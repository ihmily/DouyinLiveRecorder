# 模块 Rust 重写适配性分析

> 性质：只读分析，未修改任何源文件。
> 日期：2026-12-12
> 取证基线：`rust/src/lib.rs`（PyO3 扩展现状）、`rust/Cargo.toml`、`src/_dlr_core.pyi`、
> `docs/rust-acceleration/spec-phase1-url-matching.md`（Phase 1 实现契约）、
> 全仓 Python 模块盘点（`wc -l *.py src/*.py src/platforms/*.py src/proto/*.py`，合计约 40,278 行）。
> 配套阅读：本文只做适配性判定与优先级排序，不替代 Phase 1/Phase 2 的实现规格；
> 若决定启动某个候选，仍须按仓库流程另出规格、走设计评审。

## 1. 结论先行

**本仓不存在「Python 构成性能瓶颈」的热点。** 录制热路径是 ffmpeg 子进程，网络层是
httpx / websockets——两者在等待时释放 GIL；Phase 1 规格也已写明迁移函数单次微秒级，
验收标准是「不劣化 + 有基线对比数据」，而非显著加速。据此：

- 适合下沉的不是「最慢的模块」，而是**纯计算、可逐例差分证明等价、且被安全边界或
  高频二进制路径放大的叶子函数**。
- 判定优先级的第一驱动不是 CPU 耗时，而是**等价可证明性**与**改动影响面**。
- 全量重写以月计、GUI 生态弱，混合 PyO3 热点迁移是既有且正确的路线，不在本文重开。

## 2. 四项判据的评估口径

| 判据 | 本仓实际情况 | 对重写决策的含义 |
| --- | --- | --- |
| 性能瓶颈 | 不成立。CPU 在 ffmpeg 内（已原生）；Python 侧是 I/O 编排与字符串/正则解析，等待时释放 GIL；无 CPU-bound 长循环 | 不能作为重写理由；写「显著加速」的预期会误导验收 |
| 内存安全 | Python 已有边界检查与 GC；`src/platforms/_tars.py` 的 `_need` 显式边界校验已封住负长度导致的 100% CPU 死循环面 | 改成 Rust 不提升安全性，反而新增 PyO3 FFI 边界；唯一收益是把运行时防御变成零成本边界保证（前提是差分覆盖不退化） |
| 并发需求 | 每房间独立线程 + 独立事件循环，I/O 协调为主；`src/scheduler.py` 的 `ResizableSemaphore` / `PlatformBreaker` 语义另有 standalone 孪生副本 | 无 CPU 并行诉求；并发语义重写同时触及锁顺序、GIL 假设与双份同步，风险远大于收益 |
| 现有依赖限制 | Node + 5 个签名脚本（`utils._JS_SHA256_EXPECTED` 钉定）确是负债，但脚本是可热换资产 | 下沉成 Rust 会把「平台改版换脚本」变成「重编译 + 重钉哈希」，属净负收益 |

## 3. 模块清单与逐项评估

### 3.1 汇总表

表中行数仅为规模读数（取数命令见附录），不是判据本身。

