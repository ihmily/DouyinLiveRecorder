# PyO3 热点迁移规格 — Phase 1:URL 匹配/归一化

> 状态:**待用户评审** · 日期:2026-11-29 · 设计流程:dlr-dev-playbook `design-brainstorming.md`
>
> 用户决策链:全仓换 Rust(范围澄清)→ 选定**混合 PyO3 热点迁移** → 试点顺序**先 URL 匹配/归一化、后 spider.py 解析热点** → 设计获批但构建集成**改用 maturin**(原推荐 setuptools-rust)。
>
> 本文档是 Phase 1 的实现契约。Phase 2(spider.py)只在此处登记边界,不展开细节;启动 Phase 2 时另出规格。

## 1. 背景与目标

- 录制热路径是 ffmpeg 子进程,Python 不是性能瓶颈;全量重写以月计、GUI 生态弱,故走混合路线。
- PyO3 的真实收益排序:① 验证 Rust 扩展工具链,为 Phase 2(spider.py 正则热点,理论最大 Python CPU 池)铺路;② 单独看 Phase 1 函数,性能收益预期是**微小但可测量**——这些函数单次微秒级,胜利标准是「不劣化 + 有基线对比数据」,不是「显著加速」。规格如实钉死这一点,避免验收时用错误的预期判分。
- 成功标准(全部满足才算 Phase 1 完成):
  1. 扩展可用与不可用两种形态下,pytest 全绿、`run_gates.py` 全绿、`check_coverage.py` 达标;
  2. 差分测试(同语料双实现逐例一致)落地且做过变异验证;
  3. 同机性能基线对比数据(迁移前 Python 实现基准 vs 扩展路径)写进收尾回复;
  4. 真机验证(DoD #2):真实直播 URL 走一遍解析链路,扩展开启形态下行为与迁移前一致。

## 2. 范围

### 2.1 Phase 1 迁移清单(全部为无网络依赖的纯函数)

| 函数 | 现位置 | 移植要点 | 风险 |
| --- | --- | --- | --- |
| `host_in_platform_list` | `main.py`(`_host_in_platform_list`) | `urlsplit().hostname` 小写化 + 条目 strip 归一 + 子串比对;`_PROXY_PLATFORM_MIN_SUFFIX_LEN` 下限语义逐字保留 | 低 |
| `_match_host` / `_match_stream_suffix` 的**匹配核心** | `main.py` | 迁移的是叶子逻辑 `host_matches_labels(url, labels) -> bool` 与 `stream_suffix_matches(url, suffixes) -> bool`;Python 侧 `_match_host` 闭包工厂保留,内部改为委托 Rust。**不迁**分派表结构 | 低 |
| `contains_url` | `src/stream_select.py` | `_URL_PATTERN.search is not None` 的等价正则(`regex` crate) | 低(需差分) |
| `get_quality_code` | `src/stream_select.py` | 静态映射表 + 未知回退 `"OD"` | 极低 |
| `clean_name` | `src/stream_select.py` | 依赖 `main.rstr`、`main.clean_emoji`、`utils.remove_emojis`。方案:Rust 签名扩参 `(input, rstr, clean_emoji)`,emoji 范围表移植进 Rust;Python 薄封装传参。**清单内唯一含 Unicode 重语义的函数** | 中(见 §4.2) |
| `is_recordable_url` | `src/stream_select.py`(`_is_recordable_url`) | **安全防线**(挡 `file:///`、`concat:`、`-` 选项注入)。Rust 侧**不得用 `url` crate**——解析语义与 `urllib.parse.urlsplit` 不同,须按 urlsplit 行为手写对齐子集:scheme 提取(小写化)、netloc 提取、hostname 小写化、**惰性端口校验**(0-65535 纯数字、非法取值即 False)、scheme 白名单 `_ALLOWED_STREAM_SCHEMES` | 中高(差分语料必须含现有 InvalidURL 测试用例) |

不迁(YAGNI,Phase 1 明确不做):网络层(`sync_http`/`async_http`)、ffmpeg 编排、scheduler、spider.py 全部、`urlsplit` 全语义(只对齐上述函数用到的子集)。

### 2.2 Phase 2 边界(仅登记,不展开)

spider.py 解析热点须先做纯函数抽取(解析器与 HTTP 解耦),另出规格、另走设计评审。

## 3. 架构

### 3.1 Crate 与模块形态

- 顶层新增 `rust/`(cargo crate,包名 `douyin-live-recorder-core`),产出 PyO3 扩展模块 **`src._dlr_core`**(Windows `.pyd` / POSIX `.so`;挂 `src` 包下,与全仓绝对导入风格一致)。
- `rust-toolchain.toml` 钉 Rust 工具链版本;依赖最低集:`pyo3` + `regex`(含 `regex` 特性所需 unicode 支撑)。不引入 async/serde 等重依赖。
- **abi3**:`pyo3` 开 `abi3-py314` 特性,一个编译产物同时覆盖 Python 3.14/3.15,CI 四组合矩阵不为每个 Python 版本单独编译。
- Rust 侧单测 `#[cfg(test)]` 走 `cargo test`;扩展模块附 `_dlr_core.pyi` 存根(mypy 消费)。

### 3.2 Python 侧接入模式:函数名覆盖 + 可选降级

每个热点模块底部(`main.py` / `src/stream_select.py`)新增统一模式:

```python
# Rust 加速可选:扩展缺失(无 Rust 工具链的环境、降级路径)时保持纯 Python 实现,运行行为不变。
# 两个分支下 host_in_platform_list 均有定义:上方纯 Python 版在前,下方扩展版覆盖在后;调用点零改动。
# 扩展模块挂 src 包下(src._dlr_core,maturin module-name),与全仓「from src import …」绝对导入风格一致。
try:
    from src._dlr_core import host_in_platform_list as _rust_host_in_platform_list
except ImportError:
    _rust_host_in_platform_list = None
if _rust_host_in_platform_list is not None:
    host_in_platform_list = _rust_host_in_platform_list
```

- 调用点(房间主循环、`_PLATFORM_RESOLVERS` 分派表、画质映射)**一行不改**。
- mypy:`try/except ImportError` 双形态下函数名恒有定义(纯 Python 版在前,Rust 覆盖在后);`.pyi` 存根只给 `_dlr_core`,不改变现有模块类型面。
- **约束**:扩展实现与纯 Python 实现并存期间,纯 Python 实现不得删除、不得改语义——它是降级路径与差分测试的基准侧。两实现漂移由差分测试锁死(§5)。

### 3.3 禁止事项

- 扩展内不做任何 I/O、日志、配置读写、线程创建;只做纯计算。
- 不在扩展内持有 Python 全局状态;`rstr`/`clean_emoji` 等全局语义一律走参数传入。
- 不用 `url` crate 解析 URL(§2.1 `is_recordable_url` 行)。

## 4. 函数移植契约

### 4.1 语义对齐基准

每个迁移函数以**现实现 + 现有测试**为唯一语义基准;Rust 版注释不得复述 Python 逻辑,只写「为什么」与「与 Python 版的已知行为差异=无」。锚点引用函数名,不写行号。

### 4.2 `clean_name` 的 Unicode 对齐(中风险)

- `main.rstr` 是**纯字符类**正则(`r"[\/\\\:\*\？?\"\<\>\|&#.。,， ~！·% ]"`),`regex` crate 字符类语法兼容,逐字面移植。
- `utils.remove_emojis` 用模块级 `_EMOJI_PATTERN`(emoji 范围表);Rust 侧按同一范围表重写。Python `re` 与 `regex` crate 在 Unicode 标量语义上存在已知差异面,ZWJ 序列、变体选择子(U+FE0F)、皮肤色调修饰符是高发差异点。
- 差分语料(§5)对 `clean_name` 必须额外覆盖:中英混合截断(`_MAX_NAME_CHARS=60` 边界)、Windows 保留设备名(CON/COM1/LPT9 及带扩展名形态)、全角括号、`&`、控制字符、emoji 多样本(ZWJ 家庭组合、旗帜、皮肤色调)。
- 若差分发现 regex crate 无法逐字对齐的范围,**回退方案**:该子逻辑留在 Python(薄封装内先走 Python 版再交 Rust),Phase 1 不强行全函数下沉。

### 4.3 `is_recordable_url` 的 urlsplit 对齐(中高风险)

- 对齐子集:成功/失败路径逐条对应 `urlsplit` 行为——`ValueError` 触发条件(非法端口、非法 IPv6 字面量等)、`.port` 惰性校验、空端口(`http://host:/`)、IPv6 方括号形态、scheme 大小写归一、`netloc` 判空。
- 差分语料来源:现有 `tests/` 对 `_is_recordable_url` 的全部用例 + 补充属性用例(合法/非法端口边界、控制字符、`-` 前缀、空白)。
- 本函数是防 ffmpeg 选项注入的安全防线,**变异验证必做**:改坏 Rust 侧端口校验或 `-` 前缀判定,差分测试必须转红。

## 5. 测试与防漂移

- **差分测试**(新增 `tests/test_differential_rust_core.py`):对 §2.1 清单逐函数,同一语料依次喂纯 Python 实现与扩展实现,断言逐例相等。语料含:现有 pytest 全部相关用例的输入快照 + 边界属性用例。扩展缺失时整文件 `pytest.skip`(登记原因「扩展未编译」;本仓已有平台条件性跳过先例,不计入 0 警告口径的违规)。
- **变异验证**:至少覆盖 `is_recordable_url`(§4.3)与 `host_matches_labels` 标签边界判据(`evilweibo.com` 不命中 `weibo.com` 等 SSRF 用例)。
- **现有回归锁原样绿**:`test_every_platform_host_matches_without_scheme`、stream_select 相关用例、`tests/test_runtime_version_compat.py`。
- Rust 侧 `cargo test` 进 CI rust-ext job;Python 门禁不变。

## 6. 构建集成(maturin)

### 6.1 pyproject 变更

- `[build-system]`:`requires = ["maturin>=<版本实施期钉定>,<2"]`、`build-backend = "maturin"`(maturin 自带 wheel 构建,不另列 wheel)。版本钉定是 M1 第一件事(§9 第一行风险),非开放决策。原 setuptools>=84.1.0 下限(GHSA-xmj3-9gf7-h52w 解析面加固)随 backend 切换失去作用点,注释保留历史注说明,不得静默删除。
- `[tool.maturin]`:**逐项对账**现 `[tool.setuptools]` 的发行面——`python-source = "."` + `include` 清单复刻:packages 五项(`src`、`src.gui_qt`、`src.gui_qt.pages`、`src.platforms`、`src.proto`)、py-modules 五项(`main`/`web`/`gui`/`i18n`/`msg_push`)、package-data(`src/javascript/*.js`、`src.proto/*.proto`)。漏项的失败形态与 setuptools 时代相同(入口 ModuleNotFoundError),以安装后 `pip show -f` 对账。
- `uv.lock` 用 `uv lock --upgrade-package` 语义重新生成并核对;`scripts/sync_metadata.py` 在 maturin backend 下的 editable install 行为须实测验证(egg-info 生成面变化),不兼容处改脚本并在日志章节记录。

### 6.2 CI(.github/workflows/ci.yml)

- **test 矩阵(py3.14/3.15 × node24/26)不受影响**:该 job 只装 `requirements.txt` 不装项目本体,不触发构建后端(现状 431/550/766 行,实施期以当日文件为准复核)。差分测试在扩展缺失时 skip,矩阵照常绿。
- 新增 **rust-ext job**:Rust toolchain(rust-toolchain.toml 钉版)+ `pip install .`(触发 maturin 编译)+ 跑差分测试子集(强制扩展可用,不 skip)+ `cargo test`。纳入 `run_gates` 等价的失败阻断链。
- build/release/integration-verify job:补 Rust toolchain 前置;`pip install ".[build]"` 路径经 maturin 后端实测。

### 6.3 Docker / PyInstaller / AGENTS.md 同源

- `Dockerfile`:加 rust 构建阶段(multi-stage:rust 编译 → 运行段只拷产物),构建参数与现有 `PYTHON_VERSION`/`NODE_MAJOR` 风格一致。
- `build_exe.py`:PyInstaller 打包收集 `_dlr_core.pyd`(binaries/hiddenimports);打包冒烟(`--smoke`)必须覆盖扩展可用形态。
- `AGENTS.md`「依赖管理」节的 build-system 表述、「Python 版本」节如涉 backend 描述,随实现同步更新(文档同源义务);`docs/changelog/` 滚动归档。

## 7. 性能基线方法

- 临时基准脚本落 `%TEMP%`(铁律 1:用完即删,不入库);语料为各函数真实调用形态样本(URL 归一化 200 条、画质映射全档位、clean_name 100 条含 emoji)。
- 测量:`timeit` 每函数纯 Python vs 扩展路径,同机同轮对比;结果(µs/次与倍率)写进收尾回复。**预期管理**:Phase 1 函数收益微小,若扩展路径不劣化(±10% 内)即视为达标;显著加速不是本阶段目标。

## 8. 里程碑与验收

1. M1 crate 骨架 + maturin 后端切换:本地 `pip install .` 产出扩展,安装面对账通过;
2. M2 六函数下沉 + `.pyi` + 覆盖模式接入,调用点零改动;
3. M3 差分测试 + 变异验证 + cargo test;
4. M4 CI/Docker/PyInstaller/文档同源全量落地;
5. 验收 = 设计 §1 成功标准四条 + DoD 1→6 全序。

## 9. 风险表

| 风险 | 缓解 |
| --- | --- |
| PyO3 对 3.14/3.15 的 abi3 支持版本待实测 | M1 第一件事:钉定并实测;不支持则 Phase 1 停,交回用户 |
| Python `re` vs `regex` crate Unicode 差异 | §4.2 回退方案:无法对齐的子逻辑留 Python |
| maturin 与现有 setuptools 元数据链的兼容面 | §6.1 逐项对账 + `pip show -f` 核对;sync_metadata 实测 |
| 双实现漂移 | 差分测试 + 变异验证 + 纯 Python 实现冻结约定(§3.2) |
| detached worktree 提交 | 规格与实现统一落在新分支 `feat/rust-acceleration-phase1` |
