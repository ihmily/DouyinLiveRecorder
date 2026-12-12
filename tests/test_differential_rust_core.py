# -*- coding: utf-8 -*-
# PyO3 扩展差分测试(规格 docs/rust-acceleration/spec-phase1-url-matching.md §5):
# 同一语料依次喂纯 Python 实现(_dlr_core_mod 置 None)与 Rust 实现(标志为扩展模块),
# 断言逐例一致,锁死双实现漂移。扩展缺失时整文件 skip(规格 §5;登记原因「扩展未编译」,
# 与平台条件性跳过同口径,不违反 pytest 0 警告)。
#
# 语义基准 = 各函数 Python 原体 + 本文件语料;语料含既有回归用例的输入形态、urlsplit
# 3.14 实测角例(2026-11-29 取证:IPvFuture/IPv4 入括号/zone/端口/NFKC)、clean_name 的
# Unicode 重语义样本(ZWJ/旗帜/皮肤色调/保留名/60 码点边界)。
from typing import Any

import pytest

_dlr_core_module: Any = None
try:
    from src import _dlr_core as _dlr_core_module_impl

    _dlr_core_module = _dlr_core_module_impl
    _HAVE_EXT = True
except ImportError:
    _HAVE_EXT = False

pytestmark = pytest.mark.skipif(not _HAVE_EXT, reason="Rust 扩展未编译(降级形态,差分跳过)")


def _call_py(module: Any, func_name: str, *args: Any) -> Any:
    # 基准侧:monkeypatch 派发头标志为 None,函数走纯 Python 原体
    orig = module._dlr_core_mod
    module._dlr_core_mod = None
    try:
        return getattr(module, func_name)(*args)
    finally:
        module._dlr_core_mod = orig


def _call_rust(module: Any, func_name: str, *args: Any) -> Any:
    # 加速侧:标志为扩展模块(与本仓启用形态一致),派发头委托 Rust
    module._dlr_core_mod = _dlr_core_module
    return getattr(module, func_name)(*args)


def _call_matcher_py(matcher_factory: Any, url: str, *args: Any) -> Any:
    # 闭包形态的差分:工厂与闭包**都必须**在标志置 None 的调用窗口内执行——
    # 工厂出窗口返回、闭包出窗口调用,都会走 Rust 路径,退化为 rust-vs-rust 假差分
    # (2026-11-29 变异验证两次实锤的缺陷形态:①只 patch 工厂;②闭包出窗口调用。勿回退)。
    import main

    orig = main._dlr_core_mod
    main._dlr_core_mod = None
    try:
        return matcher_factory(*args)(url)
    finally:
        main._dlr_core_mod = orig


# ---- 共享 URL 语料:host_in_platform_list / host_matches_labels / stream_path_suffix /
# ---- is_recordable_url 四函数共用;含 urlsplit 3.14 实测角例与 SSRF 攻击形态
_URL_CORPUS = [
    # 常规流地址与配置行形态
    "https://live.douyin.com/123456",
    "https://www.huya.com/12345",
    "http://cdn.example.com/live.m3u8",
    "http://cdn.example.com/live.flv?token=abc#frag",
    "rtmp://pull.example.com/live/stream",
    "rtmps://pull.example.com/x",
    "HTTP://A.COM/x",
    "//x",
    "//host/path?query#frag",
    # 前导空白剥离(lstrip C0+space)、尾随空格保留、\t\r\n 全串移除(3.14 实测)
    "  https://a.com/x  ",
    "http://h:\t/x",
    "http://h/x\ty",
    # 端口:空端口 / 前导零 / 0 / 65535 / 越界 / 非数字(3.14 实测)
    "http://host:/",
    "http://h:0080/",
    "http://h:0/",
    "http://h:65535/",
    "http://h:65536/",
    "http://h:999999/",
    "http://h:abc/",
    # userinfo 与多 @(3.14 实测:取最后一个 @ 之后)
    "http://user@h/",
    "http://user:pw@h:99/",
    "http://user@pw@h:99/",
    # IPv6 括号:合法 / zone / IPvFuture / IPv4 入括号 / 非法字面量 / 括号失配(3.14 实测)
    "http://[::1]:8080/x",
    "http://[fe80::1%25eth0]/",
    "http://[fe80::1%eth0]/",
    "http://[::ffff:1.2.3.4]/",
    "http://[v1.x]/",
    "http://[vA.def]/",
    "http://[gg::1]/",
    "http://[1.2.3.4]/",
    "http://[a",
    "http://a]/",
    "http://a[b]/",
    # NFKC 注入形态(\u2100 展开为 a/c,3.14 实测构造期 ValueError)
    "http://exa\u2100mple/",
    # 无 scheme / 非法 scheme 首字符(3.14 实测:1http 整体为 path)
    "live.douyin.com/123",
    "1http://a/",
    "ht tp://a/",
    # 安全防线:file / concat / '-' 前缀 / 裸空白 / 控制字符
    "file:///etc/passwd",
    "file://C:/x",
    "concat:1-2",
    "-i foo",
    "http://h/ x",
    "http://h/\x01",
    "http://h/\x7f",
    # 安全防线:路径携带平台名(准入子串误判形态,SSRF 注释里的攻击面)
    "https://attacker.com/x/douyin.com",
    "https://evilweibo.com/",
    "https://evil3.cn/",
    "https://www.3.cn/",
    # 大小写与全角
    "https://LIVE.DouYin.COM/123",
    "https://h/（x）",
]