| 模块 / 组件 | 判断依据 | 替换收益 | 影响范围与兼容风险 | 改造成本 | 优先级 |
| --- | --- | --- | --- | --- | --- |
| `src/_dlr_core`（URL 匹配/归一化 8 导出） | 纯函数、无 I/O、已落地 | 已验证工具链；单项收益微小 | 差分锁 + 变异验证就位；双实现并存 | 已完成 | **P0 保持** |
| `src/stream_select.py` SSRF 族：`_aton_part` / `_ipv4_from_aton` / `_literal_address` / `_is_internal_host` / `_registrable_domain` / `_is_same_probe_scope` | 纯函数、安全防线、每次探测调用 | 把 URL 信任判定收口一处，复用 Phase 1 模式 | 中高：须对齐 `ipaddress` 角例（前导零、IPv4-mapped、zone）；`urlsplit` 子集已证明复刻一个 stdlib 就要约 300 行 Rust | 中 | **P1** |
| `src/platforms/_tars.py`（Tars 编解码） | 二进制流、逐条弹幕解码、手写游标与 `_need` 边界校验 | 零成本边界检查；降低手写游标维护面 | 中：协议规范固定，可用录制帧做逐字节差分；须保留 `_assert_progress` 语义 | 中 | **P1** |
| `src/platforms/_xbogus.py`、`spider.py::md5` / `_sign_wbi` | 纯字节运算（RC4 / MD5 / 自定 base64），自包含 | 握手期一次、非逐条 → 收益微小；价值是低风险校准样本 | 低：算法固定、输出可逐字节断言；`urlencode` 与 `hashlib` 是 stdlib C 实现，勿夸大收益 | 低 | **P2** |
| `src/spider.py` 正则提取热点（约 72 处 `re`） | 唯一潜在 Python CPU 池：大 HTML + DOTALL 正则 + JSON | 中高（若多房间高频命中） | 高：regex crate 不支持回头引用/前瞻、Unicode 语义与 `re` 有差异；解析与 HTTP 强耦合，须先抽纯函数 + 脱敏语料 | 高（数十平台） | **P2 有条件** |
| `src/scheduler.py` / `src/cookie_cache.py` | 并发与单飞是 I/O 协调，非 CPU | 无 | 高：Python API 全面暴露 + standalone 孪生副本同步义务 | 高 | 不迁 |
| `src/javascript/*.js`（5 个签名脚本） | 可执行资产，Node 子进程 + 最长 30s 超时风险 | 表面可去 Node 钉定 | 极高：JSVMP 混淆 + `eval`，逆向成本巨大；失去热换能力 → 净负收益 | 极高 | 不迁 |
| `src/async_http.py` / `src/sync_http.py` / `src/ws_client.py` | I/O 密集，httpx 生态成熟 | 无（横向替换） | 极高：代理 / TLS / Cookie 语义全要重对齐 | 极高 | 不迁 |
| `src/ffmpeg_proc.py` / `src/stream.py` / `src/collector.py` / `src/video_postprocess.py` / `src/srt_writer.py` / `src/danmaku_monitor.py` | 编排层，CPU 在 ffmpeg 内（已原生） | 无 | 高：线程 / 队列 / 句柄生命周期全动 | 高 | 不迁 |
| `src/config_*` / `src/web_*` / `src/ui_*` / `i18n.py` / `src/proto/douyin_pb2.py` | 配置、框架、GUI、生成代码 | 无 | PySide6 / Starlette 无等价 Rust 生态；proto 是生成物 | 高 | 不迁 |

### 3.2 关键判据的展开说明

- **SSRF URL 解析族为何是 P1**：它不是性能热点，而是安全防线的语义一致性问题。Phase 1 已证明
  `is_recordable_url` 可以下沉且能用差分 + 变异验证锁死；同一族函数复用同一套工具链，
  边际成本最低。代价是 `ipaddress` 语义面广，必须逐角例对齐，不能只测常见 URL。
- **Tars 编解码为何是 P1**：`_tars.py` 的 `_need` / `_advance` / `_assert_progress` 是手写防御，
  注释已记录「只判上界会让负长度退回同一字段头反复读、形成 100% CPU 死循环」。
  Rust 可用切片边界把这类防御编译化；但注意 Python 侧防御已经有效，收益是**降低维护风险**
  而非修复现存漏洞，差分语料必须含负长度 / 越界 / 未知 tag 帧。
- **`spider.py` 为何只列 P2 有条件**：它是唯一存在真实 Python CPU 池的模块（大 HTML 正则 +
  动态 JSON），但解析函数与 HTTP 请求强耦合，且 regex crate 与 `re` 的语义差异面明确。
  启动前提是「解析器与 HTTP 解耦」已完成，且用脱敏语料建立逐例差分库；在此之前不动。
- **签名 JS 脚本为何不迁**：`x-bogus.js` 是 JSVMP 混淆产物（含 `eval`），`liveme.js` /
  `haixiu.js` / `migu.js` 依赖 vendored `crypto-js.min.js`。这些是平台改版时可独立替换的资产，
  哈希钉定只作用于胶水脚本层；改 Rust 会把可热换资产变成构建期依赖，且逆向产物无法随平台
  无声改版而更新。

## 4. 优先级排序与验收口径

