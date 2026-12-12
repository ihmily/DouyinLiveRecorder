# PyO3 扩展 src._dlr_core 的类型存根（mypy / basedpyright 消费）。
# 函数清单与 rust/src/lib.rs 的 #[pymodule] 注册逐一对齐；行为契约与差分锁见
# docs/rust-acceleration/spec-phase1-url-matching.md §4。实现语义基准 = 各函数的
# Python 原体（main._host_in_platform_list / src.stream_select 等），不得单边改动。

def core_version() -> str: ...

# 对齐 main._host_in_platform_list：hostname 小写化 + 条目三段 strip + 子串比对
def host_in_platform_list(record_url: str, entries: list[str] | None) -> bool: ...

# 对齐 main._match_host 的内层匹配：标签边界判据（标签已由 Python 侧工厂归一）
def host_matches_labels(url: str, labels: list[str]) -> bool: ...

# 对齐 main._stream_path_suffix：urlsplit 取 path 后按平台 splitext 取小写扩展名
def stream_path_suffix(url: str) -> str: ...

# 对齐 src.stream_select.contains_url
def contains_url(string: str) -> bool: ...

# 对齐 src.stream_select.clean_name（rstr/clean_emoji 由 Python 侧派发头传参）
def clean_name(input_text: str, rstr: str, clean_emoji: bool) -> str: ...

# 对齐 src.stream_select.get_quality_code：未知画质回退 "OD"
def get_quality_code(qn: str) -> str: ...

# 对齐 src.stream_select._is_recordable_url：防 ffmpeg 选项注入的安全防线
def is_recordable_url(url: str) -> bool: ...

# 对齐 src.stream_select._registrable_domain：末两段 / 公共后缀退三段；IPv4 字面量与
# 单双段主机名返回 ""。调用方须保证 host 为 ASCII（\d 的 Unicode Nd 码点表随 CPython 版本变化）
def registrable_domain(host: str) -> str: ...

# 对齐 src.stream_select._is_same_probe_scope：urlsplit 的 ValueError 原样抛出（消息逐字对齐
# CPython），不得静默降级成 False；base 先于 derived 求值。调用方须保证两个 URL 均为 ASCII
def is_same_probe_scope(base_url: str, derived_url: str) -> bool: ...
