# DouyinLiveRecorder 全仓静态代码审查报告（2026-11-16）

> 审查性质：**只读审查**。本轮除本报告外未修改、新增或删除任何源文件。
> 基线：HEAD `5cb9216`（`main` 分支）；审查开始时工作区存在 5 项既有的未提交改动（详见 §2.4），均非本轮产生，本轮未触碰。
> 审查日期：2026-11-16。

---

## 1. 审查概述与背景

本次审查的目标是对工作区根目录下的全部源代码执行一次全面、系统的静态审查，**仅分析并记录发现，不修改任何源文件**。审查覆盖代码质量、潜在缺陷、安全漏洞、逻辑错误与死代码四个维度，并对上一轮报告 `CODE_REVIEW_2026-11-04.md` 的遗留项进行"已修 / 仍存在 / 被推翻"的状态核对。

DouyinLiveRecorder 是一个支持 60+ 平台的直播录制工具，提供 CLI / GUI / Web 三个入口，涉及异步 HTTP 出站、多平台协议解析（含二进制 Tars、WebSocket 弹幕）、ffmpeg 录制链、Qt 托盘与 Web 面板。其安全边界集中在三处：**出站请求的 SSRF 与凭据剥离**、**发布构建的运行时钉定（fail-closed）**、**Web 面板鉴权与路径穿越防护**。本次审查据此对相关防线做了重点复核。

**总体结论**：本轮**未发现新的严重（S 级）缺陷**，上轮唯一严重项 S-01 已修复并带回归锁。当前最需要处置的是 **1 项导致全量门禁转红的测试失败**（§5-M8，语义契约与测试隔离双重问题），以及若干上轮遗留、本轮复核确认仍存在的中等项。所有发现列于 §4，逐项分析见 §5，优先级见 §7。

---

## 2. 审查范围与方法

### 2.1 范围表

工作区取证（`repo_review_snapshot.py` + `review_scope.py`）关键读数：

| 指标 | 读数 |
| --- | --- |
| HEAD / 分支 | `5cb9216` / `main` |
| 纳入审查的源/配置文件 | 287 个，共 138,479 行 |
| Git tracked 文件 | 476 |
| 审查起点 untracked | 0 |
| HEAD / worktree 冲突标记块 | 0 / 0 |
| Python AST 解析 | ok 259 / broken 0 |

排除目录：`node_modules`、`vendor`、`.venv`/`venv`、`node`、`dist`、`build`、`out`、`coverage`、`.git`、`.workbuddy` 及各类缓存目录；排除锁文件与压缩产物。

### 2.2 方法

1. **基线锁定**：`review_scope.py` 生成临时哈希基线（`review-baseline-20261116-182037.json`，落在系统临时目录，仓库内零写入），用于成稿后证明审查过程未改动源文件。
2. **结构预扫**：AST + 正则扫描解析失败、重复定义、裸 `except: pass`、未用 `with` 的 `open()`、危险原语、无 timeout 子进程、长函数、深嵌套、多形参、疑似未用 import（结果见 §3.2）。
3. **分区审查 + 主控复核**：按平台解析 / 网络与配置 / 主线程 / Web 与 GUI / 构建与测试分区推进；高严重度断言一律由主控回到源码逐行复核后才写入报告。
4. **门禁实测**：静态门禁聚合入口、类型检查、覆盖率、定向与全量 pytest（结果见 §3.1）。
5. **遗留项核对**：读取上轮报告，逐项确认当前代码状态。

### 2.3 白名单与既有设计排除

审查遵循仓库内 `.agents/skills/code-review-lifecycle/references/dlr-design-whitelist.md`。以下经复核属**有意设计，不计为缺陷**：发布钉定的 fail-closed 与人工闸口、`os._exit(0)` 用法、静默未开播处理、`NO_PROXY` 归一化、JS 哈希告警默认非拒绝、线程/事件循环模型、控制面与拉流侧 SSL 分离。上轮 M-20（adopt 档覆盖在线值）本轮复核后确认受"签名验签 / 显式 ACK + 打印留痕"门控约束，注释措辞存在张力但行为非缺陷，降为轻微（§5-L5）。

### 2.4 覆盖边界与局限（如实声明）

本轮原计划由 5 个分区代理完成逐文件精读，但**全部因 429 频率限制失败**（`review-main-first`、`review-main-second`、`review-spider-first`、`review-spider-second`、`review-network-config`），主控工具调用期间亦多次遭遇 429。因此：

- 本报告的问题发现来自**主控直接结构扫描 + 定向逐行精读 + 门禁实测 + 上轮遗留项复核**，**并非**由代理完成逐行通读 287 个文件。
- `src/spider.py`（约 6800 行）等超长文件的逐平台分支、i18n 四目录逐 key 比对、Web/GUI 全部交互路径，**未达到逐行精读的覆盖度**。这些区域若有问题，本轮可能未发现——不宣称"已全部覆盖"。
- 上轮遗留项中 M-01（异常文本脱敏）、M-02（平台 ID 拼接）、M-15、M-16 及 L 组部分条目，本轮**未逐行重验**，仅在 §6 按其上轮状态转录并标注。
- 结论：本报告是一份**高置信度的重点区域审查 + 全仓结构扫描**，不是"逐行精读全部源码"的等价物。此边界为有意保留，不以 skip 或假绿掩盖。

