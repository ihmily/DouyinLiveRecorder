// PyO3 扩展:热点函数下沉(M2)。语义唯一基准 = Python 侧同名实现 + 既有测试;
// 每个函数的行为契约见 docs/rust-acceleration/spec-phase1-url-matching.md §4,漂移由
// tests/test_differential_rust_core.py 差分锁死。扩展内禁止 I/O / 日志 / 全局状态(§3.3)。
use pyo3::prelude::*;
use regex::Regex;
use std::collections::HashMap;
use std::sync::{Mutex, OnceLock};
use unicode_normalization::UnicodeNormalization;

// ---------------- 常量:与 Python 侧逐字对齐 ----------------

// 对齐 src/stream_select.py::_ALLOWED_STREAM_SCHEMES
const STREAM_SCHEMES: [&str; 4] = ["http", "https", "rtmp", "rtmps"];
// 对齐 main.py::_PROXY_PLATFORM_MIN_SUFFIX_LEN:过短条目(单字符/空)不参与判定
const PROXY_PLATFORM_MIN_SUFFIX_LEN: usize = 3;
// 对齐 src/stream_select.py::_MAX_NAME_CHARS(文件名长度上限,按字符数非字节)
const MAX_NAME_CHARS: usize = 60;
// 对齐 src/stream_select.py::_WINDOWS_RESERVED_NAMES(4 保留名 + COM1-9 + LPT1-9 = 22)
const WINDOWS_RESERVED_NAMES: [&str; 22] = [
    "CON", "PRN", "AUX", "NUL", "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8",
    "COM9", "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
];
// 对齐 main.py 的画质映射表(未知值回退 "OD")
const QUALITY_CODES: [(&str, &str); 10] = [
    ("原画", "OD"),
    ("蓝光", "BD"),
    ("蓝光30M", "BD30"),
    ("蓝光20M", "BD20"),
    ("蓝光8M", "BD8"),
    ("蓝光4M", "BD4"),
    ("超清", "UHD"),
    ("高清", "HD"),
    ("标清", "SD"),
    ("流畅", "LD"),
];
// 对齐 src/stream_select.py::_URL_PATTERN(contains_url 判据,字面平移)
const URL_PATTERN: &str = r"(https?://)?(www\.)?[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)+(:\d+)?(/.*)?";
// 对齐 src/utils.py::_EMOJI_PATTERN:显式码点范围表,无 Unicode 类别类,regex crate 逐字面等价
const EMOJI_CLASS: &str = "[\u{1F1E0}-\u{1F1FF}\u{1F300}-\u{1F5FF}\u{1F600}-\u{1F64F}\u{1F680}-\u{1F6FF}\u{1F700}-\u{1F77F}\u{1F780}-\u{1F7FF}\u{1F800}-\u{1F8FF}\u{1F900}-\u{1F9FF}\u{1FA00}-\u{1FA6F}\u{1FA70}-\u{1FAFF}\u{2702}-\u{27B0}]+";
// 对齐 clean_name 内的控制字符清除模式(Python: r"[\x00-\x1f\x7f]")
const CONTROL_CLASS: &str = "[\\x00-\\x1f\\x7f]";
// 对齐 urllib.parse::_check_bracketed_host 的 IPvFuture 形(\z 绝对结尾,Rust regex 同名锚)
const IPFUTURE_PATTERN: &str = r"\A[vV][a-fA-F0-9]+\..+\z";

fn url_re() -> &'static Regex {
    static RE: OnceLock<Regex> = OnceLock::new();
    RE.get_or_init(|| Regex::new(URL_PATTERN).unwrap())
}
fn control_re() -> &'static Regex {
    static RE: OnceLock<Regex> = OnceLock::new();
    RE.get_or_init(|| Regex::new(CONTROL_CLASS).unwrap())
}
fn emoji_re() -> &'static Regex {
    static RE: OnceLock<Regex> = OnceLock::new();
    RE.get_or_init(|| Regex::new(EMOJI_CLASS).unwrap())
}
fn ipfuture_re() -> &'static Regex {
    static RE: OnceLock<Regex> = OnceLock::new();
    RE.get_or_init(|| Regex::new(IPFUTURE_PATTERN).unwrap())
}

// 复刻 Python str.isspace 的字符集:比 Unicode White_Space 多 \x1c-\x1f(文件分隔符),
// 少不了其他成员;is_recordable_url 的空白判定用它而非 char::is_whitespace。
fn py_isspace(c: char) -> bool {
    matches!(
        c,
        '\t' | '\n'
            | '\u{0b}'
            | '\u{0c}'
            | '\r'
            | ' '
            | '\u{1c}'
            | '\u{1d}'
            | '\u{1e}'
            | '\u{1f}'
            | '\u{85}'
            | '\u{a0}'
            | '\u{1680}'
            | '\u{2000}'..='\u{200a}'
            | '\u{2028}'
            | '\u{2029}'
            | '\u{202f}'
            | '\u{205f}'
            | '\u{3000}'
    )
}