_PROXY_ENTRIES_CORPUS = [
    # 对齐 config 默认值形态:不含点号的标签、独立域名、带点号条目、过短条目、空白/斜杠/点包裹
    ["tiktok", "twitch", "shopee", "chzzk", "youtu"],
    ["www.youtube.com", "live.shopee.co", "shp.ee"],
    ["a", "", "  ", "ab"],
    [" https://tiktok.com/ ", ".douyin.", "/youtube/"],
    ["TikTok", "YouTube"],
    None,
    [],
    # 白名单命中但无解析器的形态(历史上 xhslink.com 等)
    ["xhslink.com", "wap.tlclw.com"],
]

_HOST_LABELS_CORPUS = [
    # 每项是一组片段列表,测试里 *labels 展开传入 _match_host(*fragments);
    # 平台分派表片段形态 + 标签边界攻击面(main.py 注释里的 SSRF 用例)
    ["douyin.com", "v.douyin.com"],
    ["live.shopee.co", "shp.ee"],
    ["www.youtube.com", "youtu.be"],
    ["tb.cn", "tbzb.taobao.com", "huodong.m.taobao.com"],
    ["3.cn", "m.jd.com"],
    ["weibo.com"],
    ["3.cn"],
    ["a"],
    ["https://probe.example/", "  .example.  "],
]


@pytest.mark.parametrize("url", _URL_CORPUS)
@pytest.mark.parametrize("entries", _PROXY_ENTRIES_CORPUS)
def test_differential_host_in_platform_list(url: str, entries: list[str] | None) -> None:
    import main

    assert _call_py(main, "_host_in_platform_list", url, entries) == _call_rust(
        main, "_host_in_platform_list", url, entries
    )


@pytest.mark.parametrize("url", _URL_CORPUS)
@pytest.mark.parametrize("labels", _HOST_LABELS_CORPUS)
def test_differential_host_matches_labels(url: str, labels: list[str]) -> None:
    import main

    # 工厂与闭包都在窗口内:见 _call_matcher_py 注释(假差分缺陷形态)
    py_result = _call_matcher_py(main._match_host, url, *labels)
    rust_result = main._match_host(*labels)(url)
    assert py_result == rust_result, f"matcher 分歧: labels={labels!r} url={url!r}"


@pytest.mark.parametrize("url", _URL_CORPUS)
def test_differential_stream_path_suffix(url: str) -> None:
    import main

    assert _call_py(main, "_stream_path_suffix", url) == _call_rust(main, "_stream_path_suffix", url)


@pytest.mark.parametrize("url", _URL_CORPUS)
def test_differential_is_recordable_url(url: str) -> None:
    from src import stream_select as ss

    assert _call_py(ss, "_is_recordable_url", url) == _call_rust(ss, "_is_recordable_url", url)


