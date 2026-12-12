# 持续监控列表动态维护：状态迁移与并发安全（离线单元测试）
#
# 被测实现（2026-12-12 落地）：
#   main.monitor_url_set   持续监控列表（未开播 / 已开播但尚未开始录制）
#   main.recording_url_set 已开始录制、已移出监控列表的 URL
#   main.monitoring        恒等于 monitor_url_set 长度，不再增量维护
#   src/notify.mark_recording_started / mark_recording_ended  两个集合之间的唯一迁移入口
#   main._reconcile_monitor_url_set                          主循环每轮整体对账
#
# 本文件锁两件事，且一律驱动真实实现（不重写状态机、不在测试里复刻判定）：
#   ① 状态迁移：监控 → 录制 → 监控的完整闭环、重复信号、注释/暂停边界、反复抖动；
#   ② 并发：多线程同时迁移与对账时，「同一 URL 不同时存在于两个集合」与「monitoring 恒等于
#      列表长度」两个不变量不得被破坏，且不得死锁。
# 并发判据刻意分两层：
#   行为层——高争用线程 + 持锁快照采样，证明「实际运行中确实没撞车」；
#   结构层——写操作必须持锁的探针（TestLockDiscipline），确定性抓住「漏锁但恰好没撞车」。
# 只留行为层会在 CI 上既可能假绿（没撞上窗口）也可能随机红（采样到合法中间态），故两层都要。

import threading
from collections.abc import Callable
from typing import Any
from unittest.mock import MagicMock

import pytest

import main
from src import notify

_ROOM_A = "https://live.douyin.com/1001"
_ROOM_B = "https://www.huya.com/2002"
_ROOM_C = "https://www.douyu.com/3003"
# 争用强度：8 线程 × 40 轮在本地是亚秒级，既足够撞开锁窗口，又不拖慢全量测试。
_WORKERS = 8
_LOOPS = 40
# 所有 join/wait 的统一上限：并发用例的价值是「正常完成」，超时即视为死锁而不是等满测试超时。
_JOIN_TIMEOUT = 15.0


def _pin_state(
    monkeypatch: pytest.MonkeyPatch,
    monitored: set[str],
    recording: set[str],
    lock: Any = None,
) -> None:
    # 监控列表是 main 的模块级状态：显式钉死起点，否则同进程前一个用例留下的条目会污染断言。
    # lock 取 Any：并发用例要把它换成锁探针（见 _LockProbe），与 threading.Lock 同协议但非同类型。
    monkeypatch.setattr(main, "monitor_url_set", set(monitored), raising=False)
    monkeypatch.setattr(main, "recording_url_set", set(recording), raising=False)
    monkeypatch.setattr(main, "monitoring", len(monitored), raising=False)
    monkeypatch.setattr(main, "record_state_lock", threading.Lock() if lock is None else lock, raising=False)
    # 对账读取的三个暂停开关：默认钉在「正常录制」一侧，单条用例再按需翻转。
    monkeypatch.setattr(main, "exit_recording", False, raising=False)
    monkeypatch.setattr(main, "disk_limited", False, raising=False)
    monkeypatch.setattr(main, "recording_enabled", True, raising=False)


def _locked_snapshot() -> tuple[set[str], set[str], int]:
    # 三件状态必须同一次持锁取出：分三次读会让断言基于三个不同时刻，出现「快照本身不自洽」的假红。
    with main.record_state_lock:
        return set(main.monitor_url_set), set(main.recording_url_set), main.monitoring


def _problem_in_state() -> list[str]:
    # 两个核心不变量的持锁判定。必须持锁读：mark_recording_started 内部按
    # 「先入录制集合、后出监控列表」两步走，那一瞬的中间态是设计使然，无锁读会把它误判成违规。
    monitor, recording, monitoring = _locked_snapshot()
    problems: list[str] = []
    both = monitor & recording
    if both:
        problems.append(f"同一 URL 同时在监控列表与录制集合: {sorted(both)}")
    if monitoring != len(monitor):
        problems.append(f"monitoring={monitoring} 与监控列表长度 {len(monitor)} 不一致")
    return problems


