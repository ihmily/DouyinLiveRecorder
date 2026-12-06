import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('segment_callback', Path(__file__).resolve().parents[1] / 'src/segment_callback.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class SegmentCallbackTest(unittest.TestCase):
    def test_partial_duplicate_and_final_entries(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(module.subprocess, 'run') as run:
            run.return_value.returncode = 0
            monitor = module.SegmentCallbacks(str(Path(temp) / '片段_%03d.ts'), 'python handler.py', '主播', 'TS')
            with open(monitor.list_path, 'wb') as listing:
                listing.write('片段_000.ts,0,1\n片'.encode())
            monitor.poll()
            with open(monitor.list_path, 'ab') as listing:
                listing.write('段_001.ts,1,2\n片段_000.ts,0,1\n'.encode())
            monitor.close()
            monitor.worker.join(2)
            self.assertFalse(monitor.worker.is_alive())
            paths = [call.args[0][5] for call in run.call_args_list]
            self.assertEqual(paths, [str((Path(temp) / '片段_000.ts').resolve()), str((Path(temp) / '片段_001.ts').resolve())])
            self.assertFalse(Path(monitor.list_path).exists())