# contains_url 语料:配置行「画质字段 vs 网址」判别,含 _URL_PATTERN 边界形态
_CONTAINS_URL_CORPUS = [
    "https://live.douyin.com/123456",
    "www.huya.com/12345",
    "http://a.b.c",
    "原画,https://live.douyin.com/1,主播名",
    "蓝光8M",
    "主播名",
    "a.b",
    "https://",
    "ftp://a.b",
    "xhttps://a.b",
    "https://a.b/c/d/e?x=1#f",
    "",
    "  https://a.b  ",
]


@pytest.mark.parametrize("string", _CONTAINS_URL_CORPUS)
def test_differential_contains_url(string: str) -> None:
    from src import stream_select as ss

    assert _call_py(ss, "contains_url", string) == _call_rust(ss, "contains_url", string)


# clean_name 语料:Unicode 重语义样本为主(规格 §4.2:ZWJ/旗帜/皮肤色调/变体选择子),
# 外加保留名、全角、控制字符、60 码点边界(中文/混合/恰好 60/恰好 61)
_CLEAN_NAME_CORPUS = [
    "主播小美",
    "CON",
    "CON.txt",
    "PRN",
    "COM1",
    "LPT9",
    "a&b",
    "（全角）括号",
    "auxiliary",  # 保留名前缀但非整段,不得误改名
    "con",  # 小写保留名:upper 后命中
    "blank\u3000space",  # 全角空格 isspace 形态
    "ctrl\x01char",
    "del\x7fchar",
    # emoji 家族(规格 §4.2 高发差异点:ZWJ 组合 / 旗帜 / 皮肤色调 / 变体选择子)
    "主播\u2764\ufe0f🔥",
    "家庭\U0001f468\u200d\U0001f469\u200d\U0001f467\u200d\U0001f466",
    "旗帜\U0001f1e9\U0001f1f0",
    "肤色\U0001f44d\U0001f3fb",
    "文本\u00a0不断行空格",
    # 截断边界:60 码点整 / 61 触发截断 / 中文长名
    "a" * 60,
    "a" * 61,
    "名" * 60,
    "名" * 61,
    "混a合" * 15 + "尾",
    "",
    "   ",
    "&&&",
    "...",
]


@pytest.mark.parametrize("text", _CLEAN_NAME_CORPUS)
def test_differential_clean_name(text: str) -> None:
    from src import stream_select as ss

    # 双侧都经生产派发头(main.rstr / main.clean_emoji 以相同实参传给 Rust)
    assert _call_py(ss, "clean_name", text) == _call_rust(ss, "clean_name", text)


# get_quality_code:全档位 + 蓝光细粒度 + 未知回退
_QUALITY_CORPUS = [
    "原画",
    "蓝光",
    "蓝光30M",
    "蓝光20M",
    "蓝光8M",
    "蓝光4M",
    "超清",
    "高清",
    "标清",
    "流畅",
    "蓝光4m",  # 大小写敏感:不在表内回退 OD
    "蓝光2M",
    "",
    "OD",
]


@pytest.mark.parametrize("qn", _QUALITY_CORPUS)
def test_differential_get_quality_code(qn: str) -> None:
    from src import stream_select as ss

    assert _call_py(ss, "get_quality_code", qn) == _call_rust(ss, "get_quality_code", qn)


# 分派表差分:全部平台解析器 matcher(生产闭包)在同一 URL 上双实现结果逐一一致——
# 闭包经派发头读 main._dlr_core_mod,monkeypatch 该标志即切换其内层实现(静态锁
# test_every_platform_host_matches_without_scheme 的差分版,覆盖 _match_host 全量标签)
def test_differential_platform_matchers_consistency(monkeypatch: pytest.MonkeyPatch) -> None:
    import main

    matchers = [m for m, _ in main._PLATFORM_RESOLVERS]
    for m in matchers:
        for url in _URL_CORPUS:
            monkeypatch.setattr(main, "_dlr_core_mod", None)
            py_result = m(url)
            monkeypatch.setattr(main, "_dlr_core_mod", _dlr_core_module)
            rust_result = m(url)
            assert py_result == rust_result, f"matcher 分歧: {url!r}"


def test_differential_core_version_matches_project() -> None:
    import tomllib
    from pathlib import Path

    from src import _dlr_core

    # crate 版本跟随主仓 pyproject version(规格 §2 注):错位说明发版清单漏同步
    pyproject = Path(__file__).resolve().parent.parent / "pyproject.toml"
    version = tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"]["version"]
    assert _dlr_core.core_version() == version