// ---------------- urllib.parse.urlsplit 复刻(安全防线子集) ----------------
// 只对齐本仓六个函数消费的行为面:scheme 归一 / netloc 存在性 / hostname(含 zone 保留) /
// port 惰性校验 / 构造期 ValueError 全家(括号失配、IPv4 入括号、非法 IPv6、IPvFuture、
// NFKC 注入)。对照 Python 3.14 Lib/urllib/parse.py:_urlsplit/_splitnetloc/_checknetloc/
// _check_bracketed_netloc/_check_bracketed_host/SplitResult.hostname/.port,逐条平移。
// Err(ValueError) 对应 Python 侧 try/except ValueError 的捕获面。

struct SplitResult {
    scheme: String,
    netloc: Option<String>,
    path: String,
}

// str.partition 语义:按首个分隔符切成 (前段, 是否命中, 后段)
fn partition(s: &str, sep: char) -> (&str, bool, &str) {
    match s.find(sep) {
        Some(i) => (&s[..i], true, &s[i + sep.len_utf8()..]),
        None => (s, false, ""),
    }
}

// str.rpartition 语义:按最后一个分隔符切成 (前段, 是否命中, 后段)
fn rpartition(s: &str, sep: char) -> (&str, bool, &str) {
    match s.rfind(sep) {
        Some(i) => (&s[..i], true, &s[i + sep.len_utf8()..]),
        None => ("", false, s),
    }
}

// urllib.parse._splitnetloc 的索引式内联:netloc 终止于 /?# 三者中最早出现者。
// 返回 netloc 结束位置(切分点),netloc = url[start..delim],余段 = url[delim..]——
// 用索引而非返回子串,避免 rest 借用函数内局部 String 的生命周期问题(E0597)。
fn splitnetloc_delim(url: &str, start: usize) -> usize {
    let mut delim = url.len();
    for c in ['/', '?', '#'] {
        if let Some(i) = url[start..].find(c).map(|i| i + start) {
            if i < delim {
                delim = i;
            }
        }
    }
    delim
}

// ipaddress.ip_address 的 IPv4 分支:四段点分,0-255,前导零非法("0" 本身合法)
fn is_valid_ipv4(s: &str) -> bool {
    let parts: Vec<&str> = s.split('.').collect();
    if parts.len() != 4 {
        return false;
    }
    parts.iter().all(|p| {
        // CPython IPv4Address:每组须全为十进制数字、长度 1-3、无前导零(仅 "0" 允许)
        !p.is_empty()
            && p.len() <= 3
            && p.bytes().all(|b| b.is_ascii_digit())
            && (*p == "0" || !p.starts_with('0'))
            && p.parse::<u16>().map(|v| v <= 255).unwrap_or(false)
    })
}

// ipaddress.IPv6Address 的解析面:单次 "::" 压缩、组 1-4 位十六进制、
// 末组可为 IPv4 嵌入(此时 hex 组 ≤ 6)、可选 %zone(zone 非空、至多一个 %)。
// 角例期望值已实测钉定:空 zone / 双 :: / 组超 4 位 / IPv4 前导零 / 组数 9 均非法。
fn is_valid_ipv6(s: &str) -> bool {
    // zone:至多一个 '%',且 zone 段非空('fe80::1%' 非法,'fe80::1%eth0' 合法)
    let (addr, zone) = match partition(s, '%') {
        (a, true, z) => {
            if z.is_empty() || z.contains('%') {
                return false;
            }
            (a, Some(z))
        }
        (a, false, _) => (a, None),
    };
    let _ = zone; // zone 内容不限(接口名任意),合法即通过
    let addr = addr;
    if addr.contains(":::") {
        return false;
    }
    let has_compression = addr.contains("::");
    // 分左右两组:一次 "::" 切分(若右侧仍有 "::" 则已由 ::: 检查排除;
    // "::x" 形态左侧为空串,"x::" 形态右侧为空串)
    let (left, right) = match addr.find("::") {
        Some(i) => (&addr[..i], &addr[i + 2..]),
        None => (addr, ""),
    };
    if right.contains("::") {
        return false;
    }
    let l_groups: Vec<&str> = left.split(':').filter(|g| !g.is_empty()).collect();
    let r_groups: Vec<&str> = right.split(':').filter(|g| !g.is_empty()).collect();
    // IPv4 嵌入只允许出现在末组(压缩形态下右组末组,无压缩形态下左组末组)
    let mut l_groups = l_groups;
    let mut r_groups = r_groups;
    let mut has_ipv4_tail = false;
    if let Some(last) = r_groups.last() {
        if last.contains('.') {
            if !is_valid_ipv4(last) {
                return false;
            }
            has_ipv4_tail = true;
            r_groups.pop();
        }
    } else if !has_compression {
        if let Some(last) = l_groups.last() {
            if last.contains('.') {
                if !is_valid_ipv4(last) {
                    return false;
                }
                has_ipv4_tail = true;
                l_groups.pop();
            }
        }
    }
    if l_groups.iter().any(|g| g.contains('.')) || r_groups.iter().any(|g| g.contains('.')) {
        return false;
    }
    let hex_groups = l_groups.len() + r_groups.len();
    // 合法组数:纯 hex ≤ 8;带 IPv4 尾 ≤ 6(+IPv4 占 2 组)。
    // "::" 压缩隐式引入至少一个零组,故压缩形态要求 hex 组 + 1 ≤ 上限
    //('::1:2:3:4:5:6:7:8' = 8 组 + 零组 = 9 超限,非法)。
    let limit = if has_ipv4_tail { 6 } else { 8 };
    if has_compression {
        if hex_groups + 1 > limit {
            return false;
        }
    } else if hex_groups != limit {
        return false;
    }
    let hex_ok = |g: &str| {
        g.len() >= 1 && g.len() <= 4 && g.bytes().all(|b| b.is_ascii_hexdigit())
    };
    l_groups.iter().all(|g| hex_ok(g)) && r_groups.iter().all(|g| hex_ok(g))
}