审查开始时工作区既有的 5 项未提交改动（均非本轮产生、本轮未触碰）：

```
.agents/skills/comment-refactor-at-scale/SKILL.md
CODE_WIKI.md
CODE_WIKI_EN.md
docs/changelog/code-wiki-history-en.md
docs/changelog/code-wiki-history-zh.md
```

---

## 3. 门禁与验证实测

### 3.1 运行结果

| 检查项 | 命令 / 入口 | 结果 |
| --- | --- | --- |
| 静态门禁聚合 | `scripts/run_gates.py` | 静态 10/10 PASS；**总 rc=1**（pytest warnings summary 兜底失败） |
| 全量 pytest | `pytest -q` | **1 failed**, 4853 passed, 16 skipped（226.99s） |
| 定向 pytest（审查面） | 定向用例集 | 231 passed, 1 skipped |
| 类型检查 | `mypy` | 0 issues |
| 类型检查（补充） | `basedpyright` | 0 errors / 0 warnings / 0 notes |
| 逐模块覆盖率 | `scripts/check_coverage.py` | 67 modules PASS |
| i18n 抽取 | `scripts/extract_i18n_strings.py` | rc=0 |

唯一失败用例：`tests/test_stream_select.py::test_select_source_url_empty_proxy_addr_becomes_none`，见 §5-M8。

### 3.2 结构预扫统计（备案，不逐条判缺陷）

| 扫描项 | 命中 | 说明 |
| --- | --- | --- |
| 解析失败 / 重复定义 | 0 / 0 | 合规 |
| `except: pass`（有注释 / 无说明） | 79 / 36 | 多数为"旁路功能静默降级"的有意设计；无说明的 36 处建议抽查归因 |
| 未用 `with` 的 `open()` | 12 | 部分由外层统一关闭，需逐处确认 |
| 无 timeout 子进程 | 27 | 多数为录制主进程（按设计等待结束），少数为构建脚本 |
| 长函数 ≥200 行 / 深嵌套 ≥6 / 多形参 ≥9 | 13 / 29 / 10 | 与上轮 L-01 同族，可维护性备案 |
| 疑似未用 import | 29 | 含条件导入误报，需人工甄别 |

---

## 4. 按严重程度分组的问题清单

> 分组原则：**严重**＝可导致凭据泄露 / RCE / 数据丢失且无有效缓解；**中等**＝特定条件下的功能失效、边界越界或安全防线缺口，存在部分缓解；**轻微**＝可维护性、资源边界或措辞一致性问题。

### 4.1 严重（S 组）

- **本轮无新增严重项。**
- 上轮唯一严重项 **S-01（出站重定向在主机白名单校验前携带凭据头）已修复**：`src/async_http.py:609-640` 的 `strip_cross_origin_credentials()` 在 response 钩子里跨源剥头，`tests/test_async_http.py::TestCrossOriginCredentialStrip` 提供 4 条回归（含反向见证）。但剥头判定面仍有残留缺口，见 §5-M7。

### 4.2 中等（M 组，共 13 项）

| 编号 | 位置 | 类型 | 一句话问题 |
| --- | --- | --- | --- |
| M1 | `main.py:2448` | 缺陷·空值 | `in json_data` 缺 None 短路保护 |
| M2 | `src/platforms/_tars.py`（多处以行号见 §5） | 缺陷·边界 | 多处协议长度读绕过 `_need`，畸形帧抛非约定异常 |
| M3 | `src/ui_scale.py:57-61` | 缺陷·边界 | `int(float(text))` 漏捕 `OverflowError`，损坏配置可致 GUI 起不来 |
| M4 | `src/platforms/bilibili.py:41-46` | 安全·输入校验 | 弹幕 host 白名单未过滤控制字符与空格 |
| M5 | `src/collector.py`（多处以行号见 §5） | 并发 | 生命周期标志位跨线程无锁 check-then-set |
| M6 | `main.py:1480-1488` | 缺陷·参数构造 | 录后脚本参数手工引号拼接，特殊路径/主播名损坏参数 |
| M7 | `src/async_http.py:601-606` + `src/utils.py:1203-1213` | 安全·凭据 | 跨源剥头 `is_credential_key` 漏剥 `X-Api-Key` 等形态 |
| M8 | `src/stream_select.py:342-358` + `tests/test_stream_select.py:1872-1884` | 门禁·语义 | 空代理语义冲突 + 测试隔离不足，全量 pytest 转红 |
| M9 | `build_exe.py:1683,1902` | 缺陷·构建 | Linux ffmpeg 解压临时目录落在发布目录且不在残留清单 |
| M10 | `msg_push.py:342-371` | 安全·传输 | STARTTLS 失败仅告警后仍明文 `login()` |
| M11 | `StopRecording.vbs:441,453` | 逻辑·死路径 | killTree 回退补刀身份复核硬编码 ffmpeg 名，补刀恒不触发 |
| M12 | `.gitignore:216-217` / `.dockerignore:133-134` / `Dockerfile:161` | 安全·配置 | 凭据排除为两文件名黑名单，新增 config 凭据文件可入库并进镜像 |
| M13 | `src/http_config.py:41-45`（+ `main.py:4703`） | 契约·一致性 | `set_https_recording` 仍保留联动语义，主线"不再联动"缺独立回归锁 |