# ---- SSRF 同域判定族差分(_registrable_domain / _is_same_probe_scope) ----
# 两函数决定「派生跳是否沿用原请求头(含 Cookie)」,判错即凭据外泄面,故逐例双实现比对。
# 语料含:公共后缀表逐条、退位边界、IPv4 字面量形态、标签数 1~5、urlsplit 异常面
# (非法括号主机名必须**原样抛 ValueError**,静默降级成 False 会让调用方少剥一次 Cookie)。

_REGISTRABLE_CORPUS = [
    # 常规与退位边界
    "a.b.example.com",
    "a.b.c.example.com",
    "a.b.c.d.example.com",
    "example.com",
    "a.b",
    "a",
    "",
    ".",
    "..",
    "...",
    "a..b.c",
    ".a.b.c",
    "a.b.c.",
    # 公共后缀表命中(末两段是公共后缀 → 退前三段;三段时返回 "")
    "a.example.co.kr",
    "a.b.example.co.kr",
    "example.co.kr",
    "co.kr",
    "a.example.co.uk",
    "a.b.example.co.uk",
    "a.example.com.cn",
    "a.b.example.com.cn",
    "y.com.cn",
    "a.b.co.jp",
    "b.co.jp",
    "a.b.com.au",
    "b.com.au",
    # 大小写:注册域不做小写化(调用方先 lower 过 host)
    "A.B.EXAMPLE.COM",
    "a.b.CO.KR",
    # IPv4 字面量形态(命中 _IPV4_HOST_PATTERN → 返回 "")
    "1.2.3.4",
    "12.34.56.78",
    "123.456.789.0",
    "999.999.999.999",
    "0.0.0.0",
    "255.255.255.255",
    "1.2.3",
    "1.2.3.4.5",
    "0000.1.2.3",
    "1234.2.3.4",
    "1.2.3.4.",
    ".1.2.3.4",
    "1.2.3.4a",
    "a1.2.3.4",
    "1.2.3.4:80",
    "1.2.3.4/24",
    "1.2.3.4 ",
    " 1.2.3.4",
    "1.2.3.4\n",
    # 非 ASCII 主机名:派发头的 isascii 闸使其回退原体,两侧必然一致(锁住回退路径本身)
    "１２.３.４.５",
    "١.٢.٣.٤",
    "éxample.com",
    "日本.co.jp",
]