// urllib.parse._check_bracketed_host:括号内 host 须为合法 IPv6(可带 zone)或 IPvFuture;
// IPv4 入括号、非法字面量一律 ValueError。
// 错误类型是 String 而非 ():is_same_probe_scope 依赖 urlsplit **原样抛出** CPython 的
// ValueError 消息(见 is_same_probe_scope 注释),只判「是否出错」会把它静默降级成 False,
// 使调用方少剥一次 Cookie。既有六函数全部按 Err(_) 消费,换类型对它们无行为影响。
fn check_bracketed_host(hostname: &str) -> Result<(), String> {
    if hostname.starts_with('v') || hostname.starts_with('V') {
        if ipfuture_re().is_match(hostname) {
            Ok(())
        } else {
            Err("IPvFuture address is invalid".to_string())
        }
    } else if is_valid_ipv6(hostname) {
        Ok(())
    } else if is_valid_ipv4(hostname) {
        Err("An IPv4 address cannot be in brackets".to_string()) // "An IPv4 address cannot be in brackets"
    } else {
        // ipaddress.ip_address() 对既非 v4 也非 v6 的串抛 ValueError,消息用 {address!r}
        Err(format!(
            "{} does not appear to be an IPv4 or IPv6 address",
            py_repr(hostname)
        ))
    }
}