### 4.3 轻微（L 组，共 5 项）

| 编号 | 位置 | 类型 | 一句话问题 |
| --- | --- | --- | --- |
| L1 | `src/danmaku_monitor.py:109,121` | 缺陷·资源边界 | 轮转退避期内照常追加且无累计字节上限 |
| L2 | `src/platforms/twitch.py:114-116` | 缺陷·资源边界 | IRC 跨帧半行缓冲 `_line_buf` 无上限 |
| L3 | `scripts/douyin_live_recorder_standalone.py:2072` | 缺陷·超时 | `proc.wait()` 无 timeout（独立副本） |
| L4 | 全仓（§3.2） | 质量·结构 | 长函数/深嵌套/多形参/裸 except 等结构度量族 |
| L5 | `build_exe.py:1546-1598` | 质量·措辞 | adopt 档覆盖在线值与"永不被覆盖"注释措辞张力（行为受门控，非缺陷） |

---

## 5. 各问题详细说明与潜在影响分析

### M1 — `main.py:2448`：`in json_data` 缺 None 短路保护
- **位置**：`main.py:2433`（`if json_data and json_data.get("new_cookies")`）对比 `main.py:2448`（`if "play_url_list" in json_data:`）。
- **类型 / 严重度**：缺陷（空值处理）/ 中等。
- **分析**：同函数已在 2433 行承认 `json_data` 可为假值，但 2448 行直接对 `json_data` 做成员判定。若 `spider.get_flextv_stream_data()` 在异常路径返回 `None`，`None` 不支持 `in` 运算，抛 `TypeError`。该 `with semaphore` 分支无对应 `except`，会向上冒泡，导致整轮取流失败；按 host 熔断样本可能被错误计入。
- **潜在影响**：TTingLive(Flextv) 平台在网络异常时由"识别为离线"退化为"线程异常终止"，影响录制稳定性。
- **建议**：改为 `if json_data and "play_url_list" in json_data:`，`None` 按未识别/离线分支处理。成本极低。

### M2 — `src/platforms/_tars.py`：多处协议长度读绕过 `_need`
- **位置**：`_take_head()` 的 `:60`、`:66`；`_skip()` 的 `:81`、`:87`；数值读取 `:164`、`:168`、`:172`、`:176`；容器读取 `:194`、`:198`、`:228`、`:232`。对照 `:29-32` 的 `_need()` 与 `:86` 已补的 `STRING4` 长度校验。
- **类型 / 严重度**：缺陷（边界处理）/ 中等。
- **分析**：模块头注释 `:25-28` 承诺"协议读出的每个长度都必须经 `_need` 消费"、畸形帧统一降级为 `ValueError`，但上述位点仍直接 `self._data[self._pos]` 或 `struct.unpack_from()`。截断帧可达时抛 `IndexError` / `struct.error` 而非约定的 `ValueError`；负长度还可能让 `while True` 循环原地打转形成 CPU 忙等（注释自身已指出该风险，故 `_need` 同时拒绝负值）。上层 `huya.py` 的宽泛 `except Exception` 兜住了崩溃，但异常类型契约与注释互相矛盾，且共享解析器被别的调用方复用时风险放大。
- **潜在影响**：畸形/截断的虎牙 Tars 帧触发非预期异常；防线注释给人"已统一收口"的错觉。
- **建议**：每处读取前补 `_need(宽度)`；统一 `except struct.error/IndexError → ValueError`；复核 `:106` MAP 注释与 `:107` 检查口径。成本低。

### M3 — `src/ui_scale.py:57-61`：`int(float(text))` 漏捕 `OverflowError`
- **位置**：`src/ui_scale.py:57-61`，注释 `:51` 明示"配置损坏绝不能让 GUI 起不来"。
- **类型 / 严重度**：缺陷（边界处理）/ 中等。
- **分析**：`float("1e400")` 返回 `inf`，`int(inf)` 抛 `OverflowError`，而代码只捕获 `ValueError`。损坏/手改的缩放配置若是超大指数字符串，异常会沿 `load_scale_preference` → `gui_qt/main_window.py:443` 的 `__init__` 链上传，导致 GUI 无法启动——与注释承诺直接冲突。
- **潜在影响**：GUI 入口因单个坏配置值整体启动失败。
- **建议**：`except (ValueError, OverflowError):` 兜底返回 `""`（自动档）。成本低；同族 `src/gui_qt/shared.py:61-65`、`src/ui_theme.py:46-47` 一并核对。