1. **P1-A SSRF URL 解析族** — 与已落地的 `is_recordable_url` 同族，直接复用差分测试 + 变异验证。
   验收：合法/非法端口边界、控制字符、IPv4/IPv6 角例逐例一致；任一判据改坏差分必须转红。
2. **P1-B Tars 编解码** — 把已存在的手写边界防御转成编译器保证。
   验收：真实录制帧逐字节差分；负长度 / 越界 / 未知 tag 语料不得退化；`_assert_progress` 语义保留。
3. **P2-A `_xbogus` / WBI 字节运算** — 成本最低的校准样本。
   验收：输出逐字节一致；验收文案不得写「显著加速」（握手期一次，收益微小）。
4. **P2-B `spider.py` 正则提取热点** — 必须先完成解析与 HTTP 解耦 + 脱敏语料库，再按平台小批量推进。
   验收：每平台逐例差分；regex 语义差异处按 Phase 1 §4.2 的回退方案处理（无法对齐的子逻辑留 Python）。
5. **P0 已落地部分** — 不做新迁移，但持续守住双实现并存约定。

## 5. 建议保留原实现的部分及理由

| 保留项 | 理由 |
| --- | --- |
| Python 降级实现（Phase 1 八函数） | 规格 §3.2 明确冻结：无 Rust 工具链环境的运行路径，也是差分测试基准侧；删除即失去反「假绿」防线 |
| 签名 JS 脚本（`src/javascript/`） | 可热换、已哈希钉定的平台适配资产；固化进二进制会把「换文件」变成「发版 + 重钉」，净负收益 |
| 调度器 / 单飞缓存 | 并发语义有 standalone 孪生副本与大量回归锁；重写同时触及 GIL 假设、锁顺序与同步义务，高危零收益 |
| ffmpeg / 网络 / 配置 / GUI 层 | CPU 不在 Python 侧；重写只扩大兼容性面与交付链负担，PySide6 / Starlette 无等价 Rust 生态 |

## 6. 风险与完成门槛

任何新增下沉都必须满足仓库现有完成定义：

- **双实现并存**：Python 侧不得删除、不得改语义；它是降级路径与差分基准。
- **存根与接线同步**：`src/_dlr_core.pyi` 函数清单与 `#[pymodule]` 注册逐一对齐；调用点零改动。
- **差分 + 变异验证**：逐例一致是准入；安全判据（SSRF / 注入防线）必须做变异验证，改坏即转红。
- **门禁全绿**：pytest 0 警告、black / isort / mypy / basedpyright / ty、逐模块覆盖率阈值。
- **交付链同步**：CI `rust-ext` job、Docker 多阶段构建、PyInstaller 收集 `_dlr_core`、文档同源。

真正的改造成本不在「写 Rust」，而在**整条发布链的同步**——这也是「只迁小叶子、不迁大模块」
在本仓是正确策略的根本原因。

## 7. 一句话结论

**只迁「纯、小、可证明等价、且踩在安全或二进制热路径上」的函数；调度、I/O、编排、框架与
签名脚本全部保留 Python。现有 `src._dlr_core` 的链式扩展是最省力且可验证的路线。**

## 附录 A 取证路径与复核命令

以下命令均在当前仓库根目录执行，可复核本文所有规模读数与判定依据：

```bash
# 模块规模
wc -l *.py src/*.py src/platforms/*.py src/proto/*.py | sort -rn

# 现有扩展导出清单（与 src/_dlr_core.pyi 对账）
grep -n '#\[pyfunction\]\|#\[pymodule\]' rust/src/lib.rs

# 扩展接线点
grep -rn '_dlr_core\|_rust_' main.py src/stream_select.py

# 签名脚本与哈希钉定
ls src/javascript/
grep -n '_JS_SHA256_EXPECTED' src/utils.py

# 正则热点密度
grep -c 're\.\|regex' src/spider.py

# 并发孪生副本
wc -l scripts/douyin_live_recorder_standalone.py src/scheduler.py
```

> 说明：本文未执行任何门禁或性能基准；「性能瓶颈不成立」的判断来自代码结构取证与
> Phase 1 规格的既有结论，不是实测计时结果。若启动任一候选，须按规格 §7 另做同机基线对比。