// Python str.__repr__ 的 **ASCII 子集**复刻(调用方以 isascii() 保证输入为 ASCII,
// 非 ASCII 主机名留在 Python 原体处理——见 is_same_probe_scope 的范围注释)。
// 规则:含单引号且不含双引号时用双引号,否则用单引号;反斜杠/制表/换行/回车转义;
// 其余 C0 控制字符与 DEL 转义成 \xNN(Python 用小写十六进制)。
fn py_repr(s: &str) -> String {
    let quote = if s.contains('\'') && !s.contains('"') {
        '"'
    } else {
        '\''
    };
    let mut out = String::with_capacity(s.len() + 2);
    out.push(quote);
    for c in s.chars() {
        match c {
            '\\' => out.push_str("\\\\"),
            '\t' => out.push_str("\\t"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            c if c == quote => {
                out.push('\\');
                out.push(c);
            }
            c if (c as u32) < 0x20 || (c as u32) == 0x7f => {
                out.push_str(&format!("\\x{:02x}", c as u32))
            }
            c => out.push(c),
        }
    }
    out.push(quote);
    out
}

// urllib.parse._check_bracketed_netloc:与 _hostinfo 同一切分口径
fn check_bracketed_netloc(netloc: &str) -> Result<(), String> {
    let (_, _, hostinfo) = rpartition(netloc, '@');
    let (before_bracket, have_open_br, bracketed) = partition(hostinfo, '[');
    let hostname;
    if have_open_br {
        // 括号前不允许有数据
        if !before_bracket.is_empty() {
            return Err("Invalid IPv6 URL".to_string());
        }
        let (h, _, after_bracket) = partition(bracketed, ']');
        // 括号后、端口分隔符前不允许有数据
        if !after_bracket.is_empty() && !after_bracket.starts_with(':') {
            return Err("Invalid IPv6 URL".to_string());
        }
        hostname = h;
    } else {
        let (h, _, _) = partition(hostinfo, ':');
        hostname = h;
    }
    check_bracketed_host(hostname)
}

// urllib.parse._checknetloc:非 ASCII netloc 做 NFKC 归一防注入(\u2100 展开为 a/c 形)
fn checknetloc(netloc: Option<&str>) -> Result<(), String> {
    let Some(netloc) = netloc else {
        return Ok(());
    };
    if netloc.is_ascii() {
        return Ok(());
    }
    let mut n = netloc.replace('@', "");
    n = n.replace(':', "");
    n = n.replace('#', "");
    n = n.replace('?', "");
    let n2: String = n.nfkc().collect();
    if n == n2 {
        return Ok(());
    }
    if n2.chars().any(|c| "/?#@:".contains(c)) {
        // 消息按 CPython 原文拼接(非 repr):"netloc '" + netloc + "' contains invalid ..."
        return Err(format!(
            "netloc '{netloc}' contains invalid characters under NFKC normalization"
        ));
    }
    Ok(())
}

// urllib.parse._urlsplit 主体。与 Python 版差异面:None netloc 表达为 Option,
// 其余切分顺序(lstrip C0+space → 去 \t\r\n → scheme → netloc+括号校验 → # → ?)逐条平移。
// Err(String) 对应 Python 侧 try/except ValueError 的捕获面,消息逐字对齐 CPython。
fn urlsplit(url: &str) -> Result<SplitResult, String> {
    // WHATWG C0 + space 前导剥离(仅前导,尾随空格保留)
    let url = url.trim_start_matches(|c: char| (c as u32) <= 0x20);
    // \t \r \n 全串移除
    let url: String = url.replace(['\t', '\r', '\n'], "");

    let mut scheme = String::new();
    let mut rest: &str = &url;
    if let Some(i) = url.find(':') {
        if i > 0 {
            let prefix = &url[..i];
            let first = prefix.chars().next().unwrap();
            let scheme_chars_ok = prefix
                .chars()
                .all(|c| c.is_ascii_alphanumeric() || c == '+' || c == '-' || c == '.');
            if first.is_ascii_alphabetic() && scheme_chars_ok {
                scheme = prefix.to_ascii_lowercase();
                rest = &url[i + 1..];
            }
        }
    }

    let mut netloc: Option<String> = None;
    if rest.starts_with("//") {
        let delim = splitnetloc_delim(rest, 2);
        let nl = &rest[2..delim];
        let open = nl.contains('[');
        let close = nl.contains(']');
        if (open && !close) || (close && !open) {
            return Err("Invalid IPv6 URL".to_string()); // Invalid IPv6 URL(括号失配)
        }
        if open && close {
            check_bracketed_netloc(nl)?;
        }
        netloc = Some(nl.to_string());
        rest = &rest[delim..];
    }

    // 先 fragment 后 query(与 Python 顺序一致)
    let rest = match rest.find('#') {
        Some(i) => &rest[..i],
        None => rest,
    };
    let path = match rest.find('?') {
        Some(i) => &rest[..i],
        None => rest,
    };
    checknetloc(netloc.as_deref())?;
    Ok(SplitResult {
        scheme,
        netloc,
        path: path.to_string(),
    })
}

// SplitResult.hostname:hostinfo 取最后一个 @ 之后的 host 段;括号形态剥括号取内层;
// 空段返回 None;zone(% 后段)不参与小写化(Python 分区后仅 lower 前)
fn hostname_of(res: &SplitResult) -> Option<String> {
    let netloc = res.netloc.as_deref()?;
    let (_, _, hostinfo) = rpartition(netloc, '@');
    let (_, have_open_br, bracketed) = partition(hostinfo, '[');
    let raw = if have_open_br {
        let (h, _, _) = partition(bracketed, ']');
        h
    } else {
        let (h, _, _) = partition(hostinfo, ':');
        h
    };
    if raw.is_empty() {
        return None;
    }
    let (head, has_zone, zone) = partition(raw, '%');
    if has_zone {
        Some(format!("{}%{}", head.to_lowercase(), zone))
    } else {
        Some(head.to_lowercase())
    }
}

// SplitResult.port:空端口(None)、非 ASCII 数字或超 0-65535 均为 ValueError
fn port_of(res: &SplitResult) -> Result<Option<u32>, ()> {
    let netloc = match res.netloc.as_deref() {
        Some(n) => n,
        None => return Ok(None),
    };
    let (_, _, hostinfo) = rpartition(netloc, '@');
    let (_, have_open_br, bracketed) = partition(hostinfo, '[');
    let port_str = if have_open_br {
        let (_, _, after) = partition(bracketed, ']');
        let (_, _, p) = partition(after, ':');
        p
    } else {
        let (_, _, p) = partition(hostinfo, ':');
        p
    };
    if port_str.is_empty() {
        return Ok(None);
    }
    // Python: isdigit() and isascii() —— 等价于全 ASCII 数字
    if !port_str.bytes().all(|b| b.is_ascii_digit()) {
        return Err(());
    }
    match port_str.parse::<u32>() {
        Ok(v) if v <= 65535 => Ok(Some(v)),
        _ => Err(()),
    }
}

// ---------------- genericpath._splitext 复刻(平台分流) ----------------
// ntpath 的 altsep='\\'、posixpath 无 altsep;算法逐条平移:ext 从最后一个点起,
// 但跳过首个分隔符后的所有前导点('.m3u8' / '...txt' 无 ext,'a..txt' 有 ext)。
fn split_ext(p: &str) -> (&str, &str) {
    // Python 泛型算法:sepIndex=-1 表示无分隔符,i64 承载该语义
    let mut sep_index: i64 = p.rfind('/').map(|i| i as i64).unwrap_or(-1);
    // ntpath 的 altsep='\\',posixpath 无 altsep
    if cfg!(windows) {
        if let Some(i) = p.rfind('\\') {
            sep_index = sep_index.max(i as i64);
        }
    }
    let dot_index = p.rfind('.');
    if let Some(dot) = dot_index {
        if (dot as i64) > sep_index {
            // 跳过首个分隔符后的所有前导点;出现首个非点字符即取 ext
            let mut filename_index = (sep_index + 1).max(0) as usize;
            while filename_index < dot {
                if !p[filename_index..].starts_with('.') {
                    return (&p[..dot], &p[dot..]);
                }
                filename_index += 1;
            }
        }
    }
    (p, "")
}

// ---------------- PyO3 导出函数 ----------------

// 对齐 main._host_in_platform_list:hostname 小写化 + 条目三段 strip + 子串比对
#[pyfunction]
fn host_in_platform_list(record_url: &str, entries: Option<Vec<String>>) -> bool {
    let Some(entries) = entries.filter(|e| !e.is_empty()) else {
        return false;
    };
    let host = match urlsplit(record_url) {
        Ok(r) => hostname_of(&r).unwrap_or_default(),
        Err(_) => return false,
    };
    if host.is_empty() {
        return false;
    }
    for entry in entries {
        let token = entry
            .trim()
            .trim_matches('/')
            .trim_matches('.')
            .to_lowercase();
        if token.chars().count() < PROXY_PLATFORM_MIN_SUFFIX_LEN {
            continue;
        }
        if host.contains(&token) {
            return true;
        }
    }
    false
}

// 对齐 main._match_host 的内层 _m:标签边界判据(host 等于片段,或等于「标签 + . + 片段」)。
// 标签归一(strip/lower/剥 scheme)留在 Python 侧工厂,本函数只消费已归一标签。
#[pyfunction]
fn host_matches_labels(url: &str, labels: Vec<String>) -> bool {
    let host = match urlsplit(url) {
        Ok(r) => hostname_of(&r).unwrap_or_default(),
        Err(_) => return false,
    };
    if host.is_empty() {
        return false;
    }
    labels.iter().any(|l| host == *l || host.ends_with(&format!(".{l}")))
}

// 对齐 main._stream_path_suffix:urlsplit 取 path,splitext 取末段扩展名并小写化
#[pyfunction]
fn stream_path_suffix(url: &str) -> String {
    match urlsplit(url) {
        Ok(r) => split_ext(&r.path).1.to_lowercase(),
        Err(_) => String::new(),
    }
}

// 对齐 src/stream_select.contains_url
#[pyfunction]
fn contains_url(string: &str) -> bool {
    url_re().is_match(string)
}

// rstr 编译缓存:rstr 是模块级常量(main.py 全库单一取值),但 Regex::new 每次编译 ~20µs,
// 不缓存会让 clean_name 相对 Python 原体回退一个量级(Python re 自带模式缓存)。
// 按原串缓存编译产物;键集合在生产中恒为 1,Box::leak 的泄漏面有界。
static RSTR_RE_CACHE: OnceLock<Mutex<HashMap<String, &'static Regex>>> = OnceLock::new();

fn rstr_re(rstr: &str) -> PyResult<&'static Regex> {
    let cache = RSTR_RE_CACHE.get_or_init(|| Mutex::new(HashMap::new()));
    let mut guard = cache.lock().expect("rstr 缓存锁中毒");
    if let Some(re) = guard.get(rstr) {
        return Ok(re);
    }
    let body = translate_char_class(rstr)?;
    let re: &'static Regex = Box::leak(Box::new(
        Regex::new(&body).map_err(|e| pyo3::exceptions::PyRuntimeError::new_err(format!("rstr 翻译失败: {e}")))?,
    ));
    guard.insert(rstr.to_string(), re);
    Ok(re)
}