### M4 — `src/platforms/bilibili.py:41-46`：弹幕 host 白名单未过滤控制字符与空格
- **位置**：`src/platforms/bilibili.py:41-46`（过滤集为 `/ : ? # @ \`）。
- **类型 / 严重度**：安全（输入校验）/ 中等·待确认。
- **分析**：该函数是 `:26-29` 自述的"防 `getDanmuInfo` 响应把登录 Cookie 引向任意主机（凭据外泄 + SSRF）"防线。过滤集未含 `\n \r \t` 与空格；形如 `evil\n.bilibili.com` 的字符串可通过 `endswith("." + suffix)` 判定，随后进入 `wss://{host}/sub`。多数 WebSocket 库会拒绝含控制字符的 URL，故未升级为严重；但判据应与下游解析器同口径，不能赌库实现。
- **潜在影响**：极端情况下弹幕 WS 目标被诱导至非官方主机，携带的 Cookie 有外泄风险。
- **建议**：过滤集补 `str.isprintable()` 判断或改严格 DNS label 正则 `^[a-z0-9.-]+$`，再做后缀判定。成本低。建议补一条含 `\n` 的反向用例。

### M5 — `src/collector.py`：生命周期标志位跨线程无锁 check-then-set
- **位置**：`_started`（`:142-144`、`:225`、`:264`、`:268`）、`_stop_called`（`:256-258`）、`_room_closed_reported`（`:229-231`、`:264-267`、`:494-498`、`:633-635`）。
- **类型 / 严重度**：并发（竞态）/ 中等。
- **分析**：这些标志由 `start()` / `stop()`（控制线程）与录制线程（`:486` 附近）共同读写，`if flag: ...; flag = True` 是典型的 check-then-set，无锁保护。理论上并发路径下可能出现"房间关闭事件重复上报"或"防重入失效导致 SRT 关两次"。代码注释已就意图作说明（`:98` 防重入、`:486` 首投生效去重），但缺少同步原语。
- **潜在影响**：弹幕枢纽房间状态计数偏差、关流重复；概率低但存在。
- **建议**：对标志位读写用同一把 `threading.Lock` 包住 check-and-set，或改 `atomic` 语义（如 `set` 返回值判断首次）。成本中。

### M6 — `main.py:1480-1488`：录后脚本参数手工引号拼接
- **位置**：`main.py:1480-1488`（`f'"{record_name...}"'`、`f'"{save_file_path}"'`、`script_command.strip() + " " + " ".join(params)`）；被调方 `src/notify.py:193-273` 的 `shlex.split(posix=True)` + argv `Popen`。
- **类型 / 严重度**：缺陷（参数构造）/ 中等（复核后从"疑似注入"降级）。
- **分析**：主控复核确认**不是命令注入**——`run_script` 全程走 argv 列表、无 `shell=True`，shell 元字符只作普通字符。真实影响是：Windows 路径中的反斜杠被 POSIX 词法当转义吞掉、含未闭合引号的主播名令 `shlex.split` 抛 `ValueError` 并被 `notify.py:265` 吞成"脚本命令解析失败"，导致录后脚本拿到错误路径或整条不执行。`if "python" in script_command` 的子串判定亦可能误选参数格式。
- **潜在影响**：录后自定义脚本在特定路径/名称下静默失效。
- **建议**：对每个动态值 `shlex.quote()`，或改为 argv 列表直传；"python" 判定改按后缀/显式配置。成本低。

### M7 — `src/async_http.py:601-606`：跨源剥头漏剥 `X-Api-Key` 等形态
- **位置**：`src/async_http.py:601-606`（`_is_cross_origin_credential_header`）+ `src/utils.py:1203-1213`（`is_credential_key`）。
- **类型 / 严重度**：安全（凭据泄露）/ 中等。
- **分析**：S-01 修复后，跨源重定向的剥头判定复用 `utils.is_credential_key()`，其判据为"整段等于 / 以凭据词开头，并先剥 `x-` 前缀"。主控实测：
  ```
  Cookie=True, Authorization=True, xy-common-params=True, x-bogus=True,
  a-bogus=True, ms_token=True, x-ss-stub=False, X-Api-Key=False
  ```
  `X-Api-Key` 经 `lstrip("x-_")` 得 `api-key`，与 `_SECRET_KEYS` 中的 `apikey` 形态（中间无连字符）不匹配，故返回 False。`src/async_http.py:598-600` 的注释承认"平台自定义头会随 302 一起送到新 host，必须单独收口"，但只单独登记了 XHS 的 `xy-common-params`。任何使用 `X-Api-Key` / `X-API-KEY` 类请求头的调用点在跨源 302 时不会被剥离，凭据可能被带到新 host。
- **潜在影响**：跨源跳转时新凭据头外带。当前平台是否实际使用此类头需进一步 grep 确认；若未使用则为前瞻性缺口。
- **建议**：在 `is_credential_key()` 归一化阶段补 `lower().replace("-", "").replace("_", "")` 后再匹配，覆盖 `api-key`/`api_key`/`apikey` 同族；或按实际调用点登记。补正向用例 `X-Api-Key` 与反向用例 `X-Api-Version`。成本低。