class _LockProbe:
    # 可观测的 record_state_lock 替身：转发真实互斥，并记录「当前由哪个线程持有」。
    # 在释放点（临界区出口）顺带校验不变量——所有迁移都在锁内完成，出口仍不互斥或计数未派生，
    # 就只可能是实现漏锁/漏更新，与调度时序无关，因此该判据是确定性的。
    def __init__(self, problems: list[str]) -> None:
        self._real = threading.Lock()
        self.depth = 0
        self.owner: int | None = None
        self.acquisitions = 0
        self.problems = problems

    def __enter__(self) -> "_LockProbe":
        self._real.acquire()
        self.acquisitions += 1
        self.owner = threading.get_ident()
        self.depth += 1
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.depth -= 1
        if self.depth == 0:
            self.owner = None
            # 此刻仍持真实锁：读到的是临界区内的最终状态，不受其它线程影响。
            both = main.monitor_url_set & main.recording_url_set
            if both:
                self.problems.append(f"临界区出口仍互斥失败: {sorted(both)}")
            if main.monitoring != len(main.monitor_url_set):
                self.problems.append(
                    f"临界区出口 monitoring={main.monitoring} 与列表长度 {len(main.monitor_url_set)} 不一致"
                )
        self._real.release()

    @property
    def held_by_current_thread(self) -> bool:
        return self.depth > 0 and self.owner == threading.get_ident()


class _GuardedSet(set[str]):
    # 写操作探针：任何未持 record_state_lock 的增删都当场记账。
    # 只压并发跑不出「漏锁但恰好没撞车」的形态（单线程也漏锁），故用结构判据补位。
    def __init__(self, label: str, probe: _LockProbe, problems: list[str], initial: set[str]) -> None:
        super().__init__(initial)
        self._label = label
        self._probe = probe
        self._problems = problems

    def _require_lock(self, op: str) -> None:
        if not self._probe.held_by_current_thread:
            self._problems.append(f"{self._label}.{op} 未持 record_state_lock")

    def add(self, element: str) -> None:
        self._require_lock("add")
        super().add(element)

    def discard(self, element: object) -> None:
        # 形参必须是 object：typeshed 里 set.discard 接受任意对象（非成员即无操作），
        # 收窄成 str 会违反 Liskov，mypy 与 basedpyright 都会判 override 不兼容。
        self._require_lock("discard")
        super().discard(element)

    def remove(self, element: str) -> None:
        self._require_lock("remove")
        super().remove(element)

    def clear(self) -> None:
        self._require_lock("clear")
        super().clear()

    def update(self, *others: Any) -> None:
        self._require_lock("update")
        super().update(*others)