// 对齐 src/stream_select.clean_name(参数化 main.rstr / main.clean_emoji,保持调用点签名不变)。
// rstr 形状契约:单个字符类 "[ ... ]",内部转义按 Python 身份转义语义(\X → 字面 X)翻译;
// 形状不符时抛 RuntimeError —— rstr 是模块级常量,差分测试锁其形态,改形态须同步本翻译器。
#[pyfunction]
fn clean_name(input_text: &str, rstr: &str, clean_emoji: bool) -> PyResult<String> {
    let rstr_re = rstr_re(rstr)?;

    // 步骤顺序与 Python 逐条对齐,不得调换(截断/strip 的先后影响结果)
    let mut cleaned: String = rstr_re.replace_all(input_text.trim(), "_").into_owned();
    cleaned = cleaned.trim_matches('_').to_string();
    cleaned = control_re().replace_all(&cleaned, "_").into_owned();
    cleaned = cleaned.trim_matches('_').to_string();
    cleaned = cleaned.replace('（', "(").replace('）', ")");
    if clean_emoji {
        cleaned = emoji_re().replace_all(&cleaned, "_").into_owned();
        cleaned = cleaned.trim_matches('_').to_string();
    }
    cleaned = cleaned.replace('&', "_");
    // Windows 保留设备名:按第一个点切基础名,改名后接回原扩展名(CON.txt → CON_.txt)。
    // partition 第二元素是「是否命中」标志;Python partition 的中段语义:命中为 "."、未命中为 ""
    let (head, has_dot, tail) = partition(&cleaned, '.');
    let dot = if has_dot { "." } else { "" };
    let head_upper = head.to_uppercase();
    if WINDOWS_RESERVED_NAMES.contains(&head_upper.as_str()) {
        cleaned = format!("{head}_{dot}{tail}");
    }
    // 超长截断按字符数(Python len = 码点数,char count 同口径),截断后补 strip
    if cleaned.chars().count() > MAX_NAME_CHARS {
        cleaned = cleaned.chars().take(MAX_NAME_CHARS).collect();
        cleaned = cleaned.trim_matches('_').to_string();
    }
    if cleaned.is_empty() {
        Ok("空白昵称".to_string())
    } else {
        Ok(cleaned)
    }
}