### M8 — 空代理语义冲突 + 测试隔离不足（全量 pytest 转红）
- **位置**：`src/stream_select.py:342-358`（`_probe_client`，其中 `:351` 为 `effective_proxy = proxy_addr or resolve_environment_proxy()`）；`src/proxy.py:59-72`（`resolve_environment_proxy`）；`tests/test_stream_select.py:1872-1884`；`tests/conftest.py:35-37`。
- **类型 / 严重度**：门禁可靠性 + 语义契约 / 中等。
- **分析**：测试 `test_select_source_url_empty_proxy_addr_becomes_none` 期望"配置代理地址留空 → 归一为 None（不使用代理）"，断言 `_ProxyContractClient.proxies == [None]`。但生产代码把 falsy 的 `""` 交给 `proxy_addr or resolve_environment_proxy()`，回退读取宿主环境代理；本机存在 `http_proxy=http://127.0.0.1:3885`，实际得到 `['http://127.0.0.1:3885']`，断言失败。
  - **测试侧**：autouse fixture 只调用 `normalize_no_proxy_env()` 归一 `NO_PROXY` 格式，未清除 `HTTP_PROXY` / `HTTPS_PROXY` / `ALL_PROXY`，导致测试在"有系统代理的宿主"与"无系统代理的 CI"上结果不同——测试隔离不充分。
  - **生产侧**：`resolve_environment_proxy()` 尊重系统代理是有意设计（`src/proxy.py:60-66` 注释明确"替代 httpx trust_env"），与"留空 = 直连"的测试语义存在**契约分歧**，需产品裁定，不宜由审查单方选边。
- **潜在影响**：全量 pytest 失败使 `run_gates.py` 总 rc=1、门禁转红；CI 与开发机的行为差异掩盖真实回归。
- **建议**：**先裁定语义**——① 若"空代理地址 = 用系统代理"成立，则改测试显式设置/清理环境代理后断言环境代理值；② 若"留空 = 直连"成立，则改生产代码区分"未配置（None）"与"显式留空（""）"，空串不回退环境代理。任一方向都须在 `conftest` 统一隔离代理环境变量，并保留 `trust_env=False` 与逐跳钩子断言。成本中（需真机/环境验证）。

### M9 — `build_exe.py:1683,1902`：Linux ffmpeg 临时目录落在发布目录
- **位置**：`build_exe.py:1902`（`tempfile.TemporaryDirectory(dir=ffmpeg_dir.parent)`）；`:1677-1683` 的 `RELEASE_TEMP_ARCHIVE_GLOBS` 与 `RELEASE_TEMP_DIR_NAMES = ("_node_extract",)`；`:1708-1719` 的残留断言。
- **类型 / 严重度**：缺陷（构建产物污染）/ 中等。
- **分析**：`ffmpeg_dir.parent` 即发布目录（`RELEASE_DIR`），故 `dlr-*` 前缀的解压临时目录直接在发布目录内创建。`TemporaryDirectory` 的 `with` 在正常退出时会清理，但构建被 `SystemExit`（钉定失配、解包缺件等 fail-closed 路径）或强杀中断时，finally 链未必覆盖该上下文的清理。残留断言的 `RELEASE_TEMP_DIR_NAMES` 只列 `_node_extract`，归档 glob 只匹配 `_*temp.*` / `node-*`，均覆盖不到 `dlr-*` 目录名——残留的临时 ffmpeg 目录可能被打进对外 zip。
- **潜在影响**：失败构建残留的解压目录（含二进制）被误打包进发布产物。
- **建议**：把临时目录移出发布目录（`dir=None` 用系统临时目录），或将其名称纳入 `RELEASE_TEMP_DIR_NAMES` / glob 使其被残留断言拦下。成本低。

### M10 — `msg_push.py:342-371`：STARTTLS 失败后仍明文 `login()`
- **位置**：`msg_push.py:358-371`（`starttls(context=ctx)` 的 `except SMTPException` 仅告警，随后 `:371` 无条件 `smtp_obj.login(...)`）。
- **类型 / 严重度**：安全（凭据传输）/ 中等。
- **分析**：非 SSL 分支已改为先 `ehlo()` + `starttls(context=ctx)`（显式校验证书，修复了"加密未认证"），但升级失败时只打 warning（`:363-369`）就继续明文 `login()`。注释称"服务器不支持时明确告警而非静默明文登录"——告警属实，**但明文发送邮箱授权码的行为本身未被阻止**。授权码等同邮箱口令，可被同网段嗅探。
- **潜在影响**：在不支持 STARTTLS 的 SMTP 服务器或被降级攻击时，邮箱授权码明文传输。
- **建议**：增加配置开关 `require_starttls`，默认对非 SSL 分支 fail-closed（升级失败即中止并报错）；仅在用户显式知情同意时允许明文。成本中。