# urlsplit 异常面:非法括号主机名在 Python 原体里抛 ValueError 且**不捕获**,
# 一路冒到 _probe_hls_segment 的 except Exception(按「列表可达」处理)。
# 扩展侧必须原样抛出同样的 ValueError —— 降级成 False 会让调用方少剥一次 Cookie。
_SAME_SCOPE_CORPUS = [
    # 同 host / 同注册域 / 跨注册域
    ("https://a.example.com/x.m3u8", "https://b.example.com/y.ts"),
    ("https://a.example.com/x", "https://a.example.com/y"),
    ("https://a.example.co.kr/x", "https://b.example.co.kr/y"),
    ("https://a.example.co.kr/x", "https://evil.co.kr/y"),
    ("https://example.com/a", "https://evil.com/b"),
    ("https://a.b.c.example.com/x", "https://d.e.example.com/y"),
    ("https://a.com/x", "https://A.COM/y"),
    ("https://a.com/x", "https://a.com:8080/y"),
    ("https://a.com/x", "//a.com/y"),
    ("https://user:pw@a.com/x", "https://a.com/y"),
    ("https://a.example.com./x", "https://b.example.com./y"),
    ("https://1.2.3.4/x", "https://5.6.7.8/y"),
    ("https://1.2.3.4/x", "https://1.2.3.4/y"),
    # 空 / 无 host
    ("", "https://a.com/x"),
    ("https://a.com/x", ""),
    ("", ""),
    ("file:///etc/passwd", "https://a.com/x"),
    ("https://a.com/x", "file:///etc/passwd"),
    ("a.example.com/x", "https://a.com/y"),
    # 前导/尾随空白与被 urlsplit 移除的 \t\r\n
    ("  https://a.com/x  ", "https://a.com/y"),
    ("https://a.com/x\t", "https://a.com/y"),
    ("https://a.com/x\n", "https://a.com/y"),
    # 端口边界
    ("https://a.com:/x", "https://a.com/y"),
    ("https://a.com:99999/x", "https://a.com/y"),
    ("https://a.com:0/x", "https://a.com/y"),
    # 合法括号主机名
    ("http://[::1]/x", "http://[::1]/y"),
    ("http://[::ffff:127.0.0.1]/x", "http://[::ffff:127.0.0.1]/y"),
    ("http://[1:2:3:4:5:6:7:8]/x", "http://[1:2:3:4:5:6:7:8]/y"),
    ("http://[fe80::1%25eth0]/x", "http://[fe80::1%25eth0]/y"),
    ("http://[v1.a]/x", "https://a.com/y"),
    ("http://[0:0:0:0:0:ffff:1.2.3.4]/x", "https://a.com/y"),
    ("http://[::1]:/x", "https://a.com/y"),
    # 非法括号主机名:必须抛 ValueError(消息逐字对齐 CPython)
    ("http://[gg::1]/x", "https://a.com/y"),
    ("https://a.com/x", "http://[gg::1]/y"),
    ("http://[1.2.3.4]/x", "https://a.com/y"),
    ("http://[::1/x", "https://a.com/y"),
    ("http://::1]/x", "https://a.com/y"),
    ("http://[fe80::1%]/x", "https://a.com/y"),
    ("http://[v]/x", "https://a.com/y"),
    ("http://[vX.y]/x", "https://a.com/y"),
    ("http://[1:2:3:4:5:6:7:8:9]/x", "https://a.com/y"),
    ("http://[::1::2]/x", "https://a.com/y"),
    ("http://[:::1]/x", "https://a.com/y"),
    ("http://[::ffff:1.2.3.4.5]/x", "https://a.com/y"),
    ("http://[1.2.3.4.5]/x", "https://a.com/y"),
    ("http://[ ]/x", "https://a.com/y"),
    ("http://[::1]x/y", "https://a.com/y"),
    ("http://a[::1]/x", "https://a.com/y"),
    # NFKC 注入防线(非 ASCII → 派发头回退原体,两侧一致)
    ("http://exam\u2100ple.com/x", "https://a.com/y"),
    ("http://a\u2100b/c", "https://a.com/y"),
]


@pytest.mark.parametrize("host", _REGISTRABLE_CORPUS)
def test_differential_registrable_domain(host: str) -> None:
    from src import stream_select as ss

    assert _call_py(ss, "_registrable_domain", host) == _call_rust(ss, "_registrable_domain", host)


@pytest.mark.parametrize("pair", _SAME_SCOPE_CORPUS)
def test_differential_is_same_probe_scope(pair: tuple[str, str]) -> None:
    from src import stream_select as ss

    base_url, derived_url = pair

    # 异常面按「类型 + 消息」双实现比对:只比返回值会把「静默降级成 False」误判成一致
    def _capture(mod_flag: Any) -> tuple[str, str]:
        orig = ss._dlr_core_mod
        ss._dlr_core_mod = mod_flag
        try:
            return ("ok", repr(ss._is_same_probe_scope(base_url, derived_url)))
        except Exception as exc:  # noqa: BLE001 —— 差分要同时比对异常类型与消息
            return (type(exc).__name__, str(exc))
        finally:
            ss._dlr_core_mod = orig

    assert _capture(None) == _capture(_dlr_core_module), f"分歧: {pair!r}"


# 公共后缀表两侧集合必须相等:改任一侧而漏同步另一侧时本条转红
def test_differential_two_level_suffix_table_parity() -> None:
    from src import _dlr_core
    from src import stream_select as ss

    for suffix in ss._TWO_LEVEL_PUBLIC_SUFFIXES:
        host = f"a.b.{suffix}"
        assert _call_py(ss, "_registrable_domain", host) == _call_rust(ss, "_registrable_domain", host)
    # 反向:扩展侧对全部 134 条都应判为公共后缀(用四段形态让退位结果可观测)
    for suffix in ss._TWO_LEVEL_PUBLIC_SUFFIXES:
        host = f"a.b.{suffix}"
        assert _dlr_core.registrable_domain(host) == f"b.{suffix}"