// 把 Python re 单字符类翻译为 regex crate 等价类:
// ① Python 身份转义(\: \/ \* 等对非字母数字的转义)在 regex crate 是错误,剥掉反斜杠;
// ② 类内 regex 特殊字符(] \ ^ -)按类上下文转义;③ 其余字符字面保留(含全角)。
fn translate_char_class(rstr: &str) -> PyResult<String> {
    let inner = rstr
        .strip_prefix('[')
        .and_then(|s| s.strip_suffix(']'))
        .ok_or_else(|| {
            pyo3::exceptions::PyRuntimeError::new_err(
                "rstr 形状超出契约:预期单个字符类 [ ... ]",
            )
        })?;
    let mut out = String::from("[");
    let mut chars = inner.chars().peekable();
    while let Some(c) = chars.next() {
        if c == '\\' {
            // Python 身份转义:\<非字母数字> → 字面字符;字母数字转义(\d \w 等)不支持
            match chars.next() {
                Some(e) if !e.is_alphanumeric() => out.push_str(&escape_class_char(e)),
                Some(e) => {
                    return Err(pyo3::exceptions::PyRuntimeError::new_err(format!(
                        "rstr 含不支持的转义序列: \\{e}"
                    )))
                }
                None => {
                    return Err(pyo3::exceptions::PyRuntimeError::new_err(
                        "rstr 以裸反斜杠结尾",
                    ))
                }
            }
        } else {
            out.push_str(&escape_class_char(c));
        }
    }
    out.push(']');
    Ok(out)
}

// regex crate 字符类上下文的特殊字符(嵌套类 [ 亦须转义),其余字面保留
fn escape_class_char(c: char) -> String {
    match c {
        '\\' | ']' | '[' | '^' | '-' => format!("\\{c}"),
        _ => c.to_string(),
    }
}

// 对齐 src/stream_select.get_quality_code:静态映射,未知回退 "OD"
#[pyfunction]
fn get_quality_code(qn: &str) -> String {
    for (zh, code) in QUALITY_CODES {
        if zh == qn {
            return code.to_string();
        }
    }
    "OD".to_string()
}

// 对齐 src/stream_select._is_recordable_url:防 ffmpeg 选项注入的安全防线。
// 步骤顺序敏感:先拒空串/'-' 前缀/裸空白与控制字符,再 urlsplit(构造期 ValueError → False),
// 再惰性取 port(非法 → False),最后 scheme 白名单 + netloc 非空。
#[pyfunction]
fn is_recordable_url(url: &str) -> bool {
    if url.is_empty() || url.starts_with('-') {
        return false;
    }
    if url.chars()
        .any(|c| py_isspace(c) || (c as u32) < 0x20 || (c as u32) == 0x7f)
    {
        return false;
    }
    let parts = match urlsplit(url) {
        Ok(r) => r,
        Err(_) => return false,
    };
    if port_of(&parts).is_err() {
        return false;
    }
    STREAM_SCHEMES.contains(&parts.scheme.as_str())
        && parts.netloc.as_deref().is_some_and(|n| !n.is_empty())
}

// ---------------- SSRF 同域判定族(_registrable_domain / _is_same_probe_scope) ----------------
// 范围约束:**只服务 ASCII 主机名**。两处 Unicode 语义随 CPython 版本漂移,静态复刻无法同时
// 对齐本仓支持的 3.14/3.15,故非 ASCII 输入由 Python 侧派发头回退原体(见 stream_select.py):
//   ① _IPV4_HOST_PATTERN 的 \d 是 Unicode Nd —— 实测零位段数 3.14=76 / 3.15=77(2026-12-12);
//   ② str.lower() 的 final-sigma 上下文规则('ΑΣ' → 'ας')同属版本敏感面。
// 纯 ASCII 下 \d 即 [0-9]、lower() 即 ASCII 小写,语义封闭可差分证明。