### M11 — `StopRecording.vbs:441,453`：killTree 回退补刀恒不触发
- **位置**：`StopRecording.vbs`（UTF-16 编码）`:424-453`、`:484-502`。
  - `:441`（killTree 主分支）：`If ProcessIdentityStillMatches(pid, PROCESS_FFMPEG) Then`
  - `:453`（WMI 单进程回退后的补刀）：`If ProcessIdentityStillMatches(pid, PROCESS_FFMPEG) Then`
- **类型 / 严重度**：逻辑（死路径）/ 中等。
- **分析**：`TerminateProcesses(procDict, killTree)` 接收的是待终止进程的 `procDict`。killTree=True 时目标是录制主进程（命令行匹配 recorder/proc），`:441` 用 `PROCESS_FFMPEG` 复核身份已属可疑；killTree=False 的回退分支 `:453` 同样硬编码 `PROCESS_FFMPEG`，导致对该分支中的非 ffmpeg 进程身份复核恒为假，`taskkill /f /pid` 补刀永不执行（`:452` 的注释亦指出该分支不在 rc<>128 守卫覆盖内）。结果是"WMI 终止失败后的兜底补刀"实际是死代码。
- **潜在影响**：录后 ffmpeg/recorder 进程残留；停止流程的兜底失效。
- **建议**：`:441` 与 `:453` 的身份复核应改用对应分支实际传入的进程名（recorder/proc 的映像名），或从 `procDict` 携带期望名；补一条针对两条分支的验证。成本中（VBS UTF-16，改动需谨慎）。

### M12 — 凭据排除为两文件名黑名单
- **位置**：`.gitignore:216-217`、`.dockerignore:133-134`、`Dockerfile:161`（`COPY --chown=recorder:recorder . ./`）。
- **类型 / 严重度**：安全（配置）/ 中等·待确认。
- **分析**：忽略规则只列 `config/config.ini` 与 `config/URL_config.ini` 两个具体文件名，而 Dockerfile 用整树 `COPY`。`Dockerfile:160` 注释称排除 `config/*.ini`（含凭据），与 `.dockerignore` 实际只排两个文件不符。任何新增的 `config/*.ini` / `config/*.json` 凭据文件都会被纳入 git 与镜像。本轮 `Glob config/*` 返回空（当前配置目录无文件），故现阶段为**潜在风险**而非已发生的泄露。
- **潜在影响**：未来新增的凭据配置文件误入库或被打进镜像。
- **建议**：忽略规则改通配（`config/*.ini`、`config/*.json`，必要时保留脱敏模板的白名单反选）；同步 `Dockerfile` 注释与 `.dockerignore` 口径。成本低。

### M13 — `src/http_config.py:41-45`：`set_https_recording` 联动语义与回归锁缺口
- **位置**：`src/http_config.py:36-45`（`set_https_recording(value)` 内调用 `set_stream_ssl_verify(not value)`）；`main.py:4704-4711`（启动时固定调用 `set_https_recording(False)` 落严格校验基线）；`main.py:4952-4958`（热更新不联动）；`main.py:4703` 注释自承"无独立回归锁"。
- **类型 / 严重度**：契约一致性 / 中等（风险受控）。
- **分析**：主线已明确"不再按开关联动"（热更新周期不调用），并固定传 `False` 落严格校验基线，上轮建议的"移除联动"在当前调用约束下**风险受控**。但函数本身仍保留 `set_stream_ssl_verify(not value)` 的联动语义，任何未来调用方传 `True` 都会关掉拉流证书校验。注释 `:4703` 明确记载"这条尚无独立回归锁"，与项目"修复须带回归锁"的纪律不符。
- **潜在影响**：误用该函数传 `True` 会让抖音/B站/YouTube 全部拉流失去证书校验。
- **建议**：要么移除函数内联动、拆成两个独立 setter；要么补一条"热更新不联动"的独立回归锁，把 `:4703` 的历史注兑现。成本低～中。

### L1 — `src/danmaku_monitor.py:109,121`：轮转退避期无累计字节上限
- **位置**：`src/danmaku_monitor.py:31`（`_ROTATE_BYTES = 5MB`）、`:59-83`（退避机制）、`:109,121`（退避期照常追加写）。
- **分析**：`:45-49` 注释详述了轮转失败的退避设计（300s），退避期内"跳过轮转但照常追加"以免丢监控流——意图正确。但退避期内单文件无累计上限：若 `.1` 备份长期被占用，5 分钟退避窗口内边车文件可持续增长。作为旁路功能影响有限。
- **建议**：退避期累计写入超过 `N × _ROTATE_BYTES` 时强制落新文件路径或告警。成本低。

### L2 — `src/platforms/twitch.py:114-116`：半行缓冲 `_line_buf` 无上限
- **分析**：跨帧半行缓冲是正确修复（MI-21），但若上游持续发送不含 `\n` 的数据，`self._line_buf` 会无限累积。实际 IRC 消息有长度上限，风险低。
- **建议**：设 `_line_buf` 上限（如 64KB），超限丢弃并告警。成本低。