def _run_workers(target: Callable[[int], None], count: int = _WORKERS) -> list[BaseException]:
    # 统一起停：Barrier 让所有线程尽量同一时刻进入临界区（最大化争用）；
    # 线程内异常必须显式收集——子线程抛错不会回传主线程，只靠最终状态断言会假绿。
    errors: list[BaseException] = []
    barrier = threading.Barrier(count)

    def wrapped(index: int) -> None:
        try:
            barrier.wait(timeout=_JOIN_TIMEOUT)
            target(index)
        except BaseException as exc:
            errors.append(exc)

    threads = [threading.Thread(target=wrapped, args=(index,), daemon=True) for index in range(count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=_JOIN_TIMEOUT)
    assert not any(thread.is_alive() for thread in threads), "并发用例线程未在超时内结束（疑似死锁）"
    return errors


class _InvariantWatcher:
    # 持锁快照采样器：worker 运行期间持续检查两个不变量，任何一次采样失败即记账。
    # 进入时先等「第一次采样落地」再放 worker 进来：否则 worker 可能在 watcher 启动前就跑完，
    # 采样 0 次的 watcher 会让这条用例对不变量什么都没证明。
    def __init__(self) -> None:
        self._stop = threading.Event()
        self._first = threading.Event()
        self.problems: list[str] = []
        self.samples = 0
        self._thread = threading.Thread(target=self._run, daemon=True)

    def _run(self) -> None:
        while True:
            self.problems.extend(_problem_in_state())
            self.samples += 1
            self._first.set()
            if self._stop.wait(0.001):
                return

    def __enter__(self) -> "_InvariantWatcher":
        self._thread.start()
        assert self._first.wait(_JOIN_TIMEOUT), "不变量采样线程未能启动"
        return self

    def __exit__(self, *exc_info: object) -> None:
        self._stop.set()
        self._thread.join(timeout=_JOIN_TIMEOUT)
        assert not self._thread.is_alive(), "不变量采样线程未退出"


class TestLifecycleTransitions:
    # 单线程下的状态机闭环：每次迁移后三件状态（两个集合 + 派生计数）都必须同时正确。

    def test_full_cycle_between_monitoring_and_recording(self, monkeypatch: pytest.MonkeyPatch) -> None:
        _pin_state(monkeypatch, {_ROOM_A, _ROOM_B}, set())
        assert _locked_snapshot() == ({_ROOM_A, _ROOM_B}, set(), 2)

        notify.mark_recording_started(_ROOM_A)
        assert _locked_snapshot() == ({_ROOM_B}, {_ROOM_A}, 1), "已开始录制的房间必须移出监控并计入录制集合"

        notify.mark_recording_ended(_ROOM_A)
        assert _locked_snapshot() == ({_ROOM_A, _ROOM_B}, set(), 2), "关播必须回到监控列表并退出录制集合"

        # 第二轮开播/关播：同一 URL 反复进出不得残留旧归属，也不得让计数累积
        notify.mark_recording_started(_ROOM_A)
        assert _locked_snapshot() == ({_ROOM_B}, {_ROOM_A}, 1)
        notify.mark_recording_ended(_ROOM_A)
        assert _locked_snapshot() == ({_ROOM_A, _ROOM_B}, set(), 2)
        assert _problem_in_state() == []

    def test_reconcile_reflects_recording_state(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 钩子与主循环对账是两套入口，必须对同一份状态给出同一结论。
        _pin_state(monkeypatch, set(), set())
        all_urls = {_ROOM_A, _ROOM_B}
        main._reconcile_monitor_url_set(all_urls, set(), set())
        assert _locked_snapshot() == (all_urls, set(), 2)

        notify.mark_recording_started(_ROOM_A)
        main._reconcile_monitor_url_set(all_urls, set(), set())
        assert _locked_snapshot() == ({_ROOM_B}, {_ROOM_A}, 1), "录制中的房间不得被对账重新放回监控列表"

        notify.mark_recording_ended(_ROOM_A)
        assert _locked_snapshot() == (all_urls, set(), 2), "关播即回到列表，不必等下一轮对账"
        main._reconcile_monitor_url_set(all_urls, set(), set())
        assert _locked_snapshot() == (all_urls, set(), 2), "下一轮对账必须与恢复钩子的结论一致"

    def test_commented_room_stays_out_after_stream_end(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 录制期间用户把该行注释掉：关播钩子会把 URL 加回列表，但对账必须按配置把它摘掉。
        # 短暂窗口无害——主循环的拉起判据取自配置解析（text_no_repeat_url），不读监控列表。
        _pin_state(monkeypatch, set(), {_ROOM_A})
        main._reconcile_monitor_url_set({_ROOM_A, _ROOM_B}, {_ROOM_A}, set())
        assert _locked_snapshot() == ({_ROOM_B}, {_ROOM_A}, 1)

        notify.mark_recording_ended(_ROOM_A)
        main._reconcile_monitor_url_set({_ROOM_A, _ROOM_B}, {_ROOM_A}, set())
        assert _locked_snapshot() == ({_ROOM_B}, set(), 1), "被注释的房间不得因关播恢复而重新进入监控"
        assert _problem_in_state() == []

    def test_paused_state_clears_list_even_after_restore_hook(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 暂停态（退出 / 磁盘满 / 停止录制）本轮不拉起任何房间：恢复钩子照常执行，但对账必须重新清空，
        # 否则恢复瞬间 monitoring 会虚高、喂给调度器的活跃数偏大。
        _pin_state(monkeypatch, {_ROOM_B}, {_ROOM_A})
        monkeypatch.setattr(main, "exit_recording", True)
        main._reconcile_monitor_url_set({_ROOM_A, _ROOM_B}, set(), set())
        assert _locked_snapshot() == (set(), {_ROOM_A}, 0)

        notify.mark_recording_ended(_ROOM_A)
        main._reconcile_monitor_url_set({_ROOM_A, _ROOM_B}, set(), set())
        assert _locked_snapshot() == (set(), set(), 0), "暂停态下恢复钩子不得留下监控假象"

    def test_flapping_cycles_keep_single_membership(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 反复开播/关播（主播抖断流）：单线程 200 轮后归属必须唯一、计数不得漂移。
        _pin_state(monkeypatch, {_ROOM_A, _ROOM_B}, set())
        for _ in range(200):
            notify.mark_recording_started(_ROOM_A)
            notify.mark_recording_ended(_ROOM_A)
        assert _locked_snapshot() == ({_ROOM_A, _ROOM_B}, set(), 2)
        assert _problem_in_state() == []


class TestLockDiscipline:
    # 结构层判据：两个集合与派生计数的每一次写都必须发生在 record_state_lock 内。
    # 这条不依赖调度——漏锁的实现在单线程下就会被抓住，不会等到 CI 偶发撞车。

    def test_all_mutations_happen_under_record_state_lock(self, monkeypatch: pytest.MonkeyPatch) -> None:
        problems: list[str] = []
        probe = _LockProbe(problems)
        monitor = _GuardedSet("monitor_url_set", probe, problems, {_ROOM_A, _ROOM_B})
        recording = _GuardedSet("recording_url_set", probe, problems, set())
        _pin_state(monkeypatch, set(), set(), lock=probe)
        monkeypatch.setattr(main, "monitor_url_set", monitor, raising=False)
        monkeypatch.setattr(main, "recording_url_set", recording, raising=False)
        monkeypatch.setattr(main, "monitoring", len(monitor), raising=False)
        # 房间线程退出清理同样在临界区内动状态，一并纳入探针覆盖
        monkeypatch.setattr(main, "recording", {"序号1 主播"}, raising=False)
        monkeypatch.setattr(main, "recording_time_list", {"序号1 主播": []}, raising=False)
        monkeypatch.setattr(main, "url_comments", set(), raising=False)
        monkeypatch.setattr(main, "running_list", [_ROOM_A], raising=False)
        monkeypatch.setattr(main, "color_obj", MagicMock(), raising=False)

        def cycle(url: str) -> None:
            notify.mark_recording_started(url)
            notify.mark_recording_ended(url)
            main._reconcile_monitor_url_set({_ROOM_A, _ROOM_B, _ROOM_C}, set(), set())
            notify.remove_room_from_running(url)
            notify.clear_record_info("序号1 主播", url)

        # 单线程段抓「根本没加锁」，多线程段抓「只在某条路径加锁」
        for url in (_ROOM_A, _ROOM_B, _ROOM_C):
            cycle(url)
        threads = [threading.Thread(target=cycle, args=(url,), daemon=True) for url in (_ROOM_A, _ROOM_B, _ROOM_C)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=_JOIN_TIMEOUT)

        assert not any(thread.is_alive() for thread in threads), "锁探针替换后出现死锁"
        assert problems == [], f"存在未持 record_state_lock 的写操作或临界区出口不变量失败: {problems}"
        assert probe.acquisitions > 0, "探针从未被获取：被测路径根本没走锁，判据失去意义"


class TestConcurrentTransitions:
    # 行为层判据：多线程同时迁移/对账，最终状态与运行期不变量都必须成立。

    def test_concurrent_start_marks_room_once(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 重复开播通知（同一房间被多路同时判定为「已开播」）：只登记一次，且不得误伤其它房间。
        _pin_state(monkeypatch, {_ROOM_A, _ROOM_B}, set())

        def worker(_index: int) -> None:
            for _ in range(_LOOPS):
                notify.mark_recording_started(_ROOM_A)

        errors = _run_workers(worker)
        assert errors == [], f"迁移线程内抛错: {errors!r}"
        assert _locked_snapshot() == ({_ROOM_B}, {_ROOM_A}, 1)
        assert _problem_in_state() == []

    def test_concurrent_end_restores_room_once(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 重复关播通知：URL 只回到列表一次，计数不得被重复递增。
        _pin_state(monkeypatch, {_ROOM_B}, {_ROOM_A})

        def worker(_index: int) -> None:
            for _ in range(_LOOPS):
                notify.mark_recording_ended(_ROOM_A)

        errors = _run_workers(worker)
        assert errors == [], f"迁移线程内抛错: {errors!r}"
        assert _locked_snapshot() == ({_ROOM_A, _ROOM_B}, set(), 2)
        assert _problem_in_state() == []

    def test_mixed_start_end_keeps_invariant_under_contention(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 多房间交叉开播/关播：每个 worker 内 start→end 成对，故全局最后一次操作必然是某个 end，
        # 终态必须是「全部在监控列表、录制集合为空」。
        rooms = (_ROOM_A, _ROOM_B, _ROOM_C)
        _pin_state(monkeypatch, set(rooms), set())

        def worker(index: int) -> None:
            for step in range(_LOOPS):
                url = rooms[(index + step) % len(rooms)]
                notify.mark_recording_started(url)
                notify.mark_recording_ended(url)

        with _InvariantWatcher() as watcher:
            errors = _run_workers(worker)

        assert errors == [], f"迁移线程内抛错: {errors!r}"
        assert _locked_snapshot() == (set(rooms), set(), 3), "成对迁移结束后全部房间必须回到监控列表"
        assert watcher.problems == [], f"并发迁移期间不变量被破坏: {watcher.problems}"
        assert watcher.samples > 0
        # 对账与钩子不得各说各话
        main._reconcile_monitor_url_set(set(rooms), set(), set())
        assert _locked_snapshot() == (set(rooms), set(), 3)

    def test_reconcile_runs_concurrently_with_transitions(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 主循环每 3 秒对账一次，房间线程随时可能开播/关播：对账整体重算必须与迁移互不破坏。
        rooms = {_ROOM_A, _ROOM_B, _ROOM_C}
        _pin_state(monkeypatch, set(), set())
        stop = threading.Event()

        def reconciler() -> None:
            while not stop.wait(0.001):
                main._reconcile_monitor_url_set(rooms, set(), set())

        def worker(index: int) -> None:
            ordered = (_ROOM_A, _ROOM_B, _ROOM_C)
            for step in range(_LOOPS):
                url = ordered[(index + step) % len(ordered)]
                notify.mark_recording_started(url)
                notify.mark_recording_ended(url)

        with _InvariantWatcher() as watcher:
            recon_thread = threading.Thread(target=reconciler, daemon=True)
            recon_thread.start()
            errors = _run_workers(worker)
            stop.set()
            recon_thread.join(timeout=_JOIN_TIMEOUT)

        assert not recon_thread.is_alive(), "对账线程未退出（疑似死锁）"
        assert errors == [], f"迁移线程内抛错: {errors!r}"
        assert watcher.problems == [], f"对账与迁移并发期间不变量被破坏: {watcher.problems}"
        main._reconcile_monitor_url_set(rooms, set(), set())
        assert _locked_snapshot() == (rooms, set(), 3)

    def test_cleanup_paths_do_not_double_adjust_counter(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # 房间线程退出清理（remove_room_from_running / clear_record_info）与关播钩子可能同时跑：
        # 旧实现会在两条路径各扣一次 monitoring，这里锁住「只有迁移钩子写计数、且由长度派生」。
        _pin_state(monkeypatch, {_ROOM_B}, {_ROOM_A})
        monkeypatch.setattr(main, "recording", {"序号1 主播"}, raising=False)
        monkeypatch.setattr(main, "recording_time_list", {"序号1 主播": []}, raising=False)
        monkeypatch.setattr(main, "url_comments", set(), raising=False)
        monkeypatch.setattr(main, "running_list", [_ROOM_A], raising=False)
        monkeypatch.setattr(main, "color_obj", MagicMock(), raising=False)

        def worker(index: int) -> None:
            for _ in range(_LOOPS):
                if index % 3 == 0:
                    notify.mark_recording_ended(_ROOM_A)
                elif index % 3 == 1:
                    notify.clear_record_info("序号1 主播", _ROOM_A)
                else:
                    notify.remove_room_from_running(_ROOM_A)

        errors = _run_workers(worker)
        assert errors == [], f"清理线程内抛错: {errors!r}"
        assert _locked_snapshot() == ({_ROOM_A, _ROOM_B}, set(), 2), "清理路径不得改写由列表派生的计数"
        assert main.monitoring >= 0

    def test_no_deadlock_between_transitions_and_room_cleanup(self, monkeypatch: pytest.MonkeyPatch) -> None:
        _pin_state(monkeypatch, {_ROOM_A, _ROOM_B}, {_ROOM_C})
        monkeypatch.setattr(main, "recording", {"序号1 主播"}, raising=False)
        monkeypatch.setattr(main, "recording_time_list", {"序号1 主播": []}, raising=False)
        monkeypatch.setattr(main, "url_comments", {_ROOM_C}, raising=False)
        monkeypatch.setattr(main, "running_list", [_ROOM_C], raising=False)
        monkeypatch.setattr(main, "color_obj", MagicMock(), raising=False)

        def worker(_index: int) -> None:
            # 四条都会拿 record_state_lock：任何一个嵌套持锁/锁序反转都会在这里挂住
            notify.mark_recording_started(_ROOM_A)
            notify.mark_recording_ended(_ROOM_A)
            notify.remove_room_from_running(_ROOM_B)
            notify.clear_record_info("序号1 主播", _ROOM_C)

        errors = _run_workers(worker)
        assert errors == [], f"并发线程内抛错: {errors!r}"
        monitor, recording, monitoring = _locked_snapshot()
        # A 反复进出后只应剩「在监控列表」一种归属；B 只被退出清理触及，不得被误移除；
        # C 的录制归属只由 mark_recording_ended 摘除——退出清理不得替它迁移。
        assert _ROOM_A in monitor and _ROOM_A not in recording
        assert _ROOM_B in monitor
        assert recording == {_ROOM_C}, "房间线程退出清理不得擅自改写录制集合"
        assert monitoring == len(monitor)
        assert _problem_in_state() == []
