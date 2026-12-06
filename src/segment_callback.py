"""Dispatch FFmpeg segment completion events without blocking recording."""
import csv
import logging
import os
from pathlib import Path
import queue
import shlex
import subprocess
import tempfile
import threading

log = logging.getLogger(__name__)


class SegmentCallbacks:
    def __init__(self, output_template, command, record_name, save_type):
        self.directory = Path(output_template).parent.resolve()
        self.command = command
        self.record_name = record_name
        self.save_type = save_type
        fd, self.list_path = tempfile.mkstemp(prefix='douyin-segments-', suffix='.csv')
        os.close(fd)
        self.offset = 0
        self.pending = b''
        self.seen = set()
        self.jobs = queue.Queue()
        self.worker = threading.Thread(target=self._worker, daemon=True)
        self.worker.start()

    def ffmpeg_options(self):
        return ['-segment_list', self.list_path, '-segment_list_type', 'csv']

    def poll(self):
        try:
            with open(self.list_path, 'rb') as source:
                source.seek(self.offset)
                data = source.read()
                self.offset = source.tell()
        except OSError:
            log.exception('Unable to read segment list')
            return
        lines = (self.pending + data).split(b'\n')
        self.pending = lines.pop()
        for line in lines:
            try:
                row = next(csv.reader([line.decode('utf-8')]))
                name = row[0]
                if not name:
                    continue
                path = Path(name)
                if not path.is_absolute():
                    path = self.directory / path
                path = str(path.resolve())
                if path not in self.seen:
                    self.seen.add(path)
                    self.jobs.put(path)
            except (UnicodeError, csv.Error, IndexError):
                log.exception('Invalid segment list entry')

    def close(self):
        self.poll()
        self.jobs.put(None)
        try:
            os.unlink(self.list_path)
        except FileNotFoundError:
            pass

    def _worker(self):
        while True:
            path = self.jobs.get()
            if path is None:
                return
            try:
                args = shlex.split(self.command, posix=os.name != 'nt')
                args += ['--record_name', self.record_name, '--save_file_path', path,
                         '--save_type', self.save_type]
                result = subprocess.run(args, check=False)
                if result.returncode:
                    log.error('Segment callback failed (%s): %s', result.returncode, path)
            except (OSError, ValueError):
                log.exception('Unable to run segment callback: %s', path)