### L3 — `scripts/douyin_live_recorder_standalone.py:2072`：`proc.wait()` 无 timeout
- **分析**：独立发行副本主等待路径直接 `return proc.wait()`，无 timeout。但同文件 `:1968/1978/1983` 的优雅停止路径已用 `proc.wait(timeout=...)`，主录制进程按设计应等待 ffmpeg 自然结束（停止靠 `_ACTIVE_FFMPEG` + terminate），故无 timeout 基本可接受；与主线的孪生差异需登记。
- **建议**：确认与主线行为一致后，在差异登记表备案；若需硬退出上限，补充外层看门狗。成本低。

### L4 — 结构度量族（备案）
- 长函数 13（最长 `start_record` 约 794 行）、深嵌套 29、多形参 10、裸 `except: pass` 36（无说明）、`open()` 未用 `with` 12、疑似未用 import 29、无 timeout 子进程 27。多数有注释与回归锁支撑，属可维护性债务，建议随功能重构逐步消化，不单独造大 diff。

### L5 — `build_exe.py:1546-1598`：adopt 覆盖与注释措辞张力
- **分析**：注释 `:1547-1549` 称"内置表与 DLR_RUNTIME_SHA256 已给出的值永不被在线值静默覆盖"，而 `:1598` 在 adopt 档确有 `merged[slot] = online`。主控复核确认该覆盖**非静默**（`:1597` 打印留痕）且受门控：仅 `PIN_SOURCE_ADOPT` 档、且槽位经签名验签或登记 `ADVISORY_ADOPT_ACK`（`:1583-1596`）才发生；verify 档明确拒绝写入（`:1571-1582`）。故**行为非缺陷**，仅注释的"永不被覆盖"措辞与 adopt 档的"经批准可覆盖"存在表述张力。上轮 M-20 据此降级。
- **建议**：把注释改为"verify/off 档永不被覆盖；adopt 档经签名验签或显式 ACK 后方可覆盖并打印留痕"，使措辞与行为一致。成本极低。

---

## 6. 上轮遗留项核对（已修 / 仍存在 / 被推翻）

| 上轮编号 | 本轮结论 | 依据 |
| --- | --- | --- |
| S-01 跨源重定向凭据剥离 | **已修**（残留缺口另立 M7） | `async_http.py:609-640` + `TestCrossOriginCredentialStrip` 4 条 |
| M-03 录后脚本参数 | **仍存在**（本轮 M6，降级为非注入） | `main.py:1480-1488` |
| M-04 Tars 边界 | **仍存在**（本轮 M2） | `_tars.py` 多处直接读 |
| M-05 弹幕 host 控制字符 | **仍存在**（本轮 M4） | `bilibili.py:41-46` |
| M-06 `in json_data` 缺短路 | **仍存在**（本轮 M1） | `main.py:2448` |
| M-07 缩放 OverflowError | **仍存在**（本轮 M3） | `ui_scale.py:57-61` |
| M-08 标志位竞态 | **仍存在**（本轮 M5） | `collector.py` 多处 |
| M-09 边车轮转字节上限 | **仍存在**（本轮 L1） | `danmaku_monitor.py:109,121` |
| M-10 Twitch 半行缓冲 | **仍存在**（本轮 L2） | `twitch.py:114-116` |
| M-11 门禁空判定面退 0 | **已修** | `check_annotations.py --root <不存在路径>` 实测 rc=2 |
| M-12 告警即失败 | **已修** | `check_skill_agents_consistency.py`：`elif warnings: ... return 1` |
| M-13 删除守卫管道绕过 | **已修** | 内联实测 `rm -rf logs\|cat`、`\|true`、裸命令均被拦 |
| M-14 文本切片假绿 | **已修** | `test_regression_gates.py` 已用 `_call_names()` / `_executable_source()` AST 判据 + 反向见证 |
| M-17 config 凭据黑名单 | **仍存在**（本轮 M12；当前 config 目录为空，属潜在风险） | `.gitignore:216-217` / `.dockerignore:133-134` |
| M-18 Linux ffmpeg 临时目录 | **仍存在**（本轮 M9） | `build_exe.py:1902` + `:1683` |
| M-19 STARTTLS 失败明文登录 | **仍存在**（本轮 M10） | `msg_push.py:358-371` |
| M-20 adopt 覆盖在线值 | **被推翻（降为轻微 L5）** | 行为受签名验签 / ACK 门控且打印留痕，非缺陷；仅措辞张力 |
| M-23 VBS 补刀死路径 | **仍存在**（本轮 M11） | `StopRecording.vbs:441,453` |
| M-24 set_https_recording 联动 | **部分存在**（本轮 M13，风险受控） | 主线不联动，但函数保留联动且缺独立回归锁 |
| M-01 / M-02 / M-15 / M-16 及部分 L 组 | **本轮未逐行重验**（见 §2.4 覆盖边界） | 分区代理 429 失败；按上轮状态转录 |

---

## 7. 改进建议与修复优先级

按"修复成本 × 风险收益"排序，分三档：