// 对齐 src/stream_select.py::_TWO_LEVEL_PUBLIC_SUFFIXES(134 条,升序;取向保守:
// 漏登记只多剥一次 Cookie,错登记才是凭据外泄,故宁可多列)。与 Python 侧集合相等由
// 差分测试锁死,改一侧必须同步另一侧。
const TWO_LEVEL_PUBLIC_SUFFIXES: [&str; 134] = [
    "ac.cn", "ac.id", "ac.jp", "ac.th", "ac.uk", "co.id",
    "co.il", "co.in", "co.jp", "co.ke", "co.kr", "co.nz",
    "co.th", "co.tz", "co.uk", "co.za", "com.ae", "com.ar",
    "com.at", "com.au", "com.bd", "com.be", "com.bg", "com.bh",
    "com.bo", "com.br", "com.ch", "com.cn", "com.co", "com.cy",
    "com.cz", "com.de", "com.dk", "com.ec", "com.eg", "com.es",
    "com.fi", "com.fr", "com.gr", "com.hk", "com.hr", "com.hu",
    "com.ie", "com.is", "com.it", "com.jo", "com.kw", "com.lb",
    "com.lk", "com.lu", "com.mt", "com.mx", "com.my", "com.ng",
    "com.nl", "com.no", "com.np", "com.om", "com.pe", "com.ph",
    "com.pk", "com.pl", "com.pt", "com.py", "com.qa", "com.ro",
    "com.rs", "com.ru", "com.sa", "com.se", "com.sg", "com.sk",
    "com.tr", "com.tw", "com.ua", "com.uy", "com.ve", "com.vn",
    "edu.au", "edu.br", "edu.cn", "edu.hk", "edu.sg", "firm.in",
    "go.jp", "go.kr", "gov.au", "gov.br", "gov.cn", "gov.hk",
    "gov.uk", "idv.tw", "in.th", "ltd.uk", "me.uk", "ne.jp",
    "ne.kr", "net.au", "net.br", "net.cn", "net.hk", "net.in",
    "net.my", "net.nz", "net.ph", "net.sg", "net.tr", "net.tw",
    "net.uk", "net.vn", "or.id", "or.jp", "or.kr", "or.th",
    "org.au", "org.br", "org.cn", "org.hk", "org.in", "org.my",
    "org.nz", "org.ph", "org.sg", "org.tr", "org.tw", "org.uk",
    "org.vn", "org.za", "pe.kr", "plc.uk", "re.kr", "sch.uk",
    "web.id", "web.za",
];

// 对齐 _IPV4_HOST_PATTERN.fullmatch:判「是不是点分四段字面量」,命中即返回 ""
// (让调用方走 host 全等比较的保守分支,避免 example.com / evil.com 被误判同域)。
// 用 \A...\z 而非 ^...$:Python fullmatch 要求整串匹配,`1.2.3.4\n` 实测不匹配,
// 而 Rust 的 $ 默认也允许尾随换行,故必须钉 \z。
fn ipv4_host_re() -> &'static Regex {
    static RE: OnceLock<Regex> = OnceLock::new();
    RE.get_or_init(|| Regex::new(r"\A\d{1,3}(?:\.\d{1,3}){3}\z").unwrap())
}

// 对齐 src/stream_select.py::_registrable_domain。末两段命中公共后缀表时退到前三段;
// 三段时退位后与「末两段比较」等价,返回 "" 让调用方走剥 Cookie 的保守分支。
#[pyfunction]
fn registrable_domain(host: &str) -> String {
    if ipv4_host_re().is_match(host) {
        return String::new();
    }
    let labels: Vec<&str> = host.split('.').collect();
    let n = labels.len();
    if n < 3 {
        return String::new();
    }
    let last2 = labels[n - 2..].join(".");
    if TWO_LEVEL_PUBLIC_SUFFIXES.contains(&last2.as_str()) {
        if n < 4 {
            return String::new();
        }
        return labels[n - 3..].join(".");
    }
    last2
}

// 对齐 src/stream_select.py::_is_same_probe_scope:派生地址与播放列表是否同 host 或同注册域。
// **异常语义是本函数契约的一部分**:urlsplit 对非法括号主机名抛 ValueError,Python 原体不捕获、
// 一路冒到 _probe_hls_segment 的 `except Exception` 分支(按「列表可达」处理)。若在扩展内把
// 出错静默降级成 Ok(false),调用方会少剥一次 Cookie —— 那是凭据外泄面,不是等价重构。
// 故 Err(msg) 必须原样转成 Python ValueError,消息逐字对齐 CPython。
// 求值顺序亦须对齐:base 先于 derived,base 抛错时 derived 不得被求值。
#[pyfunction]
fn is_same_probe_scope(base_url: &str, derived_url: &str) -> PyResult<bool> {
    let base_host = lower_hostname(base_url)?;
    let derived_host = lower_hostname(derived_url)?;
    if base_host.is_empty() || derived_host.is_empty() {
        return Ok(false);
    }
    if base_host == derived_host {
        return Ok(true);
    }
    let base_domain = registrable_domain(&base_host);
    Ok(!base_domain.is_empty() && base_domain == registrable_domain(&derived_host))
}