**P0 — 立即处置（阻塞门禁 / 低成本高收益）**
1. **M8**：先裁定"空代理地址"语义，再同步修测试隔离与（如需要）生产逻辑，恢复全量 pytest 与 `run_gates.py` 绿。这是当前唯一让门禁转红的项。
2. **M1**：`main.py:2448` 加 None 短路，1 行改动，消除一条线程异常路径。
3. **M3**：`src/ui_scale.py` 补 `OverflowError`，1 行改动，守住"GUI 不被坏配置搞挂"的承诺。
4. **M9**：ffmpeg 临时目录移出发布目录 / 纳入残留断言，构建产物卫生。

**P1 — 近期排期（安全防线与并发正确性）**
5. **M7**：`is_credential_key` 归一化补连字符/下划线形态，堵住跨源剥头残留缺口。
6. **M10**：STARTTLS 失败改 fail-closed（或显式 opt-in 明文），保护邮箱授权码。
7. **M4**：弹幕 host 白名单加控制字符 / 严格 DNS label 判定 + 反向用例。
8. **M2**：Tars 边界读统一过 `_need` + 异常降级契约。
9. **M5**：采集器标志位加同步原语。
10. **M11**：VBS 补刀身份复核改用实际进程名（UTF-16 文件，需谨慎验证）。
11. **M12**：凭据排除改通配 + 文档口径对齐。

**P2 — 可控范围内的收口（契约 / 可维护性）**
12. **M6**：录后脚本参数 `shlex.quote` 或 argv 直传。
13. **M13**：`set_https_recording` 联动拆解或补独立回归锁，兑现 `main.py:4703` 的历史注。
14. **L1 / L2 / L3**：三处资源边界与孪生副本差异登记。
15. **L4**：结构度量族随功能重构逐步消化。
16. **L5**：`build_exe.py` 注释措辞与 adopt 行为对齐（零风险）。

---

## 8. 总结性结论与可执行后续行动项

**结论**：本轮审查在高置信度的重点区域未发现新的严重缺陷；上轮严重项已修复且有回归锁。代码在出站安全（SSRF 守卫、跨源剥头、钉定 fail-closed）、配置布尔单一入口、图标三处共用等关键防线上设计扎实、注释与回归锁完备。主要待办集中在：一条**必须修复的门禁红**（M8），一批**上轮遗留但当前仍存在的中等项**（M1–M6、M9–M12），以及若干资源边界与措辞一致性收口。

**覆盖边界重申**：因分区代理受 429 限制失败，本报告未达成"逐行精读全部源码"的覆盖度（§2.4）；`src/spider.py` 逐平台分支、i18n 全 key、Web/GUI 全交互路径的审查深度有限。不得将本报告解读为"全部源码已无缺陷"的证明。

**可执行后续行动项**：
1. [ ] 裁定 M8 空代理语义，修复后重跑 `pytest -q` 与 `run_gates.py`，恢复门禁绿。
2. [ ] 按 P0 → P1 → P2 顺序建立整改任务，每条修复须带回归锁与复核判据。
3. [ ] 对 M-01 / M-02 / M-15 / M-16 等本轮未重验的上轮遗留项，安排一次专项逐行复核（可在限流恢复后重启分区代理）。
4. [ ] 对 `src/spider.py` 逐平台分支与 Web/GUI 交互路径补一轮逐行审查，补齐本轮覆盖缺口。
5. [ ] 修复完成后执行"完成口径"：pytest 0 警告 + black/isort/mypy + basedpyright 全绿 + 端到端真机验证，并更新工作日志。

---

## 附录 A：逐文件问题索引

| 文件 | 问题编号 |
| --- | --- |
| `main.py` | M1, M6, M8(关联), M13(关联) |
| `src/stream_select.py` | M8 |
| `src/proxy.py` | M8(关联) |
| `src/async_http.py` | M7（S-01 已修于此） |
| `src/utils.py` | M7(关联) |
| `src/http_config.py` | M13 |
| `src/platforms/_tars.py` | M2 |
| `src/platforms/bilibili.py` | M4 |
| `src/platforms/twitch.py` | L2 |
| `src/ui_scale.py` | M3 |
| `src/collector.py` | M5 |
| `src/danmaku_monitor.py` | L1 |
| `msg_push.py` | M10 |
| `build_exe.py` | M9, L5, M13(关联) |
| `scripts/douyin_live_recorder_standalone.py` | L3 |
| `StopRecording.vbs` | M11 |
| `.gitignore` / `.dockerignore` / `Dockerfile` | M12 |
| `tests/test_stream_select.py` / `tests/conftest.py` | M8(关联) |

## 附录 B：审查只读性自证

成稿后已用 `review_scope.py --check <基线>` 对 §2.1 的基线做全仓重哈希，实测读数：

```
baseline_at=2026-11-16 18:20:37  now=2026-11-16 19:40:45
changed=0  added=0  removed=0
RESULT: clean (read-only holds; no concurrent drift between snapshots)
```

该结果证明受跟踪源文件在整个审查期间零漂移。本报告作为唯一新增文件（untracked，不计入基线的跟踪文件集合）是本次审查对仓库的唯一写入。既有 5 项未提交改动的状态与审查开始时一致，本轮未触碰。