// (urlsplit(url).hostname or "").lower() —— hostname 为 None 时取空串。
// 本层只做 ASCII 小写:调用方已保证输入为 ASCII,非 ASCII 走 Python 原体(见函数族注释)。
fn lower_hostname(url: &str) -> PyResult<String> {
    let parts = urlsplit(url).map_err(pyo3::exceptions::PyValueError::new_err)?;
    Ok(hostname_of(&parts)
        .unwrap_or_default()
        .to_ascii_lowercase())
}

// PyO3 模块注册:函数名与 .pyi 存根、Python 侧覆盖模式逐一对齐
#[pymodule]
#[pyo3(name = "_dlr_core")]
fn dlr_core(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(core_version, m)?)?;
    m.add_function(wrap_pyfunction!(host_in_platform_list, m)?)?;
    m.add_function(wrap_pyfunction!(host_matches_labels, m)?)?;
    m.add_function(wrap_pyfunction!(stream_path_suffix, m)?)?;
    m.add_function(wrap_pyfunction!(contains_url, m)?)?;
    m.add_function(wrap_pyfunction!(clean_name, m)?)?;
    m.add_function(wrap_pyfunction!(get_quality_code, m)?)?;
    m.add_function(wrap_pyfunction!(is_recordable_url, m)?)?;
    m.add_function(wrap_pyfunction!(registrable_domain, m)?)?;
    m.add_function(wrap_pyfunction!(is_same_probe_scope, m)?)?;
    Ok(())
}

// PyO3 返回版本字符串,供 Python 侧探测扩展可用性与版本对账。
#[pyfunction]
fn core_version() -> &'static str {
    env!("CARGO_PKG_VERSION")
}

// ---------------- Rust 侧单元测试(cargo test,M3 与差分互为补充) ----------------
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_host_matches_labels_boundary() {
        // SSRF 用例:子串/前缀不得命中(对齐 main.py 注释里的攻击形态)
        assert!(host_matches_labels("https://weibo.com/x", vec!["weibo.com".into()]));
        assert!(!host_matches_labels("https://evilweibo.com/", vec!["weibo.com".into()]));
        assert!(!host_matches_labels("https://evil3.cn/", vec!["3.cn".into()]));
        assert!(host_matches_labels("https://www.3.cn/", vec!["3.cn".into()]));
    }

    #[test]
    fn test_is_recordable_url_guards() {
        assert!(!is_recordable_url(""));
        assert!(!is_recordable_url("-i foo"));
        assert!(!is_recordable_url("file:///etc/passwd"));
        assert!(!is_recordable_url("concat:1-2"));
        assert!(!is_recordable_url("http://h:99999/"));
        assert!(is_recordable_url("http://cdn.example.com/live.m3u8"));
        assert!(is_recordable_url("rtmps://a.b/c"));
        assert!(!is_recordable_url("ftp://a.b/c"));
        assert!(!is_recordable_url("http://[gg::1]/"));
        assert!(is_recordable_url("http://[::1]:8080/x"));
    }

    #[test]
    fn test_split_ext_platform() {
        let (root, ext) = split_ext("/a.b/c.flv");
        assert_eq!(ext, ".flv");
        assert_eq!(root, "/a.b/c");
    }

    #[test]
    fn test_clean_name_reserved_and_truncate() {
        // 期望值以 Python 真实实现实测裁定(2026-11-29,Python 3.14 venv):
        // 'CON.txt' → 'CON_txt'(rstr 含 '.',点先于保留名检查被替换,'CON_.txt' 形态不可达);
        // 'CON' → 'CON_'(无点路径命中保留名改名)。差分测试以双实现一致为准,不以注释为准。
        // rstr 与 main.rstr 逐字符对齐:类内末尾是 U+00A0(不间断空格),不是普通空格。
        let rstr = format!(r#"[\/\\\:\*\？?\"\<\>\|&#.。,， ~！·%{}]"#, '\u{a0}');
        assert_eq!(clean_name("CON.txt", &rstr, true).unwrap(), "CON_txt");
        assert_eq!(clean_name("CON", &rstr, true).unwrap(), "CON_");
        assert_eq!(clean_name("a&b", &rstr, true).unwrap(), "a_b");
    }

    #[test]
    fn test_urlsplit_nfkc_reject() {
        // \u2100 NFKC 展开为 "a/c" → netloc 注入形态,构造期必须报错
        assert!(urlsplit("http://exa\u{2100}mple/").is_err());
    }
}
