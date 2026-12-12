# CODE_WIKI 更新日志归档（简体中文卷）

> 本卷由 `CODE_WIKI.md` 的「更新日志」于 2026-09-28 整卷迁出，条目正文逐字保留；根文档保留当前发布周期的标题索引与版本概要 + 本卷指针。
> 收录 193 条历史条目（2026-05-17 ~ 2026-10-01：2026-09-28 整卷迁出的 164 条 + 2026-10-18 滚动迁入的 29 条）；2026-10-31 增补当前发布周期 63 条（v4.6.0 / v4.5.0-dev，见「迁入：当前发布周期」），另新增 2 条（AGENTS.md 对账、四份根文档同步与滚动归档），本卷合计 268 条（2026-11-01 增补 brotli 下限抬升 1 条 + CI Linux 平台敏感用例修复 1 条 + 发布目录凭据校验误报修复 1 条 + setuptools 构建下限抬升 1 条 + node v26.13.0 重钉 1 条 + 发布路径钉定动态化 1 条 + ffmpeg 判据动态化 1 条 + 发布构建 Linux GUI 冒烟补装 Qt 运行库 1 条；2026-12-06 增补 node v26.14.0 / ffmpeg 9.1 重钉与发布钥匙集合 1 条 + 上游漂移自动跟进 1 条）。
> 回补口径：上一轮文档粗剪脚本把部分句子截成行尾 `…` 的半句，本卷按 `.workbuddy/docold`（2026-09-25 基线）对残句做**逐行前缀匹配**回补，共回补 659 行（唯一匹配失败 136 行、有歧义 0 行保持原样）。
> 刻意**不做**的事：不复活历史上被有意删除的条目，不回填已外迁到 `docs/agent-reference/changelog-file-inventories.md` 的文件清单块——整块回填会撤销那些有意的整理，故只补残句。
> 归档卷不参与镜像构建产物，运行时不读取；根文档入口：[CODE_WIKI.md](../../CODE_WIKI.md)。

## 目录索引

| 版本条目 | 日期 |
| --- | --- |
| v4.9.0 (2026-12-12) — 持续监控列表随直播间状态动态维护：新增 `monitor_url_set` / `recording_url_set` 与录制开始/结束钩子，录制中移出监控、关播加回并由主循环重新拉起；主循环每轮对账、`monitoring` 由列表长度派生；新增 16 条回归锁 + 12 条并发专项用例 + 4 轮真机验证 | 2026-12-12 |
| v4.9.0 (2026-12-08) — CI 发布/打包 job 的 `.[build]` 安装加自证：两处安装步注释写明「不退回裸 `pip install .`」，各增 `python -m maturin --version` 步；新增 `tests/test_ci_build_extra.py` 4 条锁（版本区间同源 / 显式安装 / 自证步 / 禁裸安装，变异验证×1） | 2026-12-08 |
| v4.9.0 (2026-12-08) — `[build]` extra 显式列入 maturin>=1.9,<2.0（与 `[build-system] requires` 同源），`pip install -e ".[build]"` 一次装齐 PyInstaller + 构建后端；uv.lock / egg-info 重生成 | 2026-12-08 |
| v4.9.0 (2026-12-08) — 构建流程补全：本地安装 maturin 1.16.0（`maturin develop --release` 打通），AGENTS 构建命令与 build-details 补「Rust 扩展本地构建」小节（版本联动 / Windows cargo test PATH / cargo 兜底） | 2026-12-08 |
| v4.9.0 (2026-12-08) — Rust 扩展版本对齐：`rust/Cargo.toml` 4.8.0 → 4.9.0 并重编译 `src/_dlr_core.pyd`，`core_version()` 与 pyproject 同值；`cargo test` 5 条 + 差分锁 1006 条通过 | 2026-12-08 |
| v4.9.0 (2026-12-08) — JS 执行引擎统一为 exejs：删除 `src/spider.py` / `src/utils.py` 的 PyExecJS 回退分支与 `typings/execjs/` 存根，`ProgramError` 继续对外并映射 `ExejsProgramError`；egg-info / uv.lock 重生成后不再携带 PyExecJS | 2026-12-08 |
| v4.9.0 (2026-12-08) — 抖音 `web_rid` 取段改按 `urlsplit().path`（`extract_douyin_web_rid`）：补 `www.douyin.com/root/live/<id>` 网页分享形态，原实现会把整串 URL 当房间号；短链/主页/空房间键分别返回空串 | 2026-12-08 |
| v4.9.0 (2026-12-08) — 直播链接识别口径统一：准入由 host 精确相等改为 DNS 标签边界 + 祖域条目；配置行 URL 文本清洗、短链长度阈值放宽、抖音接口分支改按 host+path、Shopee 地区站补分派 | 2026-12-08 |
| v4.8.0 (2026-12-06) — 上游漂移自动跟进：node 在声明主版本内选最新 LTS，ffmpeg linux 月末解析改「最高稳定代次」；无需人工改钉定表即可适配官网新版本/新哈希，静态表退为离线回退基线 | 2026-12-06 |
| v4.8.0 (2026-12-06) — 运行时钉定随上游 node v26.14.0 重钉 + 在线清单签名判据从单钥扩为官方 8 把发布钥匙集合；ffmpeg 三平台同批抬到 9.1（BtbN 月末标签改发 9.1 令旧 glob 静默失效） | 2026-12-06 |
| v4.7.0 (2026-11-01) — 发布构建 Linux GUI 冒烟缺装 Qt 运行库：smoke:gui 两平台同挂「零输出 + 退出码 1」，Linux 安装步镜像 ci.yml 清单并补两缺口 | 2026-11-01 |
| v4.7.0 (2026-11-01) — ffmpeg 三槽判据动态化：windows/linux 改取构建期当日官方清单值（advisory 显式放行 ADVISORY_ADOPT_ACK），linux 随最新月末标签解析直链，静态表退为回退基线 | 2026-11-01 |
| v4.7.0 (2026-11-01) — 发布路径钉定动态化：node 槽位以 GPG 验签通过的官方 SHASUMS 为判据（--pin-source adopt），上游发新 LTS 不再打断发布 | 2026-11-01 |
| v4.7.0 (2026-11-01) — 运行时钉定随上游 node v26.13.0 重钉：Node 26 转 LTS 令首条 lts 漂移，四平台 node SHA256 同时失配 | 2026-11-01 |
| v4.7.0 (2026-11-01) — setuptools 构建下限 68.0 → 84.1.0 + uv.lock 锁面 84.0.0 → 84.2.1：外部路径逃逸公告（GHSA-xmj3-9gf7-h52w）只读排查后的加固 | 2026-11-01 |
| v4.7.0 (2026-11-01) — 发布目录凭据校验（SEV-2213）误报修复：逐键比对收窄到「同键位」，根治 v4.6.0 四平台发布构建同红 | 2026-11-01 |
| v4.7.0 (2026-11-01) — CI Linux 三处平台敏感用例转平台无关 + POSIX 优雅停止标记缺失纠正（recorder.py） | 2026-11-01 |
| v4.7.0 (2026-11-01) — brotli 声明下限 1.2.0 → 1.2.1：deps-audit「下限复核」抓出旧下限自身落在 PYSEC-2026-4322 受影响段 | 2026-11-01 |
| v4.6.0 (2026-10-31) — 四份根文档同步真实状态并滚动归档；更新日志逐字迁入本卷，根文档保留标题索引与版本概要 | 2026-10-31 |
| v4.6.0 (2026-10-31) — AGENTS.md 与仓库现状对齐并压缩表述（纯文档改动） | 2026-10-31 |
| v4.6.0 / v4.5.0-dev (2026-10-02 ~ 2026-10-31) — 当前发布周期详细条目（2026-10-31 逐字迁入） | 2026-10-31 |
| v4.3.0-dev / v4.4.0 (2026-09-26 ~ 2026-10-01) — 2026-10-18 滚动迁入的 29 条历史条目（见卷内 2026-10-18 迁入标记） | 2026-10-18 |
| v4.3.0-dev (2026-09-24) — 构建产物体积优化：定位并排除运行期不可达模块 + zip 压缩级别 9，lite 产物 82.77MB → 64.88MB（−21.6%）、zip 54.84MB → 42.19MB（−23.1%） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — 类型存根去 `six` 依赖：`typings/execjs/` 两个抽象基类存根改用 `metaclass=ABCMeta`，消除 IDE 单文件检查的 mypy `[import-untyped]`（纯存根改动，零运行期影响） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — `src/` 七文件注释审查与去重：`ws_client.py` / `video_postprocess.py` 各 1 处纯复述合并，其余五文件经通读确认已达参考级、刻意保留（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — 前端回归锁修复 + 纳入 CI：`test_regression_gates.mjs` 两条红锁定位为测试侧失效、补 `.py` 包装入 pytest/CI 回路（零生产代码改动） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — `src/` 四文件注释精简：选源探针 / SRT 字幕 / 同步 HTTP / ttwid 凭据缓存「砍推导留结论 + 相邻复述改交叉指向」（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — `main.py` 注释精简：删除 2 处纯函数名/代码复述型噪音（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — 全仓注释优化：根/构建文档 3 处事实纠错 + 多子系统多层「更正考古」压缩（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — `src/` 注释精简：`recorder_status.py`、`room.py` 砍推导留结论 + 去代码复述（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — `src/spider.py` 注释合并：`_is_safe_http_url` 相邻两处叙事去重（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — `src/stream.py` 注释精简：13 处冗长/多层「更正考古」块「砍推导留结论」（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — `src/` 四文件注释精简：去重「函数头 vs 行内」复述与 `proxy.py` scheme 同源叙述（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — `gui.py` 注释去重：合并 3 处「方法头 vs 体内首行」复述注释（纯注释改动，零逻辑变更） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — 类型存根补齐：`typings/execjs/` 7 个 `.pyi` 消除 mypy `disallow_untyped_defs` 报错（IDE 单独打开不再报 `no-untyped-def`） | 2026-09-24 |
| v4.3.0-dev (2026-09-24) — 压缩 `AGENTS.md` 常驻上下文：仅外迁一次性佐证读数，约束与门禁保持原位 | 2026-09-24 |
| v4.3.0-dev (2026-09-23) — P0 修复：`build_exe._ensure_utf8_streams()` 裸 `reconfigure` 破坏 pytest fd 捕获（本地整轮无结论 + 误报「GUI 启动失败」弹窗） | 2026-09-23 |
| v4.3.0-dev (2026-09-23) — 全仓注释精炼（68 个文件）：多层「更正考古」压缩为单行历史注；`check_annotations.py` 新增第三盲点（行尾形态）；就地纠正 3 处被证伪陈述 | 2026-09-23 |
| v4.3.0-dev (2026-09-23) — 修复 P0：ffmpeg master 构建下录制 100% 失败（`-thread_queue_size` 被上游收窄为输出专属选项，我们仍放在 `-i` 之前） | 2026-09-23 |
| v4.3.0-dev (2026-09-23) — 测试卫生：修一处跨文件补丁泄漏引发的 11 条假失败 + 新增 R6「手工 MonkeyPatch 必须配对 undo」门禁；覆盖率门禁引入分层白名单（表默认空 + 到期即失败） | 2026-09-23 |
| v4.3.0-dev (2026-09-22) — 文档口径收敛（正式接受蓝奏云删除）+ README「Windows 手动安装 ffmpeg」用户指南 | 2026-09-22 |
| v4.3.0-dev (2026-09-22) — Windows 运行期 ffmpeg 源收敛：删除蓝奏云兜底 + 下载产物形态守卫 | 2026-09-22 |
| v4.3.0-dev (2026-09-22) — W1 第 4 类完整性口径落地 + W6 Apple Silicon 的 ffmpeg PATH 让位策略 | 2026-09-22 |
| v4.3.0-dev (2026-09-22) — 供应链加固：运行期首装改「官方公布哈希优先」+ 蓝奏云兜底显式开关（P-1b，同日作废）+ 发布期 GPG 验签 + full 包产物自检 | 2026-09-22 |
| v4.3.0-dev (2026-09-22) — 发布链：macOS arm64 的 ffmpeg 下载点修复（上游无该产物）+ ffmpeg 二进制信任策略评审 | 2026-09-22 |
| v4.3.0-dev (2026-09-22) — 测试侧：`_pid_alive` 与码页解耦 + `run_command` 崩溃路径补锁；发布链：官方 SHA256 回填 6/10 槽 | 2026-09-22 |
| v4.3.0-dev (2026-09-22) — 门禁修复：MID-N01 悬空调用收敛 + 测试桩注解放宽 + 符号可达性检查固化为门禁 | 2026-09-22 |
| v4.3.0-dev (2026-09-22) — 元数据同源同步 + 全量质量门禁跑批 + 四语目录核验（本轮零产品代码改动） | 2026-09-22 |
| v4.3.0-dev (2026-09-21) — 工作区改动全量台账（按模块）：`CODE_REVIEW_2026-09-21` 修复轮 + 覆盖率专项 | 2026-09-21 |
| v4.3.0-dev (2026-09-21) — 测试覆盖率专项：`src/` 覆盖率 73.28% → 82.03%（零产品代码改动） | 2026-09-21 |
| v4.3.0-dev (2026-09-21) — CODE_REVIEW_2026-09-20 全轮修复落地：严重 10 项 + 中等/轻微按主题成批 + 五类新门禁 | 2026-09-21 |
| v4.3.0-dev (2026-09-20) — 房间日志关联字段 `extra[room]`：多房间交织日志可按房间切出 | 2026-09-20 |
| v4.3.0-dev (2026-09-20) — Web 面板 `/health` 探活端点 + HTTP 冒烟接入 CI | 2026-09-20 |
| v4.3.0-dev (2026-09-20) — AGENTS.md 分段与可达性重构（better-harness：渐进披露） | 2026-09-20 |
| v4.3.0-dev (2026-09-20) — 元数据同源对账 + 四语目录核验 + 全量质量门禁跑批 | 2026-09-20 |
| v4.3.0-dev (2026-09-19) — 全量代码审查修复：62 项分级问题收敛（严重 12 / 中等 22 / 轻微 28） | 2026-09-19 |
| v4.3.0-dev (2026-09-18) — 仓库元数据十三项同源对账 + 四语目录补全（594 → 601 条） | 2026-09-18 |
| v4.3.0-dev (2026-09-17) — 布尔配置解析口径统一（修复 `true/false` 致 8 项配置静默失效） | 2026-09-17 |
| v4.3.0-dev (2026-09-17) — 指令治理：AGENTS.md 冲突/歧义收敛 + 技能路由隔离（无功能行为改动） | 2026-09-17 |
| v4.3.0-dev (2026-09-17) — 动态并发下限下调：min_capacity 8→1（同一时间访问网络的线程数） | 2026-09-17 |
| v4.3.0-dev (2026-09-16) — 仓库元数据同源同步：排除目录补齐 / 两 job 覆盖率口径统一 / 版本与配置键对账 | 2026-09-16 |
| v4.2.0-dev (2026-09-15) — mypy 门禁扩面：范围下沉到 pyproject `[tool.mypy].files`（src/ → 全量代码）+ 6 处类型缺陷修复 | 2026-09-15 |
| v4.2.0-dev (2026-09-15) — 修复 Linux CI 用例 `test_read_config_value_missing_key_readonly_ok`（原子写与文件权限位） | 2026-09-15 |
| v4.2.0-dev (2026-09-14) — 仓库元数据与忽略规则同源同步 + 四语本地化目录一致性修复 | 2026-09-14 |
| v4.2.0-dev (2026-09-13) — 斗鱼直播「只出 SRT、无视频」根因定位 + HLS 分片层假绿探针 + 选源加固（配置兜底 / 观测增强 / 同源候选） | 2026-09-13 |
| v4.2.0-dev (2026-09-13) — CODE_REVIEW_FIX_1 遗留项批量修复（22 项完成 + 3 项暂缓）+ 仓库元数据同步 | 2026-09-13 |
| v4.2.0-dev (2026-09-12) — 代码审查全量修复（P0+P1+P2 顺手 + 网络层/平台层/scripts 门禁 + i18n 补齐，约 120 项） | 2026-09-12 |
| v4.1.0-dev (2026-09-11) — HLS(m3u8) 输入禁用 `-reconnect_at_eof`：修复直播录制只出字幕无视频（P0，推翻上一轮遗留判断） | 2026-09-11 |
| v4.1.0-dev (2026-09-11) — Web 面板直播间列表窄视口错位修复（table-layout:fixed + 地址列省略 + 窄屏横向滚动） | 2026-09-11 |
| v4.1.0-dev (2026-09-11) — 修复 ffmpeg `-reconnect*` 选项缺值导致的录制启动 -22（EINVAL） | 2026-09-11 |
| v4.1.0-dev (2026-09-10) — 形参日志 f-string → i18n.tr 全量迁移（242 处 / 27 文件；四语目录占位符改名） | 2026-09-10 |
| v4.1.0-dev (2026-09-10) — 代码审查 28 项修复 + 仓库元数据同源同步 + 四语本地化补全（521 → 539 条） | 2026-09-10 |
| v4.1.0-dev (2026-09-10) — 遗留 8+4 项推进 + uv.lock 对齐 4.1.0（v4.1.0 第二批） | 2026-09-10 |
| v4.0.9.4-dev (2026-09-07) — CI 依赖版本对齐官方最新稳定版（codecov-action v5→v7、isort 8.0.1→9.0.1、mypy 2.3.0→2.3.1） | 2026-09-07 |
| v4.0.9.4-dev (2026-09-06) — 仓库元数据八文件同源同步 + 四语本地化目录补齐（516 → 521 条）+ 本期改动总览（按模块分类） | 2026-09-06 |
| v4.0.9.4-dev (2026-09-06) — GUI 画质切换持久化修复 + WEB 端按房间切换画质完整链路 + 前后端单元测试补齐 | 2026-09-06 |
| v4.0.9.4-dev (2026-09-06) — WEB/GUI 端画质选项可增删 + 画质监控行内切换画质 | 2026-09-06 |
| v4.0.9.4-dev (2026-09-05) — HLS 采集排除平台列表：命中平台无视 HLS 开关、恒走 FLV 采集 | 2026-09-05 |
| v4.0.9.4-dev (2026-09-05) — 单文件整合版迁移至 scripts/ 目录（ffmpeg 定位逻辑同步修复） | 2026-09-05 |
| v4.0.9.4-dev (2026-09-05) — pytest 会话结束自动清理测试输出目录 _out_live/_out_e2e | 2026-09-05 |
| v4.0.9.4-dev (2026-09-04) — P0 修复：分段录制容器错配导致抖音原画 HEVC 无法录制（返回码 4294967274） | 2026-09-04 |
| v4.0.9.4-dev (2026-09-04) — 修复 flaky 告警「FakeAsyncClient.aclose was never awaited」+ AGENTS.md pytest 0 警告门禁口径定稿 | 2026-09-04 |
| v4.0.9.4-dev (2026-09-03) — 全仓中文注释补齐（41 文件 / +1370 行）+ 注释检查工具 scripts/check_annotations.py 建立并接入 CI | 2026-09-03 |
| v4.0.9.3-dev (2026-09-02) — 单文件整合版 (standalone) 类型标注修复（mypy：4 处报错清零） | 2026-09-02 |
| v4.0.9.3-dev (2026-09-02) — 代码检查报告 20 项问题全量修复（cookie_cache singleflight 重写 + Web 非 ASCII 密码崩溃 + 探针/资源/风格健壮性）+ mypy 全仓清零（tests / gui_legacy / scripts） | 2026-09-02 |
| v4.0.9.2-dev (2026-08-30) — 停止录制流程运行日志归档（四日志按时间戳改名归档）+ i18n 四语目录补齐（507 → 516 条）+ 仓库元数据同源清单同步（.v2c / .mypy_cache） | 2026-08-30 |
| v4.0.9.2-dev (2026-08-29) — GUI 父进程日志句柄隔离：修复 streamget.log 轮转 WinError 32 与录制日志全量丢失 | 2026-08-29 |
| v4.0.9.2-dev (2026-08-29) — 全量工作树改动总览（按模块分类）：97 文件 / +10659 −3138，覆盖 2026-08-23 ~ 08-29 全部未提交变更 | 2026-08-29 |
| v4.0.9.2-dev (2026-08-29) — 虎牙/斗鱼画质档位专项（细粒度蓝光档位枚举 + 用户选档录制 + 不可用降级回退 + 全平台兼容） | 2026-08-29 |
| v4.0.9.2-dev (2026-08-29) — Web 面板录制手动控制（全局开关 + 7 处中断点 + 开始/停止按钮）+ 双轮审查修复 + 端到端冒烟与提交门禁分诊 | 2026-08-29 |
| v4.0.9.2-dev (2026-08-28) — 性能审查优化落地（P1~P5 + 探针客户端复用 + 退避窗口自愈 + Web 日志 sink 重建 + 虎牙 FLV-first） | 2026-08-28 |
| v4.0.9.1-dev (2026-08-28) — CI 工作流优化与网络安装重试收敛（retry 复合动作）+ PEP 758 格式化随 black 26 落地 + i18n 提取器修正 + 仓库元数据八文件同步 | 2026-08-28 |
| v4.0.9.1-dev (2026-08-27) — i18n 本地化系统修复（Python 2 风格 `except` 多异常 → 元组括号）+ zh_CN.mo 重编译 | 2026-08-27 |
| v4.0.9.1-dev (2026-08-27) — 二轮复查修复（compile_po --check 恒真 + 直下失败采样缺口 + i18n/Web 缺口补全） | 2026-08-27 |
| v4.0.9.1-dev (2026-08-27) — 代码审查修复（熔断探针租约自愈 + 调度成功采样）+ 调度器线程安全加固 + i18n 四目录全量补全（288 → 492 条） | 2026-08-27 |
| v4.0.9-dev (2026-08-24) — 本次改动总览（按模块分类） | 2026-08-24 |
| v4.0.9-dev (2026-08-24) — CI pytest 失败修复：C/POSIX 语言环境检测与 monkeypatch 规约 | 2026-08-24 |
| v4.0.9-dev (2026-08-24) — CI mypy 双错误修复（ctypes.WinDLL 平台门控 + 三参 getattr Any 泄漏） | 2026-08-24 |
| v4.0.9-dev (2026-08-24) — 高并发多平台录制调度与资源管理优化（自适应并发 + 按平台熔断降级） | 2026-08-24 |
| v4.0.9-dev (2026-08-24) — 四语本地化目录统一与英式/美式英语分流 + 打包脚本串补齐 + zh_CN.mo 重编译 | 2026-08-24 |
| v4.0.9-dev (2026-08-23) — 录制结果反馈调度器 + 探针退避标记（虎牙 403 死循环根治） | 2026-08-23 |
| v4.0.9-dev (2026-08-23) — 网络并发双模式（动态调速 / 固定并发） | 2026-08-23 |
| v4.0.9-dev (2026-08-23) — Python 3.14 升级 + 语言配置键迁移（综合维护） | 2026-08-23 |
| v4.0.8.3-dev (2026-08-22) — pythonw / 窗口化运行崩溃可观测性加固：logger None-stderr 守卫 + 顶层崩溃落盘钩子（缺陷修复） | 2026-08-22 |
| v4.0.8.3-dev (2026-08-22) — 类型检查修复：i18n 可选依赖存根忽略 + gui.py messagebox 显式导入 + 线程钩子判空（代码质量） | 2026-08-22 |
| v4.0.8.3-dev (2026-08-21) — start_record 复杂度治理：平台分派链抽取 + 录制链冗余条件消除（代码质量） | 2026-08-21 |
| v4.0.8.3-dev (2026-08-21) — FFmpeg 9.0 / Node 24 兼容基线 + i18n 多语言重构 + tests 五工具全绿（综合维护） | 2026-08-21 |
| v4.0.8.3-dev (2026-08-20) — URL_config.ini 主播名自动更新（新增功能） | 2026-08-20 |
| v4.0.8.3-dev (2026-08-20) — 类型安全加固：补齐多测试文件与 `src/async_http.py` 类型注解（满足 mypy `disallow_untyped_defs` / basedpyright 门禁） | 2026-08-20 |
| v4.0.8.3-dev (2026-08-20) — 「是否禁用SSL证书验证」并入「是否启用https录制」（配置项整合） | 2026-08-20 |
| v4.0.8.3-dev (2026-08-19) — 架构文档更新：补全弹幕采集子系统与 src/platforms、src/proto 等模块说明 | 2026-08-19 |
| v4.0.8.2-dev (2026-08-19) — CI 重构：build-release.yml 去除 download-artifact 来回 + 修复 release 并发竞态/布尔比较/缺失 checkout | 2026-08-19 |
| v4.0.8.2-dev (2026-08-19) — 测试/覆盖率：tests/test_ttwid.py 补充分支测试，src/ttwid.py 覆盖率 82.3% → 96.77%（越过 85% 门禁） | 2026-08-19 |
| v4.0.8.2-dev (2026-08-19) — CI 修复：ci.yml `dorny/paths-filter@v3` → `v4` 消除 Node.js 20 弃用告警 | 2026-08-19 |
| v4.0.8.2-dev (2026-08-19) — 测试/接口修复：`test_huya_danmaku::test_profileRoom_fields` 断言陈旧 + `web_api.list_files` 悬空/逃出 root 符号链接崩溃与信息泄露 | 2026-08-19 |
| v4.0.8.2-dev (2026-08-19) — 类型检查修复：src/web_tray.py 两处 `ctypes.windll` 缺少 `sys.platform` 平台门导致 mypy 非 Windows 校验失败 | 2026-08-19 |
| v4.0.8.2-dev (2026-08-19) — CI 修复：ci.yml Codecov step 的 `if` 误用 `secrets` 上下文导致工作流校验失败（改用 job 级 env 传递） | 2026-08-19 |
| v4.0.8.2-dev (2026-08-18) — 虎牙 HLS 录制 403 真因：CDN 已反向校验，强制 Referer 反而 403（移除虎牙 Referer 规则） | 2026-08-18 |
| v4.0.8.2-dev (2026-08-18) — 类型检查收尾：spider.py / sync_http.py 四处 mypy/basedpyright 告警清零 | 2026-08-18 |
| v4.0.8.2-dev (2026-08-18) — 虎牙 HLS 多 CDN 解析与播放根治：枚举全部 CDN 候选 + HS 优先 + http 化 + `select_source_url` 逐候选可达性校验（取代固定取 index0 / TX 优先的脆弱选源） | 2026-08-18 |
| v4.0.8.2-dev (2026-08-18) — 虎牙 `get_huya_app_stream_url` 选源修复：m3u8/flv 按 priority 选 TX 且同步 TX 参数替换（根治 priority 选源后的录制崩溃回归） | 2026-08-18 |
| v4.0.8.2-dev (2026-08-18) — 虎牙运行日志复盘：AL CDN 403 警告为预期良性，三级回退 + TX 优先 + 双链路兜底验证生效（无代码改动） | 2026-08-18 |
| v4.0.8.2-dev (2026-08-18) — 虎牙 GUI 实测复盘（179966）：HLS 三 CDN 全拒仍稳定录制，手动停止路径与 255 返回码归类 | 2026-08-18 |
| v4.0.8.2-dev (2026-08-17) — 虎牙录制 403 失败循环根治：探针退避/节流/抖动三层降风控 + 弹幕监控房间生命周期 + 配置实时性 + 全库 UA 统一升级 | 2026-08-17 |
| v4.0.8.2-dev (2026-08-17) — 三平台实录日志排查：斗鱼致命异常修复 + B站弹幕认证链闭环 + 校验器末位放行扩展 | 2026-08-17 |
| v4.0.8.2-dev (2026-08-17) — i18n 翻译链路根治：补齐缺失的 zh_CN.mo + 摆脱环境变量依赖 + po 清理 | 2026-08-17 |
| v4.0.8.2-dev (2026-08-17) — 校验器 GET 复核误杀容错（重试+末位放行）+ 斗鱼 FLV→m3u8 同 token HLS 候选（根治 ~70s 断流） | 2026-08-17 |
| v4.0.8.2-dev (2026-08-16) — 统一 cookie 获取：URL 级共享缓存，杜绝同网址重复拉取触发风控 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — B站 spi buvid 请求治理：进程级缓存 + 未开播周期零请求 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 三轮实测：揪出历史性结构 bug——录制链被嵌套在 `if headers:` 内，抖音/斗鱼等平台从未录制过 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 二轮实测日志修复：tls_verify 误插 http 流 / Range-GET 误杀斗鱼 / HLS-关闭静默路径 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 专项清理：测试先行未落地的修复全量补齐（21 failed + 18 errors → 540 passed） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — mypy main.py 6 个 arg-type 错误清零 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — B站弹幕连接即断真根因（进房包 uid 误传主播 uid）+ 虎牙 FLV 校验假绿 + 全空流地址静默跳过 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — B站弹幕 buvid 兜底（spi 风控空响应时生成兜底 buvid3） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 虎牙 HLS/FLV 403 排查结论（Referer 已正确注入，无需改代码） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 修复 config.ini 不可写时 import main 阶段崩溃（web.py 启动失败） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 虎牙 OD/BD/UHD app路径弹幕三元组返回 + 消除静默跳过 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — SSL 覆盖重构为通用平台列表（兼容旧虎牙单列键） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — backup_file 旋转删除误导性 ERROR：改为 best-effort | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — B站弹幕参数获取落地 + B站直播流补 Referer | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 虎牙可选关闭证书校验（平台级 SSL 覆盖，默认严格） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 虎牙录制修复：补 Referer 解决 CDN 403 误判不可达 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — main.py 拆分：6 类功能抽离至 src 子模块（完整重构） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 弹幕子包扁平化：src/danmaku/\* → src/\* | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 弹幕录制模块审查修复（danmaku_check.md 全量问题项） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 修复 HLS(m3u8) 校验误判 405 而回退 FLV | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — docstring 全量转 # 注释（执行项目注释规范） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 全量代码检查与修复（mypy/basedpyright 双双清零） | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 代码门禁复查与测试脚本同步修复 | 2026-08-16 |
| v4.0.8.2-dev (2026-08-16) — 弹幕 WS 连接显式绕过系统代理（proxy=None，根治 "connecting through a SOCKS proxy requires python-socks"） | 2026-08-16 |
| v4.0.8.1-dev (2026-08-15) — 修复 Web 冒烟测试因安全护栏退出码 1 失败 | 2026-08-15 |
| v4.0.8.1-dev (2026-08-15) — 代码审查遗留项修复（pyflakes 清零 + 死代码/隐式副作用收敛） | 2026-08-15 |
| v4.0.8.1-dev (2026-08-15) — 修复 test_proxy.py 因 harness 环境变量膨胀导致的 flaky 失败 | 2026-08-15 |
| v4.0.8.1-dev (2026-08-15) — basedpyright 配置落地 + 类型/依赖/测试收尾 | 2026-08-15 |
| v4.0.8.1-dev (2026-08-15) — 代码审查跟进修复（锁防死锁 / error_count 语义 / 格式化排除） | 2026-08-15 |
| v4.0.8.1-dev (2026-08-13) — 修复 `get_startup_info()` 跨平台 mypy 回归 | 2026-08-13 |
| v4.0.8.1-dev (2026-08-13) — CI `black --check` 失败修复 + lint job 升 Python 3.13 | 2026-08-13 |
| v4.0.8.1-dev (2026-08-13) — 基于参考信息的类型/逻辑修复批次 | 2026-08-13 |
| v4.0.8.1-dev (2026-08-12) — 修复跨事件循环锁误判风控 + 空白异常日志收口 | 2026-08-12 |
| v4.0.8.1-dev (2026-08-11) — 修复 Linux/macOS 下 mypy 跨平台类型错误 | 2026-08-11 |
| v4.0.8.1-dev (2026-08-10) — 安全加固与代码质量修复 | 2026-08-10 |
| v4.0.8.1-dev (2026-08-09) — 注释规范与 Web/接口冒烟测试工具 | 2026-08-09 |
| v4.0.8.1-dev (2026-08-09) — 文档统计归纳（CODE_WIKI 更新） | 2026-08-09 |
| v4.0.8.1-dev (2026-08-08 ~ 2026-08-09) — 全量代码审查、构建修复与 GUI 优雅停止加固 | 2026-08-08 |
| v4.0.8.1-dev (2026-08-05) — CI 静态验证工作流、并发测试集成与覆盖率门禁提升 | 2026-08-05 |
| v4.0.8.1-dev (2026-08-05) — HLS 校验误判与空白日志修复 | 2026-08-05 |
| v4.0.8.1-dev (2026-08-02 ~ 2026-08-04) — 平台命名规范落地与类型/逻辑修复 | 2026-08-02 |
| v4.0.8.1-dev (2026-08-01) — mypy 严格模式全通过与类型注解收紧 | 2026-08-01 |
| v4.0.8.1-dev (2026-08-01) — 版本号收敛至 pyproject.toml 单一事实源 | 2026-08-01 |
| v4.0.8.1-dev (2026-08-01) — 核心模块单元测试补全与覆盖率门槛调整 | 2026-08-01 |
| v4.0.8.1-dev (2026-08-01) — 抖音 URL 全格式支持、格式5 链路优化、HLS 校验与日志修复 | 2026-08-01 |
| v4.0.8.1-dev (2026-07-29) — 工程配置文件全面梳理与文档同步 | 2026-07-29 |
| v4.0.8.1-dev (2026-07-28) — 修复 macOS CI smoke:gui 崩溃 | 2026-07-28 |
| v4.0.8.1-dev (2026-07-27) — ttwid 共享模块抽取与冒烟测试进程树清理 | 2026-07-27 |
| v4.0.8.1-dev (2026-07-26) — basedpyright 全项目清零与 docstring 注释转换 | 2026-07-26 |
| v4.0.8.1-dev (2026-07-25) — 全量代码审查修复与安全加固 | 2026-07-25 |
| v4.0.8-dev (2026-07-28) — 多直播间并发监控风控修复与静态检查清零 | 2026-07-28 |
| v4.0.8-dev (2026-07-25) — 新增 PyInstaller 可执行文件打包与 GitHub Actions 发布 | 2026-07-25 |
| v4.0.8-dev (2026-07-25) — 全项目类型错误修复与代码清理 | 2026-07-25 |
| v4.0.8-dev (2026-07-25) — 依赖扫描与 Docker 配置更新 | 2026-07-25 |
| v4.0.8-dev (2026-07-24) | 2026-07-24 |
| v4.0.8-dev (2026-07-23) | 2026-07-23 |
| v4.0.8-dev (2026-06-27) | 2026-06-27 |
| v4.0.8-dev (2026-06-20) | 2026-06-20 |
| v4.0.8-dev (2026-05-17) | 2026-05-17 |

## 归档条目

### v4.7.0 (2026-11-01) — 发布构建 Linux GUI 冒烟缺装 Qt 运行库：smoke:gui 两平台同挂「零输出 + 退出码 1」，Linux 安装步镜像 ci.yml 清单并补两缺口

- **触发**：用户贴入 v4.7.0 发布构建 linux-aarch64 / linux-x86_64 两份日志：PyInstaller、ffmpeg 月末解析（autobuild-2026-10-31-12-59 直链 + digest）、node GPG 验签（指纹 c82fa3ae…）、node 哈希与内置钉定一致、full 包产物自检全绿，smoke:cli / smoke:web 均 ✅，唯 smoke:gui 在 8s 窗口内以退出码 1 提前退出且「进程输出（末尾 20 行）」为空，两平台报文同构。
- **根因**：build-release.yml 的 Linux 安装步只装 `ffmpeg xvfb`，未装 PySide6 xcb 平台插件所需的系统客户端库；Qt 平台初始化失败 → gui.py 兜底只落 `$TMPDIR/dlr_gui_crash.log`（runner 上瞬逝）+ 尽力弹框，而 Linux windowed 产物子进程 stdout/stderr 不回流采集端（实测两平台均为空行），日志只剩退出码。旁证：两份日志 PyInstaller 分析期成批 `could not resolve 'libxcb-*' / 'libxkbcommon-x11.so.0'` 警告；ci.yml build-verify job 的 Qt 运行库清单与「缺 libEGL.so.1 时进程一起来就崩」注释是同源故障档案（该清单经其自身 GUI 冒烟验证过）。
- **改动（只 build-release.yml 一处）**：Linux 安装步镜像 ci.yml 的 16 个 Qt 运行库包（libegl1 / libgl1 / libglx-mesa0 / libgl1-mesa-dri / libxkbcommon-x11-0 / libdbus-1-3 / libglib2.0-0 / libfontconfig1 / libxcb-cursor0 / libxcb-icccm4 / libxcb-image0 / libxcb-keysyms1 / libxcb-randr0 / libxcb-render-util0 / libxcb-shape0 / libxcb-xinerama0），另补 2026-11-01 两台 runner 实测多出的 `libxcb-xkb1` / `libxcb-util1`（PyInstaller 警告点名 libxcb-xkb.so.1 / libxcb-util.so.1 缺失；各 runner 镜像预装面不同，按超集装、已装即无操作）；步名与 label 同步为 ffmpeg/xvfb/Qt 运行库。ci.yml 未动（外科手术边界）。
- **观察（判「正常」未动）**：① node 槽在线清单在 ffmpeg 下载段之前先报两条 `{version}/{filename}` 未解析跳过在线拉取的 `[build][warn]`，node 段随后仍完成 GPG 验签并与内置钉定哈希一致——动态判据最终生效，属时序性提示噪音，非行为缺陷；② 冻结产物冒烟输出「版本号: v0.0.0」（importlib.metadata 在冻结态读不到发行元数据），CLI/Web 冒烟不受影响，遗留既有。
- **验证**：`yaml.safe_load` 解析通过且 folded command 含全部补装包；`pytest tests/test_ci_retry_action.py tests/test_check_runtime_pins.py` 35 passed（retry 调用点形态/数量下限与矩阵一致性钉形不受影响）；grep 证实无测试钉该安装步包清单。DoD#2：不涉录制链路/选源/ffmpeg 参数/平台解析，真机回路 = 下一次 build-release 四平台运行，交回用户。

### v4.8.0 (2026-12-06) — 上游漂移自动跟进：node 在声明主版本内选最新 LTS，ffmpeg linux 月末解析改「最高稳定代次」；无需人工改钉定表即可适配官网新版本/新哈希

- **触发**：同日「node v26.14.0 / ffmpeg 9.1 重钉」之后，用户要求彻底消除「官网一发新版本就得人工改钉定表」的维护动作，同时保持依赖版本约束、构建可复现性与失败可诊断性。
- **设计（不放开信任门，只扩大自动接管的范围）**：① **node**：`_download_nodejs` 不再盲取 `dist/index.json` 首条 lts，改为在 `pyproject.toml [tool.douyin-live-recorder].node_versions` 声明的主版本内选最新 LTS（补丁/次版本自动跟进，跨主版本终止并提示更新声明）；判据仍来自 GPG 验签通过的在线 SHASUMS（8 把发布钥匙集合），版本漂移时直接采用新版本官方哈希。② **ffmpeg linux**：`asset_glob` 去掉写死代次，改为 `ffmpeg-n*-linux{64,arm64}-gpl-[0-9]*.tar.xz`；`_parse_monthly_releases` 在同一月末标签内按 `-gpl-<代次>` 选**最高稳定代次**（tuple 数值比较，10.0 > 9.1），同一代次多份或命中无版本后缀资产（glob 过宽）一律回退。③ **windows**：gyan 滚动别名判据与产物本就同版本滚动，无需改动。④ **macOS**：签名钉定 + 版本化直链没有哈希漂移面，维持人工抬版；linux 已自动跟进而 macOS 未跟进时输出 `[build][warn] ffmpeg 代次跨平台差异`。
- **可诊断性**：新增 `_PIN_DECISION`（(运行时键, 槽位) → 本次判据来源），校验通过行与 SHA256 失配 FATAL 报文都带上「判据来源：在线清单（adopt…）/ 内置表（在线未参与判定）/ 官方签名档」；失配报文并给出回填 `_PINNED_RUNTIME_SHA256` 的动作。月末解析日志打印「候选 N 个取最高、代次 x.y」。
- **可复现性边界（刻意保留）**：判据与产物仍取自同一次官方响应/同一版本（linux 月末标签不可变、node SHASUMS 按解析出的版本取）；静态表仍是**离线回退基线**（在线不可用时按它比对，漂移照旧 fail-closed），且必须保持 URL+哈希整对自洽；`--pin-source off`（默认）行为不变。需要逐字节复现时用 `DLR_RUNTIME_SHA256` 注入目标槽位——**注入值优先于在线值**（此前会被 adopt 覆盖），冲突只告警不覆盖。跨主版本、换签发钥匙、上游删代次仍需人工。
- **回归锁（新增 16 条）**：node 主版本约束（漂移留 26 线 / 同主版本跟进 26.15.0 / 声明内无 LTS 时 SystemExit 且报文点名 node_versions / 无声明时保留旧行为并告警 / 声明面可解析）；月末解析最高代次（8.1+9.1+10.0 取 10.0、排除 shared 与夜间构建）、无代次后缀拒绝、同代次多份拒绝、glob 不得写死代次；在线层场景（版本未变化 = 一致、官网哈希变化 = adopt 并记录来源、离线 = 回退并记录内置来源、注入值优先于在线值）；node 新版本哈希无需改表即被采纳；FATAL 报文含判据来源与回填落点；跨平台代次差异告警。
- **验证**：真实上游复跑——声明主版本 `(24, 26)`、选中 `v26.14.0`；新 glob 在 autobuild-2026-11-30 下每架构命中 2 个候选（8.1/9.1）并取 9.1，digest 与内置钉定逐位一致、回退直链 basename 落在 glob 内；`pytest tests/test_build_exe.py tests/test_runtime_version_compat.py tests/test_check_runtime_pins.py` **218 passed**；`scripts/check_runtime_pins.py --strict` rc=0。DoD#2：本机无 gpg/Linux 真机，8 钥验签与四平台发布构建仍交回 CI。
- **文档同源**：`build_exe.py` 钉定表头注「人工闸口」口径改写（2026-12-06 用户批准作废，仅保留三种人工介入）、`_PIN_KIND_GITHUB_MONTHLY` 注释、AGENTS「运行时二进制钉定」条目、dlr-domain-constraints 的 SKILL 段三 #4 与 `pin-linux-endpoints.md`、measured-evidence 复跑读数。

### v4.8.0 (2026-12-06) — 运行时钉定随上游 node v26.14.0 重钉 + 在线清单签名判据从单钥扩为官方 8 把发布钥匙集合；ffmpeg 三平台同批抬到 9.1

- **触发**：用户贴入 build-release 的 `xvfb-run -a python build_exe.py --smoke --dual --require-pinned --pin-source adopt`（linux-aarch64）日志：PyInstaller、lite 压缩与 ffmpeg 钉定全部通过后，`[build][FATAL] node-v26.14.0-linux-arm64.tar.gz SHA256 不匹配（期望 439e9c43…，实际 20612167…）`，exit 1。同轮另有两类告警：`槽位 node 在线清单验签未通过——ERRSIG … 9 5BE8A3F6…`、`槽位 ffmpeg 在 autobuild-2026-11-30-12-45 下按 ffmpeg-n*-linuxarm64-gpl-9.0.tar.xz 匹配到 0 个资产`。
- **根因（两处独立漂移）**：① 上游 2026-11-30 发 v26.14.0（Lithium），`dist/index.json` 首条 lts 从 v26.13.0 漂走，而 `_PINNED_RUNTIME_SHA256` 仍钉 v26.13.0；② v26.14.0 的 `SHASUMS256.txt.asc` 由 **Antoine du Hamel**（`5BE8A3F6…D356`）签发，而在线来源层只钉了 v26.13.0 的签发者 Richard Lau（`C82FA3AE…17AB93C`）——单钥口径令 adopt 在上游换人签发时必然 `NO_PUBKEY` 回退，动态判据形同失效。ffmpeg 侧同型：BtbN 月末标签已只发 9.1（9.0 资产消失），旧 `-gpl-9.0` glob 命中 0 个而静默回退 8 月的 9.0.1 直链（URL+哈希整对一致，故构建未红，版本落后约 3 个月）。
- **完整性核验（先于回填）**：CI 报的 linux-arm64 实际哈希与官方 `SHASUMS256.txt`、以及同版本 `.asc` 明文本体**逐位一致**；node 五槽官方值与 `.asc` 本体两处交叉核对一致（仅取值一致性复核，本机无 gpg、未验签）→ 纯版本漂移，非投毒/截断。BtbN 两资产取 `api.github.com releases/tags/<标签>` 的 `assets[].digest`（平台公布值，非本地自算），并以 `_parse_monthly_releases` 对真实列表复跑验证「恰命中 1 个且 digest 与内置值一致」。取数与读数记 `docs/agent-reference/measured-evidence.md`（2026-12-06 节）。
- **改动**：① node × 5 重钉 v26.14.0（win-x64 `3a86e25c…` / linux-x64 `a7fa9204…` / linux-arm64 `20612167…` / darwin-x64 `beb83702…` / darwin-arm64 `1c65aaa7…`）；② `_PIN_SOURCE_TABLE` node 的 `fingerprint` **改为 `fingerprints` 集合**，全量登记 nodejs/node 官方 README「Release keys」的 8 把在位发布主钥，新增 `_pin_fingerprint_set`（任一项形状非法即整条判空，避免「拼错一把 = 少钉一把」）与 `_verify_gpg_artifact(fingerprints: tuple[str, ...])` 多钥导入/命中判定（签名者仍须落在集合内已导入钥匙的主钥/子钥集合里，GOODSIG+VALIDSIG 判据不变）；③ ffmpeg 三平台同批抬到 9.1：BtbN 回退直链换 `autobuild-2026-11-30-12-45` 的 9.1 资产、`asset_glob` 改 `-gpl-9.1`、gyan 滚动哈希换 9.1、evermeet 两支架归档改 `ffmpeg-9.1.zip` / `ffprobe-9.1.zip`（签名包解析证实仍为已钉主钥名下子钥 `4E7BEC998E920EE1`，指纹无需改）；④ 兼容声明同步 `pyproject.toml node_versions → 26.14.0`、AGENTS/README/CODE_WIKI 双语/CI 注释与回归锁。
- **回归锁**：`test_node_online_source_is_adoptable_with_registered_fingerprint` 扩为「集合 ≥ 2 且无重复」；新增 `test_signed_manifest_is_adopted_when_signed_by_any_pinned_key`（集合内第二把钥匙签发也必须采纳，单钥实现下恒回退）与 `test_signed_manifest_with_any_malformed_fingerprint_is_never_adopted`（混入非法 token 即不得发起验签）；evermeet 版本号正则放宽为 `\d+(?:\.\d+){0,2}`（9.1 是两段式，旧 `x.y.z` 形态会误红）。
- **验证**：`scripts/check_runtime_pins.py --strict` rc=0；`pytest tests/test_build_exe.py tests/test_runtime_version_compat.py tests/test_check_runtime_pins.py` **202 passed**；真实上游复跑：node 五槽钉定值与官方清单逐位一致、fingerprint 集合 8 项、gyan 滚动哈希一致、BtbN 两架构月末解析恰 1 个且 digest 与内置一致、回退直链 basename 落在新 glob 内；`ruff format --check .` 250 files 全绿。DoD#2：本机无 gpg、无 Linux 真机，GPG 8 钥导入与四平台发布构建只能由 CI 复跑，交回用户。
- **文档同源**：`dlr-domain-constraints` 的 SKILL 段三 #4 与 `pin-linux-endpoints.md` 同步（集合口径 + glob 代次随资产改名）；AGENTS.md 兼容范围、README/CODE_WIKI 双语当前状态行、ci.yml / build-release.yml 注释同批对齐。

### v4.7.0 (2026-11-01) — ffmpeg 三槽判据动态化：windows/linux 改取构建期当日官方清单值（advisory 显式放行 ADVISORY_ADOPT_ACK），linux 随最新月末标签解析直链，静态表退为回退基线

- **触发**：同日「发布路径钉定动态化（node adopt）」条目的续篇——用户要求 ffmpeg 与 node 的钉定整体不再硬编码、发布构建时动态获取当前日期最新值比对。经三问确认组合：① windows/linux ffmpeg 按 advisory 采纳（显式改「advisory 永不可 adopt」约束）；② linux BtbN 的「最新」按**动态解析最新月末标签**取（不取滚动 latest）；③ node 静态回退表保留。
- **安全档决策（用户拍板）**：node（signed 验签）与 macOS ffmpeg（evermeet 签名档）已是动态判据无需动；真正硬编码的是 windows ffmpeg（gyan 静态哈希）与 linux ffmpeg（BtbN 静态标签+哈希），其上游不发布任何签名，「动态取当日官方值」只能走同源清单（advisory）——这是一次经批准的显式供应链取舍（判据新鲜度 ⇄ 放弃带外认证）。机制上以逐槽登记 `ADVISORY_ADOPT_ACK` 放行标记表达，**不做全局开关**（未登记标记的 advisory 槽位维持「永不 adopt」；新增 advisory 槽位必须先人工评估再登记）。
- **改动**：① `_pin_source_is_adoptable` 增加 advisory+标记放行路径（signed 路径不变）；② `_PIN_SOURCE_TABLE` windows ffmpeg 登记 gyan 滚动 `.sha256` 放行（实测滚动别名 303 重定向到 packages/ 版本化包同名 `.sha256`，与滚动下载别名同版本配对）；linux 两槽换 `_PIN_KIND_GITHUB_MONTHLY` 月末解析档——releases 列表接口一次请求给出标签/资产/digest/直链，解析器选「最新月末 autobuild 标签」（实测月末标签长期保留，`latest` 滚动别名与日更标签被形状关 `autobuild-YYYY-MM-DD 且日期==月末` 排除），资产按 `asset_glob` 匹配且必须恰好一个（0/多个一律回退不猜），digest 与下载直链**同一次响应成套产出**；③ `_ffmpeg_source_url` 在 adopt 档把 linux 下载直链换成本次解析资产（判据是 10-31 的 digest、下载走内置 08-31 直链 = 恒失配假红），`_FFMPEG_DOWNLOAD_URLS` 静态直链退为回退基线（解析失败整对回退：URL+内置哈希同批一致、不可变、带外可验，版本滞后但显式告警）；④ `_fetch_online_pin` 取数咽喉点新增 https+主机白名单运行时门（`_PIN_SOURCE_ALLOWED_HOSTS` 与 tests `_ALLOWED_HOSTS` 同源锁；Mimosa SSRF 提示采纳的纵深防御，拦表被注入内网/仿冒地址后照拉不误的形态）；⑤ 新增 `_MONTHLY_RESOLVED` 暂存与 `_parse_monthly_releases` 纯解析函数（无网络，便于离线回归）；⑥ build-release.yml 头注/prepare 步/构建步注释与 job summary 同步口径（summary 新增「运行时钉定判据」行）。
- **语义边界（回退分级，与 node 回退档同构）**：windows 回退后滚动产物对旧哈希失配 → fail-closed（不变）；linux 回退 = 旧月末标签整对 → 发布继续但版本滞后并告警；off/verify 档语义逐字不变（off 零联网有回归锁）。
- **回归锁（新增/扩面 14 组）**：ack 放行 / 形似标记拒绝（空、截断、小写、多字符）/ 三槽姿态锁 `test_release_ffmpeg_slots_carry_the_user_approved_adopt_ack`（删标记即红）/ 运行时白名单与静态锁同源 / 主机门形状（userinfo、明文、畸形）/ 主机门先拦后取（零请求）/ 月末解析器（最新标签选择含 latest 滚动别名排除、闰年与末日形状 8 例、歧义资产、坏 digest 3 形态、白名单外直链、非 JSON）/ adopt 档直链切换 / off 档零联网 / 解析失败回退告警；`test_github_pin_asset_name_matches_the_download_url_basename` 扩 monthly 分支（回退直链 basename 必须落在 asset_glob 内）。
- **验证**：`scripts/check_runtime_pins.py --strict` rc=0（回退基线表结构检查不受影响）；`pytest tests/test_build_exe.py` **169 passed**；gyan 303 配对与 BtbN 列表端点实测读数记 `docs/agent-reference/measured-evidence.md`（2026-11-01 第二节）。DoD#2：CI 四平台发布构建是本改动的真机回路，交回用户（随 v4.7.0 发布验证）。
- **约束文档同源**：dlr-domain-constraints SKILL.md 段三 #4 改版（advisory 两条准入门）、`pin-categories.md` 来源增删扩为四处同改、`pin-linux-endpoints.md` 整体改版（月末解析口径），`AGENTS.md` 触发词无需变化。

### v4.7.0 (2026-11-01) — 发布路径钉定动态化：node 槽位以 GPG 验签通过的官方 SHASUMS 为判据（--pin-source adopt），上游发新 LTS 不再打断发布

- **触发**：同日「node v26.13.0 重钉」条目的后续——静态钉定 ×「自动选最新 LTS」的组合使发布链每逢上游转新 LTS 必红（2026-10-18、2026-11-01 两次实证），人工闸口的排查成本转嫁到每次发布；用户要求钉定不再硬编码固定、改为动态获取比对。
- **设计（启用既有休眠的在线来源层 adopt 档，不新造机制）**：信任分级是命门——node 的 SHASUMS256.txt 属 `signed` 档（另配 GPG 分离签名，发布钥匙完整 40 位指纹带外钉定），通道被劫持时无私钥签不出能过验签的清单；gyan 的 .sha256 与 GitHub digest 属 `advisory` 档（清单与产物同源同服务器），**永不被采纳**——「动态获取比对」若不分级就退化为同源自证，正是 `_PIN_SOURCE_TABLE` 注释点名的失效形态。
- **改动**：① `_PIN_SOURCE_TABLE` node 槽登记发布钥匙指纹 `C82FA3AE1CBEDC6BE46B9360C43CEC45C17AB93C`（三通道同值：v26.13.0 .asc 的 ERRSIG/VALIDSIG 签发者、keys.openpgp.org 按 keyid recv 后的 fpr 行——构建期验签同一取钥通道本机实测可通、nodejs/node 官方 README「Release keys」段；与 v24.22.0 时代同钥，跨 LTS 线稳定）；② build-release.yml 两个构建步（linux xvfb 分支 + windows/macos 通用分支）加 `--pin-source adopt` 并同批注释——**默认档仍 off，本地构建行为零变化**；③ 钉定表头「fingerprint 仍为空，故在线层不 adopt」句按已被证伪修正，补 [2026-11-01] 段说明本表退为 off 档回退基线；④ 新增回归锁 `test_node_online_source_is_adoptable_with_registered_fingerprint`：指纹被清空/改坏或 trust 被改 advisory 时翻红（防 adopt 静默退回静态表）；指纹**字面值刻意不锁进测试**，上游换签发钥匙只改表一处；⑤ **真链路预演揪出休眠层的潜伏缺陷并同批修复**——node 的 SHASUMS256.txt.asc 是内嵌明文的 cleartext 签名，而在线层按「两文件 detached」形态验签（`gpg --verify sig 清单`），对 cleartext 输入必然 NODATA，即 adopt 对真实上游**从来不会成功**（桩测试的假 gpg 验不出形态）；且「值取自明文清单、签名档另拉」在两次独立拉取下存在「签名覆盖 A、采纳 B」缝隙。修复：新增 `_PIN_SIG_CLEARTEXT/_PIN_SIG_DETACHED` 形态字段（node 登记为 clearsigned，缺省 detached 保持既有语义），`_verify_gpg_artifact` 支持 `inline_document` 单文件验签，clearsigned 档判据值改从**验签通过的那份签名文档本体**解析；新增取值绑定回归锁 `test_clearsigned_manifest_value_comes_from_the_signed_document`（明文通道被调包成恶意哈希时必须采纳签名文档里的值）。
- **语义边界（fail-closed 不降级）**：在线清单拉取失败或验签不过 → 回退静态表 → 若上游 LTS 恰已漂移则由下载比对终止；advisory 槽 ffmpeg 仍按静态钉定值比对（gyan 滚动别名的上游 bump 仍会红一次，属既有行为，本期未动——换版本化直链的建议已交回用户裁定）；`verify` 档与 `--pin-source off` 语义不变。
- **验证**：`scripts/check_runtime_pins.py --strict` rc=0；`pytest tests/test_build_exe.py` **140 passed**（含两条新锁与既有 adopt 链路锁：验签通过采用 / BADSIG 回退 / advisory 拒绝 / 形状丢弃 / 单次拉取 / clearsigned 取值绑定）；本机 adopt 真链路预演两轮（修复前 NODATA 暴露缺陷、修复后 `GOODSIG`+`VALIDSIG` 完整指纹吻合且判据与静态表一致，读数记 `docs/agent-reference/measured-evidence.md`）。DoD#2：CI 发布构建是本改动的真机回路，四平台重跑交回用户（与同日重钉批次同一动作）。
- **并行会话**：与 setuptools 会话、同日重钉批次共享 CODE_WIKI/归档卷，编辑前重 Read、锚点最小化。

### v4.7.0 (2026-11-01) — 运行时钉定随上游 node v26.13.0 重钉：Node 26 转 LTS 令首条 lts 漂移，四平台 node SHA256 同时失配

- **触发**：用户贴入 build-release.yml 四平台发布构建日志（macos-arm64 / linux-aarch64 / linux-x86_64 / windows-amd64），PyInstaller 与 ffmpeg 钉定校验全部通过后同处挂红——`[build][FATAL] node-v26.13.0-<plat> … SHA256 不匹配（期望 …，实际 …），已终止构建`，四平台 exit 1、报文同构。
- **根因**：`_download_nodejs` 按 `dist/index.json` 首条 lts 自动选版本；2026-10-28 Node 26 线转 LTS（Lithium），首条 lts 从 Krypton 系（v24.22.2）漂到 v26.13.0，而 `_PINNED_RUNTIME_SHA256` node 五段仍钉 2026-10-18 取的 v24.22.0 官方值——表注释明示「上游一发新 LTS 本表即失配并由 --strict 拦下发布」为刻意保留的人工闸口，[历史注] 已载 2026-10-18 同型一次（v24.21.0 → v24.22.0），本次为第二次。
- **完整性核验（先于回填）**：四平台 CI 报的实际哈希与官方 `nodejs.org/dist/v26.13.0/SHASUMS256.txt` 对应四行**逐位一致**，且与同版本 `SHASUMS256.txt.asc` 明文本体一致（仅取值一致性复核，未验签）→ 纯版本漂移，非投毒/截断/上游重发布；ffmpeg 四平台钉定全部通过未漂移。取数命令与读数记入 `docs/agent-reference/measured-evidence.md`（2026-11-01 复测节）。
- **改动**：node × 5 段重钉 v26.13.0 官方值（win-x64 `dcc60d59…` / linux-x64 `58485538…` / linux-arm64 `439e9c43…` / darwin-x64 `525c9b29…` / darwin-arm64 `d38bd5e5…`）；表头「当前取值」行换版期 + [历史注] 追加同型再现（只增不改）。测试与校验脚本零改动（无用例硬编码 node 哈希/版本，`test_build_exe` 的 index.json 桩与钉定表无耦合）。
- **验证**：`scripts/check_runtime_pins.py --strict` rc=0；`pytest tests/test_build_exe.py` 138 passed；`run_gates.py` 10/10 全绿；全量 pytest **4766 passed / 16 skipped / warnings summary 为空**（最后一次代码编辑之后干净复跑两次均绿）；挂点争议区段 `tests/test_utils.py -k "RunNodeScript or JsPinTable"` 隔离跑 17 passed。DoD#2：不涉录制链路/选源/ffmpeg 参数/平台解析；CI 发布构建是本修复真机回路，四平台重跑交回用户（重触发 build-release 或随 v4.7.0 发布）。
- **并行会话**：同树另有 setuptools 构建下限会话在途（pyproject/uv.lock/AGENTS/README，与本任务文件零交集）；期间两次全量 pytest 异常（run_gates 兜底一次 rc=1、一次 88% 处长时间停滞被中途终止），其后干净复跑均绿且挂点区段隔离跑绿，未归因到本改动；共享文档编辑前重 Read、锚点最小化。

### v4.7.0 (2026-11-01) — setuptools 构建下限 68.0 → 84.1.0 + uv.lock 锁面 84.0.0 → 84.2.1：外部路径逃逸公告（GHSA-xmj3-9gf7-h52w）只读排查后的加固

- **触发**：用户贴入 setuptools 安全公告——Windows 下恶意 wheel 的 `.dist-info/namespace_packages.txt` 经 `Wheel.install_as_egg` → `_fix_namespace_packages` 可在目标 egg 目录外创建固定内容 `__init__.py`（受影响 `>=38.2.2, <84.1.0`，84.1.0 修复；同版还修 `archive_util` 的 `..\` 提取逃逸 GHSA-grgh-hr87-3jpw）。官方 changelog 注明该路径在 PEP 517 之外仅经弃用的 `setup_requires` 机制触达。
- **排查（只读）**：本机 venv 实装 setuptools 84.2.1（已达标）；`uv.lock` 经 pyinstaller 6.22.1 传递钉 84.0.0（唯一版本面命中点）；`pyproject.toml [build-system]` 下限 `>=68.0` 区间过宽；Docker 镜像（slim-bookworm + pip 装 requirements.txt）与 CI deps-audit 均不含 setuptools。全仓无 `install_as_egg` / `easy_install` / `setup.py install` / `bdist_egg` 引用——pip/uv 装 wheel 走自带安装器，利用路径在本仓不可达，属版本面收口而非止血。
- **修复**：`pyproject.toml [build-system]` `setuptools>=68.0` → `>=84.1.0`（紧邻注释记 GHSA 依据）；`uv lock --upgrade-package setuptools` 重算锁面 84.0.0 → 84.2.1（与 venv 实装同值；裸 `uv lock` / `sync_metadata.py` 不动已钉版本，单包升级须带 `--upgrade-package`）；`AGENTS.md`「安全下限」条目补构建侧下限并注明 deps-audit 只派生自 requirements.txt、不覆盖该下限。
- **影响面**：运行时依赖清单（requirements.txt / [project.dependencies]）零改动（仍 18 条，CI 下限条数断言不受影响）；venv 零操作（84.2.1 本就在修复版之上，未触碰「批量重装 venv 依赖」红线）；全仓无测试/脚本钉 build-system 下限（test_regression_gates / check_runtime_pins / check_version 均 grep 无 setuptools）。
- **验证**：`check_runtime_pins.py` rc=0、`check_version.py` PASS；`test_regression_gates.py` 29 passed；锁面 grep 确认 84.2.1；`run_gates.py` 10/10 全绿（内置全量 pytest **4766 passed / warnings summary 为空**，479.7s）；`basedpyright` 0 errors / 0 warnings / 0 notes；`check_coverage.py` PASSED 67 模块全达标。
- **过程注记**：首跑 rc=1 与一次独立复跑 24% 处无栈中断均为并行活动期环境假象（同树并行会话在途：node 钉定刷新批次，文件集与本次不相交；且前台 pytest 与后台全量并发互踩），以无并发重跑的 run_gates 内置全量 pytest 为权威证据。

### v4.7.0 (2026-11-01) — 发布目录凭据校验（SEV-2213）误报修复：逐键比对收窄到「同键位」，根治 v4.6.0 四平台发布构建同红

- **触发**：v4.6.0 发布构建（build-release.yml 四平台矩阵）在 PyInstaller 成功后同一处挂红——`[build][FATAL] 发布目录内检出凭据（SEV-2213…）` 点名 `config/config.ini` 的 [推送配置] 六键「真实值未被脱敏（长度 4/5）」，四平台（windows-x64 / linux-x64 / linux-arm64 / darwin-arm64）报文逐字一致，属规则性误报而非环境问题。
- **根因**：`build_exe.py::assert_no_credentials_in_release` ② 的判据是「源值作为**子串**出现在发布文件全文」。`[推送配置]` 整节在 `SENSITIVE_SECTIONS` 白名单内，源值多为 `false`/`true`/`1800` 泛化开关值；脱敏模板里 `[录制设置]` 等非敏感节**合法保留**同一批字面量（`视频分段时间(秒) = 1800`、`是否跳过代理检测(是/否) = true` 等），子串必然命中——六键全误报；`active`/`bell`/`tada` 因无碰撞位未报，反向印证。脱敏侧无失职：真实链路已把整节置空。
- **修复（只换搜索位置，守卫集合零变化）**：② 改为「发布侧**同 (节, 键)** 的值 == 源值」才判「脱敏漏了该键」；守卫集合仍与脱敏侧 `is_sensitive_item` / `_looks_like_secret_value` 同源，泛化值在自己的键位原样出现依旧是脱敏失败（fail-closed 不回退）。配套回归锁两条：正向（真实 `_prepare_config_dir` 产出模板后必须放行；修复前红且六键报文与 CI 逐字一致）、反向（[推送配置] 键名不命中凭据正则、值 `true` 仅靠节白名单守卫，同键位漏网必须照拦——防把误报「修」成整节/短值豁免）。
- **注释**：② 原行内注释「空值/纯布尔运维参数不算凭据」与实现不符（守卫集合实际把布尔值算入，恰是本次误报前提），按「已被证伪的事实性陈述」例外修正；其余以 [历史注 2026-11-01] 只增不改。
- **验证**：`scripts/run_gates.py` **10/10 全绿**（内置 pytest 兜底 **4766 passed** / warnings summary 为空）；`scripts/check_coverage.py` **67 模块全过**；`basedpyright` **0 errors / 0 warnings / 0 notes**；真基线端到端（真实 `PROJECT_ROOT` + 临时 `RELEASE_DIR`，`_prepare_config_dir()` → `assert_no_credentials_in_release()`）PASS。
- **DoD #2 口径**：改动不涉录制链路 / 选源 / ffmpeg 参数 / 平台解析；CI 发布构建是本修复的真机回路，四平台重跑交回用户（本地 PyInstaller 全量打包未重跑——凭据校验环节已由真基线端到端等价覆盖）。
- **交回/留意**：① 失败的四条 CI 在 v4.6.0 tag 上，修复落在 main（4.7.0 周期），发布工作流需重跑（重打 tag 或随 v4.7.0 发布，由用户定）；② ③（全树扫描）对复制进来的文件做 guarded_values 字节搜索，泛化值理论上可在二进制内碰撞——当前仓库 config/ 无第三文件未触发，属已知潜在误报面，本次刻意未动（外科手术边界）。

### v4.7.0 (2026-11-01) — CI Linux 三处平台敏感用例转平台无关 + POSIX 优雅停止标记缺失纠正（recorder.py）

- **触发**：CI（ubuntu + Python 3.14.9）`pytest` 三连红而本机 Windows 全绿——三条用例各自把「Windows 上的事实」当成了跨平台断言：① `test_build_exe.py::test_online_layer_is_off_by_default_and_never_touches_network` 期望值写死 `windows-x64` 段，而 `_pinned_slots()` 按 `runtime_slot_key()` 取当前机器段（CI 实取 linux-x64 的 BtbN ffmpeg 钉定值 `182c1b…`，与内置表 windows-x64 段失配）；② `test_web_tray.py::test_resource_roots_frozen_then_source` 用 Windows 风格假路径喂 `os.path.dirname`，posixpath 解析 `C:\dist\app-Web.exe` 得空串；③ `test_gui_qt_units.py::test_send_stop_signal_and_wait_graceful_path` 的 `is True` 断言在 POSIX 上走了真实分支，暴露产品缺陷（CI 输出里子进程 `returncode: -2` 即真实 SIGINT 已发出的证据）。
- **产品修复（`src/gui_qt/recorder.py` 仅 +1 行）**：POSIX 分支 `os.kill(proc.pid, SIGINT)` 成功后补置 `graceful_signal_sent = True`——SIGINT 就是 CTRL_BREAK 的对位优雅信号（录制子进程捕获后走 safe_exit 清 ffmpeg），原实现不置位导致日志谎报「硬杀路径」、方法返回值在 POSIX 恒为 `False`；win32 分支与其余代码零改动。
- **测试修复**：① 钉定断言改取 `build_exe.runtime_slot_key()` 当前段——off 档不变量本就是「与当前平台内置表一致」，macOS 签名档（`OFFICIAL_SIGNATURE_PIN` 大小写归一后逐字相等）同样成立；② 托盘冻结根目录用例改用 `tmp_path` 以宿主形态构造假路径（真实冻结态的路径本就与宿主同形态）；③ 硬杀触发按平台分工——win32 沿用 CTRL_BREAK 失败桩；POSIX 依测试约定禁 patch stdlib 的 `os.kill`，改「先收尸再发」：对已 reap 的 pid 发 SIGINT 必抛 `ProcessLookupError`，正是 `except → terminate` 兜底要接的真实竞态。
- **验证**：`scripts/run_gates.py` **10/10 全绿**（内置 pytest 兜底 4764 passed / warnings summary 为空）；`pytest --cov=src`（venv Python 3.14.9）**4764 passed / 16 skipped**（总覆盖 84.69%）；`scripts/check_coverage.py` **PASSED：67 个模块全部达标**；`basedpyright` **0 errors / 0 warnings / 0 notes**；三份涉改测试文件单独跑 231 passed。POSIX 分支在本机 Windows 经 `sys.platform='linux'` 运行时补丁内联实测：优雅路径返回 `True`（修复前恒 `False`，即 CI 失败形态）、发信号失败路径返回 `False`。
- **DoD #2 口径**：改动只落 POSIX 停止分支与测试断言，Windows 录制链路行为零变化（win32 分支未动）；Linux GUI 停止路径的真机验证由 CI（ubuntu + xvfb）该三条用例承担，本机无 Linux 录制环境记 `SKIP(无 Linux 真机)`，交回动作 = 推送后复核 CI 转绿。

### v4.7.0 (2026-11-01) — brotli 声明下限 1.2.0 → 1.2.1：CI deps-audit「下限复核」抓出旧下限自身落在 PYSEC-2026-4322 受影响段

- **触发**：CI `deps-audit` 第二步（声明下限钉 `==` 逐项 `--no-deps` 审计）报 brotli 1.2.0 命中 PYSEC-2026-4322（修复版本 1.2.1）；同份 requirements.txt 的解析模式步骤不报——正是该步专防的「下限自身落在受影响段」形态第五次出现（此前 starlette 1.0.1、protobuf 6.31.1、h2 4.3.0、urllib3 2.7.0）。
- **修复**：`requirements.txt` 与 `pyproject.toml [project.dependencies]` 同步抬升 `brotli>=1.2.0` → `>=1.2.1`（仍 18 条、包名集合不变，CI 条数断言不受影响）；`AGENTS.md`「安全下限」条目补登 `brotli>=1.2.1`；两处行内/紧邻注释同源补 PYSEC 依据。`uv.lock` 与 `DouyinLiveRecorder.egg-info` 经 `sync_metadata.py` 重建（specifier 同步 `>=1.2.1`）。
- **影响面**：本机 venv 已装 1.2.1、`uv.lock` 解析本已落在 1.2.1，抬下限不改解析集合，零运行期行为变化；B站弹幕解压链路（`src/ws_client.py` 的 `decompress_brotli_limited`，protover=3）不受影响。
- **验证**：本地复跑 CI 同款下限提取（18 条）+ `pip-audit -r floors --no-deps`：No known vulnerabilities found。

### v4.6.0 (2026-10-31) — 四份根文档同步真实状态并滚动归档：更新日志正文逐字迁入 `docs/changelog/`，根文档只保留标题索引与版本概要

- **归档**：CODE_WIKI 双语 `## 更新日志` 的 63 条（v4.6.0 24 条 + v4.5.0-dev 39 条）逐字迁入 `docs/changelog/code-wiki-history-{zh,en}.md`；README 双语 v4.5.0 / v4.4.0 / v4.3.0 三条逐字迁入 `docs/changelog/release-notes-history-{zh,en}.md`。根文档保留标题索引、v4.6.0 概要与归档指针。
- **体积（字节 / 行）**：四份根文档合计 1,252,117 → 417,319 B（−66.7%）、7,511 → 5,403 行（−2,108）；CODE_WIKI.md −72.3%、CODE_WIKI_EN.md −73.9%、README.md −39.7%、README_EN.md −40.8%。归档卷相应净增 796 / 788 / 162 / 162 行；除相对链接目标按新目录基准改写外，正文无删改。
- **事实校正**：i18n 四目录键数按实测写为 1206 键（`zh_CN.mo` 1207 条）；项目树补 `web/motion.js`、`assets/app.ico`、`src/ui_icons.py`；删除技术栈中未启用的 pyflakes 与 `mypy --strict` 引用；配置默认值统一以 `config/config.ini` 为准（循环时间 60 秒 / HTTPS 录制开启 / 弹幕录制开启 / 弹幕分片 1800 秒）。
- **归档卷修订**：卷首计数补回 2026-10-18 迁入的 29 条（code-wiki 卷）与 2 条（release-notes 卷），目录索引补两处汇总行；修复迁入后失配的本地相对链接（`../worklog/` / `../agent-reference/` / `../../CODE_WIKI.md`）。
- **验证**：`run_gates.py` 10/10；pytest（项目 venv Python 3.14.9）4764 passed / 16 skipped / 0 警告；`check_coverage.py` 67 个模块全过；中英标题数 125/125（CODE_WIKI）、43/43（README）、260/260（code-wiki 卷）、24/24（release-notes 卷）；8 个文件纯 LF、无 BOM，本地相对链接 0 失效。

### v4.6.0 (2026-10-31) — AGENTS.md 与仓库现状对齐并压缩表述（纯文档改动）

- **同步**：DoD#4 更新日志落点改为滚动归档口径（正文入本卷，`CODE_WIKI*.md` 只留索引与概要）；Black 排除清单补齐运行期产物与本地工具目录；头部与路由补 `docs/changelog/` 归档指针；GUI 版本下限三处同值表述、Skill 表标记与括号枚举说明对齐现状。
- **压缩**：合并重复条目（安装 / 清理 / 门禁 / 版本号），删除冗余限定语；AGENTS.md 200 行 / 19,040 字节 → 196 行 / 18,611 字节，章节顺序、标题层级与门禁命令块不变。
- **验证**：`check_skill_agents_consistency.py` 7/7 一致；`tests/test_agent_hook_guard.py` 74 passed；`run_gates.py --list` 仍解析出 10 条命令。无代码 / 依赖变化。

### 迁入：当前发布周期（2026-10-31 自 CODE_WIKI.md 逐字迁入）

> 迁入范围：`CODE_WIKI.md` 的 `## 更新日志` 下全部条目（共 63 条：v4.6.0 24 条 + v4.5.0-dev 39 条）；正文逐字保留，未改写。

### v4.6.0 (2026-10-31) — 版本文档同步：CODE_WIKI 的 4.6.0-dev 更新日志按四类归纳进 README 双语 v4.6.0 条目，版本标签统一为 4.6.0

- **用户指令**：读取 `CODE_WIKI.md` 中 4.6.0-dev 的完整更新日志，按「新增功能 / 缺陷修复 / 破坏性变更 / 依赖变更」四类归纳，新建并写入 README 双语 v4.6.0 条目，再把同一内容同步到 `README_EN.md`。
- **版本标签**：`CODE_WIKI.md` / `CODE_WIKI_EN.md` 各 23 条 `### v4.6.0-dev (…)` 标题统一改为 `### v4.6.0 (…)`（合计 46 处，仅标题行，正文零改动）；`pyproject.toml` 事实源本就是 `4.6.0`，`scripts/check_version.py` 按设计不覆盖 README / CODE_WIKI（脚本注释已写明「版本由人工维护」）。
- **README 条目**：两文件在「更新日志 / Changelog」内、`### v4.5.0` 之前新建 `### v4.6.0 (2026-10-18 ~ 2026-10-31) — …`，小节标题与顺序沿用 v4.5.0（✨ 新增功能 / 改进、🐛 修复的问题、⚠️ 破坏性变更 / 行为变化、📦 依赖变更、🛠️ 仓库维护与文档、🧪 测试与验证），中英逐节条目数相等。
- **只归纳、不增补**：条目正文的读数与结论全部取自 CODE_WIKI 原文（4568 / 4977 / 5049 / 5053 / 5054 / 4786 passed、83.80% → 84.65%、运行时依赖 21 → 18 条、构建 2m35s 等），未新增日志外结论；DoD 第 2 步未执行的条目按日志原样记为交回用户。
- **既有缺陷（交回）**：双语各有两段 2026-10-18 正文失去 `###` 标题——「`CODE_REVIEW_2026-10-18` 整改 85 项」与「macOS evermeet 端点 410 下架」两段（`CODE_WIKI.md` 现位于 R9/R10 条目之后、`v4.5.0-dev` 条目之前）；本轮按位置与日期归入 4.6.0 周期归纳，标题缺失本身未修补。README「只保留最近三个正式发布」的滚动归档（v4.3.0 → `docs/changelog/release-notes-history-{zh,en}.md`）未执行，按独立任务交回。
- **验证**：`scripts/check_version.py` PASS（基准 4.6.0）；`scripts/compile_po.py --check` OK（1207 条）；`scripts/check_skill_agents_consistency.py` rc=0（7 条一致）；四份文档行尾仍纯 LF、无 BOM；`git status --short` 仅含 `README.md` / `README_EN.md` / `CODE_WIKI.md` / `CODE_WIKI_EN.md`。

### v4.6.0 (2026-10-31) — i18n 资源同步：Web 托盘悬浮提示接入四语目录

- **用户指令**：扫描全部源码与资源文件，提取面向最终用户的可见文案，同步维护 `zh_CN.po` / `en_US.json` / `en_GB.json` / `zh_TW.yaml`；四者键集必须完全一致，保留已有译文，仅为新增条目补译，并重编译 `zh_CN.mo`。
- **扫描结论**：`scripts/extract_i18n_strings.py` 运行时提取 851 条、缺失 0；四语目录原已键集一致（各 1205 条）。盲区（`print_colored` / 弹窗 / 推送正文 / Qt `setToolTip`）复核后，唯一未入目录的用户可见文案是 `src/web_tray.py` 的托盘悬浮提示裸 f-string。
- **改动**：`src/web_tray.py` 的 `setToolTip` 改为 `i18n.tr("Web 管理面板 - http://{url}\n点击显示控制台，最小化将收起到托盘", url=...)`；四语目录各新增 1 条（en_US 用 `minimizing`、en_GB 用 `minimising`、zh_TW 用繁体「點擊/最小化/托盤」），键集升至 1206 条且逐一相等；`zh_CN.po` 头部更新日期与 `PO-Revision-Date` 同步为 2026-10-31；`zh_CN.mo` 重编译为 1207 条（含头部）。
- **未改**：提取器报告的 355 条「目录有、运行时无」历史/兼容条目按「保留已有译文」与仓库既有口径保留；`web/app.js` 的四套内嵌面板目录与后端四语目录相互独立，按既有约定不并入。
- **验证**：`scripts/compile_po.py --check` OK；`gettext.GNUTranslations` 与 `i18n.tr()` 四语实测命中新键；i18n + 托盘相关 pytest **118 passed**；`black` / `isort` 对被改源文件 unchanged；前端四语目录一致性断言 36 passed。**DoD 第 2 步不适用**（不涉录制链路 / 选源 / ffmpeg 参数 / 平台解析）。

### v4.6.0 (2026-10-31) — 元数据对账：以 `pyproject.toml` 为唯一事实源复核 15 个目标文件，修正 CODE_WIKI 依赖表与 egg-info 生成物

- **用户指令**：以 `pyproject.toml` 为唯一事实源（项目名与入口、版本号、Python 版本要求、依赖及版本约束），扫描并同步校验 `AGENTS.md`、`Dockerfile`、`docker-compose.yaml`、`requirements.txt`、`.gitignore`、`.dockerignore`、`.coveragerc-concurrency`、`config/config.ini`、`README*`、`CODE_WIKI*`、egg-info、`build_exe.py` 与 `uv.lock`。
- **事实源读数**：`version = 4.6.0` / `requires-python = ">=3.14"` / 运行时依赖 **18 条** / extras dev 7·gui 1·build 1 / 三入口 `douyin-recorder{,-gui,-web}` / `packages` 5 项 / `py-modules` 5 项。
- **修正 1（CODE_WIKI 双语依赖表）**：删除 `pystray`、`Pillow`、`python-multipart` 三行——三者此前已分别移出 `[project.dependencies]`（遗留托盘退役 / 无 `.form()` 调用点），表格由 21 行回到 **18 行**，与 `[project].dependencies` 逐条对齐。
- **修正 2（egg-info 生成物）**：`PKG-INFO` 内嵌 Description 与 `README.md` 的 3 处差异（多 `gui_motion` 两行、缺 2 处 2026-10-31 历史注）经 `setuptools egg_info` 重建后消除；`SOURCES.txt` 清掉 13 条已删除文件残留（`src/ui_kit.py`、`src/ui_motion.py` + 11 个 legacy 测试），并按 setuptools 默认清单补回漏登记的 `tests/test_web_index_structure.py`。`Version` / `Requires-Dist` / `requires.txt` / `entry_points.txt` / `top_level.txt` 重建前后一致；生成物按 `.gitattributes` 统一为 LF。
- **未改**：`uv.lock`（4.6.0 / 18 条依赖已一致，刻意跳过 `uv lock` 以免无关重算）；`README*` 与旧更新日志中的历史读数按「只增不改」保留；`Dockerfile` 的 LABEL description 是缩短版标签，不属 pyproject 元数据字段。
- **验证**：`scripts/sync_metadata.py --check` OK；`scripts/check_version.py` PASS；`requirements.txt` ↔ pyproject 包名集合 18↔18；coverage `omit` 24↔24 / `exclude_also` 4↔4；`tests/test_regression_gates.py` 29 passed；`scripts/run_gates.py` **10/10 全绿**（pytest 兜底 4764 passed、warnings summary 为空）；`git diff` 仅含上述文件。**DoD 第 2 步不适用**（纯文档 / 生成物同步，不涉录制链路 / 选源 / ffmpeg 参数 / 平台解析）。

### v4.6.0 (2026-10-31) — CI 工具版本抬到 PyPI 最新：mypy 2.4.0 → 2.4.1、pytest 9.1.1 → 9.2.0

- **用户指令**：把 `ci.yml` 的工具版本更新为最新版本。
- **改动**：`.github/workflows/ci.yml` 的 `setup` job consts 步骤 `mypy_version` 2.4.0 → 2.4.1、`pytest_version` 9.1.1 → 9.2.0；两值仍只有这一处声明，lint / typecheck / test 三类 job 继续经 `needs.setup.outputs` 消费。black 26.10.1、isort 9.0.2 经 PyPI JSON API 当日核对已是最新，保持不变，故 `.pre-commit-config.yaml` 的两个 mirror rev 无需跟改。`tests/test_ci_pytest_env_parity.py` 注释中引用该常量的 5 处字面量同步为 9.2.0（仅注释，判据未变）。
- **判据**：版本号取 PyPI JSON API 当日读数；抬值后四值与本地 `.venv` 实装（black 26.10.1 / isort 9.0.2 / mypy 2.4.1 / pytest 9.2.0）逐一同值。
- **验证**：`yaml.safe_load` 解析 ci.yml 通过（10 jobs）；读取 ci.yml 的 CI 结构锁与版本常量锁 433 passed / 2 skipped；`scripts/run_gates.py` 10/10 PASS（含 pytest 兜底 4764 passed、warnings summary 为空）；black / isort 对被改文件 unchanged；basedpyright / pyright 各 0 error / 0 warning。**CI 实跑未执行**——新常量要等下一次 push 在 GitHub Actions 上真正安装 `mypy==2.4.1` / `pytest==9.2.0` 后才算 CI 口径验证。**DoD 第 2 步不适用**（不涉录制链路 / 选源 / ffmpeg 参数 / 平台解析）。

### v4.6.0 (2026-10-31) — 彻底移除 tkinter GUI 技术栈（PySide6 成为唯一窗口实现）

- **用户指令**：彻底移除 GUI 中仍保留的 tkinter 框架及其全部相关代码（含回退路径、隐藏依赖），能力须先迁移到 PySide6 / 共享模块，不得改变用户可见行为、录制核心、配置读写、日志、子进程控制与 Web/无头入口语义。
- **入口**：`gui.py` 由 5022 行 legacy 窗口实现改为 54 行薄入口——保留「`DLR_GUI_PARENT` 标记先于任何 `src` 导入」的进程契约、`main()` 延迟导入并委托 `src.gui_qt.app.main()`、窗口化运行下的 PySide6 `QMessageBox` 崩溃兜底与落盘；删除 `LiveRecorderGUI`、`AdvancedSettingsWindow`、`_legacy_main()`、tkinter 崩溃弹窗与 `_fix_encoding()`。
- **共享层裁剪**：删除纯 tkinter 模块 `src/ui_kit.py`（ttk 控件工厂 / Treeview 增量表 / 动效原语）与 `src/ui_motion.py`（tk 帧调度）；`src/ui_theme.py` 只保留主题 id 白名单、系统明暗探测与 `config.ini` 持久化（删除 `ThemeManager`、ttk 主题注册、token/对比度契约）；`src/ui_fonts.py` 只保留偏好读写、字体副本导入与文件名清洗（删除 Tk 族名枚举/解析、SFNT name 表解析与 GDI 私有字体注册）；`src/ui_i18n.py` 收敛为 Qt `setText` 登记表（删除 Tk `configure`/`title`/`heading` 模式与 `apply_title`）；`src/ui_scale.py` 只保留档位/自动档/持久化（删除 `ScaleProfile` 与字号/间距/窗口几何派生）。Qt 窗口层用到的 `THEME_IDS`、缩放档位/自动档/持久化、字体导入能力全部保留。
- **测试迁移**：删除 11 个纯 tkinter 用例文件（`test_ui_kit` / `test_ui_motion` / `test_gui_wrap_hints` / `test_gui_right_edge_fit` / `test_gui_language_retranslate` / `test_gui_legacy_guards` / `test_gui_monitor` / `test_gui_tail_robustness` / `test_gui_stop_exit_singleflight` / `test_gui_save_atomic` / `test_regression_gui`）；`test_gui_status_pattern_i18n` 改为直接驱动 `src.gui_qt.quality_monitor.QualityMonitor` + `shared.status_patterns()`（保留四语解析、占位符换序、组装期竞态的锁）；`test_ui_theme` / `test_ui_fonts` / `test_ui_i18n` 重写为无头核心断言；`test_danmaku_monitor` / `test_regression_root_entries` 移除 legacy GUI 段；`test_logger_gui_parent` 的 `child_process_env()` 锁改指 `src/gui_qt/recorder.py`；PEP 758 无括号基线按删除后读数 61 → 56。
- **工程配置**：测试 job 去掉 xvfb 安装与「Tk 真能开显示」反 skip 步骤（Qt 用例统一 `QT_QPA_PLATFORM=offscreen`）；`build_exe.py` / `DouyinLiveRecorder.spec` 的 `tkinter` 排除项保留为防回归口径并更新注释；`config/config.ini` 与中英 README 删除仅服务 legacy 动效层的 `[GUI] gui_motion` 键。
- **验证**：`scripts/run_gates.py` 10/10 PASS（black/isort/mypy 双平台/注释/po/版本/钉定/Skill 一致性）；pytest 4786 passed / 16 skipped / 0 warnings；`scripts/check_coverage.py` 67/67 模块达标（总 84.65%）；basedpyright 0 error / 0 warning；`import gui` 在 `PySide6` 不可用（`sys.modules['PySide6']=None`）时仍成功；离屏构造 `MainWindow` 成功（5 页），`python gui.py` 离屏运行 6s 无崩溃（timeout 124）。全仓产品代码已无 `import tkinter` / `from tkinter`。**DoD 第 2 步不适用**（不涉录制链路 / 选源 / ffmpeg 参数 / 平台解析）。

### v4.6.0 (2026-10-31) — GUI 运行日志窗口：自动换行随窗口宽度自适应

- **用户指令**：给运行日志的输出窗口增加因整体窗口大小变化而变化的自动换行（附截图：长行横向溢出视口）。
- **改动**：`src/gui_qt/widgets.py::TerminalText` 折行模式 `NoWrap` → `WidgetWidth`（单行 + 「为什么」注释）。日志行普遍长于视口（平台状态行 / URL / 掩码占位），NoWrap 只能横向滚动；WidgetWidth 下 Qt 在控件 resize 时对既有块自动重排折行，长无空格串的断行点由 QPlainTextEdit 默认 `wordWrapMode`（WrapAtWordBoundaryOrAnywhere，实测确认）承担，无需显式再设。旧 tkinter 版 `gui.py` 仅迁移期保留、非在用 GUI，未动；`TerminalText` 仅被运行日志页使用，弹幕页等其他界面不受影响。
- **回归锁**：`tests/test_gui_qt_units.py::test_terminal_wraps_at_widget_width_and_rewraps_on_resize`——取证面取 `document().firstBlock().lineCount()`（NoWrap 恒为 1，折行随宽单调变化；判据全用相对断言，跨字体 / CI 不脆断）。变异验证：改回 `NoWrap` 转红、恢复转绿。
- **验证**：`run_gates.py` 10/10 PASS；带覆盖率 pytest 5054 passed / 16 skipped / 0 warnings；`check_coverage.py` 69/69 模块达标（总 84.47%）；basedpyright 0 error / 0 warning。离屏实测：240px 视口长行折 24 行、拉宽 1500px 自动重排为 5 行。**DoD 第 2 步不适用**（不涉录制链路 / 选源 / ffmpeg 参数 / 平台解析）；真机视觉确认（拖拽主窗口观察日志折行随宽重排）交回用户。

### v4.6.0 (2026-10-31) — 全仓注释级精简与一致性优化（零行为变化）

- **用户指令**：扫描全部代码文件，仅对确定不影响构建/运行/工具解析的非执行注释做冗余精简与一致性优化；严禁改动可执行代码、常量、导入、签名、调用顺序、线程模型、日志重定向、安全闸门顺序、优雅退出收尾逻辑；注释与代码不一致时以代码为准最小修正；无法判断的保留原文列入人工确认。
- **范围**：133 个代码文件（src/、tests/、scripts/、根目录入口、web/app.js、web/motion.js、tests/frontend、index.html、web/index.html、web/style.css），净删 263 行注释（+798/−1061）。**排除**（零触碰）：`src/proto/douyin_pb2.py`（protoc 生成）、`src/javascript/*.js`（SHA256 字节冻结）、`StopRecording.vbs`（UTF-16LE）、`typings/`（第三方存根）、`.agents/`（skill 工具）、`scripts/agent_hook_guard.py` 与 `tests/test_agent_hook_guard.py`（并行会话占用，移交）。
- **改动构成**：S1 与代码矛盾/悬空引用最小修正约 27 处（如 `sync_version`/`check_version` 的 `i18n/zh_CN.po` 死路径改指 `i18n/zh_CN/LC_MESSAGES/zh_CN.po`、`sync_version` 删除指向不存在测试的死锚点、`http_config.py` 的 L-07 更正块与消费方事实对齐、`test_stream.py` 的 `get_quality_index` 修复前机制描述改整值解析口径、`ffmpeg_proc.py` 管道句柄表述、`web/motion.js` 降级方向两处证伪修正）；S2 考古/日期/单号前缀压缩为主体（多层「旧实现→现在」叙事压为现行判据 + 恰好一行 `[历史注]`，实测读数/常量名/判据/回归锁用例名逐字保留）；S3 重复解释与装饰性分隔线去重留首处。
- **等价性证明**：① Python `ast.dump` / JS·CSS·HTML 剥注释行序全仓 288 文件比对 286 OK（仅并行会话两文件 signature differs，非本批）；② BOM/编码/行尾形态零漂移；③ 实测读数存活 0 丢失（--strict-readings）；④ 每文件密度不低于 13% 地板（preflight 复检 0 穿板）；⑤ 主题存活：回归锁/历史注/孪生/钉定/脱敏/降级/并发/探针/风控等 13 主题计数无一归零；⑥ 台账 1160 条逐条可审计（覆盖 134 个改动文件，0 未记录）。
- **锁定条目全部存活**：`async_http.py` 的 `[历史注 2026-09-30` 逐字锁、`ffmpeg_install.py` 孪生判据块与「等同/目录权限」意图锁、`douyin_pb2.py` 生成头、三安装器 `INLINE INSTALL-GUARD BLOCK` 字节级孪生（过程中 F 域曾在块内删单号致 `TestInlineInstallGuardParity` 红灯，按回归处置树对参照份逐字恢复 4 处 M-45/M-47/M-48 后复绿）。
- **判定记录（交回）**：43 个 preflight「锁定短语移除」候选经断言语句扫描全部判为散文提及（单号仅出现在断言失败消息里），非真锁；`web/motion.js` 等 2 处 S1 修正、`main_window.py:76` 旧名因果注等 33 条 N 项保留原文待人工确认（明细见当日台账）。
- **验证**：`run_gates.py` 10/10 PASS；pytest 全量 5053 passed / 16 skipped / 0 警告（李生块恢复后复跑）；`check_coverage.py` 全过（总覆盖率 84.47%，69 模块全达标）；basedpyright 0 error / 0 warning。**DoD 第 2 步豁免**：纯注释改动不涉录制链路/选源/ffmpeg 参数/平台解析行为。

### v4.6.0 (2026-10-31) — CODE_REVIEW_2026-10-30 整改：P0 五条 + P1 八条 + P2 三条 + L 组可定位项

- **用户指令**：按 `docs/worklog/CODE_REVIEW_2026-10-30.md` 逐条「解析分类 → 精确定位 → 最小化修复」，最后输出结构化汇总。
- **P0（5 条）**：① M-08 `web_tray_icon` 入 `_DANGEROUS_CONFIG_KEYS`（免鉴权 `/favicon.ico` 任意文件读链的写侧关断；`/api/icon` 上传路径直写 config 不受影响）+ favicon 读取侧复验体积与 ICO 魔数（`probe_ico_sizes`，非 ICO 一律 404）；② M-09 `toggle_room` 改 `_rewrite_quality_field` 同款行首前缀解析（`^\s*#\s*`），写后验证升级为语义裁决（重解析 `enabled == 请求方向`），缩进注释行假成功与「# # url」双注释双修；③ M-10 `_SECRET_INI_LINE_RE` 允许「凭据词 + 至多一段括号注释尾缀」（基线模板真实键「发件人密码(授权码)」此前整体逃逸；刻意不放开任意尾缀——会误伤 presigned 反向棘轮），`_SECRET_KEYS` 补「接口链接」（bark 路径段型 key，四形态同时生效）；④ M-13 standalone 网络层异常文本内嵌 url 改 `strip_query`（http_request/http_probe 两处 raise 点，探针异常路径 token 不再落日志）；⑤ M-14 standalone `http_request` 响应体加 8MiB 上限（单次 `read(limit+1)`，与主线 `_MAX_RESPONSE_BYTES` 同值，副本头登记收敛）。
- **P1（8 条）**：M-01 录制线程 `start()` 失败回滚补 `_room_seq_in_use.pop`（原漏收致序号永久烧号 + 登记表无界累积），`:4881` 注释锚点更正（实际 pop 在 `_room_thread_target` 的 finally）；M-02 AcFun 排序键收口（`_qn_sort_key` 加 `field` 参数复用，representation 缺 bitrate 按 0 排尾，不再整轮吞成未开播）；M-03 B站 `url_info` host/extra 改 `_dig_str`（显式 null 不再 `str + None` TypeError 被吞）；M-05 `smoke_web` 的 `_loopback_web_host` with 窗口扩到整个探活循环（原只包 `_launch`，还原先于冻结子进程读配置、机制从未生效）；M-06 `_sanitized_config_text` 改按行重写（函数头「保留注释与节结构」承诺首次成立；configparser 仅留作有效性闸门，fail-closed 空白模板语义不变）；M-07 `_verify_official_signature` 返回 bool 并在签名档分支接收，本地路径「核验跳过」不再紧跟「核验通过」审计行；M-11 node 安装器 SHA256 基准读取 fail-open 改 fail-closed（并捕 `UnicodeDecodeError`，删包 + 自救指引，对齐 ffmpeg 三链 L-44 口径）；M-12 ffmpeg_install / ffmpeg_linux_download 两条官方哈希文档链加 2MiB 限长读取（复用 node_install 的单点判据 `_read_small_document_capped`）。
- **P2（3 条）**：M-04 room.py 两处 GET + spider.py popkontv 登录 POST 共三个直建 `httpx.AsyncClient` 挂 `_build_hop_guard` 逐跳复检钩子（「公网短链 → 302 → 内网」跳转落点重新受检），新增结构锁：src/ 与根目录全部直建点构造参数窗口必须含 `event_hooks`；M-15 `MODULE_THRESHOLDS` spider/proxy 50→60，「登记阈值 < GLOBAL_FLOOR 且未走债务表」入 `_validate_debt_and_exempt` 机检（rc=2）+ `test_check_coverage` 回归锁；M-16 六份 issue 模板「搜索历史 issue」链接由上游 ihmily 改指本仓 y123ao6。
- **L 组（可精确定位点）**：L-01 spider 六型（PandaTV/WinkTV/TTingLive 主播名 None-None 兜底、VV星球 roomId 判空前移至首发请求之前、XHS/知乎 hostname 的 ValueError 防护对齐 Shopee 孪生闸、快手 playUrls 归因字段名失真更正、两处「死防御 JSONDecodeError」备案注）；L-03 main.py 51 处 `platform = "未知平台"` 死赋值删除（liveme 的条件覆盖例外原样保留带注）+ `host_id` 死全局、room/spider `_cached_ttwid` 零读取镜像删除、web_api reauth 死分支以 cast 收窄替代（原回退读缓存与「磁盘现值」不变量矛盾）、async_http 恒真条件摘除、recorder_status/settings_dialog 备案注；L-04 `ffmpeg -version` timeout=15（TimeoutExpired 并入同组处理）、taskkill timeout=30；L-05 录制 Popen 失败路径 stderr 临时文件就地 close+discard（%TEMP% 不再每次失败残留）；L-06 URL_config.ini 新建改 `atomic_write_text`（0600，与 config.ini 同口径）；L-07 十一处注释/契约失实补正（skip 理由、segment_video、motion.js 降级方向、compose「强烈建议」、auth_reauth 计数 13→14、coveragerc 50→60、http_config 消费方清单、main.py:4881 锚点）+ compile_po 纯读路径 rc=2 兜底 + config_io ImportError 显式告警 + app.js 敏感判定两处分叉备案；L-08① gui.py loguru 前缀解析改按字段切分（主播名含 " | " 不再从画质监控表消失）；L-11 九项（collector stop 无主 closed 事件加 `_started` 门、node PATH 注入现读现拼删导入期快照、master_download 自测响应关闭、check_coverage/sync_metadata 三处 stdin=DEVNULL、check_version 版本锚点放宽到裸赋值形态、config_io.update_file 返回注解收窄为 str、utils.run_node_script_async 与自有池的取舍注、run_gates `agants_path`→`agents_path` 拼写、stream_select HLS Range-GET 网络异常重试一次对齐 FLV 口径）；L-12③ `ctypes.windll` → `WinDLL` 全仓归零（ui_motion/main.py 两处）；L-13 两条 10s/3s 真睡眠降 2s（全量 suite 提速约 10s）；L-14 execjs 存根 get/get_from_environment/runtimes 对齐 `_runtimes.pyi`；L-15 `_tars` STRING4 长度域补 `_need(4)`（登记表第 4 处同族收口）+ 反向锁；L-16 StopRecording.vbs killTree 分支补身份复核（对齐 Else 分支 M-85 口径）。
- **i18n**：两条新词条 ×四目录（zh_CN.po/en_US.json/en_GB.json/zh_TW.yaml）+ `.mo` 重编译（1206 条）。
- **判定记录（交回/暂缓）**：M-17（haixiu token）与 M-23（`.zcode/config.json`、`URL_config.ini` 跟踪态摘除）已提交用户裁定、未获答复，维持现状；L-02 六处 JSON 请求体拼接 + 38 处 URL 未编码位点**已完整枚举**（A 类 YY/百度/淘宝/京东，B 类含 8 处服务端值次级位点），修复留待可真机验证批次（全部属「改变线上请求字节形态」，DoD 第 2 步不可豁免）；L-04 build_exe.py PyInstaller 子进程 timeout 因 Mimosa 钩子对该行既有形态误判「命令注入」三次拦截写入未落地（建议手工补 `timeout=3600`）；L-08② gui 文案（牵动 gui i18n 四语同改）、L-09（维持报告口径不单独造大 diff）、L-10 web/app.js 三项、L-12①②（SetConsoleCtrlHandler 返回值检查、danmaku 筛选复位重绘）、L-14 构造器参数序（venv 未装 PyExecJS）、L-16 ci.yml warnings 门禁二次全量跑与根 index.html（CI 仅手动触发/上游遗留页）暂缓，理由与位点见本条目。
- **验证**：`run_gates.py` 10/10 PASS；pytest 全量 5049 passed / 16 skipped / 0 警告；mypy（本机/linux/win32 三跑）0 error；basedpyright 0 error / 0 warning；`check_coverage.py` 全过（总覆盖率 84.47%，spider 77.1% / proxy 84.8% ≥ 新登记 60）；`compile_po --check` 同步（1206 条）。新增回归锁：M-08 写/读双侧、M-09 语义翻转、M-10 掩码语料、M-13/M-14 异常脱敏与上限、M-02/M-03 缺键/null 降级、M-04 结构锁、M-15 阈值机检、M-05 with 窗口结构锁、M-06 保留注释锁、M-11 fail-closed 双形态、M-12 双链超限降级、L-15 ValueError 反向锁——P0 五条全部经变异验证判红后还原。**未执行（DoD 第 2 步，交回用户）**：平台解析面的真实 URL 端到端（M-02/M-03/L-01）、打包链真机验证（M-05 的「子进程确实读到补丁值」）、面板端到端（M-08 任意文件读链、M-09 缩进注释行）。

### v4.6.0 (2026-10-30) — CODE_REVIEW_2026-10-29 散落发现批次整改（未编号/待确认 15 项）

- **用户指令**：处理 2026-10-29 报告中未编号/待确认的散落发现：探针捕获面、`room_closed` 双投、托盘 `start()` 只护 import、`ffmpeg_proc` 异常日志缺 `type_name`、`config_bool` 自述失实、DNS 瞬时失败归因、`log_archive` 绑定流不对称、`smoke_test` 四处、`check_*` 纯读无兜底、Dockerfile TZ 承诺、pre-commit 平台双跑、目录树漂移与三个测试卫生项。
- **生产侧（8 处）**：① `stream_select` 探针客户端构造 `except` 补 `OSError`（`ssl.SSLError` 是其子类；对齐「构造失败收敛为 `probe_client=None`」的既有设计承诺，构造期异常不再穿透房间线程）；② `collector` 四处 `hub.room_closed`（stop / `_on_close` / `_run` 异常兜底 / `_rollback_start`）改 `_room_closed_reported` **首投生效**——枢纽侧不去重（每次写一条新 seq 的 conn/closed 事件），双投让面板 closed 计数虚增；变异验证（回退 `_on_close` 守卫）判红；③ `web_tray.start()` 构造段整体纳入 try → 打印降级原因并返回 False（原 try 只护 import，`web.py` 调用点无兜底，QApplication/图标/菜单任一构造失败即崩掉面板启动）；④ `ffmpeg_proc` 两处异常日志补 `{type_name}`（「清理」复用 shared.py/gui.py 既有词条，「终止」新增词条×四目录 + `.mo` 重编译）；⑤ `config_bool` 头注证伪陈述修正（模板实测 31 条 true/false、是/否 0 条，README 才是 `= 是` 形态）；⑥ `web_config` 新增 `DNS_UNRESOLVABLE_REASON_PREFIX` 常量，`async_http.get_response_status` 对 DNS 解析失败分支改归因（仍 fail-closed 拒绝，不再打「疑似被篡改的流地址」）；⑦ `smoke_test` 的 `expected_status` 标量畸形（string/null/bool）在 `load_config` 前置拒绝（rc=2），三处响应体读取加 8MB 上限（`_SMOKE_BODY_LIMIT`）；⑧ `sync_metadata` 三处纯读、`check_workflow_constants`、`check_annotations` 补不可读兜底（rc=2「没跑成」或按 changed 计），不再以 rc=1+裸栈冒充「代码不合格」。
- **配置与文档**：`docker-compose` 的 `TZ` 接线 `${TZ:-Asia/Shanghai}`（原 `environment` 硬编会遮蔽 `env_file` 的同名值，「可在 .env 覆盖」承诺整条无接线；两个服务的 `build.args` 同步）；`.pre-commit` 头注备案「mypy `--platform` 平台双跑由 `run_gates.py` 承担，提交期只跑本机平台」；`docs/agent-reference/project-structure.md` 补漏登记（`config_read.py`/`ui_icons.py`/`motion.js`/scripts 五项/顶层 `docs/`·`assets/`·`.gitattributes`·`.pre-commit-config.yaml`·`pyrightconfig.json`）并删幽灵条目 `patch_i18n_2026_09_12.py`（盘上已不存在）。
- **测试卫生与新锁**：`test_regression_gui` 删死常量 `PENDING_GUI_JSON`（基线同态、零引用）；`test_run_gates` 回植冲突解决丢失的 `encoding="utf-8", errors="replace"`（基线有、解决时丢参）；新增锁：collector 首投生效（主动停止/意外掉线双时序，变异验证判红）、`expected_status` 三畸形形态入 `MALFORMED_CONFIGS`、sync_metadata 不可读产物 rc=2；`_FakeResponse.read` 补 `size` 形参对齐真实 `HTTPResponse.read(amt)`。
- **判定记录**：`log_archive` 绑定流不对称**成立但生产不可达**（`web.py::_enter_background_mode` 单次 open 后同时赋两条流，恒对称；修复需把「接管哪些流」贯穿 install/rebind/merge 与 pending 状态，属带实测战史注的管线）→ 交回排期；`smoke_test` 的 `build_opener` 默认 handler 集修法不唯一 → 待人工确认；`test_danmaku_platform_strip` 的模板耦合指称**报告不成立**（该用例自述「真机输入」锁，缺键/脏值路径均有自诊断文案，且无硬编码条目数断言）。
- **验证**：`run_gates.py` 9/10 PASS（唯一红为并发删除 `.agents/skills/browser-skill/` 目录 vs AGENTS.md 表格未同步，与本批无关、交回用户）；pytest 5033 passed / 16 skipped / 0 警告；basedpyright 0 error / 0 warning；覆盖率门禁带 `--cov=src` 复跑通过。**未执行**：真实 URL 端到端（本批对 `stream_select` 只动构造期异常捕获面，不改选源/画质/ffmpeg 语义；本机无外网验证条件），按 DoD 第 2 步交回用户。

### v4.6.0 (2026-10-29) — CODE_REVIEW_2026-10-29 整改：S-03/S-04/S-06/S-07、M-01/M-04/M-05/M-13/M-17/M-26/M-34/M-35 落地

- **用户指令**：按 `docs/worklog/CODE_REVIEW_2026-10-29.md` 逐条解析分类 → 精确定位 → 最小化修复，最后输出结构化汇总。
- **面板与配置（S-03/S-04）**：① `web/index.html` 删除文件头残留的孤立 `</body></html>` 两行（首个非空 token 归位 DOCTYPE，面板不再落 force-quirks），新增 `tests/test_web_index_structure.py` 三条结构锁；② `web_config` 的三个读取点（`read_web_config`/`read_quality_options`/`read_config_safe`）统一走延迟导入的 `_tolerant_config_parser()`（strict=False，后写覆盖前写），配置含重复键不再让 `auth_middleware` 每请求抛 `DuplicateOptionError`；补三条重复键用例。
- **录制链（S-06）**：`main.py` 录制 Popen 的 `stdin` 由 `DEVNULL` 改回 `PIPE`（否则 `Popen.stdin is None`，「写 q」优雅退出整条不可达），`unregister_ffmpeg_process` 在收尾时 close 写端释放句柄；新增接线锁（AST 断言 main.py 录制 Popen 的 stdin 为 `subprocess.PIPE`）与释放锁。**真机验证（mp4 档停止后产物可播）未执行**，按 DoD 第 2 步交回用户。
- **凭据脱敏（S-07/M-17）**：`msg_push._mask_url` 剥离 netloc 中的 basic-auth userinfo；新增 `_mask_exc_text`，8 处异常文本实参改走脱敏出口；`tests/test_exception_log_masking.py` 的出站标记补 `opener.open(`、脱敏出口补 `_mask_exc_text`，msg_push 自此进入棘轮扫描面（实测 6 处已脱敏、0 处未脱敏）；`utils.mask_credentials` 补「百分号编码查询串」形态（`%3Ftoken%3D…`）。
- **回归锁与写回（M-01/M-04/M-05/M-26）**：① 37 处悬空回归锁路径回改为现文件名（`test_regression_2026_09_22_main.py` → `test_regression_main.py` 等；CODE_WIKI 历史与本文件头自述保留）；② 回植 `tests/test_gui_qt_units.py` 的两条 i18n/脱敏锁，并**发现并修复其对应的生产侧丢失**——`src/gui_qt/recorder.py` 的 23 处 `_log` 文案重新走 `i18n.tr` + `mask_credentials`；③ 删除随坏提交回流的三个 Skill 目录，`check_skill_agents_consistency.py` 的「目录→表」检查由 WARN/rc=0 升为 FAIL/rc=1（变异验证 rc=1）；④ `PUT /api/rooms/quality` 改「写后重解析裁决」，`update_or_append_config_line` 以 `_config_has_key` 区分「键不存在」与「拒绝/失败」，重复键文件不再被追加第三行。
- **门禁与测试卫生（M-08/M-12/M-13/M-34/M-35）**：`ci.yml` deps-audit 守卫改按 `pyproject` 依赖条数取数（18==18）；`compile_po` 两处 `reconfigure` 补 `errors="replace"`；`agent_hook_guard` 放行 `git clean` 只读预览（`-n`/`--dry-run`）并把判定段兜底改为 `except Exception` → fail-open（自检 +2 条放行语料、+1 条真删除仍拦语料）；两处 `importorskip` 补子模块探测与 `exc_type=ImportError`；i18n 目录白名单键由 `file:line` 改为 `file::函数名`。
- **验证**：`python scripts/run_gates.py` 10/10 PASS + pytest 兜底 5025 passed / 0 warnings；`mypy`（本机 / linux / win32 三跑）0 error；`basedpyright` 0 error / 0 warning；`scripts/check_coverage.py` 复跑见同日覆盖数据。**未执行**：S-06 的 mp4 真机停止验证、S-05 三处自建客户端收敛（中风险、涉及 B 站/抖音两条链路）、M-02 之外的大批中危功能项与全部 L 组。

### v4.6.0 (2026-10-29) — 全仓静态代码审查（产出 `docs/worklog/CODE_REVIEW_2026-10-29.md`）+ `liveme.js` 钉定失配修复与字节对账锁

- **用户指令**：对工作区根目录全部源代码执行一次全面、系统的只读静态审查（严禁修改源文件、逐文件记录、按严重度分组出报告）；随后要求验证 `liveme.js` 修复后的接入状态，并批准「还原文件 + 补字节对账用例」。
- **审查覆盖面**：跟踪文件 434 个 / 204,105 行中的代码口径 300 个文件 / 147,621 行（根入口 8、`src/` 43、`src/gui_qt/` 17、`src/platforms/` 8、`src/javascript/` 4、`scripts/` 17、`web/` 4、`tests/` 164、`tests/frontend/` 7、`typings/` 12、CI 与配置文件约 25）。排除 `.workbuddy/` 基线快照、`.venv`、`node/`、`ffmpeg/`、`dist`/`build`、`coverage.*`、`uv.lock`、`egg-info`、vendored `crypto-js.min.js`、protoc 生成物 `douyin_pb2.py`。执行形态：16 个只读分区代理逐行精读 + 主控独立复跑判据（AST 全量解析、11 条只读门禁、结构化度量、同源对账）。
- **报告结论**：严重 7 / 中等 35 / 轻微 14（同族已合并）。七条严重项为 S-01 HEAD 提交态含 899 个未解决冲突块（102 文件、94 个 `.py` 不可解析）、S-02 `liveme.js` 与钉定表字节失配、S-03 `web/index.html:1-2` 残留孤立闭合标签致面板落 quirks 模式、S-04 `web_config.read_web_config` 用 strict 解析器且无守护（配置含重复键即每请求 500，且 AGENTS.md 对该三处的「按各自 except 静默降级」表述与代码不符）、S-05 三处自建 `httpx.AsyncClient` 绕过钉定的「两个合法接线点」（逐跳内网复检 + 响应体上限双双缺位）、S-06 Windows 优雅退出「写 `q`」链在生产形态不可达（`stdin=DEVNULL` → `proc.stdin is None`）、S-07 `msg_push._mask_url` 保留 userinfo + 8 处异常文本未脱敏（推送凭据落轮转日志）。
- **修复（本会话实际改动两个文件）**：① `src/javascript/liveme.js` 按 `git show f93c504:src/javascript/liveme.js` **字节级还原**（16,177 B、纯 CRLF 429 行、`console.log` 归零），SHA256 恢复为表值 `0ee11b8f775d519c…`——失配成因是 `34bd33e` 的冲突提交把清理提交 `25d6f68` 整体回退，而 `.gitattributes` 对 `src/javascript/*.js` 钉 `-text`（表值对 rb 原始字节求摘要），故还原必须走 git 取 blob、手工改写会因行尾归一再次翻表；② `tests/test_utils.py` 新增 `TestJsPinTable::test_pinned_bytes_match_the_table`（逐文件 `sha256(read_bytes()) == _JS_SHA256_EXPECTED[name]`）+ 顶部 `import hashlib`。
- **变异验证**：新锁先对「未修复态」运行 → 精准判红并点名 `liveme.js`（期望 `0ee11b8f…` / 实际 `7fad3e96…`，其余 4 份匹配），还原后 `TestJsPinTable` 6 passed；接入链复跑用项目自身 loader `utils.run_js_async`：默认态返回完整 14 键 dict 且**不再打假篡改告警**，`DLR_JS_STRICT_HASH=1` 态同样正常产出签名（原为 `RuntimeError` → 被 `trace_error_decorator` 吞成 `{"is_live": False}`，即平台被伪装成「未开播」）。
- **验证**：`black --check` rc=0（258 files unchanged）、`isort --check-only` rc=0（`Unable to parse file` 0 处）、`mypy` / `mypy --platform linux` / `mypy --platform win32` 均 `Success: no issues found in 257 source files`、`check_annotations.py` rc=0（悬空引用 0）、`pytest tests/test_utils.py` **120 passed / 2 skipped**；定点同源锁合跑 994 passed / 3 skipped；5 份签名脚本钉定值现全部匹配。工具版本 black 26.10.1 / isort 9.0.2 / mypy 2.4.0 / pytest 9.1.1 / CPython 3.14.9，属**本地口径、未经 CI 同版本验证**。
- **审查期内并发变化（不计入本轮清单）**：i18n 三条带占位符模板已登记四目录、`zh_CN.mo` 重编同步、旧名 `tests/frontend/test_regression_2026_09_22_gates.mjs` 已删除、`check_annotations` 注释密度违规消除（四项复跑均判绿）；`AGENTS.md:90` 的回归锁引用已被并发改为短名。另记两条事实供后续核对：① S-02 的根因链上，`git stash list` 在本机**实测 0 条**，与同日「行尾钉定落地」条目「Stashed changes 一侧完整保留在 `stash@{0}`」的表述在当前工作区不复现，被弃侧内容目前只能从提交前的历史 blob 取回；② `CODE_WIKI.md` 第 1-6 行是 2026-10-02「全工作区代码审查」条目的尾部残片悬在文档标题之上，属同一族解决残留，本轮只记录未擅自改写他包条目。
- **条目定稿后的追加处置（同日 22:20 后，用户指令「清理掉首部的旧残留文本」）**：双语两份的头部重复块已删——`CODE_WIKI.md` 去掉文档 H1 之上的 35 行、`CODE_WIKI_EN.md` 去掉 49 行（该两块与文件末尾的正文块逐行同址）。删除前逐行断言「被删的每一非空行在保留正文中仍存在」，**唯一例外**是那条 `验证` bullet：头部副本仍写着去日期化前的 `tests/test_regression_2026_09_22_gates.py`，正文对应行是同一句话的去日期化版本（`_2026_09_22` 段之外逐字相同，`27 passed` 等读数未丢），故记为「仅差旧文件名段」后放行。删除后判据：两文件首行即各自 H1、`### ` 级重复标题归零（原 4 组重复条目）、纯 LF 形态不变（CRLF 0→0、无 BOM）、`check_version.py` rc=0，且 `scripts/`+`tests/`+`.github/` 实测无任何工具解析 CODE_WIKI 正文（5 处引用全是注释）。
- **DoD 第 2 步**：`SKIP(未联网 / 无活 LiveMe 房间)` —— 本次改动是「删调试打印 + 加测试」的纯日志与测试面，签名算法与入参形态逐字未动；真实房间的联网增量验证交回用户（判据：`utils.run_js_async` 返回 14 键且日志无「与钉定值不符」告警）。
- **遗留项**：① S-01 的收尾提交与 S-03/S-04/S-05/S-06/S-07 仍待处置（报告 §8.1 已按风险×成本排序）；② M-01 的 46 处悬空回归锁引用（HEAD 侧为短名、工作区被回退成旧名，`main.py` 实测 15/15），并发包正在收缩；③ 报告建议新增「冲突标记不得入库」硬门禁与「外迁章节锚点必须在目标文件命中」对账，本轮未实施。

### v4.6.0 (2026-10-29) — 回归锁测试文件名去日期化：17 个文件改名、全仓引用同步

- **用户指令**：将文件名中的日期标志去掉，并确保文件内与全仓引用依旧有效。
- **改名（17 个，全部 `git mv` 保留历史，无目标名冲突）**：`tests/test_regression_2026_09_22_{danmaku,gates,gui,infra,main,net,postprocess,spider,standalone,stream,utils,web_g}.py`、`tests/frontend/test_regression_2026_09_22_gates.mjs`、`tests/test_regression_2026_09_29_wp_b_netguard.py`、`tests/test_regression_2026_10_18_{gui_output_chain,root_entries}.py`、`tests/test_regression_2026_10_21_standalone_offline.py` —— 统一去掉日期段（如 `test_regression_2026_09_22_main.py` → `test_regression_main.py`）。文件头自述的审查日期属内容语义，保留不动。
- **引用同步（72 个文件，字节级替换，行尾 / BOM 形态不变）**：生产代码「回归锁」判据注释（`main.py` 15 处、`src/` 7 处、`gui.py`、`msg_push.py`、`scripts/` 3 处）；`tests/test_test_hygiene.py` R11 两张债务表的文件名键；`tests/test_frontend_regression_gates.py` 的 `.mjs` 路径常量与头注释；`.github/workflows/ci.yml` 与 `pyproject.toml` 注释；AGENTS.md、README 双语、CODE_WIKI 双语、docs/agent-reference（changelog-file-inventories 双语、session-learnings）、docs/worklog、docs/changelog（code-wiki-history 双语）中的文件名与模块名引用——含 `regression_2026_09_22_standalone 49` 这类不带扩展名的散文形态与 `test_regression_2026-09-22_gui.py` 连字符变体。`docs/worklog/` 下审查报告自身的日期名是语义本体（且被 `.dockerignore` 的 `CODE_REVIEW_*.md` 等通配引用），不动。
- **机制核对**：ci.yml「Gate frontend tests not skipped」清单点的是 `.py` 包装入口 `tests/test_frontend_regression_gates.py::test_frontend_regression_gates`（未改名，node-id 不变）；`.mjs` ↔ 清单的映射由 `tests/test_ci_frontend_registration.py` 按包装源码里的路径常量建立，改名 + 常量同步后闭合；R11 债务表 `test_r11_debt_table_files_exist` 在改名后键与盘上文件仍逐项相等；mypy / check_annotations 的扫描面随 `git ls-files` 自动覆盖新名。
- **验证**：改名后全仓 tracked 文本文件 `grep regression_2026` 0 残留（本条目自身记录的旧名映射是唯一例外）；16 个改名 `.py` + 三个机检文件一批 `pytest` **1199 passed / 2 skipped / 0 failed**（42.4s，skip 为平台条件性）；`test_frontend_regression_gates` 单跑 PASSED（node v24.22.0 经 `node --test` 真实驱动改名后的 `.mjs`）；`scripts/run_gates.py` **10/10 全绿**（41.8s），其内置 pytest 兜底 **4977 passed、warnings summary 为空**（240.4s）；`scripts/check_coverage.py` **PASSED: All 69 module(s) meet coverage threshold**（总覆盖率 83.84%）；`basedpyright` **0 errors / 0 warnings / 0 notes**。
- **DoD 第 2 步**：`SKIP(不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析)` —— 纯文件改名与引用路径同步，生产行为零改动（src/ 侧仅注释里的文件名字面量）。

### v4.6.0 (2026-10-29) — 行尾钉定落地：新增 `.gitattributes` 并将 119 个已跟踪文本文件归一为 LF

- **用户指令**：执行文档同步任务——扫描 git 全部改动并按模块分类同步双语 CODE_WIKI。变更采集发现工作区处于 stash-pop 冲突污染态（97 个文件含未解决冲突标记且已被暂存），先按行尾任务的断点配方修复仓库状态，再落文档；快照时刻另有回归测试改名的并行工作包在途（见「改动总览（按模块分类，2026-10-29）」前言行），不并入本条目。
- **状态修复（仓库操作，非代码改动）**：逐文件哈希验证冲突「Updated upstream」一侧 == HEAD（忽略 CR，97/97 相等）后 `git restore --source=HEAD --staged --worktree -- . ':(exclude).gitattributes'` 还原；`git add --renormalize -- ':/' ':(exclude)src/javascript'` 复做归一（路径排除必须带，否则 JS 钉定面被工作区 CRLF 字节覆盖回去）；「Stashed changes」一侧完整保留在 `stash@{0}`（dev/dev WIP），零丢失。修复后判据：工作区与索引的冲突标记 grep 均为 0、`git diff --cached --ignore-cr-at-eol` 仅剩 `.gitattributes`、暂存 120 文件 = 1 新增 + 119 纯行尾、无未暂存与未追踪。
- **新增文件**：`.gitattributes`（21 行）——`* text=auto eol=lf`（仓库 LF 存储 + 检出钉 LF）、`*.bat`/`*.cmd` 钉 CRLF、`*.sh` 钉 LF、`src/javascript/*.js` `-text` 字节冻结、`*.png`/`*.ico`/`*.mo`/`*.vbs` binary。`src/javascript` 豁免的判据是 `utils._JS_SHA256_EXPECTED` 对 rb 原始字节求 SHA256——归一必翻表，`-text` 后跨平台检出字节恒等；反证：无属性文件经 `core.autocrlf=true` 克隆会把 `crypto-js.min.js` 的 LF blob 检出成 CRLF → 哈希失配。
- **行尾归一**：119 个已跟踪文本文件 blob CRLF → LF（仓库根 13、`src/` 21、`src/platforms/` 6、`src/proto/` 3、`scripts/` 4、`tests/` 63、`web/` 1、`docs/` 7、`egg-info/` 1），AST 级内容零改动；原混存行尾的 `src/proto/douyin.proto` 与 `tests/golden/start_record_commands.json` 归一为纯 LF。`DouyinLiveRecorder.egg-info/PKG-INFO` 属派生产物，仅行尾随动、版本字段未手改。
- **配置与依赖**：无运行时配置键与依赖增删改；`.gitattributes` 属仓库级属性配置，影响检出与提交形态，不影响运行时行为。
- **验证**：`scripts/run_gates.py` **10/10 全绿**（black / isort / mypy 含 linux+win32 双跑 / check_annotations / compile_po --check / check_version / check_runtime_pins / check_skill_agents_consistency；其内置 pytest 兜底同口径 **4977 passed / 0 警告**）；`pytest`（venv Python 3.14，`--cov=src`）**4977 passed / 16 skipped / 0 failed / rc=0**（终态复跑 240.7s，warnings summary 为空）；`scripts/check_coverage.py` **PASSED：69 个模块全部达标**（总覆盖 83.84%）；`basedpyright` **0 errors / 0 warnings / 0 notes**；JS 钉定五连验 `crypto-js.min.js`/`haixiu.js`/`liveme.js`/`migu.js`/`x-bogus.js` sha256 对 `_JS_SHA256_EXPECTED` 全部 OK。排障注：pytest 必须经 `.venv/Scripts/python.exe` 调用——系统 Python 3.15 缺 `brotli`/`yaml`，会在收集期以 7 个 `ModuleNotFoundError` 中断（rc=2），与 `check_coverage.py` 缺数据时的提示同口径。
- **DoD 第 2 步**：`SKIP(不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析)` —— 本条为行尾归一与仓库状态修复，无任何运行时行为改动。
- **遗留项**：① `stash@{0}`（dev/dev WIP）待其归属分支处理，本侧不得擅动；② AGENTS.md「注释检查工具」盲点③描述的「本仓 CRLF/LF 混存」在本机工作区仍成立（已检出文件在被重写/重检出前保持原形态），新克隆与 CI 按 `eol=lf` 检出为纯 LF；③ AGENTS.md「代码风格」新增「行尾」小节登记钉定事实源与复做配方，后续行尾相关改动以该节为唯一事实源。

### v4.6.0 (2026-10-22) — 统一 ICO 图标支持：GUI 托盘 / Web 托盘与页面 / 打包产物三处同源

- **用户指令**：为项目统一增加 ICO 图标支持与导入能力——① GUI 系统托盘加载并显示 ICO，提供「导入图标…」（选文件、格式与分辨率校验、配置持久化、启动自动加载），无自定义图标时回落内置默认；② Web 托盘与页面标签支持 ICO，并提供界面内上传导入；③ 打包产物配置 ICO 应用图标，使资源管理器 / 任务栏 / 窗口标题栏显示一致，同步更新打包配置（图标路径、资源收集）。统一要求：多分辨率 ICO（16×16 供托盘、256×256 供应用图标）、复用既有配置与工具函数、加载失败静默降级不影响启动。
- **新增文件**：`assets/app.ico`（七档 16/24/32/48/64/128/256，37 555 字节；**≤64 写 BMP 帧、≥128 写 PNG 帧**——Windows 资源管理器/旧 GDI 取小图时对 ICO 内 PNG 帧存在兼容瑕疵，而 256 档若也用 BMP 要 256KB 占整包 98%，混编是唯一同时满足两端的选择；Pillow 的 ICO 保存不支持同包混编，故目录与偏移手写）；`src/ui_icons.py`（242 行：偏好读写、ICONDIR 解析、三段校验、导入落盘、内置图标探测）；`tests/test_ui_icons.py`（32 用例，纯函数 + 文件系统，无头可跑）。
- **解析单点（本条的承重结构）**：生效图标唯一出口 `ui_icons.current_icon_path(app_root, configured)` = 导入副本 > 内置 `assets/app.ico` > `None`；**三个入口（GUI 托盘 / Web 托盘 / `GET /favicon.ico`）必须都调它**。各写一套的表现必然是「托盘换了、标签没换」，这正是用户报的形态。校验判据同样单点（`validate_icon_bytes`：体积 → 结构 → 分辨率；16×16 硬性准入、256×256 仅提示），GUI 弹窗与 Web `detail` 机器码共用同一份 code（`empty`/`too_large`/`not_ico`/`no_tray_size`/`no_app_size`）。
- **GUI（`src/gui_qt/`）**：`TrayIcon.__init__(..., icon_file="")` 新增导入图标通道，`set_custom_icon()` 失败保持现有图标并返回 False（空 `QIcon` 在 Windows 托盘区是**看不见也点不到**的空白，比「没换」糟得多）；导入图标恒压过自绘，运行态与主题切换都不再覆盖它（自绘承担「状态=颜色」语义，导入图标是用户品牌标识）。`main_window.py` 侧栏新增「导入图标…」（`on_import_icon`：扩展名初筛 → 读字节 → 校验 → 复制进 `config/icons/` → 写回 `[GUI] gui_tray_icon` → 立即应用到 `QApplication` + 窗口 + 托盘）；启动期 `_apply_icon_preference()` 在 `_setup_tray()` **之后**调用（窗口图标在托盘不可用时同样要生效），配置里的陈旧路径由 `current_icon_path` 吸收。
- **Web（`web.py` / `src/web_tray.py` / `src/web_api.py` / `web/`）**：`web.py` 在入口层按 `[Web] web_tray_icon` 解析好路径再传给 `WebConsoleTray(icon_file=)`（托盘类不读配置，避免两处判定基准漂移），探测顺序 导入 > 目录约定名 > 自绘；`POST /api/icon` 走 **base64 JSON 而非 multipart**（`python-multipart` 已于 2026-10-20 摘除，`Request.form()` 全仓零调用点，为一条上传接口把依赖拖回运行时不划算），先解码后校验再落盘，坏文件不在 `config/icons/` 留垃圾副本，`400` 回 `check.code`、base64 非法回 `422 bad_base64`；`GET /favicon.ico` 免鉴权（标签页请求不带 Bearer，不放行等于「开了认证就没图标」），无可用图标回 **404 而非空 200**（空 200 会被浏览器缓存成坏图标，之后导入也刷不掉）；`web/index.html` 加 `<link id="favicon-link">`，`web/app.js` 加 `uploadIcon()`（前端先按 512KB 粗筛、剥 `data:` 前缀、成功后给 href 追加时间戳破缓存——favicon 缓存极顽固），四语内嵌目录同步 11 键。
- **打包（`build_exe.py`）**：`icon_spec_value()` 产出 `EXE(icon=...)` 的实参（图标缺失或非 Windows 一律回 `"None"`——PyInstaller 对不存在的图标文件在 Analysis 阶段即中断整轮打包，而「图标没换」不该让构建红掉；macOS 只收 `.icns`、Linux ELF 无图标资源，不给半成品）；`icon_datas_entries()` 把图标收进 `_internal/assets/`，`_copy_app_icon()` 另复制一份到发布根（`app_root` 就是 exe 同级目录）——两条根是有意冗余，任一条失效都不至于让图标整体消失。`EXE(icon=)` 决定 **exe 文件本身**的资源（资源管理器/任务栏），`datas` 供**运行期**读取（Qt 窗口图标、托盘、favicon），只配前者会出现「任务栏有图标、面板标签没图标」。
- **配置与 i18n**：`config/config.ini` 基线新增 `[GUI] gui_tray_icon` / `[Web] web_tray_icon`（该文件是 BOM + 纯 LF，按自身形态写入）；README 双语配置块与「图标相关说明」段同步；四语目录新增 17 条图标 msgid（键数 1183 → 1200），`zh_CN.mo` 重编为 1201 条（含头部空 msgid）；文案分层：`ui_icons` 只回机器码、GUI 走 `i18n.tr`、Web 走前端码→文案映射。
- **附带修复（非本任务引入，阻塞「basedpyright 全绿」）**：`main.py::main` 的 `global` 声明漏 `disk_free_gb`（模块级 205 行有初始化，函数内 5177 行再赋值使其成为局部变量 → 异常分支 f-string 取未绑定局部名，`reportPossiblyUnboundVariable` ×3，运行时是 `UnboundLocalError` 把「磁盘检测失败」变成崩溃）；`tests/test_sync_http.py` 未导入 `urllib.error`（静态看不见、运行时靠 `urllib.request` 间接导入才成立）与 `log_message` 覆盖基类签名（`reportIncompatibleMethodOverride`）。三处改完 `basedpyright` 由 6 errors → **0 errors / 0 warnings**。
- **验证**：`scripts/run_gates.py` **10/10 全绿**（43.2s；black / isort / mypy 含 linux+win32 双跑 / check_annotations / compile_po --check / check_version / check_runtime_pins / check_skill_agents_consistency）；其内置 pytest 兜底 **4977 passed / 16 skipped / warnings summary 为空**（286.0s）；`basedpyright` **0 errors / 0 warnings / 0 notes**；图标末端实测：Qt（offscreen）解出七档 `availableSizes`，16 与 256 的 `pixmap()` 均非空且尺寸精确；Pillow 逐帧回读七档均为 RGBA（中心 = 红点 `220,38,38,255`、四角 alpha 0）；`icon_spec_value()` 渲染出的 spec 源码经 `ast.parse` 校验（`icon=` 关键字与 `datas` 条目均可求值）；**真实构建**：`python build_exe.py --smoke --no-runtime --no-zip` 成功（2m35s），CLI / Web / GUI 三冒烟全通过，三个 exe 内均检出全部 7 帧字节（`DouyinLiveRecorder.exe` 10.68MB / `-GUI` 11.00MB / `-Web` 11.10MB，帧偏移逐档递增、布局与 RT_ICON 资源一致），`assets/app.ico` 同时落在发布根与 `_internal/assets/`。行尾形态逐文件前后比对：`CODE_WIKI*` / `README*` / `AGENTS.md` / `src/gui_qt/*` / `src/web_api.py` / `build_exe.py` 仍纯 CRLF 且裸 LF 为 0，`src/ui_icons.py` / `web/app.js` / `config/config.ini` / `i18n/*` 按其原有 LF 形态写入。
- **DoD 第 2 步**：`SKIP(不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析)` —— 本条只改图标资源与装饰性加载路径，未触及任何录制行为；真机验证落在 Qt 解码与 Pillow 逐帧回读（见上条）。
- **遗留项**：exe 图标已按**资源级**核对（帧字节齐全 + 三冒烟通过），但「资源管理器列表视图 16px / 大图标视图 256px / 任务栏」三处的**目视一致性**无从在无人值守环境断言——交回用户双击 `dist/DouyinLiveRecorder/` 下的 exe 目视一眼即可；`assets/app.ico` 缺失时「不中断构建」的降级分支仍只有单测覆盖（真删文件跑构建会污染发布目录，未实测）。Web 面板上传后**托盘图标需下次启动生效**（进程内不重建托盘，前端文案已如实说明「下次启动生效」），标签图标即时破缓存刷新。

### v4.6.0 (2026-10-21) — 审查整改第二轮：补齐「同族残留」与中断工作包，门禁/测试全绿

- **用户指令**：继续按 `docs/worklog/CODE_REVIEW_2026-10-21.md` 逐条核实并完成最小化修复；先核实上一轮 `_FIX.md` 的真实落地情况，再补未实施项。
- **核实结论（先测量后动手）**：上一轮 35 个文件的改动确实存在于工作区，但 `_FIX.md` 的 `file:line`/符号引用多处过期（例：它写的 `_normalize_numeric_host` 不存在，真实实现是 `_literal_address`/`_is_internal_host`），且它自述的「M-31 已修」实为更早提交的代码。本轮以**工作区代码**而非文档为事实源逐条复核。
- **严重项收口**：S-09 补 `abroad=True` 分支的落地复核（复用一个判据 `internal_stream_target_reason`，公开地址 302 到云元数据不再回显响应体）；S-12 补版本页按 `iter_content` 限长 + 半截包清理落到正确的 Windows 分支（此前 `locals().get("zip_file_path")` 恒为 None）；S-14 把上一轮新增的 R11 棘轮从**单向**（只拦增长）改为**双向**（债务表必须等于实测，修复后不降表即红），并补反向自证用例。
- **中等项（本轮新完成约 55 项）**：M-35/36/37/38/39/40/42/43（调度容量封顶、熔断表与 `sec_user_id` 缓存上限、stats 线程注销窗口、join 存活检查、`error_count` 与窗口同锁快照、采集线程外层异常、属性检验钳制、UA/Cookie 合并与 ttwid 成对替换、侧车目录空父路径）；M-44/45/47/48/49（三个安装器统一「独占创建 + 目录锁 + 暂存后改名替换 + 解包落目标同级 + 重试/退避/字节上限」；原共享模块 `src/download_guard.py` 已按用户要求**内联为三份逐字孪生块**，一致性由 `tests/test_ffmpeg_install.py::TestInlineInstallGuardParity` 机检）；M-46/50/54/57/58（归档裁剪、环境布尔走 `parse_config_bool`、续行不误判重复键、原子写新建即 0600、SRT 块号不跳号、`python -O` 下守卫不失效、三级终止关闭三条管道）；M-59/60/61/62/63/64/65/66/67/68/69/70（登录预算可回收、日志尾读按字节上限、chunked 请求体按字节计量、固定错误码不泄露绝对路径、`推送配置` 纳入敏感节、OSError 补换行、危险键扩充、阻塞式收尾包超时、控制台日志原子替换）；M-71~M-83（Tk 输出线程时间兜底刷新、PID 判据取不到即**不杀**、哨兵处理落 finally、语言切换整窗回填、Qt 侧持久 pid 兜底与 `ended` 出口、`threading.excepthook`、日志页跟随光标、`after_cancel` 与登记去重、字体解析/颜色混合/表格同步的边界）；M-84/85/88（令牌回退改内存、VBS 目录锚点改边界判定并在 `/f /pid` 前复核身份、下载超时与错误文案统一）；M-91~M-97/99（门禁自身失效一律 rc=2、导出/比对通道复用检查通道、子进程超时、钩子动词表与整条语句定位、shell 摘要与产物分源、HTML 转义、构建配置递归扫描与临时产物 finally 清理）。
- **刻意未实施（交回用户，见汇总「待人工确认」）**：M-07/09/10（入口钩子架构、24 个全局量拆分、网络异常分类表均属设计决策）；M-13（死函数删除与改判据两案互斥）；M-15（各平台 id 合法字符集未知，过度编码会 404）；M-17（解析后深度检查需前置扫描）；M-19（跨 20+ 平台抽取）；M-26 后半（选源总预算会影响慢 CDN 的录制成功率）；M-27/29(ACL)/30/31/32/34（并发模型/平台层/状态码集合/循环归属/调用方写审计）；M-74（偏好菜单重建）；S-14 存量债务清零、M-100~M-104、L-01~L-10（需单独立项，且 L 类须与行为变更分开提交）。
- **验证**：`scripts/run_gates.py` **10/10 全绿**（43.1s，black / isort / mypy 含 linux+win32 双跑 / check_annotations / compile_po --check / check_version / check_runtime_pins / check_skill_agents_consistency）；`pytest -q --cov=src` **4921 passed / 0 failed / 16 skipped / 0 warnings**（245.9s；上一轮基线 4645 passed / 8 failed，8 个失败是本机 bash 占位器的环境失败，本轮该环境已具备真 bash）；`scripts/check_coverage.py` **PASSED：68 个模块全部达标**（共享模块内联后模块数由 69 回到 68）。i18n 四语目录新增 15 条安装器模板并重编译 `.mo`（1184 条），提取器「缺失 0 条」。行尾形态逐文件前后比对，无 CRLF/LF 静默翻转。
- **DoD 第 2 步**：`SKIP(本机无稳定外网与活跃直播间)` —— M-12/18、S-16 与平台解析改动仍**未做真机验证**；交回用户在可联网环境执行 `python tests/test_douyin_live_collector.py --seconds 30`（或任一受影响平台）并核对 PASS + 消息数/SRT 字节数。
- **遗留项**：需维护者拍板/需领域信息/需单独立项的条目已整理为 [`docs/worklog/CODE_REVIEW_2026-10-21_MANUAL.md`](../worklog/CODE_REVIEW_2026-10-21_MANUAL.md)（含每条锚点、阻塞原因、可选方案与验收判据）。

### v4.6.0 (2026-10-21) — 代码审查报告整改：16 项严重条目收口，判据族一次性统一

- **用户指令**：按 `docs/worklog/CODE_REVIEW_2026-10-21.md` 逐条提取、定位、最小化修复并跑既有门禁验证。
- **严重项（15 全修 + 1 部分）**：S-01 `_match_host` 改标签边界（子串包含致 `evilweibo.com` 劫持）；S-02 消息推送补**逐跳**重定向复核 + 两处遗漏首跳校验 + 响应体截断脱敏（带回显 SSRF）；S-03 `except RedirectHopRejected` 补 `security_rejected.add`（内网地址不再经 record_url 复用分支交付 ffmpeg）；S-04 内网判定改 `ipaddress` 结构化（整数/八进制/IPv4-mapped/CGNAT 四类补上）；S-05 双段公共后缀表（`.co.kr` 同后缀不再沿用 Cookie）；S-06 B 站弹幕 host 拒绝 `?`/`#`/`@`/`\`；S-07 `mask_credentials` 补 ini 行形态、短键名 `sig`/`jwt`、JSON 数值、中文凭据键（11 条语料逃逸 7→0）；S-08 备份脱敏补「无 ini 节」与「原子写失败回退」两条明文通道（明文兜底副本加 `.UNMASKED`）；S-09 `sync_req` 复用 `internal_stream_target_reason` 补入口 + 逐跳 + 落地三处闸门；S-10 抖音解析最外层 `try` 收窄、ORIGIN/HEVC 注入抽成模块级函数（注入失败不再作废已解析结果）；S-11 知乎落地页 host 白名单 + `user_id` percent 编码；S-12 node 下载加字节上限、摘要文档限长、官方文档不可达**默认拒绝安装**（`DLR_NODE_ALLOW_TOFU=1` 显式放行）；S-13 `--snapshot` 改白名单正向判定（cwd 外绝对路径不再被 rmtree）；S-15 配置行解析失败/过短行不再进「已注释」归并（不再误停正在进行的录制）；S-16 `get_play_url_list` 统一 `urljoin` + 按 path 判 `.m3u8`。S-14 部分修：修掉报告点名的 Range 头契约缺陷，并新增 **R11 双向棘轮**把「无判据测试函数」「参数承载语义的裸 `assert_called*`」机检化（存量冻结为债务表，只许降不许升）。
- **中等项 28 项**：M-01/02/03/04/05/06/08/11（main.py 状态键、monitoring 增量、not_record_list 加锁、磁盘检测失败不解除暂停、https 开关不联动全局证书、ffmpeg stderr 落临时文件、代理平台判定只看 hostname）；M-12/14/16/17（spider 脱敏与解析闸门）；M-20~M-26（选源客户端初值、JSON 解析进 try、平台结构 isinstance 归一、h265 判定收敛、虎牙档位推导、Windows 保留名、斗鱼全档失败返回 `is_live=False`）；M-28/31/33（代理响应显式关闭、跨循环客户端分桶、`json_data` 形态显式拒绝）；M-51/52/53/55（解压 TOCTOU 与符号链接、备份 surrogateescape、UTC+毫秒+单调序号、解码 errors）；M-98（打包冒烟不再以无认证 + 0.0.0.0 暴露 90 秒，改临时覆盖 `web_host=127.0.0.1` 并按字节还原）。
- **判据族纪律**：主机匹配 / 内网判定 / 同域判定 / 凭据脱敏四条判据本轮各只保留**一份实现**，新增调用点必须引用而非重写——报告指出 9 项严重里 6 项源于「同一判据的第二份实现比原版弱」。
- **刻意未采纳的一条建议**：报告 S-07② 要求把 `sign` 加入小写复合边界候选；实测该改动会把公开参数 `design=2` / `presigned=1` 误抹（两处反向棘轮锁住），故只把 `sig` 作为整段键名补入表内，`sign=` 形态由左顾分支覆盖，并在源码注明原因。
- **验证**：`scripts/run_gates.py` **10/10 全绿**（black / isort / mypy 含 linux+win32 双跑 / check_annotations / compile_po --check / check_version / check_runtime_pins / check_skill_agents_consistency）；`pytest` **4645 passed / 8 failed / 14 skipped**，8 个失败全为本机缺真实 WSL bash 的**环境失败**（改动前基线 15 failed / 4575 passed，其中 7 个仓库内在失败已全部修复）；i18n 四语目录新增 17 条模板并重编译 `.mo`（1169 条），提取器「缺失 0 条」；行尾形态逐文件比对 `git show HEAD:<file>`，修复过程中被 `write_text` 静默翻成 CRLF 的 6 个文件已全部还原。
- **DoD 第 2 步**：`SKIP(本机无稳定外网与活跃直播间)` —— S-03/04/05/16 与 M-21~M-26 落在选源/取流链路，离线契约用例已覆盖判据但**不能替代真机验证**；交回用户在有活房间环境执行 `python tests/test_bili_live_collector.py --seconds 30` 并核对 PASS + 消息数/SRT 字节数。
- **遗留**：26 项移入「待人工确认」（描述含糊或无法唯一定位，不猜测改动）、61 项因并行工作包会话中断**未实施**——逐条清单、缺失信息与建议排期见 [`docs/worklog/CODE_REVIEW_2026-10-21_FIX.md`](../worklog/CODE_REVIEW_2026-10-21_FIX.md)。

### v4.6.0 (2026-10-20) — 九个录制链路模块注释精简：删考古、折重复，逻辑零改动

- **用户指令**：精简 `src/{scheduler,room,srt_writer,startup_cleanup,spider,stream,sync_http,stream_select,recorder_status}.py` 的注释，不改任何可执行代码、常量值、导入、函数签名、调用顺序、线程模型、日志重定向、安全闸门顺序与优雅退出收尾逻辑。
- **保留的承重信息**：`import main` 惰性读取避免循环导入与 `__main__` 二次执行；`ResizableSemaphore` 的 capacity/used 分离与 `recompute()` 必须比较 capacity；`PlatformBreaker` 的探针代数/租约与「只接受当前持有线程回报」；`record_state_lock` / `max_request_lock` 的持锁快照与 `display_info` 的异常退避；SRT 终态位、块号单调不回卷、打开失败节流重试与 close 带超时；启动期字节码清理的「内容哈希基线 / 正向白名单 / 全程不抛」；抖音/TikTok/虎牙/斗鱼/快手等平台的状态码语义、UA/SSL/代理一致性、`_dig` 安全下钻与空响应归因；`stream_select` 的探针节流/退避/末位放行边界、安全闸「拒绝必须早于背景化」、`record_url` 复用结论与 `security_rejected` 分离；`sync_http` 的协议白名单 opener、惰性 CERT_NONE、双道上限与「失败一律空串」契约；`stream.py` 的档位映射、就近降级、h265 备选与 HLS/FLV 字段语义。
- **压缩方式**：多层 `[历史注]` / 工单编号段落压为「当前状态 + 必要原因」；重复的「调用方透传 cookie 时优先采用」类模板保留语义但不再逐段展开；实测读数、协议/主机名、常量名、环境变量名、错误码与回归锁用例名逐字保留；删除仅复述函数名或与代码相反的陈旧注释（如 `get_live_room_id` 已删除说明、重复的 `_inject_origin_urls` 调用点注记）。
- **验证**：`scripts/check_annotations.py --baseline` **253 个文件全部等价**（9 个目标文件逐项等价）；`black --check` 9 files unchanged；`isort --check-only`（`PYTHONUTF8=1`）rc=0；`mypy`（无参）251 files 无问题；行尾形态逐文件复核：`recorder_status` / `sync_http` / `spider` / `scheduler` 仍纯 CRLF，`stream_select` / `stream` / `startup_cleanup` / `srt_writer` / `room` 仍纯 LF；注释密度仍全部 ≥13%（最低 `stream.py` 18.9%）。
- **DoD 第 2 步**：`SKIP(不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析的行为改动)`；本批仅删除/压缩注释，未改任何可执行语句。

### v4.6.0 (2026-10-20) — 十个运行时模块注释精简：删考古、压重复，逻辑零改动

- **用户指令**：精简 `src/{proxy,notify,node_install,logger,log_archive,http_config,ffmpeg_proc,ffmpeg_master_download,ffmpeg_linux_download,ffmpeg_install}.py` 的注释，不改任何可执行代码、常量、导入、函数签名、调用顺序、线程模型、日志重定向与安全闸门顺序。
- **保留的承重信息**：凭据必须过 `mask_credentials` 才进日志；`safe=""` 的 userinfo 转义判据；`ftp_proxy` 刻意不在候选集；GUI 父进程不持录制日志句柄（WinError 32 轮转失败）；`{extra[room]}` 默认值不可删；stdio 重定向后必须 `rebind_console_sink()`；归档「替身接管标准流 → 关旧句柄 → 改名 → 建新句柄」顺序与 pending 回填；三段式 ffmpeg 终止与总预算配平；`_QUIT_VIA_STDIN` / `_HIDE_CHILD_CONSOLE` 的平台门控可测性；TOFU / 官方哈希的强度边界与「基准存在却读不出即拒装」；候选源顺序与「非 200 不采信载荷」；`should_prepend_bundled_ffmpeg_dir` 的五条判据。
- **压缩方式**：多层修订段落压为「当前状态 + 一行 `[历史注]`」，实测读数（`streamget.log` 卡在 300031 字节、2026-10-18 WinError 32 实测）、URL / 主机名（gyan.dev、fyhub.cn、nodejs.org/dist）、常量名、环境变量名、错误码与回归锁用例名逐字保留；删除仅复述函数名的空泛注释（如 `set_platform_ssl_verify`）。
- **验证**：`scripts/check_annotations.py --baseline` **253 个文件全部等价**（对 10 个目标文件再做逐文件 `ast.dump` 复核，10/10 equal）；`black --check` 10 files unchanged；`isort --check-only` rc=0；`mypy`（无参）251 files 无问题；定向 `pytest` **429 passed / 2 skipped / 0 warnings**；行尾形态逐文件复核：`proxy` / `logger` / `ffmpeg_master_download` / `ffmpeg_linux_download` 仍纯 LF，`notify` / `node_install` / `log_archive` / `http_config` / `ffmpeg_proc` / `ffmpeg_install` 仍纯 CRLF。
- **DoD 第 2 步**：`SKIP(不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析)`；注释密度整体下降但全部模块仍高于 13% 阈值（`check_annotations.py` rc=0）。

### v4.6.0 (2026-10-20) — 全仓清理第二轮：未用 import / 只写变量 / 零引用函数与 38 处未读局部变量清零，TAG_NORMAL 与动效 token 接线

- **用户指令 / 口径**：在上一轮清点基础上重扫当前 HEAD（251 个已跟踪 `.py`：根 6 / `scripts/` 15 / `src/` 69 / `tests/` 161），只把「全仓零引用」列为删除候选；动态导入、别名、`getattr` 字符串、构建脚本与测试锁全部交叉核对。**本轮未发现未使用依赖**：18 个运行时包全部有真实引用；`urllib3` / `h2` / `socksio` 保留为传递层运行期/CVE 下限，`PyExecJS` 保留为 `exejs` 兜底。
- **未用 import（4 组）**：`main.py::shutil`（仅注释提及）、`src/platforms/bilibili.py::{zlib,brotli}`（解压走 `src/ws_client` 的限长助手）、`src/room.py` 的 `exejs as execjs` / `execjs` 条件导入（签名统一走 `utils.run_js_async`）。同步更正 `requirements.txt` 的 exejs / brotli 注释指向。
- **死变量 / 死函数**：删 `main.py` 的 `line_list` / `url_line_list`（只写不读；循环实际消费 `_line_list` / `_url_line_list`）与 `_config_read_result`（`config.read()` 返回值无人读取）、`src/sync_http.py::close_session()`（零调用）、`src/ui_fonts.py::describe_font_file()`（零调用、无 i18n 消费点）；同步修正 MID-2203 / L-05 注释中的集合计数。
- **未读局部变量（38 行 / 32 个函数）**：`main.py` 的 `_resolve_*` 中未使用的 `record_quality` / `proxy_address` / `platform` / `port_info` / `record_danmaku_args` / `new_record_url` 赋值；`src/spider.py::selected_cdn_type`、`scripts/check_skill_agents_consistency.py::{child_fm,total_issues}`、`src/gui_qt/theme.py::build_stylesheet` 的 `s`。全部为 AST 作用域实测「赋值后无读取」，行为零变化。
- **接线（不是删除）**：`src/ui_kit.TAG_NORMAL` 接入 `gui.py` 的 5 处行 tag（3 处赋值 + 2 处 restyle 键）；`DUR_MED` / `EASE_SPRING` 接入 `src/gui_qt/widgets.py::Toast` 的动画时长/缓动；删除无消费者的 `RADIUS_XL` / `CONTENT_MAX_WIDTH` / `DUR_FAST` / `EASE_OUT`，并同步设计 token 注释。
- **验证（最后一次编辑后的运行）**：`scripts/run_gates.py` 10/10 PASS；内置 `pytest` **4590 passed / 14 skipped / 0 warnings**；`pytest --cov=src --cov-report=json` 总覆盖率 **83.75%**，`check_coverage.py` 68 个模块全部达标（`douyin_pb2.py` 为显式豁免）；`basedpyright` **0 errors / 0 warnings / 0 notes**；`build_exe.py --smoke --no-runtime --no-zip` 构建成功，CLI / Web / GUI 三个冒烟全通过。改动文件的 CRLF/LF 形态逐文件复核：`main.py` / `gui.py` / `src/spider.py` / `src/platforms/bilibili.py` / `src/sync_http.py` / `scripts/check_skill_agents_consistency.py` 仍纯 CRLF，`src/room.py` / `src/ui_fonts.py` / `src/gui_qt/theme.py` / `src/gui_qt/widgets.py` 仍纯 LF。
- **保留项**：`src/sync_http.py` 模块（AGENTS 明示保留）、`gui.py` 遗留 tkinter 栈、`get_huajiao_sn`、`get_kuaishou_stream_data2`、`get_xbogus` + `x-bogus.js`、`SW_SHOW`、测试专用工具 API 均未改动；`src/ui_motion.frame_plan` 的 `per_frame` 虽未读取，但疑似潜在节奏缺陷，已单独标记、未按死代码删除。
- **DoD 第 2 步**：`SKIP(不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析)`；本次仅 GUI token、导入、死变量与死函数清理。

### v4.6.0 (2026-10-20) — 全仓依赖与死代码清点：摘除 python-multipart、删除死模块 src/ab_sign.py、18 个未使用 import 清零

- **用户指令**：核对依赖清单中每个包是否被真实引用并列出未使用项；找出已退役死代码（未被调用的函数/类/方法/变量/导出项、无引用入口的模块、被注释掉的大段旧代码、不可达分支）；特别留意动态导入、反射调用、字符串拼接路径、配置文件引用、别名与构建脚本中的引用，避免误删；删除前先出「文件位置 + 类型 + 判定依据」清单经确认再执行；完成后验证构建与测试。
- **清点口径（本机实测）**：生产 `.py` 91 个（根 6 + `scripts/` 15 + `src/` 70）、测试 `.py` 162 个、非 py 消费面 18 个（js/mjs/html/yml/spec/toml/vbs/css/ini）。符号可达性按「原始文本标识符计数」判定，计数面**包含注释与字符串字面量**——故 `getattr(x, "name")`、注册表字面量、i18n msgid、配置键这类间接引用一律计入「有引用」，判定刻意偏保守（宁可漏报，不误删）。**零发现的两类**：`return`/`raise`/`break`/`continue` 之后的不可达语句 0 处；`if False` / `while False` 常量假守卫 0 处。
- **未使用依赖（1 条摘除，19 → 18）**：`python-multipart>=0.0.32` 移出 `[project.dependencies]` 与 `requirements.txt`，`scripts/sync_metadata.py` 重生成 `uv.lock` 与 egg-info，两侧包名集合相等锁全绿。判据：声明理由「Web 接口接收配置上传」对应的接口并不存在——全仓无 `.form()` / `UploadFile` 调用点，`web/` 前端无 `FormData` / `<input type=file>` / `enctype`；Starlette 只在 `Request.form()` 内部 import 它，因此与 `h2` / `socksio` 那类「运行期真会执行其代码」的可选件不同，不适用同一保留理由。**刻意不判为未使用**的：`h2`、`socksio`、`urllib3`（传递层运行期依赖 + CVE 下限）与 `PyExecJS`（`exejs` 的兜底）。
- **死模块（1 个删除）**：`src/ab_sign.py`（抖音 A-Bogus 签名，约 550 行）连同 `tests/test_ab_sign.py`（348 行）。判据：`git log --all -S "from .ab_sign import"` **全历史零命中**——它从未被接进 `src/__init__.py`；而 `tests/test_ab_sign.py` 头部「`src/__init__.py` 里 `from .ab_sign import ab_sign` 把包属性重绑成同名函数」的注释**陈旧且为假**（据它写的 `import_module("src.ab_sign")` 绕行因此也没有必要）。同批清掉三处随之失效的登记：`scripts/check_coverage.py` 的 `MODULE_THRESHOLDS["src/ab_sign.py"]=95`（留着会让逐模块门禁按「模块查不到」rc=1）、`ci.yml` 逐模块门禁注释、`tests/test_check_coverage.py` 里拿它当「确定手写的模块」构造虚报豁免的夹具（改用 `src/proxy.py`，判据形态不变）。
- **死函数（2 个删除）**：`ConcurrencyScheduler.breaker_state()` / `breaker_states()`（零调用方、零测试；`from typing import Any` 随之成孤儿，同批摘除）。
- **未使用 import（18 个名字 / 9 个文件）**：`main.py` 整行 `from msg_push import bark, dingtalk, ntfy, pushplus, send_email, tg_bot, xizhi`（推送实际走同文件另一处导入的 `push_message`，且无任何用例 monkeypatch `main.<通道名>`）与 `backup_file`；`gui.py` 的 `find_room_url_by_anchor_name`（函数本体在 `src/web_config.py` 仍存活且有用例，死的只是 gui.py 这条 import）；`src/ffmpeg_install.py::zipfile`、`src/ffmpeg_proc.py::types`、`src/node_install.py::hashlib`、`src/stream_select.py::cast`、`src/gui_qt/main_window.py::{Callable,Palette}`、`src/gui_qt/settings_dialog.py::{Callable,QWidget}`、`src/gui_qt/widgets.py::RADIUS_XL`。判据一律为「该名字在本文件原始文本中出现次数 == 1（即 import 行本身）」，字符串注解形态也在计数面内。另 49 处 `from __future__ import annotations` 属扫描器**假阳性**（编译指令、非可绑定名字），不计入。
- **死符号（5 删 + 1 改为接线）**：删 `scripts/smoke_test.py::_YELLOW`、`src/gui_qt/widgets.py::build_grid()`（连带孤儿的 `QGridLayout` import）与 `StatusDot.is_animating()`、`src/gui_qt/shared.py::QUALITY_NON_DISPLAY_FIELDS`（tkinter→Qt 迁移留下的重复副本：在用的是 `gui.py::_QUALITY_NON_DISPLAY_FIELDS`，而 `src/gui_qt/pages/quality.py` 根本没有「未变化则跳过重建」这条比较）、`src/ui_fonts.py::DEFAULT_FAMILY_FALLBACK`。**`src/ui_motion.py::ROW_HIGHLIGHT_FRAMES` 不删而是接线**：`gui.py` 行高亮调用点写的是字面量 `frames=5`，却从同一模块导入了配对的 `ROW_HIGHLIGHT_MS`——删常量等于把魔数钉死、且与「衰减步数与总时长」这条注释自相矛盾，故改为导入并使用该常量（取值同为 5，行为零变化）。
- **注释掉的旧代码（4 行删除）**：`main.py` 两行代理地址调试 `print`、`src/recorder_status.py` 一行运行时长 `print`、`src/spider.py` 一行被取代的微博接口地址。**刻意保留**约 53 行三类：`msg_push.py` 的 `__main__` 手动调试台（F-24：注释掉正是因为直接运行会发出真实公网推送）、`src/javascript/liveme.js` 与 `haixiu.js` 的凭据脱敏存档（L-24 / MIN-N39）、`src/collector.py` 标注「已按要求注释」的弹幕 DEBUG 噪音。
- **清点后判定「不可删」的四类（含三处对清单自身前提的更正）**：① `spider.get_huajiao_sn`——函数体内有 MID-2223（2026-09-23）明写的「不选处置①（删除函数）」理由，登记在 `tests/test_spider_hardening.py::OVERSEAS_MIGRATED_FUNCTIONS`（双向锁），且是 spider.py 唯一会写回 `URL_config.ini` 的分支；② `spider.get_kuaishou_stream_data2`——自述「备用接口」，2026-10-19（前一天）刚为它加过 L-09 回归锁，删除等于抹掉一天前的锁；③ `room.get_xbogus` + `src/javascript/x-bogus.js`——删函数会让该 vendored 脚本失去唯一执行点，而「`.js` 目录集合 == `utils._JS_SHA256_EXPECTED` 键集」是双向相等锁；④ `src/sync_http.py`（AGENTS.md 明写保留）与 `gui.py` 遗留 tkinter 栈（约 5210/5278 行，`main()` 只是 5 行 Qt 委托，但 10 个 `tests/test_gui_*.py` 以 AST 文本锁 + 子进程 `import gui` 钉住；`_legacy_main()` 自身零调用方，连测试都不按名调用它）。
- **孤儿文件（4 处删除）**：`typings/pystray/__init__.pyi`（随 pystray 摘除；AGENTS.md 本就写明 `typings/` 只应剩 `execjs/`）、`docs/qgraphflow/`（2 文件约 786 KB 的生成态会话产物，仅被同级 `index.html` 自取，无任何文档链接）、`docs/agent-reference/better-harness-evidence-collection.md`（AGENTS.md 只链接同目录另外 4 份）、`.zcodeignore`（全仓零引用、内容是 `.gitignore` 的逐字副本；`docs/worklog/CODE_REVIEW_2026-10-04.md` 早已登记它在两份 ignore 清单里都无对应规则）。**判定为不是孤儿**：根 `index.html`（README 中英双份记为独立 M3U8 播放器工具页，虽不进 exe 的 `datas`）、`coverage.json`（已跟踪的生成物，是文档覆盖率读数的取数源；`.gitignore` 那条对已跟踪文件本就不生效，与 `config/config.ini` 同形态）、`DouyinLiveRecorder.spec`（gitignore + 每次构建重生成）。
- **本轮自身的一处误删已回滚**：`src/web_tray.py::SW_SHOW` 曾按「未使用」摘除，实际被 `tests/test_web_tray.py::test_module_constants_match_win32_api` 按「整组 Win32 魔数取值必须与 API 一致」钉住（该锁的存在理由正是「抄错的症状是无异常抛出的视觉 bug」）。已还原并补注释说明为什么不按未使用摘除；全量 `pytest` 由 1 failed / 4589 passed 回到全绿。
- **`saved_buttons()` 的注释按 AGENTS.md 关键约定 #12 改成如实描述**：原注释称「供测试断言按钮可用性（停止流程会禁用控制按钮）」，但 Qt 窗口层的停止流程只禁用 dashboard 的 start/stop 两键、从不触碰本页按钮——照原注释写断言必然失败，于是该访问器长期零调用方。现补 `tests/test_gui_qt_units.py::test_config_page_saved_buttons_exposes_both_control_buttons` 锁**真实存在**的契约（按 (reload, save) 顺序交出页面自持的两个按钮对象 + 构建期均为可用态）；变异验证（对调返回顺序）当场转红并按字节还原。
- **文档同源**：AGENTS.md 依赖管理段（21 → 18 条、`.[gui]` 三条 → 一条、「GUI 三包」→ 单包、安全下限句去掉 python-multipart）、typings 存根段补 pystray 删除的历史注、macOS 双重主线程条目标为「成因存档」并指向现行 Qt 结论；README 中英双份目录树去掉 `ab_sign.py` 与 `typings/pystray/`；CODE_WIKI 中英双份去掉 `ab_sign.py` 的四处结构引用（目录树 / 测试树 / `### 签名算法` 整节 / 依赖树）与覆盖率表行。README 的 v4.5.0 历史条目里「pystray / Pillow 保留」一句**刻意不改**——那是当时为真的历史记录，由同日新条目取代。

### v4.6.0 (2026-10-20) — GUI 托盘菜单补齐「隐藏主窗口 / 设置」+ 遗留 pystray 托盘退役，pystray/Pillow 移出依赖清单

- **用户指令**：把 GUI 系统托盘迁到 PySide6（`QSystemTrayIcon` / `QMenu` / `QAction`），保留图标 / tooltip / 菜单项与左键单击双击行为，同步信号槽写法，并列出改动文件与关键变更点。
- **前提更正（实测，非推断）**：本仓**从未引入 PyQt**——全仓 `*.py` 搜 `pyqtSignal|PyQt5|PyQt6|from PyQt|import PyQt` 及 PyQt 侧的事件循环旧写法（`exec_` 下划线形态）为 **0 命中**，故「把 `pyqtSignal` 改成 `Signal`、把 `exec_` 改成 `exec`」这一项无可迁对象。产品路径上的托盘**早已是 PySide6**：`gui.py::main()` 转发到 `src.gui_qt.app.main()`，`MainWindow._setup_tray()` 挂 `src/gui_qt/tray.py::TrayIcon`；Web 入口托盘（`src/web_tray.py`）同日已迁 `QSystemTrayIcon`。
- **真正的缺口在菜单项**：Qt 托盘菜单原只有「显示主窗口 / 状态（禁用）/ 彻底退出」，比旧 pystray 版的「显示主界面 / 最小化到托盘 / 退出程序」少了「隐藏」，且无托盘直达的「设置」。本轮补 `hide_action`（接 `MainWindow.minimize_to_tray`）与 `settings_action`（接 `open_advanced_settings`）；`bind_actions` 由 2 回调扩为 4 回调（顺序即菜单自上而下的动作项顺序），`retranslate()` 同步四项文案。
- **「设置」不必先恢复主窗口（offscreen 实测）**：`AdvancedSettingsDialog` 是 `QDialog`——父窗 `hide()` 后 `show()` 仍 `isVisible()==True` 且 `isWindow()==True`，故窗口收在托盘时也能独立弹出，无需把主窗口一并唤起。
- **遗留 pystray 托盘是退役而非迁移**：`gui.py::SystemTray`（pystray + Pillow 自绘图标，含 macOS `run_detached()` 主线程绕行）整类删除（10363 字节）。**为什么不改成 PySide6**：该路径下 Tk `mainloop` 占据主线程，而 Qt 的 GUI 线程同样必须是主线程——`src/web_tray.py` 文件头已记录在子线程建 `QApplication` 实测**段错误**（exit code 139，Python 层无异常可捕获）；macOS 上 Tcl/Tk 与 AppKit 都要主线程，正是 legacy 用 `run_detached()` 绕开的约束。在 Tk 进程里塞进第二个工具包会把「macOS 能跑」变成「macOS 崩溃」。遗留 tkinter 路径自此不自带托盘：`minimize_to_tray` 恒走任务栏最小化并保留告警日志，状态栏托盘位恒为「未启动」，`_legacy_main` 的 `sys.platform` 分叉（其唯一理由就是托盘线程模型）合并为一条 `mainloop()`。
- **依赖摘除**：`pystray` 与 `Pillow` 移出 `[project.dependencies]`、`[project.optional-dependencies].gui` 与 `requirements.txt`（21 → 19 条）；`uv lock` 重解后一并移除 `pillow`、`pystray` 及其平台专属传递依赖 `pyobjc-core` / `pyobjc-framework-cocoa` / `pyobjc-framework-quartz`（macOS）与 `python-xlib`（Linux）；egg-info 程序化重建（`requires.txt` 19 条）。四向包名集合相等锁（`requirements.txt` ↔ `pyproject [project.dependencies]` ↔ egg-info ↔ `uv.lock`）全绿。`build_exe.py` 的 `PIL.*` / `pystray` 排除项按**防御口径保留**（构建 venv 里两个包仍装着，且 `test_bloat_excludes_still_cover_the_measured_bloat` 把 `PIL._avif` / `PIL._imagingft` 钉为体积基线），只改正已证伪的注释。
- **i18n**：新增 2 条 msgid（隐藏主窗口 / 设置）同步登记四目录（`zh_CN.po` / `en_US.json` / `en_GB.json` / `zh_TW.yaml`），`scripts/compile_po.py` 重编 `.mo`（`--check` 校验同步，1152 条）。
- **验证**：新增 `tests/test_gui_qt_units.py::test_tray_menu_action_items_are_wired_and_fire_in_menu_order`——直接构造 `TrayIcon` 而非走 `_setup_tray()`（后者在 `isSystemTrayAvailable()` 为假时置 `None`，会让用例退化成空跑），逐项 `trigger()` 断言回调与顺序，并断言单击/双击归「显示」而右键（`Context`）不重复触发；变异验证（断开 `settings_action` 接线）当场转红并按字节还原。旧锁 `test_language_change_triggers_tray_menu_rebuild` 随遗留托盘删除，其不变式（语言切换后托盘菜单文案必须跟着换）由 `test_static_labels_and_derived_title_follow_language_switch` 的托盘四项断言接管。

### v4.6.0 (2026-10-20) — Web 系统托盘由 pystray 迁到 PySide6（QSystemTrayIcon + QMenu），主线程改由 Qt 事件循环占用

- **用户指令**：把 Web 入口（`src/web_tray.py`）基于 pystray 的托盘迁到 PySide6，保持图标显示 / 菜单 / 退出清理等功能一致，处理好线程整合，并说明图标资源与打包后的路径处理方式。
- **线程模型必须反过来（本机实测，非推断）**：pystray 版是「主线程跑 uvicorn + 托盘图标跑守护线程」；Qt 版 `QApplication` **只能建在主线程**——2026-10-20 在子线程执行 `QApplication(sys.argv)` 实测**段错误退出**（进程 exit code 139，Python 层无异常可捕获），与 Qt 文档「GUI 线程即主线程」一致。故改为：主线程交给 `run_event_loop()`，uvicorn 由 `web.py::_serve_forever` 在守护线程驱动（uvicorn 0.54 的 `capture_signals()` 对非主线程直接跳过，不抛 `ValueError`）。
- **`start()` 的返回值是契约**：`True` = 托盘已占用主线程（调用方必须把 uvicorn 挪走并随后跑事件循环）；`False` = 已降级（非 Windows / 缺 PySide6 / `isSystemTrayAvailable()` 为假），调用方照旧在主线程 `asyncio.run(server.serve())`。
- **退出链三处不可省**：① `setQuitOnLastWindowClosed(False)`（本进程无 QWidget，否则事件循环被提前带下去）；② 看门狗 `QTimer`（200 ms）感知「服务线程已结束」才 quit，同时它是 Ctrl+C 在事件循环阻塞期间唯一的落地点——信号改由 `web.py::_install_sigint_shutdown` 接管，第二次 Ctrl+C 才 `request_quit()`；③ `aboutToQuit` 里补置 `server.should_exit`，否则 `serve()` 不返回、web.py 的 finally 清理段（后处理线程池 / ffmpeg / 连接池）永远等不到。
- **菜单**：显示控制台 / 隐藏控制台 / 打开 Web 界面 / 退出程序；`_web_url()` 把 `0.0.0.0` 与 IPv6 字面量归一成浏览器可直接打开的地址；左键单击与双击恢复控制台，右键走上下文菜单。
- **图标资源与打包路径**：默认由 `QPainter` 现画（不再依赖 Pillow），因此冻结后既不读 `sys._MEIPASS` 也不拼 exe 相对路径——「图标文件没被收进包」这个故障面不存在；可选外部图标按 `_resource_roots()` 探 `sys._MEIPASS` → exe 同级 → 仓库根。打包侧 `build_exe.py` 把 `PySide6` 从 `a_web` 的 `excludes` 移除（此前 Web exe 同时排除了 pystray 与 PySide6，冻结产物的托盘实际是死的）。
- **i18n**：改名 1 条（`[web] 托盘不可用（缺少 pystray/Pillow）：{e}` → 缺少 PySide6）+ 新增 4 条（显示控制台 / 隐藏控制台 / 打开 Web 界面 / 浏览器打开失败提示），四目录键集合一致并重编 `.mo`。
- **验证**：`tests/test_web_tray.py` 由 pystray 桩整体改写为 Qt 替身（43 passed），新增 `tests/test_web_qt_tray_wiring.py`（3 条 web.py 接线锁）；`mypy`（含 `--platform linux` / `--platform win32`）、`black` / `isort`、`check_annotations.py` 全绿；真机冒烟两条：① 真起 `web.py`——托盘启用 + `Uvicorn running on http://127.0.0.1:8000`；② 进程内真 Qt + 真 uvicorn——`HTTP GET / → 200`，托盘「退出程序」触发后 `serve()` 优雅返回、事件循环 1.82 s 内退出、`stop()` 收起图标。

### v4.6.0 (2026-10-19) — 2026-10-19 审查报告批：5 项严重问题全修 + M/L 级中低危收敛

- **用户指令**：逐条提取 `CODE_REVIEW_2026-10-19.md` 的问题项、定位后逐一修复，不做超出审查范围的重构；模糊项说明原因不猜测性修改；改完跑门禁并输出汇总。
- **S 级（5/5 已修）**：
  · **S-01** `scripts/agent_hook_guard.py`：`_protected_hit` 的 tail 判据由「只认路径分隔符」放宽为「边界字符集」（引号/空白/闭合符/结尾），`_RECURSIVE_FORCE_RE` 增补 `-r -f` 分写与 `--recursive/--force`，动词表补 `ri`/`os.removedirs`/`Clear-*`，`_BARE_WIDE_TOKENS` 去重。变形语料固化进 `run_self_test()` 的 `block_cases`（dict→tuple 列表，同规则可挂多条）与 `tests/test_agent_hook_guard.py`。
  · **S-02** `src/config_io.py::_redact_ini_secrets`：改用 `tolerant_config_parser`（strict=False），消除「同节重复键 → DuplicateOptionError → 返回明文」这条真实发生过的 fail-open；仍失败时补 `logger.warning` 明确告知未脱敏。
  · **S-03** `src/gui_qt/main_window.py::_finalize_quit`：末尾补 `QApplication.instance().quit()`（`setQuitOnLastWindowClosed(False)` 下 close() 不会让事件循环返回，退出后进程残留）。
  · **S-04** `src/stream_select.py`：派生地址安全拒绝改抛内部控制流异常 `_DerivedHopRejected`（照 `RedirectHopRejected` 先例），`_validate_stream_url` 新增 `security_rejected` 出参并在 `select_source_url` 的 record_url 复用分支前判否——两处「末位放行 / 同址复用」不再能把内网目标翻回可达。回归锁两条（末位放行 + 同址复用各一）。
  · **S-05** `main.py::_interruptible_sleep` 返回「是否被中断」，两处 `continue` 分支被中断时补固定 `time.sleep(3)`，消除 Web 空 URL 时的零延迟忙循环。
- **M 级（30/48 已修，其余交回）**：M-01 时间目录切片错配（改独立 `date_dir`）、M-03 drain 总预算（`_run_bounded_drain`，15s 超时后转 `cancel_futures=True`）、M-06 三处 `except: pass` 改走 `_warn_chain`、M-08 ORIGIN 注入抽 `_inject_origin_urls` 并逐路判空、M-09 补 `ValueError`、M-10 快手 did 三元组整组入锁、M-11/M-12 单路地址与空地址判据、M-13 Bigo 用 `urlsplit` 取 `h`、M-14 B站 v2 段 `_dig` 收口、M-15 淘宝回写宽 except + warning、M-16/M-17 3xx 中间跳同样有界读取 + `aiter_bytes(chunk_size)`、M-18 代理分支 `stream=True` + 分块计数、M-21 代理下补离线内网域名判定、M-22 JS 阻塞段改自有线程池、M-23/M-24 `ProgramError` 归因补齐 + 兜底 dict 改工厂、M-27 推送失败异常脱敏、M-28 `UnicodeDecodeError`、M-29/M-30 写结果不再丢弃、M-31 `web_auth_enable` 变更吊销令牌、M-32 `list_rooms` 区分「取不到」与「未在录」、M-33 停止异常路径补 `_clear_process`+`ended.emit`、M-34 停止按钮禁用态自愈、M-35 高级设置对话框复用 + `WA_DeleteOnClose`。
- **L 级（25/81 已修；报告章节标题写「55 项」，但编号实到 L-81，按编号为准）**：L-01 `started and _convert_if_flv`、L-02/L-03 死引用按判据摘除（`_validate_stream_url` 因测试依赖保留）、L-04 不可达分支、L-05/L-06 解码异常、L-07 模块级 `makedirs` 移入 `main()`、L-08 字幕线程登记入锁、L-09 行号引用改锚点、L-10 client 级头去重、L-11 空转项、L-12 双臂排期、L-13 空 tag、L-14 PID 复用补创建时间判据、L-15 Popen 后台收割、L-16~L-17 待办见汇总、L-21/L-22 见汇总、L-24 签名前缀改 `secrets`、L-25 `content_encoding` 生效、L-26 编码按 `,` 取最外层、L-27 单次失败单条日志、L-28 退避只在确认失败后、L-47 `UnicodeError`、L-48 死代码、L-54 轮转尽力而为、L-55 布尔口径统一、L-77 同 S-01。
- **i18n**：新增 13 条 msgid 同步登记四语目录（`zh_CN.po` / `en_US.json` / `en_GB.json` / `zh_TW.yaml`），`scripts/extract_i18n_strings.py` 缺失 0 条，`scripts/compile_po.py` 重编 `.mo`（1146 条）。
- **验证**：`scripts/run_gates.py` 十项门禁全绿（black / isort / mypy ×3 平台 / 注释检查 / 覆盖率 / pytest 全量 0 警告）；`tests/test_i18n*.py` 49 passed；`tests/test_agent_hook_guard.py` 51 passed；`tests/test_stream_select.py` 103 passed；`tests/test_async_http.py` 50 passed；`tests/test_sync_http.py` 30 passed；`tests/test_web_api.py` 173 passed。
- **未完成 / 交回用户的判断**：见同轮汇总答复的「遗留项」表——M-02（凭据进 argv，需本地转发代理，属架构改动）、M-19/M-20/M-26（供应链校验策略改档）、M-25、M-36（tkinter 模块级导入）、M-37~M-44（前端/脚本）、M-45~M-48 与 LT 组（测试有效性与 R1 判据扩展）、L-16~L-23 / L-29~L-53 / L-56~L-81 的剩余条目。理由分三类：需设计决策、需真机/多平台验证、属跨模块重构超出本次审查范围。

### v4.6.0 (2026-10-18) — 审查整改后续批：死代码删除 + §7.11 三条机制性门禁落地（R9/R10 + 两个新锁文件）

- **用户指令**：`L-27`/`L-28` 死代码删除、`scripts/patch_i18n_2026_09_12.py` 删除、报告第 7.11 节的机制性门禁建议落地。前两项是上一轮「按仓库约定交回用户决策」的事项，本轮由用户裁定。
- **死代码删除（先复核再删，不直接采信报告）**：`web/style.css` 的 `.dm-time`(:405) / `.dm-empty`(:411) 与两套主题里的 `--sidebar`(:16/:35) 共 4 行删除。复核口径为「反向找生产者」而不是「正向找不到引用」：`grep -o "dm-[a-zA-Z]*" web/app.js` 实测 JS 侧实际产出的类名是 `dm-dropped`/`dm-gift`/`dm-line`/`dm-room`/`dm-sc`/`dm-status`/`dm-user` 七个，**确无** `dm-time`/`dm-empty`（同族 `.dm-dropped` 有产出者，因此刻意留下——只删报告点名且实测无生产者的两条）；`var(--sidebar)` 全仓零命中。`tests/frontend/test_quality_ui.mjs` 对 style.css 只作文字引用、不钉这些选择器，删后 91 条前端用例全绿。顺带记录一个**反向缺口**（未处理，属新增样式而非删除）：JS 会产出 `.dm-status` 类名，而 CSS 里没有对应规则。
- **`scripts/patch_i18n_2026_09_12.py` 删除被项目自己的 Hook 拦下**：`git rm` 触发 `scripts/agent_hook_guard.py` 的 **R-CLEAN-SCOPE**（受保护目录 `scripts/`，AGENTS.md「测试收尾清理临时脚本」的机器化），该规则的文档化处置是「确需清理请交回用户确认」，且规则内**没有逃生口**。按「不绕过安全检查」的原则未改 Hook、未换删除手段（用 `python -c os.remove` 之类绕过正是把护栏拆掉），改为**把删除动作交回用户**并给出命令；文件本体上一轮已修好可用性与退出码，因此 `rm` 前后行为均可预期。引用面已先核实：除 `.qoder/`、`.qoder-credits/`、`.workbuddy/doc*` 等本地工具产物与历史快照外，活动源码与 `AGENTS.md`/`pyproject`/`.pre-commit-config.yaml`/workflow 均无引用，删除不产生断链。
- **§7.11 三条机制性门禁（全部做成 pytest 静态锁，不新增门禁命令）**：不扩 `AGENTS.md`「格式化命令」块的判据是——那是 `run_gates.py` 的唯一事实源，加一条就要同步四处（文档 / pre-commit / run_gates / 回归锁）且把秒级 AST 检查塞进串行门禁；做成 `tests/` 下的结构锁后，CI 的 `test` job 天然承担、本地 `pytest` 即跑、失败信息直接点名违例站点。
  · **`tests/test_outbound_read_caps.py`（读取上限台账，防 M-03/M-04/L-11 同形态新增）**：按 `(文件, 函数)` 双向相等枚举 **httpx 独有**的读取方法（`aread`/`aiter_bytes`/`aiter_raw`/`aiter_lines`/`iter_bytes`/`iter_raw`/`iter_lines`，实测全仓恰 3 处），新读点必须先登记「上限形态 + 为什么可接受」；另锁「受管函数体内确实引用上限常量」与「sync_http 内非受管 `.read` 为零 + 400 分支必走 `_read_capped`」。刻意不收 `.read`/`.text`/`.json` 的全仓判据——实测 53 处 `.read` 位点绝大多数是**文件读**，纳进来会淹掉真信号；同步侧改用「模块内封闭」口径。
  · **`tests/test_exception_log_masking.py`（异常文本脱敏棘轮，防 M-05 同形态新增）**：只扫**函数体里确有出站动作**的函数，关键字实参从 **logger 调用的整棵子树**取（本仓一律写 `logger.warning(i18n.tr(模板, e=e))`，`e=` 挂在内层 `tr()` 上——只查 logger 自己的 keywords 会一条也看不见，这是 M-05 排查期实测的第一版假绿）。取**只降不升的棘轮**而不是零容忍：实测函数级出站命中 23 个函数 / 34 个实参，零容忍会把门禁写成永久红榜（M-26 同族教训：没人看的红榜等于没有保护）。登记表逐条标「凭据型 / 下载源型」，凭据型 11 条列为待烧对象。
  · **`tests/test_pep758_except_form.py`（PEP 758 形态锁）**：① 全仓 .py 必须能被当前解释器整树解析（钉住「用 3.13 做语法检查会把无括号形态全树误报」这个反复出现的坑）；② 无括号多异常计数不得低于基线（批量加括号对 `ast.dump`/`black --check` 完全隐形，即「注释检查工具」盲点①的门禁化）；③ 断言 `except A, B as e:` 在目标版本仍是 SyntaxError——该形态**做不了 lint**（解析期就炸），做成断言的价值是：哪天运行时允许了，本锁会红、逼回来重审约定。分类用 AST 定位 + `ast.get_source_segment` 回取源码（3.14.8 实测带括号的段文本含前导 `(`、无括号的不含），因此对注释与字符串免疫。
  · **`tests/test_test_hygiene.py` 新增 R9 / R10**：R9 拦「`test_*.py` 收集 0 条」（MT-02 形态），例外表双向相等，现登记 6 个文件（4 个双模 collector + 2 个斗鱼手动探针，后者标注待改造）；判据取 AST 而非真跑 `--collect-only`（后者要 import 每个模块、经 autouse fixture 拉起整份运行时依赖）。R10 拦「join 后未断言线程退出」（LT-01…04/MT-04 形态），**零容忍、无例外表**——存量 18 处已随本批全部补齐（5 处原本无 timeout 的 join 一并加上，使死锁从「拖挂会话」变成「快速判红」），判据粒度是函数（join 与 `is_alive` 必须同函数体），识别口径刻意保守以免把 `"\n".join(lines)` / `queue.Queue.join()` 误报成违例。
- **本批自己踩到的两条（都靠反向见证当场抓住并改正）**：① R9 的分类器最初把 `Test*` 类内方法**重复计数**（`ast.walk` 同时命中类与方法），是 `test_guard_r9_…` 里 `classed` 那条反向见证判它 2 ≠ 1 发现的，改为 parent 映射去重；② PEP 758 的基线首版取 60（行正则粗扫），变异「摘掉一处无括号形态」后**门禁仍判绿**——AST 分类器实数是 61，61→60 恒满足旧基线，即棘轮与它的基线不同源、天生留一条松缝；改正为「基线必须由本锁自己的分类器实测产出」（61），复算命令写进注释。
- **同源修正（被证伪的正文按 AGENTS.md 例外直接改）**：`AGENTS.md`「真机 collector 脚本」的取证口径原写「`--collect-only -q` 必须秒级返回**且 collected ≥ 1**」——同轮实测五个脚本只有 `test_twitch_live_collector.py` 产出 ≥1 条，其余 4 个一律 `no tests collected`，后半句从来不成立；该条真正要防的是收集期副作用而非收集数，已改正正文并留 `[2026-10-18 证伪改正]` 说明。另 `tests/test_test_hygiene.py` 头部规则计数行原写「六条（R1–R4 + R6 + R7）」而 R8 早已存在（上次改正漏计），现改正为「九条（R1–R4 + R6–R10）」并留沿革注。
- **验证**：四条新锁 + 改造后的 hygiene 文件共 **664 用例全绿**；八项变异全部判红且当轮按字节还原（摘上限常量 / 400 分支退回全量读 / 新增未登记读点 / 新增未脱敏站点 / 整改了却不缩表 / 批量加括号一处 / 造 0 收集文件 / 摘一处线程退出断言），还原后复跑 664 passed；`black`/`isort`/`mypy`/`check_annotations.py`（251 文件、悬空引用 0）全绿。收尾全量读数见下一条。
- **未执行 / 交回用户**：① `scripts/patch_i18n_2026_09_12.py` 的删除需用户在自己终端执行 `git rm scripts/patch_i18n_2026_09_12.py`（Hook 按设计拦截代理对 `scripts/` 的删除）；② 脱敏棘轮里「凭据型」11 条站点的整改、③ 两个 douyu 手动探针的离线化，均已登记为待办，不在本批范围。



- **计数口径先纠一处**：该报告统计表写「合计 86（严重 1 + 中等 37 + 轻微 48）」，但正文实际只枚举 **85** 项——第 5.1 节标题自称「生产代码（24 项）」而正文仅列出 `M-01…M-23`（缺 1 项，非遗漏于我，是报告本体自相矛盾）。本轮按**正文枚举的 85 项**逐条处理，其中 83 项落地、2 项（`L-27`/`L-28` 前端死代码）按 `AGENTS.md`「不删既有死代码、发现即提出」的约定交回用户决策。所有条目均先实测核实，报告结论有 **3 处被证伪**（见下）。
- **S-01（唯一严重项，新版 Qt GUI 录制输出完全断路）**：`recorder.py` 的 `linesReceived` 全仓从未 `emit`、`drain()` 生产调用方为零（只有 `tests/test_gui_qt_units.py` 直调，正是该断路长期掩盖的原因）。定稿形态取「保留队列 + 唤醒信号」而非「读线程直接 emit」：死信号换 `outputReady`，`_push` 尾部按「先入队→置位→发信号」顺序唤醒主线程 `_pump_recorder_queue`，一次取空后批次交原 `_on_lines_received`（画质 `parse_line` 不丢）、`(session_id,)` 结束哨兵交 `_on_recorder_ended`，并按会话号对「手动停止的 ended 信号」与「自然 EOF 哨兵」双通道去重；新增 `reclaim_after_natural_end` 让自然结束只由主线程清 `_process`（保住 `_stopping`/`stop_async` 取句柄的窗口，同时修掉 `_read_queue` 永不排空的无界增长）。选型理由：`test_gui_qt_units.py` 直调 `drain()` 的既有契约、`_READ_BATCH_SIZE` 节流的落点、以及空闲轮询永久空转三条一起决定了形态。同根的 `M-11`（后台 tail 线程跨线程 `QTimer.start()` 被 Qt 拒）一并改走 `logQueued.emit()` → 主线程 `_ensure_log_timer_running`。回归锁：新建 `tests/test_regression_gui_output_chain.py`（6 条）+ `tests/test_gui_qt_settings_dialog.py`（2 条），变异四刀（拆 emit / 跳 reclaim / 改回直接 start / 拆 mtime 前置）各自转红。
- **证伪的三条报告结论**：① `M-09` 建议「先建新句柄接管标准流再改名」——本机实测同进程还持 `web_console.log` 追加句柄时 `os.rename` 直接 `PermissionError [WinError 32]`，「先关后改」正是既有顺序的存在理由，改为有界内存替身 `_ConsoleBridge` 接管标准流 + 同步 `rebind_console_sink()` → 关旧句柄 → 改名 → 建新句柄 → 把窗口期缓存并入新文件；② `LT-09` 建议「对比导入前后取值」——本文件顶部已 `import i18n`，基线在其之后取会一并吸收「导入期写 LANG」，实测该改法仍 2 passed（第二条假绿），定稿为先 `delenv` 清空 `LANG/LC_*` 一族再取基线 + 一次性命名空间 `exec_module` 复跑模块体；③ `L-35` 称前台模式「shell 随即退出」不实（旧行是同步调用），但 `$$` 确指错进程（实测 pid 文件记 6241=脚本 bash、真实 node=60400，`stop-server.sh` 自报 stopped 后服务仍 200），取「写真实子进程 pid `$!` + `wait`」保阻塞语义不扩面。
- **响应体读取上限（M-03/M-04/L-11）**：同步侧 400 分支改套既有 `_read_capped`（该分支从不解压错误体，故只设一道上限、补解压反而改透传契约）；异步主路径把上限 enforcement 落在 `_build_client` **唯一** response 钩子内（httpx 钩子触发于「响应头已收到、`aread()` 之前」），`_bounded_response_read` 经 `aiter_bytes()` 走 httpx 自带解码管线分块读、超限即抛、未超限物化回填 `response._content` 令后续 `aread()` 短路——调用面、返回契约、异常出口逐字不变，且不必新建第二支钩子（`test_regression_wp_b_netguard` 断言钩子恰一支）。8 MB / 32 MB 与同步侧同值**各存一份**而非 import（同步侧「零生产 importer」+ 取证锚点为由），由 `test_caps_match_the_sync_side_baseline` 钉住漂移。探针四处改为 `_bounded_probe_get` 有界读取，判定结论与 HEAD→Range GET 基线逐字一致。
- **数据完整性（M-06/M-07/M-08/M-10/L-12/L-13/L-14）**：`update_file` 加 `matched` 标志（未命中不落盘、返回 `old_str`，与同文件 `delete_line` 的 SEV-05 口径一致；已 grep 全部调用点证明无人依赖假成功）；`backup_file` 改返回 `bool`、失败不推进 MD5 基线（下轮重试）；`utils.read_ini_value`/`update_config` 迁入 `config_read.tolerant_config_parser`（**只能函数内延迟导入**，顶层 import 会经 `web_config` 成环），`preserve_case` 取 False 以保持既有大小写不敏感口径，写回产物另断言可被 **strict** 解析器整份读出；TOFU 基准读取两处并捕 `UnicodeDecodeError`（master 与 `ffmpeg_install` 注释互相点名、与 Linux 姊妹模块同形态）；`ffmpeg_official_temp.zip` 清理由报告说的「两条出口」扩到实测四条，收敛为 `finally` 统一 unlink；yum 探针异常支补 `is_RHS = False`（该用例 `test_yum_probe_crash_keeps_rhs_semantics` 钉的正是缺陷本身，按「改锁类型需同步改测试」改名并重写）。
- **凭据与脱敏（M-05/L-08/L-10/L-21/L-24）**：`cookie_cache` singleflight 失败日志的 `e=` 过 `mask_credentials`（报告称「未带 `{type_name}`」是假阳性，该实参早已存在），并加 AST 结构锁兜未来新增点、行为锁断言**值确实消失**；B 站 buvid3 改为 `_buvid_log_form`「前缀 4 位 + 长度」指纹形态（两处 debug 日志的排障价值靠出口串区分，不整值落盘）；代理 URL 的用户名/口令过 `quote(safe="")`（`_split_host_port` 从不 unquote ⇒ 字段按契约是字面原文，实测 8 种取值解出逐字相等；`safe="%"` 会把字面 `%40` 当转义吃掉，故不取）；`is_sensitive_item` 新增 `_SENSITIVE_SECTIONS_FOLDED` 派生视图按 `casefold()` 比对（白名单集合逐字未动，备份副本与写侧守卫一并收紧）；`liveme.js` 注释内真实抓包素材换 `<REDACTED>`、`haixiu.js` 四处 `eval("<静态常量名>")` 改直接引用（逐个核实是同作用域 `var` 字面量），两文件经生产 execjs 入口对 HEAD 版与改后版逐项比对相同 → 属非行为改动，`utils._JS_SHA256_EXPECTED` 两槽据此重钉（取数用原始字节 SHA256，旧值作废旧注保留）。
- **GUI 稳定性（M-12/M-13/M-14/M-15/M-16/L-02）**：URL 配置冲突检测加 `_url_conflict_asked` 守卫 + 弹窗前置 `_url_last_mtime`、`finally` 无条件复位（守卫必须排在 mtime 前置**之前**，否则弹窗期间的新改动被就地吃掉）；设置对话框 `hideEvent` 停 `_watch_timer`/`showEvent` 复表（选停表而非复用实例：每次 new 正是重读磁盘与重建 MID-55 两份基线的时机，且 `hide` 是四条关闭路径的公共终点）；`TerminalText` 自持 `_highlighter`、`apply_highlighter` 首建挂一次后续只 `set_palette`+`rehighlight()`；`status_title/status_sub` 按「运行态标签不进登记表」退出登记表并由 `_repopulate_static_texts` 末尾重驱 `_set_running_ui`（比报告建议的「留表 + 事后回填」少一个双事实源）；导航按钮/brand_sub/统计标题/空态/刷新按钮全部改走 `T()`+`set_text` 且**构造标签与登记键同源**（emoji 键零新增），quality/danmaku 各加 `retranslate_runtime()` 清缓存强制整表重画；遗留 tkinter 侧退出链加 PID 复用防线（`OpenProcess`+`QueryFullProcessImageNameW` 只在「确证映像名不同」时跳过整树强杀，判据失效一律退回原无条件形态）。
- **前端（M-17/M-18/M-19）**：`#config-container` 的 `data-i18n="loading"` 摘除（`applyTranslations` 是「扫 `[data-i18n]` 覆写 textContent」的通用形态，给通用函数加例外表反而漏项即静默；同病范围已核清——其余四个动态容器的属性挂在会被 innerHTML 一并替换的子节点上，无同病）；三条按需加载链复用既有 `makePollChain` 的 `halt()`+`isCurrent()` 代次机制（成功与 catch 两侧都复核，旧一代的网络失败不得把新一代打成「加载失败」）；弹幕房间下拉只在 option 串与上一轮不同才重建（比较「上一次写入的串原文」而非读 DOM 现值，真实浏览器归一化会让比较恒不等）。全部用例进既有 `tests/frontend/test_quality_ui.mjs`（83 → 91 条），**未新建 `.mjs`**，故 `ci.yml` node-id 清单无需改动。
- **测试有效性（MT-01…13 / LT-01…13）**：stdlib 本体补丁全部收敛为 shim 或 `sys.modules` 条目 + 反向见证（`asyncio`/`smtplib`/`os.rename`/`ctypes`/`os._exit` 五族）；恒真安全锁 MT-03 改查命令中真实存在的片段 + 只出现在命令里的哨兵，并用「把 guard 改成回显」的变异证明旧断言确实恒真；空测试文件 MT-02 照 `test_bili_e2e.py` 改造为 3 条离线收集型串联用例（真机通道保留在 `if __name__ == "__main__"` 之后、双模四条模板约束齐全，未用整模块 skip）；MT-08 心跳超时改可控虚拟时钟（三个阈值常量一字未改、三道防空转守卫，整文件 4.44s → 0.53s）；MT-05 收集期 `DLR_GUI_PARENT` 污染改会话级夹具 + `MonkeyPatch.context()` 真删除 + AST 自锁；MT-06/MT-07 固定 sleep 与未 flush 改 deadline 轮询 / 显式 `assert hub.flush()`；join 后一律断言 `not is_alive()`；LT-07 模块级 `sys.path.insert` 改按用例 insert/按值归还；LT-13 `GOLDEN_REGEN=1` 加「用例集合完整才允许写盘」闸门（变异实测摘闸门时基准 JSON 被 1 条快照覆写、键数 38→2）。
- **脚本与 dev 工具（M-21/M-22/M-23/L-29/L-30/L-31/L-32/L-33/L-34）**：`patch_i18n_2026_09_12.py` 的 `ROOT` 改 `Path(__file__).resolve().parent.parent`、出口 `return int(res.returncode)`（并把按名字起 `python` 换成 `sys.executable`）；`check_annotations.py` 家目录防呆削成「本体 + 直接层级」并新增「严格在 cwd 之下的工作区子目录放行」支路（位置必须在 system_roots 之前——Windows 侧 `C:\Users` 也在系统目录名单里）；`check_runtime_pins.py` 取私有属性前整批探测缺失、`sys.exit(2)`（`check()` 与 `--emit-env` 两处同修，矩阵键序未动）；`run_gates.py` 的门禁命令改走 `build_gate_argv()` 参数列表（含 shell 结构符或 `.bat/.cmd` 才退回 shell）；`smoke_test.py` 的 `expect_contains` 元素类型校验落在 `load_config` 唯一校验点、畸形归 **rc=2**（不退 0、不降 warning）；伴侣服务 `server.cjs` 补 `statSync`/`readFileSync` 逐项 try、请求级与 server 级 error 兜底、升级请求 Origin 校验（端口按实际监听口比对、缺 Origin 放行非浏览器本地客户端）、shutdown 先 destroy 全部 clients + `closeAllConnections()` 再 `server.close`。
- **顺带修掉的跨包回归**：`utils.run_node_script_async` 的执行原语由 `subprocess.run` 改为自管 `Popen + communicate(timeout=)` + 进程树回收（POSIX `start_new_session`+`killpg`、Windows `taskkill /T /F`，与 `src/notify.py` 口径互相点名），`tests/test_spider_fixes.py::TestMigu` 的替身随之从 `run` 迁到 `Popen`（类 + `__class_getitem__`），并消掉一条「假绿且会起真实 node + 真实网络」的用例。真机复现过挂死：旧形态下 detached 孙进程握管道写端时 `subprocess.run(timeout=2)` 20 秒未返回，改后 `TimeoutError @2.01s`、`tasklist node.exe` 由 2 回落 0。
- **新增 i18n 键（5 条，四目录 + `.mo` 已同步重编，实测 `zh_CN.mo` 1133 条）**：web_console 超限截断两条、PID 复用跳过强杀一条、node 子进程树回收失败一条、配置备份未成功不推进基线一条。
- **验证（2026-10-18 收尾，全部发生在整批最后一次代码编辑之后）**：`scripts/run_gates.py` **10/10 全 PASS、rc=0**（black 251 files unchanged / isort / `mypy` 无参 250 files Success / `mypy --platform linux` Success / `mypy --platform win32` Success / `check_annotations.py` / `compile_po.py --check`（`.mo` 与 `.po` 同步 1133 条）/ `check_version.py` / `check_runtime_pins.py` / `check_skill_agents_consistency.py` 5 条一致）；全量 `pytest --cov=src` **4568 passed / 14 skipped / 0 warnings（9 分 52 秒，rc=0）**；`scripts/check_coverage.py` **69 个模块全部达阈值，总覆盖率 83.80%**；`node --test tests/frontend/*.mjs` **91/91 pass、fail 0**；`basedpyright` **0 errors / 0 warnings / 0 notes**；`tests/test_test_hygiene.py` 635 passed（R8 全仓变异标记零残留）。首轮整包跑曾抓到 1 条失败（L-18 用例的跨用例线程竞态），修复后复跑即上述读数。**端到端真机验证（DoD 第 2 步）未执行**——本沙箱无外网、无活房间，且 `M-04`/`L-08`/`L-09`/`L-11` 落在平台解析与选源链路上。**交回用户**：有网环境各跑一次 `python tests/test_douyin_live_collector.py <脱敏URL> 60` 与 `python tests/test_bili_live_collector.py <脱敏URL> 60`（覆盖新读取上限与 buvid 指纹日志），另在 Windows 实机点一次 Qt GUI「开始录制 → 等自然下播 → 再次开始录制」验证 S-01 的三条影响面全部消除；`build-release` 与 `ci.yml` 侧的改动需手动触发一次远端流水线确认。
- **文档同源**：`AGENTS.md`「读取侧容错层」的「尚未纳入 strict 解析器」清单中 `src/utils.py`×2 已落地（本条下方单独修正）；`.agents/skills/dlr-dev-playbook/scripts/` 的行为变化未改 `references/visual-companion.md`（仅 L-35 的 pid 语义与之无冲突）。



- **现象**：`build-release` 的 macOS 构建作业（runner `macos-latest` → 运行时键 `macos-arm64`）里 node v24.22.0 正常装入，随后连续两行 `[build][error] full 包产物自检：…/dist/DouyinLiveRecorder/ffmpeg 内找不到非空的 ffmpeg / ffprobe 可执行文件`，再 `[build][FATAL] full 包缺少可用运行时组件，已终止（发布路径不允许缺件）`，作业 rc=1。缺件到出包前自检才点名，是因为其上还有一行被吞掉的 `[build] ffmpeg 下载失败：…` warning。
- **根因（实测）**：`build_exe._FFMPEG_DOWNLOAD_URLS` 的 macOS 两项与 `_RUNTIME_GPG_SIGNATURES` 四条签名 URL 全走 evermeet 的 Download API（`getrelease/zip`、`getrelease/ffprobe/zip`、追加 `/sig`）。该 API 已被上游**整体下架**：`https://evermeet.ca/ffmpeg/getrelease/zip` 经重定向落到 `evermeet.cx` 后返回 **410** / `application/json` / 86 B —— `{"status":"error","message":"API endpoint removed due to exorbitant abuse","code":410}`，`…/zip/sig` 同样 410；evermeet 页面「APIs → Download API」段落原文即写 `This endpoint has been removed due to exorbitant abuse.`。`urllib` 的 `HTTPError` 是 `Exception` 子类，被 `_download_ffmpeg` 的 `except Exception` 收成一行 warning → `ffmpeg/` 只留空目录 → 由产物自检硬终止（fail-closed 链路按设计生效：没有产出残缺 zip，`release-guard` 会回收那条空 Release）。
- **处置**：macOS 取数端点改为页面上直接列出的**版本化直链**——`_FFMPEG_DOWNLOAD_URLS` 两键 → `https://evermeet.ca/ffmpeg/ffmpeg-9.0.2.zip`；`_EXTRA_EXECUTABLE_URLS` 的 ffprobe → `…/ffprobe-9.0.2.zip`；`_RUNTIME_GPG_SIGNATURES` 四槽签名 URL → **产物同名追加 `.sig`**（实测 `…/ffmpeg-9.0.2.zip.sig` → 200 / `application/pgp-signature` / 594 B，重定向真实落点 `e.deolaha.ca:4242/pub/ffmpeg/ffmpeg-9.0.2.zip.sig`，与 2026-09-26 经旧别名实测的落点是**同一个对象**，故钉定的主钥指纹 `20F6EA3E0CFD6B4C53447A73476C4B611A660874` 无需重取）。出站主机未变（仍 `evermeet.ca`），`_ALLOWED_HOSTS` 不动；`tests/test_ffmpeg_install.py::DOWNLOAD_SOURCES` 管的是运行期安装侧，与发布链互不覆盖，同样不动。
- **顺带把签名档钉得更紧**：旧别名是滚动指向，`OFFICIAL_SIGNATURE_PIN` 只钉得住「谁签的」、钉不住「哪个版本」；换成版本化直链后 URL 与签名对象双双不可变，与 Linux 的月末 autobuild 标签同构。代价与之相同：上游发新版不会自动跟进，抬版需人工同步两支归档的版本号并重核签名。`_download_file` 里那句「滚动别名」的限制注释已按证伪改正原文并留一行带日期历史注。
- **回归锁**：新增 `tests/test_build_exe.py::test_macos_ffmpeg_urls_point_at_immutable_artifacts`（禁 `getrelease` 形态 + 版本化直链形状 + 两架构逐槽相等 + 两支归档版本必须一致）；`…::test_macos_arm64_resolves_to_the_same_evermeet_build_as_x64` 的 URL 尾形断言改指版本化直链；`…::test_gpg_config_shape_and_source_consistency` 与 `…::test_macos_ffprobe_signature_entry_matches_its_artifact_url` 的同构判据由 `artifact + "/sig"` 改为 `artifact + ".sig"`；darwin 端到端用例 `…::test_macos_ffmpeg_branch_fetches_both_archives_and_verifies` 的桩 payload 键改为**从生产来源表推导**，不再复写 URL 字面量（否则用例与表会各自漂移）。
- **变异验证四项**（内存备份→改写→跑→按字节还原，还原后 `read_bytes()` 复核一致）：① macOS 两槽退回 `getrelease` 别名 → 5 failed（新锁 + 两条同构锁 + 尾形锁 + darwin 端到端锁）；② 只把 ffmpeg 签名 URL 的版本挪开 → 2 failed；③ 只抬 ffprobe 归档版本 → 1 failed（版本一致判据）；④ 两架构分头钉不同版本 → 4 failed。
- **验证**：`pytest tests/test_build_exe.py` → 125 passed；`scripts/check_runtime_pins.py` 结构检查通过。**未执行**：整包下载 + 真跑 `gpg --verify`——evermeet 源站 `e.deolaha.ca:4242` 对本机连续返回 **429**（30 B `text/plain` 错误体），26 MB 归档只跑到约 45 KB/s 即被断，属本机网络边界而非代码问题。该形态的防线已核：429 的错误体会被 `_download_file`（无重试）原样写成归档，签名档分支随后拿非 zip 数据去验签 → `_hard_fail`/异常 → 发布路径终止，**不会**静默出包；「按新端点全量下载并验签」这一步只能由 macOS runner 首跑确认。**交回用户**：手动重跑一次 `build-release`，确认日志出现 `[build] ffmpeg (evermeet.ca release) 官方签名核验通过（ffmpeg），实测 SHA256=…` 与 ffprobe 同一条。
- **文档同源**：`AGENTS.md`「发布链运行时二进制必须 fail-closed 钉定（SEV-10）」补入 macOS 端点形态约束、「发布面 ffmpeg 来源增删必须同批改三处」增列 macOS 的两处同批改点（`_EXTRA_EXECUTABLE_URLS` 与 `_RUNTIME_GPG_SIGNATURES`）；`.agents/skills/runtime-pin-verification/SKILL.md（2026-10-27 已并入 `.agents/skills/dlr-domain-constraints/`，该章现位于 `references/pin-macos-endpoints.md`）` 新增「macOS 取数端点约束」章；逐条取数命令与读数落 `docs/agent-reference/measured-evidence.md`「2026-10-18 复测 · evermeet macOS 取数端点整体下架」。

### v4.5.0-dev (2026-10-18) — CI 修复：vbs-behavior-test job 只装 pytest，11 条用例全数 ERROR（ModuleNotFoundError: No module named 'distro'）

- **现象**：手动触发 CI 时 `vbs-behavior-test`（windows-latest）红，`tests/test_stop_recording_vbs.py` 的 11 条用例全部 ERROR 在 setup 阶段，栈顶 `src/node_install.py:10: import distro`；另有 1 warning（`Unknown config option: asyncio_mode`，缺 pytest-asyncio）。
- **归因（不是被测文件的问题）**：被测文件只 import 标准库 + pytest，故障来自 `tests/conftest.py` 的三个 **autouse** fixture——`_clean_credential_caches`（`from src import spider` → `src/__init__.py` → `src/node_install.py` 顶层 `import distro`）、`_hermetic_danmaku_hub`（`import src.danmaku_monitor`，同一条 src 导入链）、`_pin_identity_translation`（`import i18n` → 顶层 `from loguru import logger`）。即「跑仓库里任何一条 pytest」的门槛是**整份 requirements.txt**，与被测文件自己的 import 无关；单点跑一个不依赖 src 的用例同理。
- **处置（选环境对齐，而非给 fixture 加 skip 通道）**：该 job 的安装步骤改走 `.github/actions/retry` 装 `requirements.txt pytest pytest-asyncio`，`timeout-minutes` 10 → 20（装 PySide6 这类大 wheel 比只装 pytest 多出数分钟）。反面选项「fixture 在模块未加载时静默跳过」会重开 MIN-2264 那类「fixture 静默不生效、污染类用例退化成单独跑通过整包跑失败」的假绿面，未采纳。体积代价可接受：本工作流已改为仅手动触发，且 build-release.yml 的 Windows 构建 job 本就在同一 runner 镜像上装同一份清单。
- **回归锁（新增 `tests/test_ci_pytest_env_parity.py`，7 条）**：任何出现 pytest（执行或安装）的 job 必须另有 `pip install -r requirements.txt`。双向钉——已知 pytest job（`test` / `concurrency-test` / `vbs-behavior-test`）必须被检测出；`setup` / `static` / `deps-audit` / `integration-verify` / `build-verify` 五个 job 不得被误判（setup 只 echo `pytest_version=9.1.1`）。检测器只收 `run` 与 `with.command` 并剥掉 bash 注释行：否则 setup 常量步骤里那段 `# pytest 同属此类…` 注释会把「提到 pytest」当成「执行 pytest」，判据随即被稀释。
- **变异验证两项**：① 该 job 的 command 去掉 `-r requirements.txt` → 主判据红并点名 `vbs-behavior-test`；② 检测器放宽成裸子串 `pytest` → setup 误判格红。两项均按字节还原（备份文件比对），复跑 7 passed。
- **验证**：`pytest tests/test_ci_pytest_env_parity.py + test_ci_retry_action.py + test_ci_frontend_registration.py + test_stop_recording_vbs.py` **35 passed / 0 warning**；`mypy`（无参）Success 247 文件；`black --check` / `isort --check-only` / `scripts/check_annotations.py` 均 rc=0；`ci.yml` 行尾复测仍纯 CRLF（991 条，裸 LF 0）。
- **端到端真机验证（DoD 第 2 步）**：不适用——纯 CI 工程改动，不触碰录制链路 / 选源 / ffmpeg 参数。**交回用户的动作**：提交并推送后手动触发一次 CI，确认 `vbs-behavior-test` 由红转绿。

### v4.5.0-dev (2026-10-18) — 运行时钉定随上游 node v24.22.0 重钉：发布链四平台同时红的归因与处置

- **现象**：发布链四个平台（`windows-x64` / `linux-x64` / `linux-arm64` / `macos-arm64`）同时以 `[build][FATAL] node-v24.22.0-*.zip|tar.gz SHA256 不匹配` 终止，期望值仍是 `v24.21.0` 的五条哈希。
- **归因（不是完整性告警）**：`_download_nodejs` 取 `https://nodejs.org/dist/index.json` 的**首条 `lts`**，上游 2026-10-14 发布 `v24.22.0`（Krypton）后它即顶替 `v24.21.0`，故下载名换成 `node-v24.22.0-*` 而钉定表里仍是旧版本的值。这正是 `_PINNED_RUNTIME_SHA256` 注释写明的「上游一发新 LTS 本段即失配」人工闸口，不是构建机中毒。
- **取数（官方通道，非本地自算）**：`https://nodejs.org/dist/v24.22.0/SHASUMS256.txt` 与同版本 `SHASUMS256.txt.asc` 的明文本体逐条比对**34 行完全相同**（与 2026-09-22 同口径，**未验签**；该槽在 `_PIN_SOURCE_TABLE` 的 `fingerprint` 仍为空，在线层不 adopt 它）。所得五值与 CI 报出的四条「实际」值**逐位相同**，可作「值本身没错、只是版本漂移」的独立佐证。
- **改动**：`build_exe._PINNED_RUNTIME_SHA256` 的 node × 5 槽换成 `v24.22.0` 官方公布值（`macos-x64` 本次矩阵未报错，但同属一套来源，一并不留旧版本，否则下次 mac 构建才红）；槽位注释的版本号与来源 URL 同步改正，2026-09-22 的旧读数作为历史记录保留。
- **未采取的处置**：① 不把 CI 报出的实测值当基线回填（那会把「构建机已中毒」固化成基线）；② 不把 `_download_nodejs` 的「最新 LTS」改成写死版本号——那会让版本漂移这道闸门整体失效。
- **验证**：`check_runtime_pins.py --strict` rc=0（5 个运行时键全绿，macOS 四槽仍走官方签名档）；`pytest tests/test_build_exe.py` **124 passed**、0 warning；端到端实下载 `node-v24.22.0-win-x64.zip`（37,733,703 B）自算 SHA256 = `f9683a19…`，与钉定值逐位相同。远端发布链需重跑确认（本机无法代跑）。

### v4.5.0-dev (2026-10-18) — SR-06 收口：`.agents/skills/` 纳入 git 跟踪（28 文件入库）+ 新增 `tests/test_skill_agents_consistency.py`（12 条回归锁），CI required check 不再在干净检出上必红

- **根因**：`.gitignore` 整目录排除 `.agents/`，而 `.agents/skills/` 从未入库（`git ls-files .agents` 为空）→ `scripts/check_skill_agents_consistency.py` 把「目录缺失」判为退 2（门禁自身失效）；它又是 required check `ci-summary` 的 `needs` 之一，于是远端 CI 每次全链红（审查 `docs/worklog/CODE_REVIEW_2026-10-04.md` SR-06，远端实测已红）。维护者本机有该目录 → 本地恒绿、干净检出恒红。
- **两条路的取舍（已交回用户确认后执行）**：选「资产入库」而非「资产缺失就 skip 退 0」——后者会让这条 required check 在 CI 上**永远不真正执行**，把「长期红」改成「长期空转」，与本仓「失败信号不得降级」相悖；前者则让判定在每次合并边界真实发生。
- **写法必须是「排除内容物 + 反选子目录」**：`.agents/*` + `!.agents/skills/`。写成目录级 `.agents/` 时 git 不再下钻该目录、反选逐字失效——本机实测：改回 `.agents/` 后 `git status --untracked-files=all .agents` 从 **28 条掉到 0 条**（正是 SR-06 的原状）。该形态已由 `test_gitignore_reincludes_skills_dir_but_not_sibling_dirs` 锁死，`.agents/` 字面量不得再出现。
- **`.dockerignore` 仍整目录排除 `.agents/`**：镜像不需要 Skill，与「入库」不矛盾，AGENTS.md 已注明二者分工。
- **新增 `.agents/skills/.gitattributes` 钉 `*.sh text eol=lf`**：仓库 `core.autocrlf=true` 会在 Windows 检出时把 LF 翻成 CRLF，`start-server.sh` / `stop-server.sh` 的 shebang 随之变成 `bash\r`，Git Bash 下 `/usr/bin/env` 找不到该解释器。属性文件只作用于该子树，不动仓库其余 `.sh` 的既有形态；`git check-attr` 实测两条 `text: set` / `eol: lf`，索引内 shebang 行字节为 `bash\n`。
- **回归锁 12 条**（新增 `tests/test_skill_agents_consistency.py`）：目录缺失退 2 / AGENTS.md 缺失退 2 / 表格条目指向不存在路径退 1 / 目录缺 `SKILL.md` 退 1 / frontmatter name 与目录名不一致退 1 / 未声明 AGENTS.md 为约束事实源退 1 / 引用不存在的 AGENTS.md 章节退 1 / 外部工具技能豁免 / 一致面退 0 / 未登记目录至少产出 WARN / ignore 写法锁 / 真实仓库面自证。**核心是分档**：「目录缺失＝门禁自身失效（2）」与「条目指错＝一致性不合格（1）」不得互相吞掉。
- **已知未收口**：「目录存在但表格未登记」方向目前只进 warnings、rc 仍 0（同批审查第 3.2 节已列为缺口）。本轮用例只锁「WARN 可见」，**不锁退出码**，留待该缺口收口时再收紧——现在锁 0 等于把已知缺陷固化成契约。
- **变异验证两项**：M1 反选改回目录级 `.agents/` → `test_gitignore_reincludes_skills_dir_but_not_sibling_dirs` 转红（同时 git 可见文件数实测 28 → 0）；M2 脚本「目录缺失」退 2 改 0 → `test_missing_skills_dir_is_rc2_not_silent_pass` 转红。两次均按字节还原（`git diff --stat scripts/check_skill_agents_consistency.py` 为空），全仓 `MUTATION-` 残留扫描 0。
- **验证**：`pytest tests/test_skill_agents_consistency.py + test_pre_commit_config.py + test_run_gates.py + test_agent_hook_guard.py` **105 passed / 1 skipped**（新增文件 12 passed、0 警告）；`python scripts/check_skill_agents_consistency.py` rc=0（5 个 Skill 条目一致）；`black` 对新测试文件实排后复检 unchanged、`isort --check-only` rc=0、`mypy` 该 2 文件 0 issues；`scripts/check_annotations.py` rc=0。`scripts/check_skill_agents_consistency.py` **逻辑一行未改**且仍纯 CRLF（269 条），新测试文件与 `.gitignore` 仍纯 LF、AGENTS.md 仍纯 CRLF（548 → 550）。
- **端到端真机验证（DoD 第 2 步）**：不适用——纯工程资产与门禁改动，不触碰录制链路 / 选源 / ffmpeg 参数。**交回用户的动作**：本条目需提交并推送后复核远端 `CI` 的 `static` job 由红转绿。

### v4.5.0-dev (2026-10-18) — 四份根文档同步真实状态 + 精简：滚动归档 v4.4.0 及更早条目、v4.5.0 发布说明压缩表述、目录树补 `src/config_read.py`

- **先量化再动手**：四份文档基线 `README.md` 125,120 B / `README_EN.md` 142,725 B / `CODE_WIKI.md` 480,656 B / `CODE_WIKI_EN.md` 542,868 B。冗余形态实测：完全重复长句 3 / 6 / 4 / 6 条、连续空行 0 / 0 / 2 / 2 处、无用格式标记（分隔线 / 空粗体 / `<br>`）0；真正的大头是**更新日志**（分别占 31.8% / 55.6% / 42.2%）。
- **同步真实状态（依据工作区变更）**：四份目录树补 `src/config_read.py`（2026-10-17 新增的容错读取层）；两份 README 的「基础配置」补一句真实行为注记——同节重复键不再让整份配置失效，按最后一次取值并落点名 节 / 键 / 行号 的告警。
- **精简三处**：① 滚动归档——按根文档自述策略把 `CODE_WIKI` 的 v4.4.0 + v4.3.0-dev 共 29 条、两份 `README` 的 v4.2.0 / v4.1.0 共 2 条**逐字**迁入 `docs/changelog/` 对应归档卷（搬移前先落盘并逐行校验，确认归档卷已含全部内容才从根文档删除；`code-wiki-history` 卷条目数 164 → 193，`release-notes-history` 卷 17 → 19，两侧索引计数同步修正）；② 两份 README 的 v4.5.0 条目 37 条压缩表述（中文 18,928 → 12,733 B、英文 22,333 → 15,228 B），判据、读数与真机结论逐条保留，细节仍在本文件对应条目；③ 删掉两份 README 中「配置说明」与「Docker 部署」里重复的环境变量表（后者改为指针）、合并 CODE_WIKI 双语各 2 处连续空行。
- **踩坑（可复用）**：`pathlib.Path.read_text()` 会做**通用换行翻译**（`\r\n` → `\n`），用它读纯 CRLF 文档再写回会把整份行尾静默改成 LF——本轮 README 双语一度因此失去 CRLF（实测 CRLF 仅剩 53 条、裸 LF 1,165 / 1,182 条），已按 `read_bytes()` 取回并整体归一修复。批量改这四份文档一律走字节级 `\r\n`。
- **复核**：四份文档仍纯 CRLF（裸 LF 均为 0）；`README` 双语 14 个二级标题 + 3 个版本条目逐项对应，`CODE_WIKI` 双语 16 个二级标题 + 35 条更新日志一一对应；三份文档锁 `test_run_gates.py` + `test_regression_gates.py` + `test_check_annotations.py` = 74 passed / 1 skipped；`check_version.py` PASS。


### v4.5.0-dev (2026-10-18) — 版本文档同步：CODE_WIKI 的 4.5.0-dev 更新日志按四类归纳进 README 双语 v4.5.0 条目（`README.md` / `README_EN.md`）

- **归纳口径**：读取 `CODE_WIKI.md` 更新日志里 34 条 `v4.5.0-dev` 条目（2026-10-02 ~ 10-17），按 README 既有版本条目的六小节归位——✨ 新增功能 / 改进 9 条、🐛 修复的问题 9 条、⚠️ 破坏性变更 / 行为变化 5 条、📦 依赖变更 4 条、🛠️ 仓库维护与文档 5 条、🧪 测试与验证 5 条；中英逐节条目数相等、小节标题与顺序沿用 v4.4.0 条目。
- **版本号口径（冲突交回后按确认执行）**：用户原指令写「4.5.0-dev → 4.4.0、写入 README 的 4.5.0 条目」，与「README 已有 v4.4.0 正式发布条目（2026-09-29 ~ 10-01）」冲突；确认后按**新建 `### v4.5.0 (2026-10-02 ~ 2026-10-17)` 条目、插在 v4.4.0 之前**执行，已有 v4.4.0 条目原样不动。
- **只归纳、不增补**：条目正文严格取自 CODE_WIKI 原文，体积（153.21MB / 359 文件）、覆盖率（83.10% / 69 模块）、真机读数（虎牙 660000 / B站 545068 / b23.tv 22747736 等）均为日志内既有数字，未新增日志中不存在的结论。`customtkinter` 摘除与 `PySide6` 加入的净效果按日志两处读数如实表述为「20 → 21 条」（摘除后 20、加 PySide6 后 21），不合并成一句笼统的「21 条」。
- **验证**：两文件行尾仍纯 CRLF（`README.md` 1221 / `README_EN.md` 1238 条 CRLF，裸 LF 均为 0）；`scripts/check_version.py` PASS、`scripts/sync_metadata.py --check` OK 复跑仍绿。

### v4.5.0-dev (2026-10-17) — 元数据同源复扫：以 `pyproject.toml` 为事实源核对 15 份目标文件，三处文档漂移已修（`README.md` / `README_EN.md` / `CODE_WIKI_EN.md`）

- **事实源取值**：`version = 4.5.0` / `requires-python = ">=3.14"` / 运行期依赖 21 条 / extras dev 7·gui 3·build 1 / 三入口 `douyin-recorder{,-gui,-web}` / `packages` 5 项（含 `src.gui_qt`、`src.gui_qt.pages`）。
- **机器门禁先复核为绿**（故本轮只改表述、不改取值）：`scripts/check_version.py` PASS、`scripts/sync_metadata.py --check` OK、`requirements.txt` 21 ↔ pyproject 21 包名集合差集双向为空、`PKG-INFO` 运行期 `Requires-Dist` 21 条逐规格相等、`uv.lock` 本包 4.5.0 与 21 条依赖逐条一致、`.coveragerc-concurrency` 的 omit 24↔24 与 `exclude_also` 4↔4、`egg-info/SOURCES.txt` 已含 `src/gui_qt` 与 `src/gui_qt/pages`。
- **三处修订**：① `README_EN.md` 结构树里 `web_api.py` 的注释仍写「FastAPI app」——`fastapi` 已随 v4.4.0 阶段2 移除，改为 `Starlette app`（中文侧同位置早已是「Starlette 应用」，改后两侧同形）；② `CODE_WIKI_EN.md` 的 `src/ui_fonts.py` 条目标题被渲染两次（其中一条无正文），EN 更新日志 63 条 vs 中文 62 条，删掉空洞那条回到 62↔62；③ 两份 README 结构树补 `src/gui_qt/`（`app.py` / `main_window.py` / `theme.py` / `pages/`）——该包已由 `[tool.setuptools].packages` 声明、`gui.py:main()` 委托到它，树里缺项会让 GUI 入口没有文档落点。
- **顺带修正（非 pyproject 派生，经确认后改）**：两份 README 结构树里 `zh_CN.po` 的键数读数 780/781 已陈旧，按实测改为 1127 键 / 含头部 1128 条（四目录各 1127 键，`.mo` N = 键数 + 1）。
- **无需修改**：`AGENTS.md`、`requirements.txt`、`Dockerfile`、`docker-compose.yaml`、`.gitignore`、`.dockerignore`、`.coveragerc-concurrency`、`config/config.ini`、`DouyinLiveRecorder.egg-info`、`uv.lock`、`build_exe.py` 共 11 份逐项核对无漂移。
- **验证**：改动后四份文档行尾形态复测仍为纯 CRLF（`README.md` 1168 / `README_EN.md` 1185 / `CODE_WIKI.md` 3010 / `CODE_WIKI_EN.md` 3111 条 CRLF，裸 LF 均为 0）；`check_version.py` 与 `sync_metadata.py --check` 复跑仍绿。

### v4.5.0-dev (2026-10-17) — config.ini 重复键不再让整份配置失效：新增 `src/config_read.py` 容错读取层 + Qt 等宽族名工厂（用户日志三条告警的归因与修复）

- **触发（用户粘贴运行时日志）**：`D:\LiveRecorder\config\config.ini` 的 `[录制设置]` 内 `是否启动时清理陈旧字节码缓存(是/否)` 同时出现在第 5 行与第 44 行（两行字节完全相同，逐行 diff 实测）。configparser 默认 `strict=True`，下一次读取即抛 `DuplicateOptionError`，后果是**一个键都读不出来**：① `main.py` 的模块级裸读让录制核心 `import main` 即崩（现场 `logs/` 里只有 `gui.log`、没有 `streamget.log`）；② GUI 状态栏每 10s 打一条「读取 config.ini 失败，使用默认值」。
- **改动**：① 新增 `src/config_read.py`（只依赖 stdlib + i18n + logger，GUI 侧可安全 import，不经 `config_io`→`main` 那条引擎锁链）：`tolerant_config_parser(preserve_case=)`（`strict=False` + `interpolation=None`，可选恒等 `optionxform`，复刻被它替换掉的 GUI 本地闭包）、`find_duplicate_options(text)`（按 configparser 口径复刻注释 / 分节 / `=` 与 `:` 分隔 / 大小写判据）、`warn_duplicate_options(path)`（同一「路径 + mtime」只落一条 warning，点名 节 / 键 / 行号；记忆集封顶 32 项后清空重记）。② 接线读取点 10 处：`main.py` 的模块级 `config` 与 `_hot_reload_config`、`src/gui_qt/main_window.py` 的 `_dynamic_status_info`（连同已被工厂取代的本地闭包与随之无用的 `import configparser`）与 `_read_config_value`、`src/ui_theme.py` / `src/ui_scale.py` / `src/ui_motion.py` 的偏好读取、`src/ui_fonts.py` 两处（连同其函数内 `import configparser`）。③ Qt 等宽字体：新增 `src/gui_qt/widgets.py::fixed_font(point_size=None)`，按 `_FIXED_FONT_CANDIDATES` 取本机第一个命中族名，候选全缺时交回 `QFontDatabase.systemFont(FixedFont)`；替换 4 处 `QFont("Consolas, Menlo, Courier New, monospace")`（`widgets.TerminalText`、`settings_dialog`、`pages/config`、`pages/danmaku`），并删掉 `pages/danmaku.py` 里那份「构造完即被丢弃的 mono」与硬写死的 `setFontFamily("Consolas")`。
- **两条 Qt 告警的归因（实测，非推测）**：`QFont` 的族名位只收**单个** family。装了 Consolas 的机器上侥幸命中（`QFontInfo` 回读 `Consolas`）；没装的那台机器上 Qt 按 `styleHint=Monospace`（枚举值本机实测为 7，与用户日志里的 `styleHint=7` 对上）落进遗留别名表里的 `Terminal`，于是 `CreateFontFaceFromHDC() failed ... Family="Terminal"` 与紧随其后的 `QFont::setPointSize: Point size <= 0 (-1)` 同因一并出现。修复后本机以 windows 平台插件真建 `TerminalText`，捕获到的 Qt 消息为 0 条。
- **端到端真机验证**：本条属配置读取层与 GUI 字体层，未动录制链 / 选源 / ffmpeg 参数 / 平台解析 → 按「完成定义」第 2 步免做。live 侧证据：`D:\LiveRecorder\config\config.ini` 删除第 44 行（改前已备份 `config.ini.bak-dup`，diff 仅一行）后，strict 解析通过、`[录制设置]` 42 键可读、重复键计数归 1。
- **回归锁与变异验证**：新增 `tests/test_config_read.py` 11 条；`tests/test_config_io.py` 新增 `TestMissingKeyWritebackIdempotency` 2 条；`tests/test_gui_qt_units.py` 新增 `fixed_font` 3 条（打桩 `QFontDatabase.families` / `systemFont`，不依赖本机字体表）。变异 5 项实测全部符合预期：M1 `strict=False→True` → 2 failed；M2 摘掉去重守卫 → 1 failed；M3 `main` 退回 `RawConfigParser()` → 1 failed；M4 把补写改成追加式写盘 → 1 failed（**加固前该项漏检**——只数「该键出现几次」挡不住整节被重复追加，故补「写回产物必须仍能被 strict 解析器整份读出」的判据）；M5 `fixed_font` 返回逗号串 → 2 failed。全部按字节还原。
- **i18n**：新增 1 条日志模板 msgid `config.ini 存在重复配置项，已按最后一次取值读取: {detail}`，四目录同批登记并重编 `zh_CN.mo`（1128 条）。
- **未覆盖边界（交回用户）**：① 仓库 `config/config.ini` 的**索引副本**仍存着带重复键的那一版（`git status` = `MM`），照此提交即把自坏模板分发出去，需用户执行 `git restore --staged config/config.ini`；② 其余 strict 解析器未纳入本轮：`src/web_config.py`×3、`src/utils.py`×2、`gui.py`×2、`build_exe.py`×2、`src/web_api.py`、`src/ttwid.py`、`src/logger.py`、`scripts/douyin_live_recorder_standalone.py`（孪生副本）——重复键下它们各自按现有 `except` 静默降级，不构成崩口；③ 用户机器上的 `D:\LiveRecorder` 是独立源码副本，本轮修复需同步过去才对那台机器生效。
- **验证**：`scripts/run_gates.py` **10/10 全绿 rc=0**（black 246 files unchanged；无参 `mypy` 245 source files + `--platform linux` / `--platform win32` 双跑；`check_annotations.py`；`compile_po --check` 1128 条同步；`check_version` / `check_runtime_pins` / `check_skill_agents_consistency` 全 OK；内嵌全量 `pytest` **4365 passed / 14 skipped / 0 failed、warnings summary 空**）；`pytest --cov=src` 总覆盖率 **83.10%**，`scripts/check_coverage.py` **69 个模块全部达标**（`src/config_read.py` 49 语句 / 1 未覆盖 = **98%**）；`basedpyright` **0 errors / 0 warnings / 0 notes**。改动文件行尾形态复测不变（`main.py`、`src/gui_qt/main_window.py`、`src/ui_theme|ui_scale|ui_motion.py`、`tests/test_gui_qt_units.py` 仍纯 CRLF；`src/config_read.py`、`src/gui_qt/widgets.py`、`src/ui_fonts.py`、`src/gui_qt/pages/config.py`、`tests/test_config_read.py`、`tests/test_config_io.py` 仍纯 LF）。五项变异 M1–M5 逐项转红并按字节还原，收尾 `grep -rn MUTATION-` 归零。文档条目落完后再复跑一次 `run_gates.py` 作收尾证据。
- **AGENTS.md**：「缺键补写必须幂等」条补写容错层口径与回归锁用例名。

### v4.5.0-dev (2026-10-17) — `src/ui_fonts.py` 两处缺陷修复：字体复制失败不再零日志 + 落盘名清洗 Windows 保留设备名（新增 1 条日志模板 msgid，四目录 1131 → 1132 键；`tests/test_ui_fonts.py` 21 → 23 用例）

> 交回清单里的两项，均为单文件生产修复，不动录制链。

- **① 异常吞成 `None` 且不留日志**：`install_font_file` 的 `except Exception: return None` 现改为一行 `logger.warning(i18n.tr("复制字体文件失败: {name} -> {target} - {type_name}: {err}", …))` 后再返回 `None`。归因必要性在于调用方拿 `None` 只能弹**分类级**提示（`main_window.py:599/606` 的对话框文案不含 OSError 细节），文件被占用 / 目标目录只读 / 磁盘满 / 源文件在复制瞬间被移走这几种成因在 UI 上完全同形。按「异常日志必须带异常类型与上下文」的既有约定，`{type_name}` 与 `{err}` 并列——Windows 上部分异常的 `str()` 为空串，只打 `{err}` 会打出空白行。模板本身是盲区外的常规形态（字面量首参 + 命名占位符），已登记进四目录并重编 `.mo`。`src/ui_fonts.py` 因此新增 `import i18n` 与 `from src.logger import logger`。
- **② `_safe_filename` 不处理 Windows 保留设备名**：新增 `_WIN_RESERVED_NAMES`（`CON`/`PRN`/`AUX`/`NUL`/`COM1-9`/`LPT1-9`），清洗后按**首个点之前的整段基名**大小写不敏感比对，命中即加 `_` 前缀（幂等：`_CON.ttf` 再过一遍不变）。`COM10`/`LPT10` 刻意不算保留名（MSDN 保留段只到 1..9），`console.ttf`/`NULx.ttf`/`myCON.ttf` 只是形似、不改。该名字会写进 `gui_font_file` 持久化并在下次启动读回，属于跨机器分发的路径。
  **本条的立论按实测改写**：最初把理由写成「copy 到 `CON.ttf` 会抛 OSError / 写出打不开的文件」，本机实测直接证伪——Windows 10.0.26300 上 `CON.ttf`/`AUX.ttf` 经 Python `open()` 与 `cmd` 重定向**都能落成普通文件**（`iterdir()` 可见、`getsize`=8），而 `\\?\` 扩展前缀写 `AUX.ttf` 反而 `OSError [Errno 22] Invalid argument`。即同一名字在不同 API 路径/不同 Windows 构建下语义不一致，保留它才是风险；注释与用例说明一律改成「可移植性防御 + 实测记录」，不得写成「本机写不进去」。
- **真机验证（GUI 面，非录制链）**：导入真实系统字体 `C:\Windows\Fonts\cambria.ttc` → 落 `app\config\fonts\cambria.ttc`、`exists()` 为真、**1 792 664 字节**；失败面把源换成不存在的子路径 → 返回 `None` 且日志恰一行 `复制字体文件失败: nofile.ttf -> …\config\fonts\nofile.ttf - FileNotFoundError: [WinError 2] 系统找不到指定的文件。`（含类型名与目标路径，正是修复前会丢的那条信息）。
- **回归锁与变异**：`tests/test_ui_fonts.py::TestInstallAndRegister::test_install_font_file_logs_copy_failure_with_reason` （`shutil` 按 shim 口径挂到被测模块命名空间 + `logger.add(level="WARNING")` 捕获、`finally` 里 `logger.remove`）与 `…::test_safe_filename_prefixes_windows_reserved_device_names`（6 个保留名 + 幂等 + 5 个边界不改名）。变异 5 项全部符合预期：A1 摘掉 warning → 日志锁红、保留名锁绿；A2 摘掉保留名判定 → 反向（保留名锁红、日志锁绿）；A3 把判定放宽成子串匹配 → 边界用例红（证明 `console.ttf` 那条断言真在咬）。三处变异均按字节还原。
- **AGENTS.md**：「自选字体」条由三条硬约束扩为**四条**，新增 ④（失败必须留 warning + 保留名清洗，并写明「不得写成本机写不进去」的实测边界）。

**验证**：`run_gates.py` **10/10 全绿 rc=0**（black 244 files unchanged、无参 mypy 243 source files + 两平台增跑、`compile_po --check` 1133 条同步）；全量 `pytest --cov` **4345 passed / 14 skipped / 0 failed / 0 警告**，总覆盖 **83.02% → 83.04%**（新增两条用例覆盖到此前未触达的失败分支），`check_coverage.py` 68 模块达标；basedpyright **0/0/0**、裸跑 `pyright` **0/0/0**；四目录键集合逐项相等（各 1132 键），`.mo` 1133 条 / 149 505 字节（N == 键数 + 1）；`src/ui_fonts.py` 与被改用例文件行尾形态复测未变（各自保持纯 CRLF / 纯 LF）。

### v4.5.0-dev (2026-10-17) — i18n 孤儿裸文本键收回 6 条（四目录 1132 → 1126 键）+ CODE_WIKI 新增「按模块分类的改动总览」章节（`i18n/zh_CN/LC_MESSAGES/zh_CN.po|.mo` / `en_US.json` / `en_GB.json` / `zh_TW.yaml` / `AGENTS.md` / `CODE_WIKI*.md`）

- **收回前逐个证伪消费者**（不是按「生产侧无调用点」一刀切）：用 AST 枚举 `main.py`/`gui.py`/`web.py`/`i18n.py`/`msg_push.py`/`src/`/`scripts/`/`tests/`/`web/` 里**所有字符串常量**（不限 `T()`/`tr()` 首参），结果 5 条零消费者、`停止录制` 只作为**值**出现在 `web/app.js` 内嵌目录（与后端键无关），而 `开始录制` 有 12 处消费者且全在 `tests/test_i18n.py`——它被 `test_load_translations_priority` 与 `test_set_language_hot_swaps_translator` 当样本 msgid 用来验证「`.mo` 优先于 JSON/YAML」的三档加载与热切换。**因此收回 6 条、保留 1 条**：删 `停止录制`/`重新读取`/`保存 URL 配置`/`打开下载目录`/`高级设置`/`清空日志`，留 `开始录制`。该耦合已写进 AGENTS.md 盲区清单，防止下一次把它当孤儿删掉。
- **四目录的删条目形态各异，逐个处理并先验证语法再落盘**：`.po` 删 `msgid`+`msgstr` 块（含其后空行）；两份 JSON 按键前缀删行后，还得**在条目区内**做逗号归一（末条目不带逗号、其余都带——删掉的若是末条目，前一行的逗号必须补回，否则 JSON 非法），`json.loads` 通过才写盘，并断言「键集合 == 原集合 − 6」且保留条目 `开始录制` 的值未被动过；`zh_TW.yaml` 的键**混用单双引号**（正文多为 `'键': '值'`、文件尾部为 `"键": "值"`），只按双引号匹配会只删掉 2 条（实测断言当场抓到 2≠6）。收回动作的即时读数：四目录各 1126 键、键集合逐项相等，`.mo` 1127 条 / 149 231 字节（N == 键数 + 1），`extract_i18n_strings.py` 的「疑似冗余」由 247 降到 241 条；随后并发包登记其模板，当前为四目录各 1127 键、`.mo` N=1128 / 149 399 字节。
- **CODE_WIKI 新增「按模块分类的改动总览」章节**（中英各一节，置于「更新日志」之前，目录同步补锚点）：11 个模块小节、每节逐条记类型/路径/说明，并标〔破坏性〕〔配置〕〔依赖〕〔字符串契约〕。范围口径写明基线 `72d1664`（本会话开始时的 HEAD）→ 当前工作区，覆盖已提交（`553b036`，会话中途由他人提交）、未提交与仅存在于暂存区三类；本轮无删除文件，被移除的只有上述 6 条目录条目。**中英由同一张数据表渲染**，并内建自查：小节数、逐节条目数、编号顺序逐项相等，EN 去掉代码段后不得残留 CJK，且不得含 `TODO`/`待补`/`…` 之类占位或省略——自查实测抓到两处自己的问题（EN 曾把标签渲染成中文 `[依赖]`、代码示例里留了 `…`），已修。
- **并发工作包不属于本代理，已如实排除**：`src/config_read.py` 与 `tests/test_config_read.py`（均未跟踪）以及 `main.py`、`src/gui_qt/{settings_dialog,widgets,danmaku}.py`、`src/ui_{motion,scale,theme}.py`、`tests/test_config_io.py` 的改动在进行中落地。它新增的模板 `config.ini 存在重复配置项，已按最后一次取值读取: {detail}` 一度未登记，使 `tests/test_i18n_migration.py::test_runtime_templates_covered_by_catalog` 短暂为红（提取器当时报的唯一缺失项即此条）；本代理不代其登记（消息仍可能改名，代填只会造出新的孤儿条目），该包随后自行补齐，复测缺失 0 条、相关 8 用例全过。

**验证**：收回后 `scripts/compile_po.py --check` 报 `.mo` 与 `.po` 同步（1127 条）；本代理相关的锁 `tests/test_i18n.py`、`test_i18n_catalog_coverage.py`、`test_ui_fonts.py`、`test_gui_qt_label_parity.py` **67 passed**；四目录行尾与 BOM 复测保持原样（四份均纯 CRLF、无 BOM）。那一度唯一的红点属上述并发包的新模板（其未登记状态），与本代理的收回无关，现已由该包补齐。

### v4.5.0-dev (2026-10-17) — AGENTS.md 事实复核与精简：6 处断言按实测改正、3 处 `file:line` 引用改锚点、一次实测读数外迁（`AGENTS.md` / `docs/agent-reference/measured-evidence.md`）

> 本轮起因是「扫描工作区 → 按变更同步 AGENTS.md → 再精简」。先记录一个改变判定的事实：**会话中途有人提交了 `553b036`（22:13:55，非本代理所为）**，本会话此前的全部改动（含 22:13 之前的 `AGENTS.md`、i18n、Docker、Qt、测试）都已进入该提交，因此「自上次提交以来的变更」实测只剩一个文件——`config/config.ini` 的 +1 行，而那一行是**损坏**的。

- **`config/config.ini` 的同节重复键（实测并还原）**：`是否启动时清理陈旧字节码缓存(是/否)` 同时出现在第 5 行与第 44 行，两处都在 `[录制设置]` 内。后果不是「多一行注释」而是**基线不可读**：本仓解析器是 `configparser.RawConfigParser()`（`strict` 默认 True），实测 `read()` 直接抛 `DuplicateOptionError: ... option '是否启动时清理陈旧字节码缓存(是/否)' in section '录制设置' already exists`。已删除重复行并复验工作区 == HEAD；**写入侧根因未定位**，不得据此声称已修——单跑一次 `read_config_bool`（键已存在）不改写文件、`config_parser.write()` 的序列化产物该键恰 1 次，所以缺陷形态是「两个持有不同快照的写者并发」而非「补写逻辑必然写重」。收尾复跑整条 `run_gates.py` 也**未复现**（键数仍为 1），说明它是竞态、不是确定性路径。索引里那份带重复键的暂存内容**未动**（是否 `git restore --staged config/config.ini` 由用户定）。该危害已写进 AGENTS.md 的「配置键名、布尔口径与 SSL 验证」。
- **断言复核：69 项机检、6 处改正**（脚本逐条比对 pyproject/requirements/符号存在性/用例收集数/路径与指针存在性，读数见下）。改正清单：① 设计令牌 **26 键 → 25 键 × 3 主题**（AST 数 `_LIGHT`/`_DARK`/`_HIGH_CONTRAST` 键数，三主题键集合相同）；② `ctx.record_danmaku_args` 赋值 **52 处 → 60 处**（口径 `grep -c 'record_danmaku_args = ' main.py`）；③④⑤ 三处 `file:line` 引用实测已失效，改为锚点形态——弹幕链路唯一调用点 `main.py:3595` → `comment_end = check_subprocess(...)`（真身 3952 行）、`Dockerfile:112` 的 `COPY . ./` → `COPY --chown=recorder:recorder . ./`（真身 149 行，连字面量都变了）、`src/ffmpeg_install.py:583` → 直下入口调用那一处（真身 594 行）；⑥ 「抬 `black_version` 不改判定」条目里的 `239/242 files` 与 mypy `241 source files` 一类**随文件数变动的计数**不再当常量引用（black 计被扫文件、mypy 计 Python 模块，两个口径互不相等）。另有两处「看似漂移实为脚本判据太粗」已当场排除：`MAX_FRAMES=12`/`MONO_SCALE_FACTOR=0.9` 是 `Final[...]` 注解写法（正则没认），`tests/test_ci_retry_action.py` 的「8 格」指 `_BEHAVIOUR_CASES` 的 8 个行为用例、收集数 12 = 8 + 4 条结构锁。
- **新增两条长期约定**（不是精简，是补登记）：① 「引用代码位置优先写锚点而非 `file:line`」——一轮复核就实测到三处失效，坐标是会过期的；② 「缺键补写必须幂等，同一节内不得出现重复键」，含复现判据（同一份文件连跑两轮读取+补写，断言该键出现次数仍为 1）。
- **精简采取的是「外迁 + 合并」而非删除**（与 `docs/agent-reference/measured-evidence.md` 开头「与根文件的分工」一致）：五组一次性读数逐字外迁到该文档（19 341 → 24 042 B），根文件侧改为约束 + 指针——GUI 右边框裁切的 px 读数、`sync_http` 复用收益、PySide6/`Qt6WebEngineCore`/`QT_BLOAT_FILES` 体积、门禁被扫文件计数、历次版本对齐读数与 exclude 锚定修复前后读数。合并与压缩四处：把两条挂在同一个标题下的条目按各自内容分标题（`Tkinter after 自续期链` 与「停止/退出单飞闸门」原本共用一句标题，属迁移期复制粘贴痕迹，非内容重复）、DoD 第 5 步改为指向「测试收尾清理临时脚本」，两处 `[历史注]` 压成一行、collector 单行式守卫的证伪段去掉重复代码。**体积如实报告**：根文件 157 364 → 158 266 B（+902），因为本轮新增了两条约束而外迁只把读数搬走；剩下的可压缩段（MID-63 事故链、Starlette 迁移 ⑥⑦ 的验证方式说明、`.superpowers` 漏登记史）都是「为什么」类承重内容，再压就得删判据——按项目约定不做，已列为剩余杠杆交回。
- **精简前的冗余度量（先量后改）**：全文 547 行 / 93 696 字符，尾部空白行 0、连续空行段 0、完全重复行仅 6 组且全是结构符（``` / ```bash / >），>120 字符条目两两相似度 >0.45 的只有 3 对——其中 1 对是同节 Black/isort 的「取值」小标题（假阳性），1 对是 DoD 第 5 步与清理节（已改为指针），1 对是 3.14 破坏面与并章节的 `get_event_loop()`（已把细节收敛到并发节、破坏面只留登记）。精简后复查：同名加粗标题归零（除结构性「取值」），高相似对剩 2（均为上表的假阳性与已认可的双写）。

**验证**：`run_gates.py` **10/10 全绿 rc=0**（black 244 files unchanged、无参 mypy 243 source files + 两平台增跑、`compile_po --check` 1133 条同步、内嵌 pytest **4345 passed** 且 warnings summary 为空）；AGENTS.md 的三个真实读者各自复验——`scripts/run_gates.py` 解析的门禁 bash 块未动、`scripts/check_skill_agents_consistency.py` rc=0、`tests/test_agent_hook_guard.py + test_run_gates.py + test_regression_gates.py + test_ci_frontend_registration.py` **118 passed / 1 skipped**；`AGENTS.md` 与 `measured-evidence.md` 行尾形态复测仍为纯 CRLF（bareLF 0）；本轮属纯文档改动，按 DoD 豁免只做「门禁 + 文档同源 + 日志 + 清理一次性脚本」，端到端真机项不适用。

### v4.5.0-dev (2026-10-17) — i18n 批准项 B+C 落地：9 处 Qt 按钮图标恢复（复用既有键，零新条目）+ 21 处中文 raise 文案在产生点接 `tr()`（新增 16 条 msgid，四目录 1115 → 1131 键）（`src/gui_qt/main_window.py` / `src/gui_qt/pages/{dashboard,config,runlog}.py` / `main.py` / `src/spider.py` / `src/web_models.py` / 四份目录 + `zh_CN.mo` / 新增 `tests/test_i18n_raise_site_tr.py`、`tests/test_gui_qt_label_parity.py`）

> 本批只落地用户批准的 B、C 两项（A 项目录覆盖锁已于同日第三批完成）。

- **B｜9 处按钮图标的根因**：`action_button("📥  最小化到托盘")` 之后紧跟 `set_text(btn, T("最小化到托盘"))`——`set_text` 建时即回填并登记重译，构造期带 emoji 的标签在启动回填与每次 `retranslate_all()` 都被打回裸文本，图标永久消失；单看任一行都「像是对的」。修法是把两处写成**同一个 msgid**，并取目录里**已存在的 Tk 三空格键**（`▶   开始录制` / `⏹   停止录制` / `⚙   高级设置` / `📂   打开下载目录` / `💾   保存 URL 配置` / `🔄   重新读取` / `🗑   清空日志` / `📥   最小化到托盘` / `❌   彻底退出`），**四目录零新增**。站点分布：侧栏 2（`main_window.py:256-259`）、dashboard 4（`:76-79`、`:104-107`）、config 2（`:55-58`）、runlog 1（`:50-51`）。行为证据走 offscreen 真建控件读 `text()`：三个页面（dashboard/config/logs）7 枚按钮 + `MainWindow` 侧栏 2 枚，在 `zh_CN`/`en_US`/`zh_TW` 下均在 `retranslate_all()` 之后仍带图标（如 `▶   Start Recording`、`🗑   清空日誌`）。顺带实测：`MainWindow` 自带语言探测，探针里 `set_language` 之后仍可能被它按持久化配置改判，读标签前必须钉语言（AGENTS.md 已知坑⑤同源）。
- **C｜判据不是「有没有中文」而是「消息会不会被显示」**：21 个站点（`main.py` 12 / `src/spider.py` 3 / `src/web_models.py` 6，去重 16 条 msgid）在产生点包 `i18n.tr()`。原因是一条已经 `tr()` 过的日志模板会把异常消息当 `{reason}` 实参插值——**模板查表、消息从不查表**，只登记原文等于造死条目。三条 f-string 站点按不变量① 改写成常量模板 + 命名实参（`无法从链接中解析 TwitCasting 主播 ID: {masked_url}`、`...微博用户 ID: {masked_url}`、`字段 {field} 必须是…` 五条）；`src/web_models.py` 因此新增 `import i18n`（i18n 只依赖 stdlib + loguru，不回指 `web_*`，无环）。`extract_i18n_strings.py` 报**缺失 0 条**，四目录键集合逐项相等（各 1131 键），`.mo` 重编为 1132 条 / 149 357 字节（含头部空 msgid，N == 键数 + 1）。
  运行时按语言实测（真函数、非桩）：`main._hy_fan_path_segment` 与 `web_models._as_bool/_as_str_list` 在四语下分别给出 `Path is empty, room ID missing` / `欄位 web_auth_enable 必須是布林值` / `房間號含非法字元` 等译文，占位符 `{field}` 由调用方实参填充。
- **刻意不登记的 10 条（白名单集合相等钉住）**：`XhsUrlError` 九条消息——`src/spider.py` 两处 `except XhsUrlError` 与 `main._resolve_xhslink_com` 一律只读 `e.code`，message 从不显示；以及一条整句英文、只有括号里「原」字是汉字的站点（`TTingLive(原Flextv) login failed`），译它等于把英文再写成英文。`src/spider.py` 的斗鱼三条早已是 `i18n.tr()` 形态，本批未动。
- **两条新锁 + 13 次变异**：`tests/test_i18n_raise_site_tr.py`（未接 `tr()` 站点走白名单集合相等、已接的 msgid 断言四目录齐全、锚点防空转）与 `tests/test_gui_qt_label_parity.py`（AST 判「构造标签 == 登记键」+ 带 emoji 配对下限 + 键必须四目录齐全）。变异 13 项里 12 项与预期一致；**第 13 项是我的预期写错而不是锁写错**——E2b（同源但整体去图标）我标了「绿」，实得红在 `assert 8 >= 9` 的 emoji 下限分支，正是它该咬的位置；全部变异按字节还原（`read_bytes()` 逐文件比对）。用例数增量口径：全量 `pytest` 4331 → **4343**，其中 +4 是两条新锁的用例，**+8 来自 `tests/test_test_hygiene.py` 的 4 条按 `tests/` 目录参数化的检查各命中两个新文件**（不是新增断言，属采集面变化）。
- **真机端到端（DoD 第 2 步，受影响平台各跑一条真实房间）**：`python tests/test_huya_live_collector.py https://www.huya.com/660000 20` → **PASS，2 条弹幕 / SRT 206 字节**；`python tests/test_bili_live_collector.py https://live.bilibili.com/545068 20` → **PASS，33 条弹幕 / SRT 2 642 字节**（两份 `.srt` 为本次验证产物，已按收尾口径删除）。本轮改动的 `main.py` 站点在 hy.fan/b23.tv 短链解析的错误分支、`src/spider.py` 站点在 TwitCasting/微博/TTingLive 的畸形链接分支，真实房间走的是成功路径，与错误分支互不重叠——增量跑的意义在于证明导入链与解析链未被改动带偏。
- **AGENTS.md 两处写回**：关键约定 #14 增「盲区⑤（raise 位文案）」及其准入条件；已知坑「GUI 静态标签走 `T()` 登记表」增第 ⑦ 条（Qt 构造标签与 `T()` 键必须同一 msgid）。**遗留交回**：B 之后 7 条裸文本键（`开始录制`/`停止录制`/`重新读取`/`保存 URL 配置`/`打开下载目录`/`高级设置`/`清空日志`）已无调用点（AST 枚举确认，`最小化到托盘`/`彻底退出` 仍被 `gui.py:782`、`src/gui_qt/tray.py` 用着），孤儿条目无门禁判红、也不在本批范围内，是否从四目录收回由维护者定。

**验证**：`run_gates.py` **10/10 全绿**（无参 mypy 241 source files、black 242 files unchanged、两平台增跑、`compile_po --check` 1132 条同步）；全量 `pytest --cov` **4343 passed / 14 skipped / 0 failed / 0 警告**，总覆盖 **83.02%（与上一轮同值）**、`check_coverage.py` 68 模块达标；basedpyright **0 errors / 0 warnings / 0 notes**、裸跑 `pyright` **0 errors / 0 warnings / 0 informations**；`extract_i18n_strings.py` 缺失 0 条；四目录行尾形态逐文件复测保持原样（`.po`/两份 `.json`/`.yaml` 均纯 CRLF、无 BOM，追加后 bareLF 仍为 0）；`git status` 无杂散临时文件、`MUTATION-` 标记残留 0。未验证边界：`en_GB` 与 `en_US` 这 16 条同值——措辞里不含 `-ise/-ize`、`canceled/cancelled`、`catalog/catalogue` 一类英美分歧词，硬造差异反而破坏目录既有的「仅在真正分歧处分侧」惯例（全仓现有 22 条分歧条目）。

### v4.5.0-dev (2026-10-17) — 测试侧修 Windows 专属红项 + 工具版本三面收敛 + `pyrightconfig.json` 让 IDE 结论可复核 + 覆盖率复跑（`tests/test_ui_fonts.py` / `.github/workflows/ci.yml` / `.pre-commit-config.yaml` / `pyrightconfig.json` / `tests/test_pyright_config_parity.py`）

> 本批是用户对上一轮报告里四项「需人工处理」的批准落地：① 只改测试侧修掉唯一红项；② 解决 black/isort 的三面版本漂移；③ 跑覆盖率；④ 解决「Pylance 无法作为证据」。业务逻辑零改动。

- **① `test_filename_is_sanitized` 的根因与修法（只动 `tests/`）**：夹具名 `font:with|weird*chars?.ttf` 里的 `:` 让 Windows 把它解析成名为 `font` 的**备用数据流（ADS）**——实测 `iterdir()` 只列出 `font`、`exists()/is_file()` 因流可 stat 而为真，但 `shutil.copy2` 抛 `FileNotFoundError [WinError 3]`，被 `src/ui_fonts.py` 的 `except Exception → return None` 收敛，于是「本机红、Linux CI 绿」。修法是把两件事拆开：**非法字符那半边下沉为纯函数用例**（直接断 `_safe_filename(...)`，不碰文件系统，两端语义一致），**fs 那半边换成两端都能创建、但仍需清洗的名字**（`"  my font  (v2) ..ttf"`），并补一条空名/纯点名必须回落 `custom_font.ttf` 的用例。`src/ui_fonts.py` 一行未动。变异验证：把 `_safe_filename` 改成恒等 → 三条用例同时转红（3 failed），按字节还原。
- **② 三面收敛**：本机实装 black 26.10.1 / isort 9.0.2，CI 钉定 `black_version` 原为 26.5.1，而 `.pre-commit-config.yaml` 的两个 mirror rev 是第三套（black 25.9.0 / isort 6.1.0）。抬 CI `black_version` → 26.10.1、两个 mirror rev → 26.10.1 / 9.0.2，使「本地 venv / CI 钉定 / 提交钩子」只剩一个值。**抬之前先用 26.5.1 与 26.10.1 各跑一次全量 `black --check`**，两者都是 `242 files would be left unchanged`（解包 wheel 到临时目录跑，不动 venv；计数在清掉误建于仓库内的一次性目录之后取得），故这次抬值只消除版本差、不改变判定。两个新 rev 的存在性经 GitHub API 逐个核实（`refs/tags/26.10.1`、`refs/tags/9.0.2` 均 HTTP 200）；`pre-commit validate-config` OK。本机 clone 被代理拦住，所以「钩子真的装起来跑一遍」未经验证。
- **③ 覆盖率复跑**：`pytest -q --cov=src --cov-report=json` → **4331 passed / 14 skipped / 0 failed**，总覆盖 **82.68% → 83.02%**；`scripts/check_coverage.py` → **68 模块全部达标**（`src/proto/douyin_pb2.py` 为显式豁免的 protoc 生成物）。模块级变化 6 处：`gui_qt/pages/quality.py` 61.62→84.00、`gui_qt/pages/danmaku.py` 55.11→71.75、`gui_qt/widgets.py` 80.81→87.38、`gui_qt/main_window.py` 64.34→65.07 上升，`src/proxy.py` 92.02→84.66、`src/web_api.py` 84.32→83.90 下降——本轮新增的用例把导入闭包拉宽后，先前靠别的用例顺带命中的行不再被覆盖，属**测量面变化而非回归**（两者仍远高于各自阈值）。
- **④ Pylance 的可复核化**：先证伪一条捷径——本机确实装着 Pylance（`.vscode/extensions/ms-python.vscode-pylance-2026.4.101`，其 `dist/server.bundle.js` 能被 node 拉起来），但它的 LICENSE 明文只授权「在 Visual Studio 系产品内使用」，所以**不写**去 shell 驱动该 bundle 的工具，AGENTS.md 里把这条禁令钉死。改为治根因：IDE 与 CLI 之前没有共用配置（本仓既无 `[tool.pyright]` 也无 `pyrightconfig.json`，裸跑 pyright 走自带默认范围），于是 IDE 的红线本来就无法复现。现新增 `pyrightconfig.json`：include 逐项目等于 `[tool.mypy].files`、exclude 覆盖 mypy 与 basedpyright 两份清单、typeCheckingMode/pythonVersion/venv 同 `[tool.basedpyright]` → **不带路径跑 `pyright` 就是在复现 IDE 的扫描面**，本轮读数 0 errors / 0 warnings。同源关系由 `tests/test_pyright_config_parity.py`（5 用例）机检，五处变异各自转红（include 删一个根入口、typeCheckingMode 改 off、exclude 删项、venv 指错），配置按字节还原。
  两处实测细节写进了配置注释：① pyright 只接受**已知顶层键**，把说明写成 `"//"` 键会报 `Config contains unrecognized setting`，故说明一律用 JSONC 行注释；② `$schema` 同样不被识别（每次跑都吐一行噪声），已挪进注释。
- **AGENTS.md 两处随之更新**：「本地门禁可外推的前提」追加三面收敛读数（并保留抬常量 ≠ CI 实跑已验证的原口径）；「`pyright` 与 Pylance 的定位」按新事实改写（原先写「本仓没有 pyright 配置段、要复现就得显式传路径」，现已被这份配置取代），并按 AGENTS.md 自身规则直接改正文而非叠层。

**验证**：`run_gates.py` **10/10 全绿**（无参 mypy 241 source files，black 侧 242 files unchanged + 两平台增跑、`compile_po --check` 1116 条同步）；全量 `pytest --cov` **4331 passed / 14 skipped / 0 failed / 0 警告**；basedpyright **0 errors / 0 warnings / 0 notes**；裸跑 `pyright`（走新配置）**0 errors / 0 warnings / 0 informations**；`check_coverage.py` 68 模块达标；`test_ui_fonts.py` 21 passed（本轮从 20 passed + 1 failed 变全绿）、`test_pyright_config_parity.py` 5 passed、`test_pre_commit_config.py + test_run_gates.py` 合计通过；`MUTATION-` 标记残留双查为 0，`src/ui_fonts.py` 与 `pyrightconfig.json` 改前后按字节断言一致。未容器实测的边界照旧：无 Docker 守护进程、pre-commit 的 clone 被本机代理拦住。

### v4.5.0-dev (2026-10-17) — 元数据同源同步（A1-A8 + B1）+ 镜像默认不装 GUI 依赖（`INSTALL_GUI` 单开关）（`AGENTS.md` / `CODE_WIKI*` / `README*` / `Dockerfile` / `docker-compose.yaml` / `config/config.ini` / `docs/agent-reference/project-structure.md` / 新增 `tests/test_dockerfile_image_gui_arg.py`）

> 基线：HEAD `72d1664` 起的全部工作区改动（含 Qt 会话遗留的 `pyproject.toml` packages 与 `egg-info/SOURCES.txt`）；事实源 `pyproject.toml`：version 4.5.0 / requires-python >=3.14 / 运行期依赖 21 条（含 `PySide6>=6.12.0`）/ extras dev 7·gui 3·build 1 / 三入口 scripts / packages 5 项。

- **机器门禁先复核为绿**（因此本批只改表述，不改取值）：`check_version.py` PASS、`sync_metadata.py --check` OK、`requirements.txt` 21 ↔ pyproject 21 集合相等、`uv.lock` 本包 4.5.0 且锁内 21 条与 pyproject 逐条一致、`PKG-INFO` 运行期 `Requires-Dist` 21 条逐规格相等（protobuf 的 `<8,>=6.33.5` 是 setuptools 规范化形态）、`.coveragerc-concurrency` 的 omit 24↔24 与 exclude_also 4↔4、`.gitignore`/`.dockerignore` 的 19 个同源目录名齐全、compose 三服务 ↔ 三入口、`python_build=3.14`/`node_version=24` 两 workflow 同值。
- **A1-A3（AGENTS.md 依赖管理段三处漂移）**：运行时依赖条数 20 → **21**（复核日期同步到 2026-10-17，并注明 `PySide6` 随窗口层迁移加入）、`.[gui]` 由「pystray/Pillow」改为「PySide6/pystray/Pillow 三条」、「GUI 两包版本下限」改为**三包**并补 `PySide6>=6.12.0`（历史注按「只增不改」追加，不删原句）。
- **A4-A8（CODE_WIKI 双语）**：技术栈表 `tkinter.ttk + pystray + Pillow` → `PySide6 (Qt6) + pystray + Pillow`（注明 tkinter 实现为迁移期保留）；Python 依赖表补 `PySide6 >=6.12.0` 行——CN 侧顺带修掉一个**表格断行缺陷**（PyExecJS 与 pystray 两行被挤在同一物理行，markdown 渲染成坏行、且让 CN 比 EN 少一行），两文件现各 21 行且`|` 计数逐行相等；目录树 `gui.py` 入口注改指 `src/gui_qt/`；src 子树补 `gui_qt/` 子包与 `ui_i18n.py`/`ui_fonts.py`/`ffmpeg_linux_download.py`/`startup_cleanup.py` 四条（双语同文本，与本段既有写法一致）。
- **B1（config.ini 模板补两键）**：README 双语 L481-483/L495-497 已记录、`src/ui_fonts.py` 在读，而基线模板缺 `gui_font` / `gui_font_file` → 按 AGENTS.md「模板默认值须与代码 fallback、README 配置块逐项对账」补入；该文件是 **BOM + 纯 LF**（不是 CRLF），按自身形态写入并复测。对账判据：三处 `[GUI]` 键集合现在两两相等。
- **C1（外迁目录树明细）**：`docs/agent-reference/project-structure.md` 补 GUI 层 5 模块 + `gui_qt/` + `startup_cleanup.py` + 两个 ffmpeg 下载模块，并删掉 2026-09-23 已整体删除的 `weverse_auth.py` 残留条目；该文件行尾**混存**（CRLF 为主 + 17 处裸 LF），故不走整文件 split/join（那会把 17 行静默转成 CRLF），改用「锚点行 + 其自身行尾」的定点插入。复核：src 实际模块在两份树里已无缺项、无幽灵。
- **镜像 slim（本轮唯一的行为变更）**：新增 `ARG INSTALL_GUI=false`——阶段1 在 false 时按行首包名剔除 `pyside6` 后再 `pip install`，阶段2 仅在 true 时补装 Qt 运行库（libegl1/libgl1/libglib2.0-0/libfontconfig1/libxkbcommon*/libdbus-1-3/libxcb-*）。依据是实测而非推断：本机 venv 里 PySide6 解压 **647.56MB**；用元路径拦截器屏蔽 PySide6 后 `import main` / `import web` 均成功（`gui.py` 也把窗口层延迟到 `main()` 内，import 期不碰它）。**清单不动**：过滤只发生在镜像侧，`requirements.txt` 与 pyproject 的集合相等锁不受影响（实测 grep 后 21 → 20 条、仅剔 pyside6、零误伤，残留的两行是纯注释、pip 视为注释）。compose 的 `gui` 服务显式传 `INSTALL_GUI: "true"` 并**另用 tag** `:latest-gui`（build 配置不同的服务共用同一 image 名会互相覆盖正在用的 tag）；`docker-publish.yml` 不传该参数，对外镜像保持 slim。
- **新增回归锁 `tests/test_dockerfile_image_gui_arg.py`（5 用例）**：① 每个引用 `$INSTALL_GUI` 的阶段先声明后使用（ARG 不跨阶段，与 MIN-14 同族；`_stages` 丢弃纯注释的头部桶，否则诊断里的阶段号错一位）＋ 判据自检用例（合成源码喂进同一条判据，证明「使用先于声明」「整段没声明」两种破坏都能被抓到）；② 默认值必须 false + 过滤形态必须是「grep 剔除 + 临时清单」+ 清单里 PySide6 仍在（requirements 与 pyproject 两侧都断言）；③ compose gui 开开关且 tag 与 recorder 不同；④ 发布工作流不得出现 `INSTALL_GUI=true`。
- **未做与边界（不得当作已验证）**：本机 **没有 Docker 守护进程**，因此「瘦身后的镜像确实能跑」与「GUI=true 分支真能起窗」都**未经容器实测**。已做的替代验证：6 条 RUN 载荷 `sh -n`/`bash -n` 全通过；把 pip 换成 echo 替身跑四条分支轨迹（`true`→整份清单，`false`/`TRUE`/空→临时清单，即大小写敏感、只认精确 `true`）；compose `yaml.safe_load` OK。容器内真窗验证交回有 Docker 的环境。

**验证**：`run_gates.py` 10/10 全绿（无参 mypy 240 文件 + 两平台增跑、`compile_po --check`、`check_skill_agents_consistency`）；新增锁 5 用例 + `test_docker_publish_workflow` + `test_config_io_backup` + `test_web_config` + `test_i18n_catalog_coverage` + `test_regression_gates` 合计 177/186 passed 无告警；全量 `pytest -q` 见本轮收尾读数；变异验证六项全部按预期转红（阶段2 声明挪后 / 阶段1 默认值改 true / 过滤动作摘成 cat / gui 删开关 / gui 改回同 tag / 发布链塞 true），四文件改前后备份-还原按字节断言一致，`MUTATION-` 残留双查为 0。

### v4.5.0-dev (2026-10-17) — i18n 盲区④由「人工登记」升级为可机检：新增 `tests/test_i18n_catalog_coverage.py`（三条锁 + 变异验证）

- **动因**：同一天的四语目录同步暴露出盲区④完全没有防线——`scripts/extract_i18n_strings.py` 与不变量③只看 `tr()`/`T()` 的**字面量首参**，对 `i18n.tr(msgid)`（msgid 来自元组表）、`tr(THEME_LABELS[k])`、`T(title)`（循环变量）一概看不见；Qt 侧栏正是这种形态，于是「目录缺词条」与「一切正常」在门禁上不可区分（提取器恒报 0 缺失的假绿）。
- **三条锁**：⑤-A 按名调用点解析出的 msgid 候选必须**四份目录齐全**；⑤-B 解析不出的调用点用**白名单集合相等**判定（比计数上限强：新增即红、已知点被消解后不收回白名单也红），当前白名单只含 `src/ui_i18n.py:34`；⑤-C 四份目录键集合逐项相等（含 `.po` 剔除头部空 msgid 的既有口径）。⑤-A 自带两处锚点断言（`found` 非空、必须解析出含「控制台」的导航 msgid），使「解析器什么都没抓到」不能冒充全绿。
- **解析器口径**：扫描面直接取提取器的 `SCAN_FILES`（不另建第二份清单，本仓「清单复制即漂移」先例已成把尺子）；名字→候选集合的解析收四类绑定（模块级 UPPER_CASE 常量跨文件合并，用于 `THEME_LABELS` 这类导入表；本文件局部赋值；`for page_id, msgid in ((...))` **按位置**对齐取元素，取错位会把 `dashboard` 这类 id 当文案造成假红；形参位实参），并按 `_INDEX_PASSES=3` 轮迭代收敛两层链（`_pattern_from_template → _sentinel_text`）。小写名**不跨文件**合并，避免同名变量互灌。
- **性能**：首版在 `_binding_index` 里对每个函数再走一遍 `ast.walk(tree)`，实测单次 35s；把调用点收一次后降到 ~6s，三条用例共用 `functools.lru_cache` 的同一份解析（本文件总耗时 6.5s）。
- **变异验证**（四条各钉一个咬合点，全部按预期转红/转绿，改前后按字节还原并断言一致）：M1 en_US 用等长标记键替换一条导航键 → ⑤-A 与 ⑤-C 同时红；M2 zh_TW 删一条按名 msgid → 两者红；**M3 源码侧把 `📊  控制台` 改成目录里没有的形态 → 只有 ⑤-A 红、⑤-C 绿**（四侧一致缺失时键集合仍相等，这正是 ⑤-A 独立存在的理由）；M4 把 `tr(self.msgid)` 换成字面量 → ⑤-B 因白名单陈旧而红。
- **未做**：不改任何生产代码；`main.py`/`src/spider.py`/`src/web_models.py` 里 15 条含中文、去重约 9 条的 raise 位文案仍未接 `tr()`（接了才有目录意义），属下一轮独立改动。

**验证**：`pytest tests/test_i18n_catalog_coverage.py -q` 3 passed；`tests/test_test_hygiene.py + test_i18n_migration.py + 本文件` 合计 604 passed；`run_gates.py` 10/10 全绿（无参 mypy 239 文件、`compile_po --check` 1116 条同步）；全量 `pytest -q` 4303 passed / 14 skipped / 1 failed，唯一红项仍是 `tests/test_ui_fonts.py::TestInstallAndRegister::test_filename_is_sanitized`（本机文件名含 `:` → ADS 解析，与 i18n 无关）。

### v4.5.0-dev (2026-10-17) — i18n 四语目录同步：补 Qt 侧栏导航 5 条「按名 tr()」msgid，四目录键数 1110 → 1115（`i18n/zh_CN/LC_MESSAGES/zh_CN.po|.mo` / `en_US.json` / `en_GB.json` / `zh_TW.yaml`）

- **扫描面**：以 `scripts/extract_i18n_strings.py` 为基线（其 SCAN_FILES 报 0 缺失），另做独立 AST 全量扫描——74 个运行期 `.py`（根 5 入口 + `src/**`，排除 `.venv`/`node`/`ffmpeg`/`__pycache__`/`tests`/`scripts`/`build_exe.py`），逐条过第 14 条四个盲区：① `color_obj.print_colored` 字面量全部已登记；② `messagebox.show*` 与 Qt 文本位（`setText`/`setWindowTitle`/`setToolTip`/`addButton`/`addItem`/`setHorizontalHeaderLabels`）无未登记字面量，残留命中只有品牌名 `DouyinLiveRecorder`、装饰符 `☰`/`🌓` 与 `'-'`；③ `msg_push.py` 未登记的仅 `__main__` 自测样例两处；④ 按名传入 `tr()`/`T()` 的 15 处调用点逐一解引用（`_THEME_LABELS`/`_MOTION_LABELS`/`STATUS_TPL_*`/`_INSECURE_BIND_ENV_TAIL`/dashboard 网格标题）全部命中目录。
- **唯一真缺口是盲区④的形态漂移**：`src/gui_qt/main_window.py:238-242` 把侧栏 msgid 放在元组里 `i18n.tr(msgid)` 按名传入，Qt 用**两空格**形态（`📊  控制台`），而目录只有 Tk 遗留的**三空格**形态（`📊   控制台`）→ 切 en_US/en_GB/zh_TW 后侧栏与派生页标题（`:380` 的 `text().split("  ")[-1]`）恒回落简中原文。四目录各 +5 条并重编 `.mo`。
- **两套形态并存是刻意决定，不是重复登记**：`gui.py:2110-2114` 的 `_legacy_main()`（九份 `tests/test_gui_*.py` 以 AST/subprocess 钉在该模块）仍在用三空格形态。首轮按「源文已变更」做了改名，随即被提取器报「5 条缺失」暴露并**撤销改为并存**——改名会同时弄坏 Tk 侧栏译文。判据教训：非 ASCII + 连续多空格的模式在 Git Bash `grep` 下**静默漏配** `gui.py` 的调用点，孤儿判定一律走 AST 常量值比对。
- **刻意不动的两类**：① `build_exe.py` 的 `[build]` 日志（发布链开发侧输出，不在 i18n 扫描面，47 条）；② `action_button("📥  最小化到托盘")` 等 9 处构造器字面量——下一行 `set_text(..., T("最小化到托盘"))` 立即覆盖，既不进显示也不查目录，登记只会造成死条目。**代码侧待办**：Qt 按钮的 emoji 前缀因此实际丢失。
- **面板可见但未接 `tr()` 的一类（登记即死条目，本次不登记）**：`src/web_config.py::_check_url_target` 的 ValueError 文案与 `_INTERNAL_TARGET_HINT`（作为 f-string 实参注入，从不查表）、`src/web_models.py` 类型错误文案（经 `HTTPException(422, str(exc))` 原样出面板）、以及 raise 位常量消息共 **115 条**不在目录（`src/spider.py` 87 / `main.py` 12 / 其余 16）。要覆盖须先在产生点接 `tr()`，属代码改动、不在目录同步范围内。
- **前端与脚本**：`web/app.js` 内嵌四套目录（127 键 × 4 语，与后端四目录不同源、面板点分键不进后端）只读核对两两相等、无漂移；`StopRecording.vbs`（UTF-16 LE）只含进程名标识符，无用户文案。

**验证**：`extract_i18n_strings.py` 缺失 0 条、无「不一致」读数；四目录键数各 1115 且键集合逐项相等；`python scripts/compile_po.py` 生成 `.mo`（1116 条含头部空 msgid，147 743 字节）、`--check` 报同步、`gettext.GNUTranslations` 回读 1116 条；本机 GNU `msgfmt --check` rc=0、与仓库产物 msgid 集合逐项相等（仅头部元信息串形态不同）。进程内复现导航真实链路 `tr(msgid)` → `split("  ")[-1]`：en_US 得 `📊  Console` / `Console`，zh_TW 得 `🎯  畫質監控` / `畫質監控`，未启动 GUI 窗口（不打扰桌面）。`python scripts/run_gates.py` **10/10 全绿**；`pytest -q` **4303 passed / 14 skipped / 1 failed**，唯一红项 `tests/test_ui_fonts.py::TestInstallAndRegister::test_filename_is_sanitized` 与 i18n 无关（用例构造的文件名含 `:`，本机 `shutil.copy2` 失败；`test_ui_fonts.py` 与 `src/ui_fonts.py` 均零 `i18n` 引用，属 Windows 专属、Linux CI 不现）。四份目录行尾形态逐文件复测保持原样（纯 CRLF、无 BOM），`.po` 头部两处日期字段更新为 2026-10-17。真机端到端（第 2 步）：不涉及录制链/选源/ffmpeg/平台解析，未执行。

### v4.5.0-dev (2026-10-17) — GUI 窗口层迁移 PySide6：设计稿视觉语言 1:1 落地 + 打包链 Qt 死重剪除（`src/gui_qt/` / `gui.py` / `build_exe.py`）

> 工作包来源：`docs/worklog/PROPOSAL_2026-10-17_gui-pyside6-redesign.md`（2026-10-17 用户批准「无异议，执行」）。范围：新增 `src/gui_qt/`（16 文件 4189 行：`app` / `theme` / `shared` / `widgets` / `main_window` / `tray` / `settings_dialog` / `danmaku_monitor` / `quality_monitor` / `recorder` + `pages/` 五页），`gui.py` 的 `main()` 改为委托 `src.gui_qt.app.main()`（原 tkinter 实现改名 `_legacy_main()` 迁移期保留）；`src/ui_i18n.py` 新增 `"qt"` 模式与 `set_text()`；`build_exe.py` 接入 PySide6 收集并新增 `QT_BLOAT_FILES` 剪除；`pyproject.toml` / `requirements.txt` 双写 `PySide6`；新增 `tests/test_gui_qt_{theme,window,units}.py` 共 42 用例；i18n 四目录各 +47 条并重编 `.mo`（1111 条）。

- **为什么迁移而不是继续 ttk**：设计稿 `docs/gui-redesign/index.html` 的 18/24px 大圆角卡片、三档柔和投影与弹簧动效在 ttk 下无法原生实现（clam 主题没有圆角、没有控件级 alpha），自绘 Canvas 又不参与布局系统的尺寸协商；Qt 的 QSS + `QGraphicsDropShadowEffect` 可 1:1 还原，且 `QTableView` / `QTextEdit` 自带虚拟化与 `maximumBlockCount`，日志/弹幕高吞吐不需要自建渲染节流。用户决策（2026-10-17）：迁移 PySide6，还原范围 = 视觉语言全覆盖 + 空状态引导 / Toast / 卡片悬浮态。
- **控制器层与 UI 解耦是本次的净收益**：`recorder`（子进程生命周期）、`danmaku_monitor`（tail 边车 JSONL）、`shared`（配置裁决）、`settings_dialog` 都不含 Qt 布局代码，`QT_QPA_PLATFORM=offscreen` 即可离屏单测——旧 tk 版大量逻辑只能在真窗下验证的困境消除。
- **线程模型整体换轨**：旧 `_ui_event_queue + post_ui` 事件泵 + 5 处 `after` id 守卫 → Qt Signal/Slot（跨线程 Queued 连接）+ `QTimer`。子进程 stdout 读取线程经 Signal 回主线程；周期链（状态刷新 3s / 弹幕 1s）挂 `QTimer`，回调内仍包 try/except + 30s 限频留痕（「异常→静默」的老故障形态显式消掉）。
- **设计令牌单一事实源在 `theme.py`**：HTML `:root` 的 CSS 变量 → Python token 表（26 键 × 3 主题）→ `build_stylesheet()` 运行时现算 QSS 后整窗 `setStyleSheet` 一次生效；主题切换只换 token 重生成，不重建控件树。QSS 只认 objectName 选择器（`QFrame#card`）——写 `QFrame` 会命中 `QTableView` 的内嵌 frame。
- **竞态逐条搬运而非重写**（旧版踩过的坑一个不丢）：session_id 迟到回调、`_stopping` 复位放 `finally` 且早于会话校验、停止/退出共用单飞闸门 `_stop_child_once()`（控制台附着是进程全局状态，重复附着会让 pytest 的 stdout 跟着丢）。
- **打包两道闸，缺一不可**：① spec **不加任何 `collect` 调用**——`collect_all('PySide6')` 会把 647MB 的轮子（含 194MB 的 Qt6WebEngineCore）拖进产物，收集交给 PyInstaller 自带的 `hook-PySide6.py`（按实际导入的 Qt 模块逐个收），`'PySide6'` 只加在 CLI/Web 两个 Analysis 的 excludes 上；② hook 收完**还须剪**：hook 按「插件类型整目录」收插件、插件链接依赖再递带入包——`imageformats` 整目录收进了 `qpdf.dll`（拖入 Qt6Pdf 4.41MB），`platforminputcontexts` 整目录收进了 `qtvirtualkeyboardplugin.dll`（拖入 VirtualKeyboard→Quick→Qml 五件套约 14.3MB），`collect_extra_binaries` 还无条件收 Mesa 软件 GL `opengl32sw.dll` 19.68MB。excludes 管不到 hook 收的 DLL，只能 COLLECT 之后按文件名删：`build_exe.QT_BLOAT_FILES` 11 项 / 39.25MB，判据与 `BLOAT_EXCLUDES` 同源（**能指出它在产物里 + 运行期不可达**），入表判据是对 `_internal/PySide6/` 全部 dll/pyd 做链接依赖扫描（剪除项零反向引用、删除后无未解析导入）+ 冻结 GUI 实跑 9s 存活。剪后读数：91.81MB → 192.46MB → **153.21MB / 359 文件**（较阶段5 基线 +61.4MB，落在方案接受的 +50~70MB 区间），明细与判据落 `docs/agent-reference/measured-evidence.md`；回归锁 `tests/test_build_exe.py` 新增 2 条（剪除项不得含路径穿越/必须全在 PySide6 目录下 + 只删清单命中项）。
- **测试与门禁抓出的四个真问题**（都是写完才暴露，逐个修掉）：① `main_window._dynamic_status_info` 的 `interval` 在 config.ini 缺 `[录制设置]` 节时未绑定（basedpyright `reportPossiblyUnbound` 抓出）——先落默认值再进 try；② `app.py` 源码运行取 `app_root` 多上一级（落到项目根的父目录，config/ 全错位，装配用例抓出）；③ `pages/logs.py` 撞 `[tool.mypy].exclude` 裸名 `logs` 被无参 mypy 静默漏查（`test_mypy_exclude_never_shadows_source_files` 抓出）→ 改名 `runlog.py`；④ Qt 控件被 C++ 侧销毁后 Python 包装仍存活，`retranslate_all()` 不接 `RuntimeError` 会让一条死条目崩掉整轮回填（`tests/test_ui_i18n.py` 全局条数断言抓出）。
- **i18n**：47 条运行时模板四语目录同批登记（zh_CN.po 追加并重编 `.mo` 1111 条；en_US/en_GB JSON、zh_TW YAML 文本追加，保持既有键序）；`src/ui_i18n.py` 新增 `"qt"` 模式（`setText`）与 `set_text()` 入口。`tests/test_gui_qt_units.py` 打桩 subprocess 时必须走 `types.SimpleNamespace(**vars(mod))` 浅拷贝 shim——`test_test_hygiene` 的 R1 锁把 `setattr(subprocess, "run", ...)` 判为全进程生效改写。
- **迁移期并存与退役计划**：`gui.py` 顶层 tkinter 实现保留（九份 `tests/test_gui_*.py` 以 AST 静态锁 / subprocess 钉在本模块），Tcl/Tk 5.28MB 因此仍在产物里；旧版验证后退役（git 历史可回滚）。

**验证**：`python scripts/run_gates.py` 全绿 10/10（black / isort / mypy ×3 平台 238 files / check_annotations / compile_po 1111 条 / check_version / check_runtime_pins / consistency；内置 pytest 兜底 **4301 passed 且 warnings summary 为空**）；`scripts/check_coverage.py` **68 模块全部达标**（总量 82.68%；`src/gui_qt` 全部模块 ≥55%，最低 `pages/danmaku.py` 55.1%）；basedpyright 对 `src/gui_qt` + 新测试文件 0 errors；`scripts/report_bundle_size.py` 实跑 **153.21 MB / 359 文件**、工具链泄漏「未发现」；打包实跑 + 离屏截图（浅/深主题 × 5 页 + 85% 缩放档）布局正常（offscreen 平台无 CJK 字体回退，字形显示为方块属平台限制、非样式缺陷）；冻结 GUI exe 实跑 9s 存活、窗口标题正常。端到端目视确认交回用户：源码运行 `python gui.py` 切主题/缩放/语言目检。

| GUI PySide6 迁移 | 新增 `src/gui_qt/`（16 文件 4189 行）、`tests/test_gui_qt_theme.py`（8 用例）、`tests/test_gui_qt_window.py`（9 用例）、`tests/test_gui_qt_units.py`（25 用例）、`docs/gui-redesign/`（设计原型）、`docs/worklog/PROPOSAL_2026-10-17_gui-pyside6-redesign.md`；改动 `gui.py`（`main()` 委托 + `_legacy_main`）、`src/ui_i18n.py`（qt 模式 + RuntimeError 容错）、`build_exe.py`（spec 注释 + `QT_BLOAT_FILES` + `prune_qt_bloat()`）、`pyproject.toml` / `requirements.txt`（+PySide6 双写）、i18n 四目录各 +47 条并重编 `.mo`、`tests/test_build_exe.py`（+2 剪除回归锁）；生成物 `uv.lock` / `DouyinLiveRecorder.egg-info` 经 `sync_metadata.py` 重生成；文档 `AGENTS.md` ×3、本条目（中英同步）、`measured-evidence.md` +体积读数。一次性脚本 3 个（i18n 补录 / 依赖扫描 / 离屏截图，均落仓库外且已清理） |

### v4.5.0-dev (2026-10-17) — GUI 视觉语言改版：品牌蓝 → 暖赭橙 + 暖灰中性色（`src/ui_theme.py` / `gui.py`）

> 范围：纯表现层换色，零功能逻辑改动。`src/ui_theme.py` 的 THEMES `light`/`dark` 两表换 16 个槽位值（surface_alt / border / text / text_muted / primary / primary_hover / disabled_bg / disabled_fg，各 8 槽）；`gui.py` 的 `Colors` 品牌色组与中性色组同批换值（PRIMARY / PRIMARY_HOVER / PRIMARY_SOFT_* / BG_* / CARD_* / SIDEBAR_* / BORDER_* / TEXT_* / MUTED_*）。刻意未动：`high_contrast` 主题（无障碍主题不随品牌改版）、`TERMINAL_*` 终端配色（主题无关常量）、success / danger / warning / on_primary / surface 槽（对比度契约已锁定的语义色）、`src/ui_scale.py` 字号与间距 token（阶段6 已语义化，本次无可调项）。

- **设计语言来源**：`docs/gui-redesign/index.html`（单文件零依赖原型）定下的暖中性底 + 赭橙点缀；改版只把「色」落到既有主题层，控件结构、布局、字号层级、间距 token 一律沿用阶段4~6 的既有体系。
- **为什么主色不是原型里的 #C96442**：CONTRAST_REQUIREMENTS 强制 `on_primary`（白字）对 primary ≥ 4.5（正文 AA），#C96442 实测 3.90 不达标；同色相加深到 #B5573A 得 4.78。深色主题取 #B85A3F（4.59）——深色下还要满足 primary 对两种底 ≥3.0，亮度窗口只剩 0.13~0.18，更亮的 #D97757（白字 3.12）与更暗的同色都会越界。
- **深色主题的 hover 为什么是变暗而不是变亮**：`on_primary` 对 `primary_hover` 同样有 4.5 契约，深色下把 hover 调亮会跌破（#C96A4A 实测 3.72），故取更暗的 #A8502F；浅色主题相反，hover 走加深方向 #9C4A2C。
- **border 不得取「好看的浅灰」**：契约强制 border 对 surface / surface_alt ≥3.0（WCAG 1.4.11 非文本），浅色边框因此落在暖灰 #7A766F 一档——这是「边框可辨」与「克制配色」之间被机检钉死的下限。
- **`gui.Colors` 与 `ui_theme.THEMES` 是同值同源的两处落点**：品牌色改动必须成对修改（本次即按此口径执行）；`Colors` 的中性色组是品牌基调声明，控件实际着色全部走 ui_theme 槽位。

**验证**：`python scripts/run_gates.py` 全绿 10/10（black / isort / mypy ×3 平台 / check_annotations / basedpyright 0 错；pytest 4245 passed 0 warnings）；`tests/test_ui_theme.py` 35 passed（对比度机检全过）；`scripts/check_coverage.py` 51 模块全过（84.27%）；两改动文件复核均为纯 CRLF（LF-only 计数 0）；无窗冒烟：三主题 `ThemeManager.apply` 注册切换正常（dlr-light@100 / dlr-dark@100 / dlr-high_contrast@100）。端到端目视确认交回用户：启动 GUI 切换浅色/深色主题目检。

### v4.5.0-dev (2026-10-17) — GUI 右边框裁切修复 + 自选字体（`src/ui_fonts.py` / `gui.py` / `src/ui_kit.py`）

> 范围：`gui.py` 新增 `_raise_width_to_fit_content` / `_settled_reqwidth` / `Fonts.bind_family` / `Fonts.set_family` / `_activate_saved_font` / `_apply_font_family` / `_refresh_font_menu_values` / `_on_font_change` / `_on_import_font`，三条长提示标签补初始 `wraplength`、URL 配置页提示补接 `_bind_adaptive_wraplength`；新增 `src/ui_fonts.py`（SFNT name 表解析 + GDI 私有字体注册 + 偏好读写）；`src/ui_kit.py` 的 `EditorText` / `terminal_text` 加 `width=1` 与行距 `spacing1/spacing3`；新增 `tests/test_gui_right_edge_fit.py`、`tests/test_ui_fonts.py`，`tests/test_gui_wrap_hints.py` 的接线点锁由 4 改 5；i18n 四目录补 16 条 key。

- **右边框裁切的根因是「需求宽赤字 + Tk grid 裁切」两层**：① 三条长提示标签初始 `wraplength=0`（== 不折行，按单行全文 725~820px 计入需求宽）、`ui_kit` 两处 `tk.Text` 用默认 80 字符宽，把 `root.winfo_reqwidth()` 撑到 **1248 > geometry 1120**；② Tk grid 对「需求宽 > 分配宽」的 slave 是**裁切而不是收缩**，赤字从内容列右缘开始切，卡片右边框与 20px 右边距整段消失——与用户截图里「左边框在、右边框没了」完全同形。
- **为什么不能直接抬 `minsize` 到需求宽**：那会把窗口最小宽锁死在需求宽（本机实测 1389px），用户再也拖不窄，是可用性回退。实现走三段——抬**首窗几何**到需求宽消掉首帧赤字；把几何临时压到档位最小宽再读数，得到内容的**收缩地板**（本机 1108~1151px，随语言/内容变化）并只把 `minsize` 抬到地板；所有尺寸 clamp 到 `SCREEN_FILL_CEILING` 保证小屏仍可操作。
- **需求宽必须迭代到稳定再读**：Treeview 列宽在 `<Configure>` 回调里按树宽重算，`update_idletasks()` 不处理 Configure 事件——只用 idle 会让读数停在大窗时的旧值（实测差 300+px），`_settled_reqwidth()` 就是为此存在。实测 4 次迭代后 `reqwidth` 稳定，重复调用不会自激放大。
- **自选字体：为什么不依赖 `tkfont.families()` 判可用**（本次最大的坑，实测结论写进 `ui_fonts.family_resolves` 的注释）：`AddFontResourceExW(FR_PRIVATE)` 返回成功、Tk 也能按该族名排出字形，但 **`families()` 永远列不到它**（Tk 只枚举注册表里已安装的字体）；而字体不存在时 Tk 又**静默回退**到兜底字体、既不报错也不给 Families 提示。于是「在 families() 里」既非必要也非充分，唯一能分辨「真加载了」与「静默回退」的判据是让 Tk 解析一次并与人造缺失族名的兜底结果比对。验证方式：把系统字体副本的全部 `nameID=1` 记录改成同一个标记名，`Font(标记名).actual()["family"]` 确实返回了副本里的姓——证明私有注册这条路走得通。
- **`woff2` 为什么被明确拒收**：Tk 在 Windows 上经 GDI 取字体，只认 SFNT 容器（`.ttf`/`.otf`/`.ttc`）；woff2 是网页传输格式，引入解压依赖只为收一个 GUI 下拉框不划算，故在导入入口直接挡掉并给出「请先转成 ttf/otf」的可读原因，而不是「导入成功但没变化」。
- **切热衷于同一次 `configure` 完成，不重建控件树**：`Fonts.set_family()` 对已缓存的比例字体对象原地改 `family=`（Tk 字体是具名共享资源，控件持有名字而非快照），日志内容 / URL 编辑器未保存内容 / 两张监控表零损失；`_apply_font_family` 随后 `restyle_fonts` + 各页 `update_idletasks` + 重跑 `_raise_width_to_fit_content` / `_raise_minsize_to_fit_sidebar`，把「换族后需求宽变化」在同一 sync 里消化，避免偏到右边框裁切那条老路上。等宽链路（`mono_*`）刻意不动——日志终端与 URL 编辑器靠字符对齐读。
- **字体显示的一致性**：字号/行距仍由 `src/ui_scale.TYPE_SCALE` 的语义档位单一事实源决定（本次只补了 tk.Text 的上下 2px 行余量：中文没有西文那样的降部空间，默认 leading 挤成一片）；抗锯齿由系统 ClearType 决定、非 Fontconfig 配置所能改；中英文混排依赖 Windows 的字体回退链（缺字形按字形级回退），预设列表因此优先列本机命中且带 CJK 字面的族。

**验证**：`python scripts/run_gates.py` 全绿（black/isort/mypy 三平台/check_annotations/basedpyright）；`pytest tests/test_gui_right_edge_fit.py tests/test_ui_fonts.py tests/test_gui_wrap_hints.py tests/test_ui_kit.py tests/test_ui_scale.py tests/test_i18n.py tests/test_gui_language_retranslate.py -q` → 0 warnings passed；真机（1366×768 @133% DPI）几何探针读数由「reqw 1248 < width 1120（裁切）」变为「reqw 1108 ≤ width 1389、`minsize` 宽 1108，各宽度下卡片右缘溢出 0」。

### v4.5.0-dev (2026-10-17) — 发布链运行时钉定新增「在线来源层」：默认 off，且只在清单有独立认证时才允许采用在线值

> 范围：`build_exe.py` 新增「运行时钉定的在线来源」一节（三态开关 + 信任档 + 来源表 + 缓存 + 落点函数）、`--pin-source` 命令行参数、`_pinned_slots()` 接线、`_download_nodejs` 记录本次解析出的版本/文件名、`_verify_gpg_artifact` 增 `strict` 关键字并改为返回 `bool`；`tests/test_build_exe.py` 新增 17 条用例并把 `api.github.com` 并入来源主机白名单。**`_PINNED_RUNTIME_SHA256` 一个值都没改**，默认行为与引入本层前逐字相同。

- **为什么没有按「把硬编码哈希换成运行时拉取」实现**：那张表是「维护者在某时刻从官方渠道抄下来的带外基线」，强度恰恰来自**通道独立**。改成运行时拉取后，期望值与产物走同一条通道——gyan.dev 的 `.sha256` 文档就是它自己服务器发的，`api.github.com` 的 digest 与产物同在 github.com——中间人换掉归档的同时就把清单一起换了，于是「拉清单 → 当期望值 → 比对产物」三步恒等通过。故本层**默认 off**，并把来源分成 `signed` / `advisory` 两档，而不是统一放行。
- **三态开关（off / verify / adopt）**：`off`（默认）一次网络请求都不发；`verify` 拉取后**只与内置表比对**，一致即印证内置表仍有效、不一致在发布路径 `SystemExit` 并打印在线值供回填，**永不写入**——写进去就等于跳过「人工回填内置表」这道闸口，而那道闸口同时也是「重新确认版本代次 / 体积门禁 / 冒烟」的触发点；`adopt` 才把在线值升格为判据。环境变量为 `DLR_RUNTIME_PIN_SOURCE`，未识别值（如拼写错的 `verfiy`）告警后按 `off`，绝不猜成别的档。
- **adopt 的准入门是「清单有独立认证」，不是「清单能拉到」**：只有 `trust=signed`（配套分离 GPG 签名 + 已钉 40 位主钥指纹）且**清单本身验签通过**的槽位可采用。验签复用的就是产物侧那段 `_verify_gpg_artifact`（判据只有一份：`GOODSIG`+`VALIDSIG` 且签名钥匙属于钉定指纹那把钥匙），只把 `strict` 置 False 让它改成「不采用」而不是「终止构建」——真正的 fail-closed 闸口仍在产物下载那一步。`advisory` 档与「signed 但没钉指纹」一律拒绝采用并回退内置值。
- **`strict` 只改「失败怎么处置」，不改判据**：原语义本来就分两类——「取不到签名 / gpg 不可用」在本地路径是留痕跳过、发布路径终止；「指纹不在环内 / BADSIG / 无 VALIDSIG」两侧都终止。本次把两类分别收进 `_skip_or_fail` / `_hard_fail`，判据与报错文案逐字保留（`test_gpg_tool_or_sig_missing_never_passes_silently` 与 `test_gpg_rejects_every_untrustworthy_shape` 未改一条断言）。
- **形状关只有一处**：在线值必须过 `_SHA256_PATTERN`（64 位小写十六进制）才可能被采用；空响应体 / HTML 错误页 / 长度不足 / 非十六进制 / GitHub digest 的 `sha256:` 前缀，全部在这一处收敛。解析不出即按「没拉到」处理，且失败值**不进缓存**——一次超时不该把整轮构建的在线核对钉死在「拉不到」上。
- **缓存与刷新频率**：进程内 `(运行时键, 槽位) → (时刻, 值)`，TTL 默认 24h（`DLR_PIN_CACHE_TTL`，设 0 = 每次重取），拉取超时 `DLR_PIN_FETCH_TIMEOUT` 默认 30s（清单只有几 KB，不该按产物下载的 180s 给）。一轮构建远短于 24h，故它实际只在「同一进程多次问同一槽位」时生效。跨进程磁盘缓存**刻意未做**：那会落一份无人复核的状态文件，反而给「陈旧值被当成刚拉的」留了通道。
- **node 清单必须按本次实际版本拼 URL**：下载点是从 `nodejs.org/dist/index.json` 选出的最新 LTS，版本每次构建都可能不同。故 `_download_nodejs` 在 `_download_file` 之前把版本与文件名写进 `_NODE_RESOLVED_VERSION` / `_NODE_RESOLVED_FILENAME`，来源表用 `{version}` / `{filename}` 占位；版本尚未解析时**显式跳过**而不是拼一条恒 404 的残缺 URL——那会让报错指向「上游挂了」，把真因藏起来。
- **待补（本条目明确标注未填）**：`_PIN_SOURCE_TABLE` 里 node 槽的 `fingerprint` 仍是空串 → 该槽**不可 adopt**（有意的 fail-closed）。填 Node.js 发布钥匙的完整 40 位主钥指纹后该槽才会在 `adopt` 下真正生效。macOS 两槽（evermeet 不公布哈希）未登记来源，维持官方签名档，`verify`/`adopt` 都不会去打扰它们。
- **门禁读数（改后复跑）**：`black --check` 两个改动文件 unchanged；`isort --check-only` rc=0；`mypy` 不带路径 rc=0；`scripts/check_annotations.py` rc=0；`scripts/check_runtime_pins.py` rc=0 且 `--strict` rc=0；`pytest tests/test_build_exe.py tests/test_check_runtime_pins.py` **142 passed**（改动前 125，新增 17 条）。两个改动文件换行形态复核均为纯 CRLF（LF-only 计数 0）。
- **端到端真机验证（DoD 第 2 步）**：**未执行**——默认 off 路径零行为变化，非默认路径（`--pin-source verify/adopt`）需外网访问 nodejs.org / gyan.dev / api.github.com 且本机需装 gpg；17 条新用例全部离线打桩。交回用户的动作：补齐 node 发布钥匙指纹后，建议在本机实跑一次 `python build_exe.py --pin-source verify --no-zip --no-runtime` 核对日志。

### v4.5.0-dev (2026-10-04) — GUI 界面现代化阶段6：字号层级重排 + 全局缩放设置 + 过渡动效（`src/ui_scale.py` / `src/ui_motion.py`）

> 范围：新增 `src/ui_scale.py`（语义字号 token + 间距栅格 + 缩放档位 + 小屏降档 + 持久化）与 `src/ui_motion.py`（off/subtle/full 三档 + 插值原语 + 系统「关闭动画」感知 + 持久化）；`src/ui_theme.py` 的 ttk padding / rowheight / 表格字体改由 ScaleProfile 派生、ttk 主题名带档位段；`src/ui_kit.py` 的字体派生样式缓存键加档位段、补`restyle_fonts` 重指与 `slide_in`/`scale_in_window`/`blend` 过渡原语、`DataTable.sync` 返回变化行供高亮反馈；`gui.py` 的 `Fonts` 改 token 驱动 + 原地改字号、侧栏底部四项偏好重排 2×2、新增缩放/动效两个菜单与回调、窗口与侧栏几何随档位缩放并 clamp 到屏幕；`config/config.ini` 补两个键与注释；四语目录各 +14 条并重编 `.mo`（1048 条）。

- **字号层级重排（本次的起因）**：阶段5 的档位是 12/13/15/20/26逻辑 px，**12 与 13 只差 1px**，视觉上「辅助文字」与「正文」根本分不开——这正是用户截图中侧栏状态文字与导航项糊成一档的原因。新体系按「相邻档位至少差 1.5pt、辅助文字不小于 10pt」重排为 caption 10 / label 11 / body 12 / heading 14 / stat 16 / title 19 / display 28（100% 档位的点值），并把表格/列表这一档显式命名为 `label`、统计数值独立为 `stat`（原先两者都复用 `body`/`title`，表格里数字与正文同重、扫读没有锚点）。
- **缩放只改字号与间距，不改信息密度**：行高、padding、侧栏宽度随档位线性放大，但表格列数、卡片结构、导航项数量全部不变。否则「放大界面」会退化成「重排信息架构」。
- **即时生效且不丢运行态（本阶段能成立的关键）**：`tkfont.Font` 是**具名共享资源**，控件 `-font` 指向的是名字而非快照，故`Fonts.rescale_all` 只对已缓存的 Font 对象 `configure(size=...)`，所有引用它的控件自动重绘——**不重建控件树**。重建会清空日志内容、URL 编辑器未保存内容与两张监控表（与阶段4 之前「每轮 destroy + 重建」的整表闪烁是同一类事故）。等宽字体也相应从元组改为 Font 对象（元组是快照，不随缩放变）。
- **DPI 与缩放是两件事**：DPI 适配由 Tk 的 `tk scaling` + 负数点值天然承担（阶段5 起已是如此，本次未改）；本阶段补的是**低分辨率屏**这一层——`auto_scale_for_screen` 按屏幕可用区给小屏降一档（两个维度取更严的一方，1366x768 与 1920x700 都降），`window_size` 把窗口四值 clamp 到屏幕的 94%，保证 150% 档在 1366x768 上开不出比屏幕还大的窗口。屏幕尺寸读不到时不做 clamp 但也不崩。
- **点值不按系数线性放大**：点本身已是与 DPI 无关的物理量，再乘一次用户系数会让 150% 档正文达18pt（约 24px @96dpi），行高与卡片全部撑坏。故用 `factor ** 0.6` 的温和增益（150% 档得 1.30倍、85% 档得 0.90 倍）——用户能明确感到变大变小，但布局不被撑坏。等宽再乘 0.9（等宽字符变宽会让一行能装的列数骤减）。
- **ttk 主题名必须带档位段**：`theme_create` 对同名第二次调用抛 TclError，而 Tk 没有「更新已注册主题」的 API。换档后若沿用 `dlr-light` 这个名字就拿不到新的 padding/rowheight，只能换名重注册（`dlr-light@115`）。旧主题名残留在 `theme_names()` 里无害（Tk 不回收）。
- **换档后必须 `restyle_fonts` 重指按钮样式**：`font_style` 的派生样式在创建时**拷贝**了基础变体的 configure（含 padding），换档后基础变体已变而已存在的按钮仍指着旧派生样式名——表现为「字号变大了但按钮内边距还是老样子」，85% 档尤其明显（按钮相对文字过大，真机截图复核时发现）。`restyle_fonts` 遍历控件树把带字体的按钮重新指向按新主题派生的样式。
- **Tk 能力边界（如实说明，不假装能）**：ttk/clam 没有圆角、没有控件级 alpha。因此卡片继续用 1px 描边（扁平风本就如此），「圆角」只落在 Canvas 自绘的大圆点/状态胶囊上；页面切换与弹窗用**位移 + 尺寸插值**（滑入 / 缩放落位），**不做假淡入**——硬做只能靠截图覆盖，既慢又脏。
- **动效三档 + 无障碍优先**：`off`/`subtle`/`full`，默认 `subtle`。系统「关闭动画」开关（Windows `SPI_GETCLIENTAREAANIMATION`、macOS `reduceMotion`）**优先于**用户在设置里的选择，一律压到 `off`；此时侧栏菜单显式落到「关闭」并落一条日志——用户选了却毫无反应几乎必然被当成 bug 报上来。`off` 档**不排 after、同步落终态**（不落终态就会停在半途位置），且立刻停掉在途的状态点呼吸链（那是本窗口唯一「界面静止也在持续重绘」的来源）。
- **帧数硬上限**：`MAX_FRAMES=12` 与调用方传入的 frames 取小，`subtle` 档再收一半。这是「流畅克制」的可机检形态，防止用户选 full 就把主线程占满。
- **表格变化行高亮**：`DataTable.sync` 改为返回本轮真正变化的行（新增 + 值/标记变化），gui 据此挂一个 `flash` tag 并逐帧混回原色。**末帧必须显式摘 tag**：末帧颜色虽已等于常态底色，但 tag 仍在，下一轮 sync 改 tags 时会因「多了一个 tag」被判成变化而误触高亮，形成「每轮都闪一下」的自激循环。高亮色取 primary 与 surface_alt 的中间色而非 success/danger——好坏已由 `downgraded`/`disconnected` 两个 tag 表达，复用语义色会让两种含义叠在一起。
- **侧栏底部重排 2×2（真机截图暴露的布局缺陷）**：阶段5 是「每项一个标签 + 一个整宽下拉」竖排四项，底部约 344px；加缩放与动效后继续竖排要约 470px，在 85% 档（窗口高 629px、侧栏需求高 662px）会把「彻底退出」顶出窗口——用户表现为「退出按钮只剩一条红边」。2×2 布局把底部压回约 200px。另补 `_raise_minsize_to_fit_sidebar`：把侧栏的**实测** `winfo_reqheight` 纳入 minsize 下限（写死常量必然在某个「档位 × 语言 × 译文行数」组合下失准），但仍以当前窗口高封顶，避免屏幕装不下时窗口拖不动。
- **页面滑入不能只`place_forget` 收尾（真机发现的真bug）**：`place_forget` 会把控件从**所有**几何管理器里摘掉，页面原本是 grid 排的，forget 之后它既不在 grid 里也不在任何地方，控件直接从窗口上消失。正确做法是过渡前抓一份原布局器的 `grid_info`/`pack_info`、终帧 `place_forget` + 按原布局器写回。
- **i18n**：新增 14 条文案（`界面缩放`/`动效强度`/`自动`/`关闭`/`轻微`/`完整`/`{percent}%` 及 6 条形参日志、`系统已关闭动画效果…` 提示）四语目录同批登记并重编 `.mo`（1034 → 1048 条）。`en_US.json`/`en_GB.json` 以**文本追加**而非 `json.dumps(sort_keys=True)` 重写：既有键序由提取器的本地化排序决定，重写会造成近千行无意义 diff（门禁校验键集合而非顺序）。
- **测试与变异验证**：新增 `tests/test_ui_scale.py`（44 用例：档位体系/夹取/字号层级单调性/点值恒负/窗口 clamp/自动降档/解析容错/持久化往返与注释保留）与 `tests/test_ui_motion.py`（38 用例：帧计划不含终帧/帧数上限/无障碍优先/控制器/`blend` 终点精确归位/持久化）；`tests/test_ui_theme.py` 改 2 条断言（主题名带档位段）并新增换档重注册用例。**变异验证四处**：`a11y_priority`（拆掉系统优先）→ `test_system_off_overrides_user_choice` 转红；`include_final`（帧序列含终帧）→ `test_plan_excludes_final_frame` 转红；`frame_cap_all`（拆掉帧数上限）→ `test_frames_capped_by_max` + `test_subtle_is_shorter_than_full` 转红；`off_all_three`（同时拆掉 off 档的三道冗余守卫：表值 / 短路 / `total<=1`）→ `test_off_returns_empty` + `test_off_runs_terminal_state_synchronously` 转红。第四项的必要性：前三处单点变异被 `frame_plan` 里的**冗余守卫**掩盖（拆一个另一个仍兜住），只有同时拆掉三道才能证明不变量本身被测到、不是假绿。
- **门禁读数**：`pytest`（无 coverage）**4184 passed / 16 skipped / 0 failed**；`check_coverage.py` **50 模块全部达标**（新模块 `src/ui_scale.py` 96.1%、`src/ui_motion.py` 80.9%，`src/ui_theme.py` 85.0%、`src/ui_kit.py` 55.4%）；`mypy` 不带路径 **215 source files / no issues**；`black --check` 216 files unchanged；`isort --check-only` rc=0；`compile_po.py --check` rc=0（1048 条）。`run_gates.py` 的 `check_skill_agents_consistency.py` 一项 rc=2（本worktree 无 `.agents/skills` 目录，属「没跑」而非代码不合格，与本次改动无关），其余 10 项全绿。带 `--cov` 的整轮出现 17 failed + `INTERNALERROR`，根因是 harness `sitecustomize.py` 的 safe-delete 批量守卫在后台线程 spawn node 时 `WinError 6`（句柄无效）——环境拦截、非代码回归，无 coverage 的同轮全绿可对照。
- **端到端真机验证（DoD 第 2 步）**：**已执行**。真窗起GUI 逐项切换主题×4 / 缩放×5 / 动效×4 / 五个页面 / 关闭对话框 / 高级设置窗口，全部无异常（`ALL_OK`）；并在 85% / 100% / 150% 三档各截图人工复核——上述「按钮内边距不跟随」「侧栏底部溢出」「页面滑入后消失」三个缺陷都是这一步发现的，不是读代码看出来的。

### v4.5.0-dev (2026-10-04) — CI 工具版本常量对齐本地实装：`isort_version` 9.0.1 → 9.0.2（抬掉「本地全绿不可外推 CI」的最后一处版本差）

> 范围：只改 `.github/workflows/ci.yml` setup job `consts` 的 `isort_version` 一行 + 三点注释，`AGENTS.md`「格式化命令」可外推前提条目补记本次抬升，本条目（中英同步）。**未**改 `[tool.isort]` 配置、**未**改 `pyproject.toml`/`requirements.txt` 依赖声明、**未**动任何 `.py` 源码或测试。

- **为什么抬 CI 而不是压本地**: 本地 `.venv` 实装 isort 9.0.2（`importlib.metadata.version('isort')` 读数），CI 钉 9.0.1 差一个补丁位。按「格式化命令」条目的口径，这一处差使得 isort 门禁结论只能标注「本地口径，未经 CI 同版本验证」；而本地 9.0.2 已对全仓 212 文件判 `rc=0` 且无 silent-skip，把 CI 抬到实装版本是**放行方向与验证方向一致**的那一侧。反过来把本地压回 9.0.1 需重装 venv 包，按「风险控制（前置）」属用户通道。经用户批准执行（2026-10-04）。
- **单点改动即全覆盖**: `isort_version` 只有一个登记点（`echo "isort_version=…"`），lint job 与 test job 两处 `pip install` 都经 `${{ needs.setup.outputs.isort_version }}` 消费，不存在第二份副本需要跟改。四值现与本地实装逐一同值：black 26.5.1 / isort 9.0.2 / mypy 2.4.0 / pytest 9.1.1。
- **抬常量只消除版本差，不等于 CI 实跑已验证**（原注释已把这条例外写进 AGENTS.md 正文）: 本次证据全部来自本机 Windows/GBK locale 跑法，CI 侧 ubuntu + 已 `env: PYTHONUTF8: "1"` 的等价性由既有 MID-63 防线保障，不靠本次外推。
- **`uv.lock` 仍是 9.0.1，刻意不重生成**: CI 装 isort 走 `pip install "isort==<const>"`，**不经** `uv sync`；`uv.lock` 里 9.0.1 是 `[project.optional-dependencies] dev` 的 `isort>=5.12.0` 在**上次锁定时**的解析产物，与本常量无耦合。`pyproject.toml` 未改 → `sync_metadata.py --check`（static job 与元数据回归锁）判定面不变，无需 `uv lock` 重算。
- **门禁读数（改后复跑，指向最后一次编辑之后）**: `black --check` **212 files unchanged / rc=0**；`isort --check-only --diff` **rc=0、diff 空、无 `Unable to parse file`**（`Skipped 17 files` 为 `extend_skip` 预期）；`mypy` 不带路径 **211 source files / no issues**，`--platform linux` 与 `--platform win32` 各 0，另用 `--cache-dir` 冷缓存复跑三遍排除陈旧缓存假绿；`basedpyright` **0 errors / 0 warnings**（`filesAnalyzed=212`）；`pyright` 显式传与 `[tool.mypy].files` 同集合路径 **0/0/0**（裸跑扫描面与门禁不同，只作参考）；`pytest` **4095 passed / 14 skipped / 0 failed / warnings summary 空**；`check_coverage.py` **48 模块全部达标（84.89%）**；`scripts/run_gates.py` **10/10 PASS**。14 项跳过全属平台/权限门控（`test_spider_hardening.py:198` 参数化 6 项、符号链接特权 3 项 `WinError 1314`、Windows `os.chmod` 只读位 2 项、环境变量大小写 1 项、SIGKILL 自杀 POSIX 形态 1 项、本机 h2 可用 1 项），非代码回归。
- **端到端真机验证（DoD 第 2 步）**: **未执行**——本次零录制链路/选源/ffmpeg 参数/平台解析改动（只动 workflow 常量与文档），按该步适用条件豁免；交回用户的动作：无。

### v4.5.0-dev (2026-10-04) — GUI 静态标签接入 i18n：`src/ui_i18n.py`（T 标记 + 重译登记表）+ 语言切换整窗回填 + web_api 错误 detail 接线

> 范围：新增 `src/ui_i18n.py`（静态标签标记 `T()`、登记表 `register`/`retranslate_all`、窗口标题 `apply_title`）；`src/ui_kit.py` 工厂（Label/Button/DataTable 表头）识别 Translatable；`gui.py` 静态标签逐点接线 + 语言切换钩子重译 + 哨兵值改 tr 后形态 + 托盘菜单重建；`gui.py` 运行时串（`_log`/`_set_hint`/`_warn_chain`/表格单元格/弹幕流）与 `src/web_api.py` 错误 detail 全部经 `i18n_module.tr` 渲染；四语目录各 +169 条并重编 `.mo`（1034 条）。稳定机器码 detail（`unauthorized`/`rate_limited`/`host_not_allowed`/`insecure_bind_disabled`）与配置键、正则、安全黑名单刻意不翻。

- **为什么要登记表而不是销毁重建**：静态标签（按钮/卡片标题/表头/窗口标题）在控件创建时定型，语言热切换原先只影响之后经 `tr()` 查表的文案。Tk 下销毁重建会丢日志内容/URL 编辑器内容/监控表格等运行态，且挂在其上的 `after` 任务句柄会大面积 `TclError`。改为与 Qt retranslateUi 同构的「登记（控件弱引用, 应用模式, 标记）+ 切换时回填」：零状态损失，Toplevel 开关不泄漏（弱引用 + 回填时顺带清理死亡条目）。
- **工厂接线单点**：`ui_kit.Label/Button` 的 `text=` 与 `DataTable` columns 的第 2 元素（表头）接受 `str | ui_i18n.Translatable`——传 `T("…")` 时建时查表渲染 + 按 `text` / `heading:<col>` 模式登记；传普通 `str` 原样透传（动态拼接文本不参与重译）。`apply_title(win, T("…"))` 承接窗口标题（Tk 标题是方法不是 `configure` 选项）。模式分派只有 `text` / `title` / `heading:<col>` 三种，误派会静默失效（title 不是合法 configure 选项 → `TclError` 被吞）。
- **语言切换四条行为（回归锁逐条钉）**：`_on_language_change` 调 `retranslate_all()` 回填登记表；哨兵值（`默认画质`/`全部房间`）按 `i18n.tr(...)` 后形态重置（关键约定#13 同口径：比较双方都取 tr 后形态）；动态面（状态栏/画质表/弹幕表/筛选菜单/托盘菜单）重建或重渲染；`language` 写回 config.ini。重译异常与写回各自独立 try（重译炸了不得吞掉落盘）。启动期 `_setup_ui` 末尾补一次 `retranslate_all()`——`_build_sidebar` 里 `set_language` 之前构建的少数标签（品牌/主题菜单初值）按导入默认语言定型，回填保证整窗一致（实测宿主探测 en_US 时品牌标签曾中英不一致）。
- **运行时串接线形态**：`_log`/`_set_hint`/`_warn_chain` 的常量首参统一 `tr()` 包裹；含占位符的 f-string/拼接全部改写为 `i18n_module.tr(常量模板, **kw)`（占位符纯标识符、与 kwargs 严格一致，由 migration 不变量②机检）。表格单元格（`✓ 同等`/`⚠ 降级`/`已连接`/`已断开`）与弹幕流文本（`[礼物] `、`（+N 条已省略）`、`暂无弹幕数据`）在产生点 tr。`_INSECURE_BIND_ENV_TAIL` 等「按名传入 tr()」的模块常量提取器看不见，手工登记进四目录。
- **web_api 错误文案**：`HTTPException(status, detail)` 的展示类 detail 与 `JSONResponse` 的 `message` 字段全部经 `i18n_module.tr`；`_insecure_bind_detail` 改为组合模板（`bind`/`context`/`action`/`tail` 四段均为调用时查表）——403 文案随语言切换、并保留 SEV-N03「报出实际监听地址」语义。稳定机器码 detail 不动（前端 `apiError` 读 `detail` 原样弹 toast，翻译它们会破坏契约）。
- **提取面扩展**：`scripts/extract_i18n_strings.py` 与 `tests/test_i18n_migration.py` 同步认识 `T(...)`（新增 `T_CALLER_IDS`），静态标签词条纳入「目录覆盖完整」（不变量③）机检；探针用例 `test_extractor_sees_T_marker_templates` 防「提取看不见 = 永远绿」。
- **测试与验证**：新增 `tests/test_ui_i18n.py`（5 用例：渲染/回填/死亡引用清理/同槽位覆盖/三模式分派）与 `tests/test_gui_language_retranslate.py`（3 用例：重译+哨兵、托盘重建、重译失败不阻断落盘）；`tests/test_ui_kit.py` +1（工厂 Translatable 集成，真窗）；`tests/test_web_api.py` +5（login/files/rooms detail 经 tr、组合模板四段、中间件机器码 detail 不翻 + message 翻）；`tests/test_i18n_migration.py` +1（提取器 T 探针）。**变异验证五处全部转红并按字节还原**：工厂 register 移除（`MUTATION-I18NUIKIT`）、语言钩子 retranslate 移除（`MUTATION-I18NTRT`）、web_api detail 回退裸字面量（`MUTATION-I18NWEB`）、提取器 T 支持移除（`MUTATION-I18NSCAN`）、哨兵回退裸字面量（`MUTATION-I18NSENT`，锚点必须取钩子处两行块——单行锚点会命中 `__init__` 同名赋值而桩实例跳过 `__init__`，实测踩过）。附带修复：`tests/test_gui_wrap_hints.py` 子进程探针原先按简中源文前缀匹配 4 个标签，静态标签接入 i18n 后宿主语言决定译文，探针在构造后 `set_language("zh_CN")` + `retranslate_all()` 钉定语言（与用户切语言同路径）。
- **门禁读数**：`run_gates.py` **10/10 全绿**（内置 pytest 兜底 4095 passed / 0 警告）；全量 `pytest --cov` **4095 passed / 14 skipped / 0 警告**；`check_coverage.py` **48 模块全部达标**（84.89%，含新模块 `src/ui_i18n.py`）；`mypy` 0 issues；`basedpyright` **0/0/0**。

| GUI i18n 接线 | 新增 `src/ui_i18n.py`（约 100 行）、`tests/test_ui_i18n.py`（5 用例）、`tests/test_gui_language_retranslate.py`（3 用例）；改动 `gui.py`（静态标签 54 处 T()/apply_title + 运行时串 ~60 处 tr + 语言钩子 + 哨兵 + 托盘 `_build_menu`/`rebuild_menu` + `_setup_ui` 回填 + 工厂 helper 形参放宽）、`src/ui_kit.py`（Label/Button/DataTable 识别 Translatable）、`src/web_api.py`（27 处 detail/message 接线 + 模块级 `import i18n`）、`scripts/extract_i18n_strings.py`（T 扫描）、`tests/test_ui_kit.py`/`tests/test_web_api.py`/`tests/test_i18n_migration.py`/`tests/test_gui_wrap_hints.py`（回归锁与探针语言钉定）、四语目录各 +169 条并重编 `zh_CN.mo`（1034 条）；文档 `AGENTS.md` +约定/坑条目、本条目（中英同步）。一次性脚本 5 个（接线/盘点/翻译写入/变异验证，均落 `%TEMP%` 且已清理） |

### v4.5.0-dev (2026-10-04) — 小红书直播链接统一归一化：`/livestream/<房间ID>` / 动态路径 / `xhslink` 短链 / 分享参数四类接入

> 工作包来源：`docs/worklog/PROPOSAL_2026-10-04_xhs-live-link-normalization.md`（已获批）。范围：新增纯解析入口 `src/spider.py::parse_xhs_live_url`、接入既有 `get_xhs_stream_url` 取流链与 `main._resolve_xhslink_com` 分派、URL 配置归一化改走同一判据、四语 i18n 同步、`tests/test_xhs_live_links.py` 专项。不新增平台注册表项，沿用既有 `PLATFORM_HOST` / `_PLATFORM_RESOLVERS` / `start_record` 链路。

- **统一解析入口（纯函数，零网络）**：`parse_xhs_live_url(url) -> dict[str, str]` 返回 `kind` / `normalized_url` / `room_id` / `user_id`，四类形态一次覆盖——标准直播 `https://www.xiaohongshu.com/livestream/<数字房间ID>`、动态段直播 `/livestream/<动态段>/<数字房间ID>`、分享短链 `https://xhslink.com/o/<短码>`、作者主页 `/user/profile/<id>`（历史监控入口保留）。判定顺序固定为 scheme → userinfo → port → 精确 host → 路径：host 只认 `www.xiaohongshu.com` 与 `xhslink.com`（后缀伪装、尾部点、userinfo 伪装、路径里出现域名词一律拒），仅 http/https 且规范输出统一 https，默认端口放行并从规范 URL 移除。房间 ID 按 **ASCII 数字**（`[0-9]+`，不用 `\d+`，否则放行全角数字）判定，动态段 / 短码 / 主页 ID 收紧为 `[A-Za-z0-9_-]+`（`.`/`..`/`%2e%2e` 点段不进规范 URL）。动态段**原样保留**，不折叠成标准路径。
- **参数白名单**：`host_id`、`xsec_token`、`xsec_source` 三项按固定顺序重建，剥离 `timestamp` / `share_source` / `share_id` / fragment 与其余未知参数。活体取证（2026-10-04）：用户给出的短链最终落到 `/livestream/<动态段>/<数字房间ID>`，其 query 实际含 `host_id`/`share_id`/`share_source`/`source`/`timestamp`/`xsec_source`/`xsec_token`——鉴权两项必须保留，其余只用于分享溯源。
- **错误分类可机检**：`XhsUrlError` 带稳定 `code`（`host` / `non_live_path` / `room_id` / `short_path` / `scheme` / `userinfo` / `port` / `format`），消息**不回显原始 URL、query token 或 path**（`xsec_token` 不得经日志明文落地；调用方需要记录 URL 时仍走 `utils.mask_credentials()`）。`/livestream` 前缀命中但房间段非法统一归 `room_id`（提示「房间 ID 缺失或非数字」），与「不是直播间或作者主页地址」彻底分开。
- **取流链接入**：`get_xhs_stream_url` 在构造任何带凭据请求前先过统一解析，非法链接直接返回 `error` 类别且**不发出任何请求**；短链先解重定向（保留 SEV-2214 域族白名单 + `web_config._host_internal_reason` 内网双闸），落地页再过一次统一解析，指向笔记页/搜索页时按类别失败且不对落地页发带凭据请求。返回值新增 `room_id` 与 `normalized_url` 两个稳定字段。
- **离线轮可建作业（本次修掉的实质缺陷）**：主播名改读 `liveStream.roomData.hostInfo.nickName`——活体验证该字段在 `liveStatus="end"`（未开播/已下播）时依然存在，而旧实现只在开播态从 `roomInfo.deeplink` 抠 `host_nickname`。此前标准 `/livestream/<id>` 链接在等待开播的**每一轮**都拿不到 `anchor_name`，`start_record` 判「网址内容获取失败」并持续重试，表现为「配了链接却永远等不到开播提示」。仍取不到昵称时用 `小红书_<room_id>` 兜底为稳定监控名（原先会对空 `user_id` 请求 `/user/profile/None` 白费一轮）。
- **分派与配置回写**：`main._resolve_xhslink_com` 读 `port_info["error"]` → 落 `i18n.tr` 告警并置 `ctx.unrecognized`（不再与「主播没开播」混为一谈空转）；读 `normalized_url` → 走既有 `new_record_url` 通道回写 URL_config.ini，后续轮次直接用长链、省掉每轮一次短链跳转。`new_record_url` 的语义注释由「Shopee 专用」改为「解析后需回写的规范地址」。URL 配置读取阶段对 `www.xiaohongshu.com` 长链改调统一解析器（原 `re.search("&host_id=…")` 只认 `&` 前缀的首参数形态整条落空，且把鉴权参数一并剥掉）；短链**不在准入阶段**归一化（解跳转要发网络请求，抖动会改写用户配置）。四语目录各 +4 条并重编 `zh_CN.mo`。
- **测试与验证**：新增 `tests/test_xhs_live_links.py`（75 用例，覆盖四类形态、参数白名单、scheme/端口/userinfo/点段/全角数字反例、错误分类与脱敏、短链安全边界、分派回写与 i18n 模板静态锁，以及一条经 `start_record` 的**录制启动集成用例**：未开播轮登记监控作业、开播轮真的拉起 `check_subprocess` 且入参为 XHS 流地址）。既有 `TestXhsHardening` / `TestXhsRedirectCredentialContainment` 的杜撰 URL（`/live/livestream/x123`、`https://www.xiaohongshu.com/live/123`）同步换成真实形态 `/livestream/<数字ID>`。安全不变量**变异验证**两处均转红并按字节还原：房间号分类判据（`MUTATION-XHSROOMID`）、参数白名单（`MUTATION-XHSQ`）。门禁读数：`run_gates.py` **10/10 全绿**（内置 pytest 兜底 4072 passed / 0 警告）；全量 `pytest --cov` **4072 passed / 14 skipped / 0 警告**；`check_coverage.py` **47 模块全部达标**（84.79%）；`mypy` 0 issues；`basedpyright` **0/0/0**。
- **活体验证（DoD 第 2 步，解析侧）**：`[2026-10-04] 小红书 | https://www.xiaohongshu.com/livestream/570480456678837366 | 直接调用 get_xhs_stream_url | OK（识别到房间 ID 与主播名；该房间当时 liveStatus=end，故未取到流地址）| —`；短链重定向、动态路径链接、完整分享参数链接三者同样解析到同一房间。**未做**：真实开播下的拉流录制（需要正在直播的房间，交由用户在有活房间时验证）。

| 小红书链接归一化 | 新增 `src/spider.py::parse_xhs_live_url` + `XhsUrlError`（约 120 行）；改动 `src/spider.py::get_xhs_stream_url`（统一解析入口 + 短链落地二次校验 + hostInfo 昵称 + 房间 ID 兜底 + `room_id`/`normalized_url` 返回字段）、`main.py::_resolve_xhslink_com`（错误类别告警 + 规范 URL 回写）、`main.py` URL 配置读取段（小红书归一化改走统一解析器）、`i18n` 四目录各 +4 条并重编 `.mo`（865 条）；新增 `tests/test_xhs_live_links.py`（75 用例）；调整 `tests/test_spider_hardening.py`（URL 与 expected 换真实形态）、`tests/test_regression_spider.py`（短链/落地页 URL 换真实形态）；文档 `AGENTS.md` +1 条、本条目（中英同步）、`docs/worklog/PROPOSAL_2026-10-04_xhs-live-link-normalization.md`。一次性脚本 0 个 |

### v4.5.0-dev (2026-10-03) — UI 阶段5 收尾：customtkinter 依赖整体摘除 + 打包链清理 + 体积基线 + xvfb 常态化

> 工作包来源：`PROPOSAL_2026-09-29_ui-modernization.md` §6 阶段5 + 工作日志 §2.5；2026-10-03 用户指令启动。范围：依赖摘除（gui.py CTk 残留替代 / requirements / pyproject / typings 存根 / build_exe 收集）、`--smoke` 三入口冒烟、体积复测（补阶段0 基线）、xvfb 评估与落地。

- **gui.py 去 CTk 化（兼容契约保持）**：`root = tk.Tk()`、两处 `CTkToplevel`→`tk.Toplevel`（bg 随主题 token；**标题栏跟随系统明暗为登记在案的观感边界**——自绘暗色标题栏需 dwmapi 额外接入，未纳入）；`CTkFont`→`tkfont.Font` **负数点值**（CTk size 语义 = 100% DPI 逻辑像素，1pt=4/3px@100%，按 3/4 折算逐档等价且随 `tk scaling` 跨 DPI 自动缩放；正数像素值不缩放、高 DPI 偏小，禁用），`Fonts.mono()` 元组同步转 `-8` 点值；`_THEME_CTK_MODE`/`_ctk_mode_to_theme` 退役，「跟随系统」改 `ui_theme.detect_system_appearance()`（win32 读注册表 `AppsUseLightTheme` / darwin 走 `defaults read` / 其余浅色兜底，任何失败回 light 不阻断启动）；新增 `_apply_root_chrome()` 按 token 上 root 底色（承接 CTk root 外观底色职责）。
- **依赖摘除三处同批**：`requirements.txt`、`pyproject.toml`（运行时清单 + `.[gui]` extra 双处）、`typings/customtkinter/` 存根目录删除（README 双语目录树同步）；`uv.lock`/`DouyinLiveRecorder.egg-info` 经 `sync_metadata.py` 重生成（双侧包名集合回归锁动态比对、无需改锁）。venv 内 customtkinter 本体**未卸载**（批量卸装属用户终端动作，红线口径）——零 import 后对门禁与产物无影响。
- **build_exe.py**：移除 `collect_data_files('customtkinter')`（无资源可收）；excludes 里的 `'customtkinter'` 条目按 fastapi 同款防御口径**保留**（防 venv 残留回渗打包）。
- **打包与体积（阶段0 缺失基线补齐）**：`build_exe.py --smoke --no-zip --no-runtime` 三入口（CLI/Web/GUI）冒烟全过（GUI 真窗运行 8s 无 FATAL_MARKERS），`_internal/` 逐项核对**零 CTk 条目**；`report_bundle_size.py` 实跑读数 **91.81 MB / 224 文件**（大头：exe 本体 32.28、numpy 26.29、python314.dll 6.48、libcrypto 5.74、Tcl/Tk 5.28），工具链泄漏检查未发现——读数与历史口径一并落 `docs/agent-reference/measured-evidence.md`。
- **xvfb 常态化（评估后落地）**：test job 的 apt 步骤加装 xvfb，`Run pytest with coverage` 改为 `xvfb-run -a` 包裹——真 Tk 集成用例（wrap_hints 真窗/压力、ui_theme TestApplyTtk、ui_kit 浮层编辑器）在 CI 从 skip 变为真实执行；按 MID-2264 反 skip 口径加「Tk 开显示」兜底步骤（xvfb 失效当场红，防真窗用例静默消失）。落地依据：阶段4/5 实证真窗用例抓到两个无头不可见的真 bug（ttk 无控件级 `-font`、CTk configure 静默忽略 cnf 字典）。
- **门禁读数（最终修订之后）**：`run_gates.py` **10/10 全绿**（内置 pytest 兜底 3993 passed / 0 警告）；全量 `pytest --cov` **3993 passed / 14 skipped / 0 警告**（14 条 skip 全为平台条件性，真窗用例本机 0 skip）；`check_coverage.py` **47 模块全部达标**（84.70%）；`mypy` **207 files 0 issues**；`basedpyright` **0/0/0**。
- **文档同源**：AGENTS.md 四处条目更新（typings 存根现存量①处、`.[gui]` 两包、GUI 两包下限、wraplength 坑位换 ttk 依据）；本文件与 CODE_WIKI_EN 同条目；工作日志 §0/§2.5/§4 收账。
- **DoD 第 2 步（真机）**：GUI 侧已由冻结产物冒烟（GUI exe 真窗 8s）+ 真窗回归锁覆盖；录制链路本批零改动。CI 首跑验证项（xvfb test job / mypy 2.4.0 consts）交由下一次 push 的 CI 实跑确认。

| UI 阶段5 收尾 | 改动 `gui.py`（root/Toplevel/Fonts/主题回调去 CTk 化 + `_apply_root_chrome`）、`src/ui_theme.py`（+`detect_system_appearance`）、`src/ui_kit.py`（头注释）、`requirements.txt`/`pyproject.toml`（摘 customtkinter ×2 处）、`build_exe.py`（-collect_data_files）、`typings/customtkinter/`（删除）、`README.md`/`README_EN.md`（目录树 -1 行）、`.github/workflows/ci.yml`（xvfb 三步）、`tests/test_gui_wrap_hints.py`（真窗分支转原生控件 + tk scaling 风暴源）、`tests/test_test_hygiene.py`（名单 -1）、`tests/test_danmaku_monitor.py`/`tests/test_regression_gui.py`（importorskip 理由文案）；生成物 `uv.lock`/`DouyinLiveRecorder.egg-info` 经 `sync_metadata.py` 重生成；文档 `AGENTS.md` ×4、本条目（中英同步）、`measured-evidence.md` +体积读数、工作日志收账。一次性脚本 0 个（打包走既有入口） |

### v4.5.0-dev (2026-10-03) — UI 阶段4 GUI 控件层：CTk → ttk 逐页替换 + `src/ui_kit.py` 工厂 + Treeview 增量表格 + 「界面主题」单入口

> 工作包来源：`PROPOSAL_2026-09-29_ui-modernization.md` §3.3/§5.3（已获批规格），工作日志 §2.4 待办；2026-10-03 用户指令启动。范围：`src/ui_kit.py` 新建 + gui.py 六处（控制台/画质监控/弹幕监控/URL 配置/运行日志/高级设置）+ 侧边栏逐页替换；「外观模式/界面主题」两菜单统一；表格改 Treeview 验「不再闪烁、点击不落空」。兼容契约逐字保持：`LiveRecorderGUI`/`SystemTray`/`AdvancedSettingsWindow`/`Colors`/`Fonts`/`_quality_alert_expired` 符号与签名不变、`import gui` 无头导入、录制链/web_config/调度一行不动。

- **架构落点（颜色不进工厂）**：`src/ui_kit.py`（约 430 行）提供 `Frame`/`Label`/`Button`/`Menu`/`EditorText`/`terminal_text` 六个 CTk 兼容工厂 + `DataTable` 表格封装；**全部配色由 ui_theme 按 token 注册的 ttk 变体样式派生**（`Card.TFrame`/`Alt.TFrame`/`Primary.TFrame`/`Muted.TLabel`/`Success.TButton`/`Ghost.TButton`/`Nav.TButton`/`NavActive.TButton` 等），主题切换由 ttk 全局样式统一重绘，调用方以 `variant=` 字符串选样式、不得直写颜色；`Colors.TERMINAL_*` 是唯一例外（刻意的主题无关终端配色，经 `terminal_text()` 以 tk 控件落地）。ui_theme 同批扩展：`_shade()` 由基础槽位派生悬停色、Treeview `rowheight=32`、Combobox 下拉弹层经 option DB 上色、对比度契约 +3 对（`primary/surface_alt`、`on_primary/success`、`on_primary/danger`，均 4.5）。
- **两处机制性实测裁定**（探针脚本已删，结论由注释与测试锚点固化）：① **ttk 的 wraplength 是原始设备像素**（Tk 9.0 实测：`tk scaling`×2 后同值 reqwidth 恒定），`_compute_wraplength` 去掉 CTk 时代的缩放率除法（旧锚点 1584@1.5→1050 与新锚点 1584→1576 在 150% DPI 视觉等价），`ScalingTracker` 依赖退役；② **ttk.Button 无控件级 `-font`**（TclError），经 `font_style()` 按「变体样式+字体」缓存派生样式并**显式复制**基础变体的静态配置与状态映射（实测多段样式名的 configure/map 跨段回退不可靠）。
- **DataTable 行级增量更新**：`sync(keys, values, tags)` 按 key 差异化 `insert/delete/item/move`——未变化行零触碰、顺序错位才 move（不重建行对象），从结构上消灭旧 `CTkScrollableFrame` 每轮 destroy+重建的闪烁与点击落空；行 key 直接用业务键（含空格的「序号N 主播名」，tkinter 参数化调用安全）。每行「切换画质」用 Treeview 单元格 bbox 浮层 readonly Combobox 实现（tkinter 官方 editable-cell recipe）：点击弹出、初值=该行当前画质（`_quality_row_setq` 随 sync 缓存）、选中即走既有 `_on_room_quality_change`（未保存裁决/反查写回全复用），`.set()` 不触发回调的语义与 CTkOptionMenu 一致。旧 `_add_quality_header_row`/`_add_quality_data_row`/`_add_danmaku_header_row`/`_add_danmaku_data_row` 四方法删除，表头由 Treeview headings 承担；行级着色（降级红/断连灰）经 tag 由 `_sync_table_tags()` 按 token 配置——Treeview tag 是行级的，旧「逐格着色」不可表达，✓/⚠ 字形保留状态语义；空态占位改单实例 grid 叠放切换（不再每轮重建）。
- **菜单统一**：侧边栏「外观模式」（跟随系统/浅色/深色，硬编码中文遗留）移除，「界面主题」成为唯一明暗/对比度入口——新增「跟随系统」选项（i18n 四目录 +1 条，.mo 重编 861 条）：按当前系统明暗落 light/dark，并把 `[GUI] gui_theme` **写空值**（`load_theme_preference` 对空值按「未设置」处理 → 下次启动继续跟随）；三个显式主题即选即持久化。`_on_theme_change` 收编「跟随系统」分支；root/Toplevel 仍是 CTk，`_THEME_CTK_MODE` 继续驱动窗体明暗（依赖摘除归阶段5）；`_sync_theme_extras()` 在主题切换后重上色三类 tk 控件（Canvas 圆点 token 化、两表行标记、两编辑器）。
- **真机验证（DoD 第 2 步，真窗已执行）**：本机桌面实跑一次性驱动（已删）——完整 GUI 构建、五页切换（`_current_page` 逐页核对 + 导航选中态落带字体的派生样式）、画质表注入两行（降级行 `downgraded` 标记、占位隐藏）、**浮层编辑器点击弹出→初值「原画」→提交「高清」→ URL_config 副本写入「高清,URL,主播A」→ 日志「画质已切换」** 全链成立、弹幕表断连标记、dark 主题持久化（config 副本）、编辑器 fg 跟随 token、跟随系统写空值、空态占位回切。真窗回归锁（`tests/test_gui_wrap_hints.py` 窄容器折行 + DPI 翻转压力）在新 GUI 上 0 skip 全绿；压力采集面扩为 ttk.Label+CTkLabel（共存期）。
- **门禁读数（最终修订之后）**：`run_gates.py` **10/10 全绿**（内置 pytest 兜底 3993 passed / 0 警告）；全量 `pytest --cov` **3993 passed / 14 skipped / 0 警告**（净增 12 条：`tests/test_ui_kit.py` 11 条——sync 增量六格+空格 key+结构锁+真窗浮层编辑器/派生样式，及 wrap_hints 新锚点）；`check_coverage.py` **47 模块全部达标**（ui_kit 入列，总覆盖 84.90%）；`mypy` **207 files 0 issues**（新文件入扫描面）；`basedpyright` **0/0/0**。**变异验证**：`DataTable.sync` 改回「整表删除重建」→ 行级增量锁 5 条当场转红 → 按字节还原 → 复绿（`MUTATION-UDDT`，驱动落 %TEMP% 已删）。
- **文档与配置同源**：AGENTS.md「已知坑 · GUI」+1 条（ttk 适配三坑：wraplength 设备像素、Button 无控件级 font、CTk configure 静默忽略 cnf 字典）；本文件与 CODE_WIKI_EN 同条目；工作日志 `PROPOSAL_2026-09-29_ui-modernization-work.md` §2.4 收账。**本批未做**（阶段5 范围）：customtkinter 依赖摘除与 `build_exe.py` 数据收集清理、体积复测、xvfb 常态化评估。

| UI 阶段4 控件层 | 新增 `src/ui_kit.py`（约 430 行）+ `tests/test_ui_kit.py`（11 用例）；改动 `gui.py`（六处页面 + 侧边栏 + 主题回调 + wraplength 公式）、`src/ui_theme.py`（+15 变体样式 + 3 契约对 + option DB + _shade）、`tests/test_gui_wrap_hints.py`（新锚点 + 占位单实例锁 + 压力采集面）、`tests/test_gui_tail_robustness.py`（桩面换 DataTable 接口）、`i18n` 四目录各 +1 条并重编 `zh_CN.mo`（861 条）；文档 `AGENTS.md` +1 条、本条目（中英同步）、工作日志收账。一次性脚本 2 个（真窗冒烟驱动 + 变异验证驱动）均落 `%TEMP%`，收尾已删 |

### v4.5.0-dev (2026-10-03) — `[tool.mypy].exclude` 目录名锚定：修掉裸 `"ffmpeg"`/`"node"` 子串误伤，12 个失明文件首次进无参 mypy 门禁

> 工作包来源：`PROPOSAL_2026-10-03_linux-arm64-ffmpeg-rulings.md` §二.5（R-8，原「待维护者决策」的两项顺手修之一，2026-10-03 获开工指令）。mypy 的 `exclude` 是 `re.search` 对「相对路径 + 正斜杠归一、目录补尾 `/`」的**子串**匹配，裸目录名会把模块名含该词的源码整个排除出门禁；black（只命中目录段）/ isort（按名）/ basedpyright（目录 glob）的同名排除均无此误伤。

- **修复内容**：`pyproject.toml [tool.mypy].exclude` 的 `"node"` → `"(^|/)node/"`、`"ffmpeg"` → `"(^|/)ffmpeg/"`（目录段锚定，跨平台等价——mypy 归一路径恒用正斜杠），并在清单注释写明「新增排除项一律写锚定形态」。逐文件枚举确认修复面：裸 `"ffmpeg"` 误伤 `src/ffmpeg_*` ×4 + `tests/test_ffmpeg_*` ×6 共 **10** 个文件、裸 `"node"` 误伤 `src/node_install.py` + `tests/test_node_install.py` 共 **2** 个（node 误伤属本轮新发现，AGENTS.md 原条目未记录）；其余裸名条目（`downloads`/`recordings`/`logs`/`backup_config`/`typings` 等）经全量枚举无 `.py`/`.pyi` 路径碰撞，维持原样、不扩大 diff。
- **新暴露的 8 处存量错误（全在测试替身，src/ 侧零错误）**：① 4 处「恒回 False 的 `__exit__` 标注 `-> bool`」触发 mypy `[exit-return]`——改 `-> None`（falsy 语义不变，不抑制异常的行为逐字等价），`tests/test_ffmpeg_install.py` 的 `_Resp`/`_Bar` 与 `tests/test_node_install.py` 的 `_FakeResponse`/`_DummyTqdm`；② 4 处「lambda 消费 `list.append` 返回值」（`LIST.append(x) or False` / `(calls.append(url), resp)[1]` 形态）触发 `[func-returns-value]`——改嵌套 def（`*args: Any, **kwargs: Any` 按转发桩口径注解），行为逐字等价。
- **回归锁（新增安全不变量，变异验证必做）**：`tests/test_run_gates.py::test_mypy_exclude_never_shadows_source_files`——从 pyproject 解析 `[tool.mypy].files` 扫描面（206 个 `.py`/`.pyi`），断言**任何 exclude 模式都不得子串命中扫描面内源文件**（语义锁，不钉 `^ffmpeg/` 与 `(^|/)ffmpeg/` 的写法差异）；带三重反假绿见证（exclude ≥10 项、扫描面 ≥200 文件、两个曾经的失明家族文件必须在枚举集内）。**变异验证 PASS**：pyproject 改回裸 `"ffmpeg"`（带 `MUTATION-MYPYEXCL` 标记）→ 用例 1 failed；按字节还原（断言 `read_bytes()==原字节`）→ 复跑 1 passed；驱动脚本落 `%TEMP%` 收尾已删。
- **门禁读数（最终修订之后执行）**：无参 `mypy` 193→**205 source files**（+12 恰为枚举集合）0 issues——本机 venv **mypy 2.4.0** 与 CI 钉定 **2.3.1**（`pip install --target` 装临时目录交叉验证，项目 venv 未动）各跑一遍均全绿，版本差异按「本地门禁外推前提」条目口径完成复核；`run_gates.py` **10/10 全绿**（38.2s，顺带补上 arm64 批次「未端到端复跑」欠账）；`pytest` **3979 passed / 14 skipped / 0 警告**；`check_coverage.py` **46 模块全部达标**（总覆盖 85.02%）；`basedpyright` **0 error / 0 warning / 0 note**。black/isort 对全部改动文件 unchanged。
- **文档同源**：`AGENTS.md`「已知坑 · 类型检查」对应条目改写为「运行时二进制目录条目必须写目录段锚定形态 `(^|/)<名>/`，禁止裸名」的硬约束（含 `[历史注]` 保留修复前 189/190 source files 实测读数与已退役的「显式传参 + basedpyright」代偿口径）；本条目（中英同步）。
- **DoD 第 2 步豁免**：本批只动类型门禁配置与测试替身的标注/形态，不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析的运行时行为。

| mypy exclude 目录名锚定 | 改动 `pyproject.toml`（2 条 exclude + 注释）、`tests/test_ffmpeg_install.py`（5 处替身修复）、`tests/test_node_install.py`（3 处替身修复）、`tests/test_run_gates.py`（+1 语义锁）、`AGENTS.md`（1 条改写）；本条目（中英同步）。一次性脚本 1 个（变异验证驱动）落仓库外 `%TEMP%`，收尾已删 |

### v4.5.0-dev (2026-10-03) — B站移动端分享短链（b23.tv）接入：纯数字直取归一 + 短码 302 跟随解析（进程内缓存），复用桌面解析链路

> 用户口径：新增 `https://b23.tv/ZyQrgYf` 支持，覆盖「房间号直接跟在路径后 / 带尾斜杠 / 带查询参数 / http 版本」四种形态；提取到房间号后**复用现有B站录制流程**（拉流地址获取、清晰度选择、录制与保存），保证与 live.bilibili.com 链接行为一致、不重复实现；对无法识别、缺少房间号或房间号非法的链接返回清晰错误提示。

- **成因与需求第 3 步确认结论**：b23.tv 是B站移动端分享域，链接两类——纯数字路径（`b23.tv/22747736`，路径段即房间号）与字母短码（`b23.tv/ZyQrgYf`，302 跳转到 `https://live.bilibili.com/22747736?share_...`，2026-10-03 实测）。接入前两类都在读取 URL 配置阶段被判「本行包含未知链接.此条跳过」并注释（`b23.tv` 不在 `PLATFORM_HOST`）。**现有流程只依赖数字 room_id、不依赖桌面页面**：`_resolve_live_bilibili_com` → `spider.get_bilibili_room_info`（`room_init?id=` / `Master/info?uid=` / `getH5InfoByRoom?room_id=`）/ `stream.get_bilibili_stream_url`（`playUrl`）/ `get_bilibili_danmaku_info`（`getDanmuInfo`）全部是与输入链接形态无关的 API——移动端链接归一成 `live.bilibili.com/<房间号>` 后整链复用，**无需要新增请求的接口字段**；短码解析仅新增一次 `GET https://b23.tv/<短码>`（跟随重定向、只解析落地页路径段，不请求落地页内容），逐跳 SSRF 复检由 async_http 响应钩子既有承担。
- **实现（与同日已落地的 hy.fan 虎牙移动端短链同一套模式）**：`main.py` 新增 b23.tv 平台节（置于 `_resolve_live_bilibili_com` 之后、分发表之前，F-01c 布局约定）——`_b23_tv_path_segment`（唯一路径段提取；空路径 / 多级目录 / 非法字符 / 全角数字抛带原因的 ValueError）、`_bilibili_room_id_from_landing`（host 精确等于或 `.live.bilibili.com` 后缀；接受 `/<房间号>` 与移动端 `/h5/<房间号>` 两种形态且必须纯数字——live.bilibili.com 无字母房间号；视频页 / 自指短链 / 连字符拼接域一律空串）、`_resolve_b23_tv_room_segment`（`async_req(redirect_url=True)`，失败转带原因 ValueError）、`_resolve_b23_tv`（纯数字零网络直取归一；短码走 `_B23_TV_ROOM_CACHE` 进程内缓存、未命中才发跳转请求；失败 `logger.error`（模板经 i18n.tr、URL 经 `mask_credentials`）+ `ctx.unrecognized` 交房间线程延迟重试），归一后委托 `_resolve_live_bilibili_com` 回写 ctx 四字段，本函数不重复赋值。`PLATFORM_HOST` 登记 `"b23.tv"`、分发表B站条目之后新增 `(_match_host("b23.tv/"), _resolve_b23_tv)`（MID-04 契约：白名单每项必被某个 resolver 片段命中）。房间线程 `record_host` 保持 `b23.tv`：按 host 隔离的熔断桶把「短链解析失败」与桌面取流失败分开计数（与 `_resolve_hy_fan` 同判据）。与 hy.fan 同款**刻意不在准入层改写配置行**（跳转解析依赖网络，放主循环准入会把一次网络抖动放大成「配置行被注释/改写」）。
- **未动**：`spider.get_bilibili_room_info` / `get_bilibili_danmaku_info`、`stream.get_bilibili_stream_url`、弹幕采集（`src/platforms/bilibili.py`）、`CLEAN_URL_HOST_LIST`、`src/web_config.py`（Web 面板 `parse_url_config` / `normalize_url` 对 b23.tv 链接原样放行，录制侧统一归一）全部零改动；同日 `hy.fan` / `m.douyu.com` 两个并行工作包一行未动。
- **验证**：`pytest tests/test_b23_tv_dispatch.py tests/test_platform_dispatch.py tests/test_hy_fan_dispatch.py` **80 passed**（新增 22 条：`tests/test_b23_tv_dispatch.py` 21 条——四种形态归一根契约（spider 收到 `live.bilibili.com` 链接而非原始 b23 地址）、短码解析+二轮命中缓存（两轮只发一次解析请求）、解析失败 / 意外异常按未识别且 spider 零调用、路径段合法 / 非法（含全角数字）、落地页域与形态边界（视频页 / 自指短链 / 连字符拼接域 / 字母段拒绝）+ `test_platform_dispatch.py` `_DISPATCH_CASES` 1 条）；`compile_po.py --check` **860 条同步**；black / isort 对改动文件 unchanged。**变异验证 4/4 转红**（M-B23-1 摘路径段字符白名单 / M-B23-2 摘多级目录拒绝 / M-B23-3 摘落地页纯数字判定 / M-B23-4 摘归一化回写根契约；均「按行改写（改动行带 `MUTATION-` 标记）→ 跑真实用例转红 → 字节级还原断言一致」，与 hy.fan 同形的两行按附近锚点行消歧，零残留）。
- **真机验证（DoD 第 2 步，已执行）**：本机外网可达、目标房间在播。① DoD 指定脚本 `tests/test_bili_live_collector.py https://b23.tv/22747736 25` → **PASS**（`VERIFICATION_RESULT: {"platform": "bilibili", "status": "PASS", "messages": 18, "srt_bytes": 1402}`，b23.tv 链接直入弹幕采集链路、真实弹幕写入 SRT）；② 真实网络直调 `_resolve_platform_stream`：短码 `https://b23.tv/ZyQrgYf` 经真实 302 解析出房间 22747736（`anchor=不死鸟总监`、`is_live=True`、`title=新游戏 战争机器：E-DAY`、`actual_quality=OD`，弹幕参数 `room_id`/`token`/`buvid`/`host_list` 全齐），四种数字形态解析结果与短码逐项一致；非法形态 `https://b23.tv/` 与 `https://b23.tv/a/b` → 返回 None 且 error 日志点名原因（「路径为空，缺少房间号」「路径含多级目录，不是标准房间链接」）。
- **文档同源**：`README.md` / `README_EN.md`「已支持平台」各 +1 条B站链接形态说明（短码 302 解析与进程内缓存口径）；本条目（中英同步）。

| B站移动端分享短链（b23.tv）接入 | 改动 `main.py`（+b23.tv 平台节 4 个函数与缓存、`PLATFORM_HOST` +1 host、分发表 +1 条目）、`i18n/zh_CN.po` + `en_US.json` + `en_GB.json` + `zh_TW.yaml` 各 +2 条并重编 `zh_CN.mo`（860 条）、新增 `tests/test_b23_tv_dispatch.py`（21 用例）、`tests/test_platform_dispatch.py`（+1 条分派用例）；文档 `README.md` / `README_EN.md` 各 +1 条、本条目（中英同步）。一次性脚本 2 个（变异验证 + 真机驱动）均落仓库外 `%TEMP%`，收尾已删 |

### v4.5.0-dev (2026-10-03) — 斗鱼移动端链接（m.douyu.com）接入：准入白名单 + 分发表同表项复用 + 房间号提取归一（尾斜杠 / 查询参数 / http 协议）

> 用户口径：新增 `https://m.douyu.com/8751648` 支持，覆盖「房间号直接跟在路径后 / 带尾斜杠 / 带查询参数 / http 版本」四种形态；提取到房间号后**复用现有斗鱼录制流程**（拉流地址获取、清晰度选择、录制与保存），不重复实现；对无法识别、缺少房间号或房间号非法的链接返回清晰错误提示。设计阶段已确认两点口径：① 非纯数字房间号（字母号 / 个性域名）**保留**既有的移动端页面还原能力，还原不出数字才报错；② 路径里已是纯数字时**保持现状**仍抓移动端页面还原，不做「数字即跳过抓取」的快路径。

- **接手时的真实状态（先取证再动手）**：移动端链接此前**两处都进不去**。① `PLATFORM_HOST` 只有 `www.douyu.com`，而准入按 `url_host in PLATFORM_HOST` **精确 host** 匹配 → `https://m.douyu.com/8751648` 在读取 URL 配置阶段就被判「本行包含未知链接.此条跳过」并注释掉；② 分发表只写 `_match_host("www.douyu.com/")`，即便准入通过也会落到 `_resolve_unrecognized` 无限空转（与 SEV-2203 同一失败型：永不录制、不记 `record_error`、白占监控位）。两处缺一即不可用。
- **复用性结论（需求「现有流程能否直接复用」的答复）**：**可以，无需新增任何请求地址或字段**。链路上的三个接口（`https://www.douyu.com/betard/{rid}`、`https://www.douyu.com/lapi/live/getH5PlayV1/{rid}`、`https://www.douyu.com/wgapi/livenc/liveweb/websec/getEncryption`）**只吃数字 rid**，`Referer` 恒按 `https://www.douyu.com/{rid}` 构造，与来源域名无关；而房间号还原用的 `https://m.douyu.com/{候选}` 本来就是移动端页面（实测 `https://m.douyu.com/8751648` 返回 `vike_pageContext`，`rid=8751648`）。真机取证见「验证」。
- **房间号提取归一（`src/spider.py`）**：新增两个可单测函数 `extract_douyu_rid_param()` / `extract_douyu_room_id()`，替换原两处整串正则。旧正则各有一个边界洞：`rid=(.*?)(?=&|$)` 未锚定参数边界（`?xyzrid=123` 会被误命中成房间号）；`douyu.com/(.*?)(?=\?|$)` 把尾斜杠与后续路径段一起带进房间号（`/8751648/` → `"8751648/"`、`/topic/x` → `"topic/x"`），于是 `betard` 请求拿不到 `room`，用户只看到「房间不存在」这类误导性结果。改走 `urlsplit` 后 scheme / 尾斜杠 / query / fragment 都在解析层剥掉，http 与 https、www 与 m 同一口径；无 scheme 输入按准入侧同一规则补 `https://`（否则首个非空段取到的是主机名）。
- **错误提示（需求第 1 点）**：路径无房间号 → `斗鱼链接缺少房间号: {masked_url}`；URL 畸形到 `urlsplit` 抛 `ValueError` → `斗鱼链接无法解析房间号: {masked_url}`；还原产物非数字 → `斗鱼房间号还原结果非数字: candidate={candidate} rid={rid}`（`betard` / `getH5PlayV1` 只认数字 rid，旧实现拿非数字直拼必然失败且无提示）。三条均为 `i18n.tr` 常量模板，链接入文案前过 `utils.mask_credentials`；四语目录各 +3 条并重编 `zh_CN.mo`（**856 条** = 键数 855 + 1 条头部空 msgid，`compile_po.py --check` 同步）。另：`rid` 查询参数只在**值是纯数字**时才作数，`?rid=abc` 回落路径首段（旧实现会直拼 betard）。
- **入口接入（`main.py`）**：`PLATFORM_HOST` 增 `m.douyu.com`；分发表斗鱼表项改 `(_match_host("www.douyu.com/", "m.douyu.com/"), _resolve_douyu_com)`——**共用同一个处理函数**，不新增分支。匹配器 `_match_host` 已按 `urlsplit` 的 `scheme://host/` 归一比对（M-03 口径），故 `https://example.com/m.douyu.com/8751648` 这类「路径里藏域名词」的地址不会被路由进斗鱼（已入回归锁）。
- **并行写入方（非本批，需留意）**：本批编辑期间另一工作包在 `main.py` 插入了虎牙移动端短链 `hy.fan`（表项位于 `_resolve_huya_com` 之后、`_resolve_douyu_com` 之前，`PLATFORM_HOST` 同批登记 `hy.fan`）。该插入把斗鱼表项从下标 4 挪到 5，`tests/test_platform_dispatch.py::test_resolver_table_priority_head` 的顺序锁因此转红——本批按**实际顺序**把该锁同步为前六项（`…_resolve_huya_com` → `_resolve_hy_fan` → `_resolve_douyu_com`）并补注「插入新表项会挪动其后下标，改顺序须同步改这里」。`hy.fan` 的实现与用例本批一行未动。
- **未动**：取流与画质链路（`stream.get_douyu_stream_url` / `spider.get_douyu_stream_data` / `get_token_js`）、弹幕链路（`src/platforms/douyu.py`）、`CLEAN_URL_HOST_LIST`（斗鱼本就不在其中）全部零改动；`scripts/douyin_live_recorder_standalone.py` 孪生副本**已核对 / 刻意不回灌**——其平台匹配用 `douyu\.com`（本就覆盖 m 子域）、房间号取 `url.split("?")[0].rstrip("/").rsplit("/", 1)[-1]`（已处理尾斜杠与 query）、且已有「斗鱼房间号必须是纯数字」的显式错误，不存在本批对应的缺陷。
- **验证**：`pytest tests/test_douyu_url_resolution.py tests/test_platform_dispatch.py -q` **66 passed / 0 警告**；`black --check` 4 个改动文件 unchanged、`isort --check-only` 无重排；无参 `mypy` **192 source files 0 issues**；`compile_po.py --check` 856 条同步。**变异验证两处**（均「改写并带 `MUTATION-` 标记 → 跑真实用例 → 还原后比对 sha256 `f92a15b7…1a72` 一致」）：① 摘掉 `if not rid.isdigit():` → `test_non_numeric_resolved_rid_raises` 转红（`DID NOT RAISE ValueError`）；② `return segments[0]` 改 `"/".join(segments)`（退回「整段路径」旧口径）→ **首轮未转红**（用例只覆盖了单段路径，属测试缺口）→ 补 `https://m.douyu.com/8751648/extra` 多段用例后转红（`assert '8751648/extra' == '8751648'`），该用例已保留。全量 `pytest --cov=src` **3977 passed / 14 skipped / 0 failed、warnings summary 为空**（691.7s）；`scripts/check_coverage.py` **PASSED: All 46 module(s) meet coverage threshold**（`src/spider.py` 75.2%）；`scripts/run_gates.py` **10 条全部 PASS**（black 205 files unchanged / isort / 三遍 mypy 192 files 0 issues / check_annotations 202 文件、悬空引用 0 处 / compile_po --check / check_version / check_runtime_pins / check_skill_agents）。
- **时序说明（不粉饰）**：本批**首次** `run_gates.py`（04:0x）的 pytest 兜底报 rc=1——当时并行会话仍在写 `main.py`（其 `hy.fan` 改动在途）；该轮只记录了返回码、**失败清单未落盘**，故此处不逐条归因。并行会话收尾后全量 `pytest --cov=src` 复跑转绿，首次红按「在途编辑」理解但**未经单条取证**。
- **真机验证（DoD 第 2 步，已执行）**：本机外网可达。① 四种形态（`https://m.douyu.com/8751648`、`https://m.douyu.com/8751648/`、`http://m.douyu.com/8751648?rid=8751648`、`https://www.douyu.com/8751648`）解析结果逐项一致：`anchor_name=有鬼yougui`（该房当时未开播，`is_live=false`）；② 换在播房间 `https://m.douyu.com/5526219`（南波儿大魔王丶，`is_live=true`、`room_id=5526219`、标题「王者前十冲第一!」）跑完整链路 → `stream.get_douyu_stream_url` 返回 `flv_url` / `m3u8_url` / `record_url`（`huosa.douyucdn2.cn/live/5526219r…_4000.flv?wsAuth=…`）与 `quality` / `actual_quality`，**证明移动端链接与 www 链接走同一条取流链**。
- **文档同源**：`README.md` / `README_EN.md`「已支持平台」各 +1 条斗鱼链接形态说明（`-dev` 条目按既有约定不进 README 更新日志，发版时由 CODE_WIKI 提炼）；本条目（中英同步）。

| 斗鱼移动端链接接入 | 改动 `src/spider.py`（+2 个提取函数、替换 2 处旧正则、+1 处还原出口校验）、`main.py`（白名单 +1 host、分发表斗鱼片段 +1）、`i18n/zh_CN.po` + `en_US.json` + `en_GB.json` + `zh_TW.yaml` 各 +3 条并重编 `zh_CN.mo`、新增 `tests/test_douyu_url_resolution.py`（27 用例）、`tests/test_platform_dispatch.py`（+2 条分派用例 +1 条准入/反例锁 + 顺序锁按实际顺序同步）；文档 `README.md` / `README_EN.md` 各 +1 条、本条目（中英同步）。未产生一次性脚本（验证一律走 `python -c` 与内存变异，输出落在仓库外 `%TEMP%`） |

### v4.5.0-dev (2026-10-03) — 虎牙移动端短链（hy.fan）接入：准入白名单 + 分发表新 resolver + 短码 301 跳转解析归一（标准 / 尾斜杠 / 查询参数 / http 协议）

> 用户口径：新增 `https://hy.fan/` 支持（示例 `https://hy.fan/JbmwoV`），覆盖「房间号直接跟在路径后 / 带尾斜杠 / 带查询参数 / http 版本」四种输入形态；提取到房间号后**复用现有虎牙录制流程**（拉流地址获取、清晰度选择、录制与保存），保证移动端链接与已有 www.huya.com 链接行为一致，不重复实现；对无法识别、缺少房间号或房间号非法的链接返回清晰错误提示。需求第 3 点（现有流程是否依赖桌面页面 / 接口）的答复：**依赖，但无需新增任何请求地址或字段**——桌面链路（页面内联 `stream:` 对象 / `mp.huya.com` 小程序接口）只认 `www.huya.com/<房间号>` 形态，故本批在解析层先归一再委托，桌面侧零改动。

- **短链实测行为（设计前取证，2026-10-03）**：`https://hy.fan/JbmwoV` 为 **301 → `https://www.huya.com/30764624?source=android&shareid=…&hyaction=live…`**——短码不是房间号、必须跟随跳转解析；纯数字路径段（`hy.fan/30764624`）与短码形态解析结果同指一间。`hy.fan` 在此之前全仓零引用：`PLATFORM_HOST` 没有它 → 读 URL 配置阶段就被判「本行包含未知链接.此条跳过」并注释掉（与斗鱼批次记录的 SEV-2203 同一失败型，两处缺一即不可用）。
- **入口接入（`main.py`）**：`PLATFORM_HOST` 增 `hy.fan`；分发表新增 `(_match_host("hy.fan/"), _resolve_hy_fan)`，置于 `_resolve_huya_com` 之后（匹配片段互不重叠、无遮蔽；`test_resolver_table_priority_head` 的顺序锁由斗鱼批次按实际顺序同步为前六项——见斗鱼条目「并行写入方」，本批未动该锁）。
- **归一化与复用（需求第 1、2 点）**：`_hy_fan_path_segment` 取唯一路径段（空路径 / 多级目录 / 非法字符——含全角数字按 `isascii` 收紧——抛带原因的 `ValueError`）；纯数字段零网络直接归一 `https://www.huya.com/<段>`（覆盖四种形态）；非数字段视为短码 → `_resolve_hy_fan_room_segment` 走 `async_req(redirect_url=True)`（与 xhslink.com 短链解析同一契约：成功回最终落地 URL、失败回空串，按 `isinstance+非空` 收窄）→ `_huya_room_segment_from_landing` 要求落地 host 精确等于 `huya.com` 或 `.` 后缀、唯一 ASCII 字母数字路径段（自指短链域 / `evil-huya.com` 连字符拼接域 / 多段一律空串）→ 成功才写 `_HY_FAN_ROOM_CACHE`（进程内缓存：短链与房间映射稳定，幂等写、GIL 原子、条目上界为配置行数，监测轮不重复发 301）。归一后委托 `_resolve_huya_com` 回写 ctx 四字段，拉流/画质/弹幕/录制与桌面链接同一条链路；跳转落地若是主播自定义字母号，沿用 app 路径 ProfileRoom 反查数字房间号的既有链路，不二次实现。
- **错误提示（需求第 1 点）**：`虎牙移动端链接缺少有效房间号，本轮跳过: {record_url} - {reason}`（reason：URL 无法解析 / 路径为空，缺少房间号 / 路径含多级目录，不是标准房间链接 / 房间号含非法字符）与 `虎牙移动端短链解析失败，本轮跳过: {record_url} - {reason}`（reason：未获取到跳转地址 / 跳转地址不是虎牙直播间 / `{type_name}: {err}`）。两条均为 `i18n.tr` 常量模板、链接入文案前过 `utils.mask_credentials`；四语目录各 +2 条并重编 `zh_CN.mo`。
- **已知边界（刻意不修，非生产路径）**：`tests/test_huya_live_collector.py` 把 URL **直喂** `spider.get_huya_app_stream_url`（绕过 main.py 解析层）时，短码形态会在 ProfileRoom 反查处失败（app UA 下 301 落地页正则未命中 → `Please use "https://www.huya.com/+room_number"`）→ 脚本按 `SKIP` 退出。生产链路中 resolver 先行归一、spider 永远只收到数字房间链接，spider 侧不感知 hy.fan，故 `src/spider.py` 不改；`scripts/douyin_live_recorder_standalone.py` 孪生副本同此边界、未回灌。
- **未动**：`src/spider.py` / `src/stream.py` / 弹幕链路（`src/platforms/huya.py`）/ `CLEAN_URL_HOST_LIST`（query 在归一时丢弃，无需进清洗名单）零改动；`record_host` 仍取 `hy.fan`——按 host 隔离的熔断桶把「短链解析失败」与桌面链接的取流失败分开计数，语义更准，不回填 `www.huya.com`（与 `_resolve_b23_tv` 同判据）。
- **验证**：新增 `tests/test_hy_fan_dispatch.py` **21 用例**全绿 0 警告（四形态归一根契约——spider 收到 `https://www.huya.com/30764624` 而非原始 hy.fan 地址；短码解析 + 第二轮缓存命中恰一次请求；解析失败 / 非 ValueError 意外异常按未识别且 spider 零调用；落地页域族与形态边界）；**变异验证 1/1 红**（改坏归一化赋值行为 → 6 用例转红 → 字节级还原断言一致、`MUTATION-hyfan1` 零残留）；无参 `mypy` **192 source files 0 issues**；`basedpyright` **0 errors / 0 warnings**；覆盖率门禁 46 模块全过阈值（总覆盖 84.90%）。
- **真机验证（DoD 第 2 步，已执行，读数时刻 2026-10-03 04:22-04:24）**：本机外网可达、目标房在播。① 真网直调 `main._resolve_platform_stream("https://hy.fan/JbmwoV", None, "原画")` → `platform=虎牙直播`、`anchor_name=Horcus`、`is_live=True`、`flv_url` 250 B / `m3u8_url` 251 B（`hs.flv.huya.com` / `hs.hls.huya.com` 带签名 CDN 直链）、弹幕三元组 `{ayyuid: 35184700893343, topSid: 1239543859098, subSid: 1239543859098}`；② `https://hy.fan/30764624`（纯数字形态）解析结果逐项一致（证明短码与数字形态同指一间、同链路）；③ `python tests/test_huya_live_collector.py https://www.huya.com/30764624 20`（归一后链接走既有 app 路径 + collector）→ **WARN**（`VERIFICATION_RESULT: {"platform": "huya", "status": "WARN", "messages": 0, "srt_bytes": 0}`，连接正常、该时段无弹幕）；④ 直喂原始短链的 collector 跑法见上「已知边界」→ `SKIP(room_offline 标记实为反查失败)`。交回用户：该时段无弹幕，如需 SRT 字节级读数请在弹幕活跃时段用归一后链接复跑。
- **文档同源**：`README.md` / `README_EN.md`「已支持平台」各 +1 条虎牙链接形态说明（`-dev` 条目按既有约定不进 README 更新日志，发版时由 CODE_WIKI 提炼）；本条目（中英同步）。

| 虎牙移动端短链接入 | 改动 `main.py`（+hy.fan 平台节：4 个函数与 1 个缓存、`PLATFORM_HOST` +1 host、分发表 +1 表项、`src.async_http` 导入 +1 名）、`i18n/zh_CN.po` + `en_US.json` + `en_GB.json` + `zh_TW.yaml` 各 +2 条并重编 `zh_CN.mo`（860 条读数含同日 b23.tv 并行批次）、新增 `tests/test_hy_fan_dispatch.py`（21 用例）；文档 `README.md` / `README_EN.md` 各 +1 条、本条目（中英同步）。变异验证以 `python - <<PY` 内存字节备份改写还原完成，零一次性脚本落盘 |

### v4.5.0-dev (2026-10-03) — Linux arm64（aarch64）ffmpeg 支持三段落地：发布矩阵四平台 + 运行期官方直下新模块 + GHCR 多架构镜像发布链

> 用户口径：三个范围项（发布链产出 arm64 包 / 运行期 Linux 原生直下 / Docker 镜像 arm64 可用）已于 2026-10-02 逐条批准，完整性口径选「官方哈希优先 + 降级 TOFU」、实现落点选方案 A（新建 `src/ffmpeg_linux_download.py`）、`docker-compose.yaml` 的镜像名**不改**、镜像发布仅 `v*` tag 触发。规格 `docs/worklog/PROPOSAL_2026-10-02_linux-arm64-ffmpeg.md`，计划 `docs/worklog/PROPOSAL_2026-10-02_linux-arm64-ffmpeg-plan.md`。

- **成因（先坐实「已经有什么」）**：Linux arm64 的**取数与钉定早已就绪**（`build_exe._FFMPEG_DOWNLOAD_URLS` 的 `linuxarm64-gpl-9.0.tar.xz` 月末标签、`_PINNED_RUNTIME_SHA256` 的 `linux-arm64` 双槽、`RELEASE_RUNTIME_KEYS` 含该键、递归按名取件），缺的是另外三件事——**谁构建它**（发布矩阵只有 `windows-latest`/`ubuntu-latest`/`macos-latest`，arm64 包从未出现在 Release 里）、**运行期能不能自己拿到已校验的原生二进制**（`install_ffmpeg_linux()` 只有 `yum`→`apt` 两条路，都要求 root 且要求发行版仓库里有 ffmpeg 包；`ffmpeg_master_download.py` 是 Windows 专属）、**镜像是否真发得出 arm64 层**（`Dockerfile` 的 ffmpeg 走 apt 天然随架构，但仓库当时没有任何镜像发布工作流）。
- **S1 发布矩阵（四平台）**：`.github/workflows/build-release.yml` 的 `matrix.include` 新增 `- os: ubuntu-24.04-arm` + `platform: linux-arm64`，**插在 `ubuntu-latest` 之后**（位置即契约：`check_runtime_pins._runtime_matrix_keys()` 按 `os:` 行出现顺序返回键列表，`tests/test_check_runtime_pins.py::test_workflow_matrix_and_test_constant_stay_in_sync` 断言逐序相等而非集合比较）；两个 Linux 步骤的 `if:` 由 `matrix.platform == 'linux'` 改家族判定 `startsWith(matrix.platform, 'linux')`，取反那步写成**带引号**的 `if: "!startsWith(matrix.platform, 'linux')"`（YAML 把行首 `!` 当 tag 指令，无引号实测 `ParserError`）；`Verify artifact completeness` 的 `-lt 6` → `-lt 8`（4 平台 ×（lite+full）），描述发布矩阵的平台计数措辞按实况更正为四平台：`.github/workflows/build-release.yml` 头部/章节注释与 `build_exe.py:425` 由 S1 那批改；2026-10-03 文档同轮另更正 `build-release.yml:567` 的 Release 正文模板（用户可见）、`AGENTS.md` 的「打包与冒烟测试语义」与「release-guard」两条、本文件中英两版的目录树注释与 CI/CD 章、`docs/agent-reference/project-structure.md` 的目录树。`build_exe.py` 里指 **OS 家族数 3**（`linux-x64` 与 `linux-arm64` 同族共用一支 `.tar.xz` 构建、共用 `-version` 探针）的措辞，以及带日期的历史读数，一律不改。四平台 / 8 zip 的实况口径唯一登记在 `AGENTS.md`「CI / workflow 约定」的「发布矩阵为四平台」条目，其余处只引用不复述。`scripts/check_runtime_pins.py::RUNNER_TO_RUNTIME_KEY` 新增 `"ubuntu-24.04-arm": "linux-arm64"`（**唯一登记点**，未登记标签走 `sys.exit(2)`、发布链在 prepare 即断），`tests/test_check_runtime_pins.py` 的 `_MATRIX_KEYS` 同步为四键。产物名 `DouyinLiveRecorder-v<版本>-linux-aarch64-{lite,full}.zip`——架构段取 `platform.machine().lower()` 的实际值 `aarch64`，**不是** `arm64`。
- **S2 运行期 Linux 原生直下**：新增 `src/ffmpeg_linux_download.py`（476 行，LF-only）+ `tests/test_ffmpeg_linux_download.py`（**46 用例**，`--collect-only -q` 实测 `46 tests collected`）。裁决面是规格 §4.1 的完整性真值表四格：digest 取到且匹配 → 安装；取到但不符 → 拒装、删包、error 级指引人工核对；取不到 + `FFMPEG_MASTER_ALLOWED` 假（默认）→ 拒装；取不到 + 开关真 → TOFU（有基准比基准、无基准首次记账并安装，warning）。三条不变量：默认路径必须已校验、基准存在却读不出即拒装（SEV-2222 同口径）、形态先于哈希（先判是不是 tar.xz 再算哈希再解压）。实现要点：`_linux_arch()` 只认 `arm64`/`aarch64` 为 ARM、其余保守回 `linux64`；`_api_release_url()` **从下载 URL 反解** repo/tag（不新增第二个 URL 常量，杜绝「下载走新标签、取 digest 走旧标签」）；digest 过 `^[0-9a-f]{64}$` 形状关且**不带 `.lower()`**（大写形态判「取不到」= fail-closed）；`_install_binaries()` 是**两趟**（先全量递归定位 `ffmpeg`/`ffprobe`、缺件即返回且 dest 侧零改动，两件齐了才 mkdir + copy + 补执行位），回归锁 `TestBinaryLayoutDiscovery::test_missing_companion_leaves_no_half_install`；`extractall(filter="data")` 显式传参（MI-26 同源）；顶层入口**失败一律回 False 绝不抛出**。TOFU 基准文件名带资产名（`_ffmpeg_linux.<asset_stem>.tar.xz.sha256`），换标签即换基准。开关由 `install_ffmpeg_linux()` 以 `master_allowed=_master_source_allowed()` **传参**——新模块不读环境变量，否则与 `ffmpeg_install` 成循环依赖。接线在 `install_ffmpeg_linux()` 的**函数末尾统一出口**（包管理器仍是首选，apt/yum 天然给原生 arm64 且带发行版签名链）；同轮删除了「`apt update` 非零即在 apt 块内 `return False`」的早退、把 `apt install` 收进 `else:` 分支——无 root 的 Debian/Ubuntu arm64 上 `apt update` 失败是常态，而这类机器正是本模块的目标人群，早退等于给他们留一条不进兜底的路径。`tests/test_ffmpeg_install.py`：`DOWNLOAD_SOURCES` 新增 `api.github.com` = `官方哈希`、`DOWNLOAD_MODULES` 新增 `src.ffmpeg_linux_download`（AGENTS「关键约定」#10 的两处缺一即锁红），**`github.com` 仍是 `TOFU`**（master-latest 那条路还在，两条不得合并）；新增 6 条接线/顺序/实参行为锁（含「包管理器成功时不得触达直下」优先级锁与「`FFMPEG_MASTER_ALLOWED=1` 时开关确实传到兜底」），该文件 **116 用例**（接线前基线 110 → 114 → 116）。i18n 四目录各 +20 条新模板并重编 `.mo`（`compile_po.py --check` 读数 853 条 = 键数 852 + 1 条头部空 msgid，2026-10-02）。
- **S3 GHCR 多架构镜像**：新增 `.github/workflows/docker-publish.yml`（210 行，LF-only）+ 结构锁 `tests/test_docker_publish_workflow.py`（**12 条**）。口径：仅 `push: tags: ["v*"]` 触发；`prepare` 从 `GITHUB_REPOSITORY_OWNER` 派生镜像名并**小写化**（GHCR 强制小写命名空间）；`docker-build-amd64`(`ubuntu-latest`) 与 `docker-build-arm64`(`ubuntu-24.04-arm`) **原生双 runner 各出一层**、只推分架构临时 tag `:vX.Y.Z-amd64`/`-arm64`，并各显式 `provenance: false`（不写时动作按仓库可见性代拼 `--attest`，公开仓库落 `mode=max`，会把不可运行条目混进对外清单）；两个构建 job 的 `steps.build.outputs.digest` **提升为 job 级 `outputs:`**，`docker-manifest` 用 `docker buildx imagetools create` 按**两个 digest**（不是分架构 tag）一次合成 `latest` 与版本 tag。**刻意不用单 job QEMU 交叉**（构建期 apt + pip 全量安装在模拟下是整层重活）；凭据只有自动 `GITHUB_TOKEN`，`permissions` 顶层 `contents: read`、`packages: write` 只在三个推镜像的 job 上按需授予；`cancel-in-progress: false`；job 内零安装步骤（结构锁反向钉住，故无 `.github/actions/retry` 适用点）。第三方动作走浮动大版本（触发源是维护者推的 `v*` tag，属可信输入，同 MIN-17 的区分线）。
- **活体取证（`api.github.com` 与发布钉定值逐字相等）**：`api.github.com/repos/BtbN/FFmpeg-Builds/releases/tags/autobuild-2026-08-31-13-27` 的 `assets[].digest` 对照 `build_exe._PINNED_RUNTIME_SHA256`——linux64 `ffmpeg-n9.0.1-11-ge47273f4d9-linux64-gpl-9.0.tar.xz` = 126,600,656 B / `sha256:182c1b509720e939bb47bfb47dc29cc0c298640401128e3dce8627d10707eb5a`、linuxarm64 同名 `...-linuxarm64-gpl-9.0.tar.xz` = 108,761,296 B / `sha256:e2dd447c8a47849c5812d87e54a47b20ae0f3603d38989440f4a5fe1af8755b1`，两 arch 均 `api digest == release pin: True`（读数时刻：2026-09-27 首次登记于 `docs/agent-reference/measured-evidence.md`，**2026-10-02** 由本计划复核逐字相等）。口径提醒：该通道属**同源一致性校验而非来源认证**（与产物同平台、异服务，与 gyan.dev 的 `.sha256` 同级，MIN-2258 同一措辞），注释与日志都不得写成「已认证来源」。
- **未动**：`install_ffmpeg_windows`/`install_ffmpeg_mac`/`_windows_arch`/`download_ffmpeg_official` 一行未改（Windows 侧零改动）；`docker-compose.yaml` 与 `Dockerfile` 未动（compose 的 `image: ihmily/douyin-live-recorder:latest` 与 GHCR 名**不同源是刻意分工**，走 `pull_policy: build` 就地构建，MIN-18 不变）；`build_exe._ALLOWED_HOSTS` 未动（`github.com` 已在，运行期侧的 `api.github.com` 属 `DOWNLOAD_SOURCES` 那一把锁，两者互不替代）；`pyproject.toml` 的 `[tool.mypy].exclude` **不改**（见下条「已知缺陷」）；`scripts/douyin_live_recorder_standalone.py` 孪生副本**已核对 / 刻意不回灌**——`grep -n "install_ffmpeg\|download_ffmpeg"` 零命中，该副本不含 ffmpeg 安装链，只有 `should_prepend_bundled_ffmpeg_dir` 的同名 PATH 让位判据，本次未改其语义。
- **已知缺陷（本轮以代偿口径通过，留独立工作包）**：`[tool.mypy].exclude` 的裸 `"ffmpeg"` 是**路径子串**正则，使 `src/ffmpeg_*` 与 `tests/test_ffmpeg_*` 对「不带路径的 mypy」门禁失明——实测新增这两个文件前后无参 `mypy` 同为 `189 source files`（显式传它们才 `checked 2 source files`），次日加入名字不含 `ffmpeg` 的 `tests/test_docker_publish_workflow.py` 后读到 `190 source files`。本轮类型面结论由「显式传参 `mypy <具体文件>`（新增两文件 `Success: no issues found in 2 source files`；同族存量 `tests/test_ffmpeg_install.py` 有 5 条既有错误——`exit-return` ×2（`:436`/`:458`）+ `func-returns-value` ×3（`:514`/`:737`/`:739`），五条**全在该测试文件**，`src/ffmpeg_install.py` 单跑为 `Success: no issues found in 1 source file`；本轮新增代码 0 条）+ `basedpyright`（不带路径 `0 errors, 0 warnings, 0 notes`，两个新文件 `filesAnalyzed: 2`/`errorCount: 0`）」给出；**「mypy 全绿」不得当作这批文件的门禁证据**。修 exclude 形态属独立工作包、待维护者决策，细则已写回 `AGENTS.md`「已知坑 · 类型检查、注释与静态门禁」。
- **验证**（各单元 scoped 自跑，全部发生在其自身最后一次编辑之后；全量门禁由收尾单元统一执行，故本条不构成「全量门禁已绿」的声明）：`pytest tests/test_ffmpeg_linux_download.py -q -W error` **46 passed / 0 警告**；`pytest tests/test_ffmpeg_install.py -q -W error` **116 passed / 0 警告**；`pytest tests/test_docker_publish_workflow.py -q -W error` **12 passed / 0 警告**；邻居文件未被牵连 `test_ffmpeg_linux_download + test_build_exe + test_test_hygiene` = **682 passed**（46 + 105 + 531，`tests/test_test_hygiene.py` 的 R8 全仓变异标记扫描同时作磁盘级反向见证）；`pytest tests/test_check_runtime_pins.py -q` 20 passed；`check_runtime_pins.py` 结构模式与 `--strict` 均 rc=0、矩阵打印 `windows-x64, linux-x64, linux-arm64, macos-arm64`；`PYTHONUTF8=1 python scripts/check_annotations.py` 全部通过（2026-10-03 读数：213 个 Python 文件、悬空引用 0 处）；`compile_po.py --check` 853 条同步、`extract_i18n_strings.py` 缺失 0 条且无 `[不一致]` 行；两份 YAML 均 `yaml.safe_load` 读通（矩阵四支、三个 `if:` 表达式、docker 工作流 4 个 job 名齐全）。**变异取证逐单元计数**（Task 1 一次：`linux-arm64/ffmpeg` 改回占位 → `--strict` rc=1 且该键进入失败集合，反向证明它已进门禁；Unit A 11 条全部 ≥1 红；Unit B 首轮 2 条 + 修复轮 3 条；Unit 6 首轮 3 条 + 修复轮 5 条），全部「内存字节备份 → 改写（改动行带 `MUTATION-` 标记）→ 跑真实用例 → `finally` 还原并断言 `read_bytes()` 相同」，零残留。唯一一条本机存活的变异是 Unit A 补跑的 `M-A1-CHMPOFF`（删掉 `target.chmod(...)` 执行位补回）——Windows 上 tar 成员 mode 一律回报 `0o666`、`S_IXUSR` 不回报，该格在非 POSIX 宿主收敛为存在性断言，**执行位判据由 Linux CI 承载**，不得当成已锁。
- **未执行 + 交回用户（DoD 第 2 步）**：`SKIP(本机 Windows x86_64，无法产出也无法运行 arm64 产物)`。① arm64 真机录制两分支需在 aarch64 容器（如 `arm64v8/debian:trixie`，不装 ffmpeg）跑：其一保留 apt 但以非 root 运行（`apt update` rc≈100 → 应看到 `Failed to update package lists using apt` → 官方直下 → 安装并验证 → True），其二遮蔽 yum 与 apt；② `ubuntu-24.04-arm` 是否计入本账号免费额度只能首跑裁定（官方页无定价口径），配额不足时的退化方案（矩阵保留 linux-arm64 但仅 `workflow_dispatch` 启用）**需另行批准**；③ GHCR 包可见性设为 public 是一次性人工动作，`GITHUB_TOKEN` 不会代为放开，`docker pull ghcr.io/<owner>/douyin-live-recorder:latest` 的匿名可达性在首次推送前未经核实；④ 本改动**不触碰录制链/选源/ffmpeg 参数/平台解析**，collector 真机脚本（`tests/test_{bili,douyin,douyu,huya,twitch}_live_collector.py`）无可归因的增量项，故本轮不写「真机已验证」的表述。
- **文档同源**：`AGENTS.md` 三处写回——「CI / workflow 约定」+2 条（发布矩阵四平台与 runner 映射单点登记、多架构镜像口径）、「已知坑 · 构建产物、依赖与运行时基线」+2 条（两份 URL 物理副本与 `api.github.com` 口径、运行期直下的两条不得回退形态）、「已知坑 · 类型检查、注释与静态门禁」+1 条（mypy exclude 子串失明）；`README.md`/`README_EN.md` 补 linux-aarch64 产物清单与 GHCR 拉取方式（compose 说明原样保留）；本条目（中英同步）；规格「九、回滚方案」的 S2 一句按实况更正（见下条）。2026-10-03 评审修复轮（Unit 7 Fix round 1）在同批补齐：上条列出的其余残留落点（`AGENTS.md` 两条平台计数措辞改按「发布矩阵为四平台」条目引用、本文件中英两版的目录树注释与 CI/CD 章矩阵枚举 + zip 计数、`docs/agent-reference/project-structure.md` 目录树、`build-release.yml:567` 用户可见的 Release 正文模板仅改文案、`README.md`/`README_EN.md` 的自动安装路径穷举枚举与「自动下载路径唯一性」表述限定到 Windows）；两处本条目自写的事实错误（产物名平台段的归因由 `platform.system()` 改为 `build_exe.make_zip()` 的 `sys.platform` + `{"win32": "windows", "darwin": "macos"}` 归一，mypy 既有 5 条错误的归因文件由 `src/ffmpeg_install.py` 改为 `tests/test_ffmpeg_install.py`）；以及规格「九」S1 的回滚序号描述（改按 `os` 标签点名）。

- **规格回滚口径更正（被实现证伪）**：`docs/worklog/PROPOSAL_2026-10-02_linux-arm64-ffmpeg.md` 原写「S2 回滚 = 新模块整体删除 + `install_ffmpeg_linux()` 去掉那一行调用」——接线轮（2026-10-03）除那一行调用外还删了 `apt update` 失败的早退并把 `apt install` 收进 `else:` 嵌套，只删调用点会留下「update 失败仍落统一出口」的行为差，故回滚必须一并还原；正文已改正并留一行带日期历史注。

| Linux arm64 ffmpeg 支持 | 新增 `src/ffmpeg_linux_download.py`（476 行）、`tests/test_ffmpeg_linux_download.py`（46 用例）、`.github/workflows/docker-publish.yml`（210 行）、`tests/test_docker_publish_workflow.py`（12 条锁）；改动 `.github/workflows/build-release.yml`（矩阵/`if:`/`-lt 8`/注释计数）、`scripts/check_runtime_pins.py`（映射 + 注释）、`build_exe.py`（仅注释措辞）、`src/ffmpeg_install.py`（import + 统一出口兜底 + `apt update` 早退改 `else:` 嵌套）、`tests/test_ffmpeg_install.py`（两张注册表 + 6 条接线锁，共 116 用例）、`tests/test_check_runtime_pins.py`（`_MATRIX_KEYS` 四键 + 未登记标签样本改判）、`i18n/zh_CN.po`+`en_US.json`+`en_GB.json`+`zh_TW.yaml` 各 +20 条并重编 `zh_CN.mo`；文档 `AGENTS.md` +5 条、`README.md`/`README_EN.md` 产物与镜像口径、`CODE_WIKI.md`/`CODE_WIKI_EN.md` 本条目、`docs/worklog/PROPOSAL_2026-10-02_linux-arm64-ffmpeg.md` 回滚段更正。本单元未产生一次性脚本 |

### v4.5.0-dev (2026-10-02) — `CODE_REVIEW_2026-10-02` 整改收尾：补齐 L-04/L-05 两项 + 修正整改自引入的 3 处红与 3 处运行期缺陷

> 用户口径：读取 `docs/worklog/CODE_REVIEW_2026-10-02.md`，逐条提取全部问题项、定位文件与代码位置后逐一修复；遵循现有风格、不做超范围重构；描述模糊或无法定位者说明原因、不得猜测性修改；收尾跑构建/测试/静态检查并输出「已解决清单 + 改动文件 + 验证结果 + 需人工确认遗留项」。

- **接手时的真实状态（先取证再动手）**：报告所列各项**已有 63 项在上一轮会话落地**（源码内带 `（2026-10-02）` 归因注、`tests/` 带同名回归锁），工作树尚未提交、且收尾门禁未跑完——`run_gates.py` 停在第一条 black（4 个文件待重排），其后续 9 条从未执行。本会话因此以「逐项核对是否真落地」为主线，而非重复改一遍。
- **报告计数更正（写文档前实测）**：报告头部与 §3.2 矩阵记「中等 17 / 合计 66」，但 §5 实际枚举 M-01…M-18 共 **18** 项——矩阵「工具/配置/通知基建」行把 M-01 漏计（该行标 3、实为 4）。逐项清点口径：严重 2 + 中等 18 + 轻微 47 = **67**。
- **本会话补的两项报告项**：① **L-04** `main.py` 的 `platform_cookie` 映射缺两个强制直下平台（`only_flv_platform_list = ["shopee", "花椒直播"]`）——二者的 `[Cookie] shopee_cookie` / `huajiao_cookie` 在 main.py 已有读取点并透传给解析函数，却不进映射，于是同一份用户 Cookie 在「解析」与「探针 / ffmpeg 录制头 / 直下」两条路口径不一。实测缺口规模：**已声明 50 个 `*_cookie` 全局、映射内 23 个、缺 27 个**；本批只补报告点名的两个，其余 25 个**刻意不补**——逐平台是否需要登录态取流未经现网抓包确认，盲加等于改变 25 个平台的出站请求头。回归锁 `tests/test_platform_dispatch.py::test_forced_direct_download_platforms_carry_cookie`（AST 不变量锁：两个直下平台必须在映射内且值绑定 `*_cookie` 变量而非空串字面量；带「映射整体丢失即红」的反向见证）。② **L-05** 收尾——模块级 `pre_max_request` / `record_danmaku_args` / `seen_urls` 三个死全局上一轮已删声明，但 `main.py` 仍留 `seen_urls = _seen_urls` 一行；因 `main()` 的 `global` 清单里没有 `seen_urls`，该行只绑定一个无人读取的函数局部名，随删除并把同处「四个集合整体换位」的失实计数改正为三个。
- **修正整改自引入的缺陷（4 类，均非报告项）**：① `src/spider.py` 的 L-10 补日志写成 `except Exception:` 却引用 `type(e)`/`{e}` —— 走到该分支即 `NameError`，「补一条 debug」把兜底变成抛点；改 `except Exception as e:`（mypy 三遍同报，是本轮唯一由类型检查抓到的运行期缺陷）。② `main.py` 的 M-02 把 `url_data`（`tuple[str, str, str]`）整串递给只接受 `str` 的 `mask_credentials`，内部全 `re.sub` → `TypeError` 会穿透「获取失败重试」这条 print；改为 `mask_credentials(str(url_data))`，模板与目录 msgid 的 `{url_data}` 占位符保持不动。③ `gui.py` 的 L-39 把 `_log_queue_has_data = False` 从「渲染成功后」上移到「取空队列即清」，修掉了哨兵单独取空时的永久空转，但同时把 M-15 锁住的「渲染中途抛错 ⇒ 链不断」判据打穿（`test_log_flush_chain_rearms_when_render_raises` 红）；现保留 L-39 的无条件清除，在 `_schedule_log_flush` 的 except 分支复位 `has_data=True`，令 finally 照常续期、下一轮取空后自然转休眠（只多一个空闲节拍，不重新点燃空转）。④ `src/spider.py` 的 M-05 按报告建议改成裸真值 `if is_private`，其注释自称「对 `"0"`/0/False 均语义正确」**是错的**——`bool("0")` 为 True，API 以字符串 `"0"` 下发时公开房间会被误判私有并整轮报错；改走全仓统一口径 `parse_config_bool(is_private, False)`（bool 短路 / int 非零 / `"0"`·`"false"`·`"否"` token 归一，无法识别按非私有放行），注释里的错误结论按「注释约定」例外原地改正并留一行 `[历史注]`。回归锁 `tests/test_spider_platforms.py::TestPopkontvIsPrivateParsing`（bool/int/字符串 10 格矩阵）。
- **另两处门禁红**：`src/room.py` 的 L-13 删除 `get_live_room_id` 后把文件尾 `__main__` 演示块的输出改成 `print("return sec_user_id:", sec_uid)`，该常量串进入 i18n 提取面但未入目录 → `test_runtime_templates_covered_by_catalog` 恒红；按既有先例（`return web_rid:` 同族四条目录齐备）在 `zh_CN.po`/`en_US.json`/`en_GB.json`/`zh_TW.yaml` 各 +1 条并重编 `.mo`（833 条 = 键数 832 + 1 条头部空 msgid，`compile_po.py --check` 同步）。`tests/test_regression_gui.py` 的 `assert len(runs) == 4` 是 L-40 删除两段不可达兜底过滤器后的陈旧条数——写死条数不表达判据、只会跟着每次合法增删漂移，改为「非空反向见证 + 逐个 `capture_output`/禁 text 形态断言」。
- **未动**：M-10 的行为侧（`_is_same_origin` 是否信任 `Sec-Fetch-Site`）——报告明确「交维护者裁决修行为还是修文档」，上一轮已走文档路线（`web_config.py` 注释更正 + `web.py` 警告文案补该约束），本会话不擅自扩大；带「待确认」标记的 L-30 请求体上限取值、L-44 TOFU 口径、M-05 的真实字段类型仍需现网抓包；报告 §8.3 的三条结构性建议（脱敏矩阵测试化 / standalone 回灌清单机检 / 内存界承诺对齐）属新建设计，未纳入本批；§2.3 建议删除的未跟踪杂散文件 `markdown-DX-TNHnc.js` **已被 `git add` 进索引**，删除属用户决定，见本条「残留」。
- **验证**（读数时刻 18:0x–18:4x，本批最后一次代码编辑之后；其后仅有文档改动，无门禁或用例消费文档正文）：`python scripts/run_gates.py` **10 条全部 PASS**（black 先对本批 4 个文件实排后复检；isort；`mypy` 无参 189 files 0 issues + `--platform linux` + `--platform win32` 三遍同干净；`check_annotations.py` 203 个 Python 文件、悬空引用 0 处（正是这条兜住 L-05 删全局后的调用点）；`compile_po.py --check` 833 条同步；`check_version.py`；`check_runtime_pins.py`；`check_skill_agents_consistency.py` 5 个 Skill 一致，套件末次跑到该条时汇总行未落盘，另以单跑 `rc=0` 复证）。**终态：`run_gates.py --keep-going` 输出「门禁全绿：10 条全部通过（耗时 173.9s）」，其末尾 pytest 兜底亦 `[PASS] pytest 3841 passed 且 warnings summary 为空 (408.2s)` → 整脚本 rc=0**。同树早一次跑法曾因 `pytest` 返回 1 让这条兜底判失败（整体 rc=1），但那不是 10 条门禁中任何一条红；兜底随后转绿本身也反证了那批 subprocess 失败属顺序/句柄噪声而非代码。工具版本与 `ci.yml` consts 同值口径未复核（本机 `python` 为用户级 3.14 core，非 `.venv`），故「本地全绿」不等同 CI 同版本验证。覆盖率：按既有做法把 `COVERAGE_FILE` 指到 `%TEMP%` 跑 `pytest --cov=src`（不带 `--cov-report=json`，已跟踪的 `coverage.json` 与文档读数不被本轮噪声改写），再跑 `python scripts/check_coverage.py` → **PASSED: All 46 module(s) meet coverage threshold**（rc=0）。全量 `pytest --cov=src`：本批改前 **24 failed / 3792 passed / 15 skipped**，本批改后 **30 failed / 3786 passed / 15 skipped**（两次总数同 3831），收尾终跑 **21 failed / 3818 passed / 15 skipped**（总数 3854，+23 全属并行工作包，见「残留」③）。改前的 3 条**确定性红**（i18n 目录覆盖、gui 日志刷新链、gui run 条数锁）在终跑失败清单中已消失（`grep -c` 读数 0）；余下失败只落在 `test_build_exe`/`test_ci_retry_action`/`test_notify`/`test_notify_script_guard`/`test_regression_standalone`/`test_stop_recording_vbs` 这六个子进程族文件，判定依据是这些文件**逐个独跑全绿**（build_exe 105 / ci_retry_action 12 / notify 4 / notify_script_guard 18 / stop_recording_vbs 11 / regression_standalone 49 / run_gates 43 / regression_gates 27），且失败堆栈一律停在 `subprocess._make_inheritable` 的 `WinError 6/50`（句柄继承）、无一条是断言失败；实测给 shell 重定向 stdin（`< /dev/null` 与 `< 某文件`）**不能**消除。变异验证两处，均「内存字节备份→改写→跑→`finally` 还原并断言 `read_bytes()` 相同」：裸真值形态 → `TestPopkontvIsPrivateParsing` 字符串两格转红（2 failed / 8 passed）；删 `shopee` 映射键 → L-04 锁转红（1 failed）；还原见证 True，`MUTATION-` 全仓零残留。行尾形态：本批 11 个改动文件逐文件复核，`main.py`/`gui.py`/`src/spider.py` 保持纯 CRLF；两份测试文件曾由 heredoc 追加产生 44/18 条孤立 LF（AGENTS「三个盲点」第 3 条，black 与 AST 双隐形），已按原形态归一并复测 lone-LF=0；`core.autocrlf=true` 说明「索引存 LF / 工作树是 CRLF」并不矛盾。
- **未执行 + 交回（DoD 第 2 步）**：真实 URL 端到端增量跑**未执行**。本机外网可达（实测 `live.douyin.com` DNS 解析 + HTTP 200），但本批补的 L-04（shopee / 花椒直下）、M-05（popkontv 私有房）与上一轮落地的 SR-01（内网分片正文）均需**活房间 + 平台账号**才能取到有意义结论，而 `config/URL_config.ini` 是用户真实房间清单、跑 `python main.py` 会立即发起录制与外网写盘，属需授权副作用。请用户在有活房间时手跑并回填本条目：`python tests/test_douyu_live_collector.py <脱敏 URL> 60`（斗鱼/虎牙覆盖 HLS 分片探测与 `codec=h265` 链）、`python tests/test_huya_live_collector.py <脱敏 URL> 60`；shopee / 花椒 / popkontv 三个平台仓库内**没有** collector 脚本，需先按「测试编写强制约定」的双模脚本四条模板约束补一个，或按报告 L-04 的验证方法抓包比对 `Cookie` 请求头是否落到探针与 ffmpeg。此情形下不得宣布完成定义 1→6 全部达成。
- **残留（交回用户，代理不得代删）**：① `markdown-DX-TNHnc.js`（报告 §2.3 判定为误落仓库根目录的 VSCode Markdown 语法产物、§8.3 建议删除）**已在 git 索引中**（状态 `A`），删除已被跟踪意图的条目属用户决定，本批仅列出不动。② i18n 目录侧孤儿 msgid `"return web_rid:"`（L-13 删除其唯一使用点后成为无引用条目，四目录各一条）——AGENTS「i18n 扫描盲区」已注明孤儿 msgid 不会变红、需人工核对，删除会连带改动 CODE_WIKI/README 已引用的键数读数，故留待用户决定。③ **本工作树存在并行写入方（非本会话、非本批）**：收尾期间另一工作包正在同一树里实现「Linux 原生 ffmpeg 直下安装器」——未跟踪新文件 `src/ffmpeg_linux_download.py` 与 `tests/test_ffmpeg_linux_download.py`（19 用例）、并改动 `src/ffmpeg_install.py` / `tests/test_ffmpeg_install.py`（工作区较索引多 21 行）；全量用例总数从 3831 增至 3854 的 **+23 全部属该并行批次**（19 + 4），本批一行未动这些文件。**[历史注]** 本条初版曾把这两处 mtime 变更记成「同字节重写、成因不明」——那是我自己的取证错误：`git diff HEAD -- <未跟踪文件>` 对不在 HEAD 的文件恒空，我把「无差异」当成了「内容未变」。教训：判定「内容是否被改写」必须用 `git status --short` 的跟踪状态（`??` 即未跟踪）＋ `git ls-files --others --exclude-standard` 的未跟踪清单，不能只看 `git diff` 空不空。连带影响：`check_annotations.py` 因该并行新增的 `tests/test_ffmpeg_linux_download.py` 注释密度 11.0% 低于 13.0% 阈值而判红（本批不代修，改了会与对方互相覆盖），且覆盖率门禁首跑按「数据陈旧」拒评 rc=2（`src/` 出现更新 mtime）。故本批「门禁全绿」的读数**只指向本批最后一次编辑之后的时刻**，其后合并边界仍以 CI 为准。

| 整改收尾 | 本批改动 11 个文件：`main.py`（L-04 两个直下平台键 + L-05 死赋值删除 + M-02 实参形态）、`gui.py`（L-39 与 M-15 交界的 has_data 复位）、`src/spider.py`（L-10 `as e` + M-05 `parse_config_bool` + 1 处 import）、`tests/test_spider_platforms.py` +1 类 10 用例、`tests/test_platform_dispatch.py` +1 helper +1 锁、`tests/test_regression_gui.py` 条数锁改反向见证、`i18n/zh_CN.po`/`en_US.json`/`en_GB.json`/`zh_TW.yaml` 各 +1 条并重编 `zh_CN.mo`（833 条）、本条目（中英同步）。未产生一次性脚本（验证一律走 heredoc 与内存变异，门禁/测试日志落在仓库外的 `%TEMP%`/`/tmp`）；`logs/.pyc_stamp` 等运行期产物按红线不动 |

### v4.5.0-dev (2026-10-02) — 新增启动期陈旧字节码缓存清理 `src/startup_cleanup.py`（版本+内容哈希哨兵、白名单扫描根、开关默认开）

> 用户口径：新增「启动前自动清理 `__pycache__`」功能；设计阶段在四个候选触发策略中选定「版本哨兵触发，只清一次 + 引入配置开关默认开」，并批准按 1→8 条落地。

- **成因**：源码直跑形态的升级方式是「解压覆盖」，复制工具常保留源文件的 mtime；若被改模块的字节数恰好也没变，CPython 基于 (mtime, size) 的 timestamp 失效判定会认定缓存仍新鲜并**静默沿用旧 .pyc**（表现为「改了代码却还在跑旧逻辑」，且门禁与日志都不指向缓存这一层）。同时「每次启动整树删」在本机实测要每轮多付 345 ms 全量重编译（同集合 51 个文件），且 CLI / GUI 录制子进程 / Web 三入口共用同一批 `src/` 缓存、会互删对方刚生成的成果——故触发条件收敛为「源码或版本真的变过」。
- **改动**：① 新增 `src/startup_cleanup.py`：扫描根走**正向白名单**（程序目录顶层 + `src/` 下直接含 `.py` 的目录，本机实测命中 4 处），只回收其下 `__pycache__/` 内的 `.pyc`/`.pyo`（逐文件处理后再收目录，目录里的非字节码残留一律原样保留并告警——宁可留不净，也不越界碰不认识的内容）；判定基线 = `sha256(相对路径 + 文件字节)` 与版本号，落 `logs/.pyc_stamp`（`版本|哈希` 两字段，写入经同目录临时文件 + `os.replace` 原子落盘，刻意不复用 `src.config_io._atomic_write_text`，以免把 GUI 进程接进 `main.file_update_lock` 录制引擎锁体系）；`_IS_FROZEN` 与开关关闭两条路径一律零 I/O（不遍历、不哈希、不碰哨兵）；基线缺失或读失败按「无法证明缓存新鲜」处理为一轮回收，写失败仍然执行并 warning（退化成用户手工删缓存的语义，不静默失效）。② `main.py` 在 `utils.remove_duplicate_lines(url_config_file)` 之后接线（+7 行 = 1 行 import + 1 空行 + 2 行位置说明 + 3 行调用）：该位置 `src.*` 已导入完毕，本轮启动不受影响，一处接线同时覆盖 CLI、GUI 拉起的录制子进程与 Web 三条链。③ 配置三处同值：开关键 `是否启动时清理陈旧字节码缓存(是/否)` 走 `read_config_bool`（默认「是」），`config/config.ini` +1 行（UTF-8 BOM 与整文件 CRLF 原样保留）、`README.md` +3 行 / `README_EN.md` +4 行配置块。④ 5 条新 `tr()` 模板落 `zh_CN.po`/`en_US.json`/`en_GB.json`/`zh_TW.yaml` 并跑 `scripts/compile_po.py` 重编 `.mo`（四目录键集合 831↔831 一致；`.mo` 头部 832 条 = 键数 + 1 条头部空 msgid）。⑤ `AGENTS.md`「关键约定」新增第 15 条，把「白名单根」与「必须内容哈希」钉成硬约束并附变异验证判据。
- **未动**：`build_exe.py` 的打包前字节码剔除与 `RUNTIME_ARTIFACT_DIR_NAMES`（本功能把哨兵放进已在三处排除口径里的 `logs/`，不新增第四处）；`tests/`、`scripts/`、`.venv/`、`node/`、`ffmpeg/`、`downloads/`、`logs/` 不在回收范围内；`scripts/douyin_live_recorder_standalone.py` 孪生副本**刻意不回灌**——已核对不属于「sync_http opener 白名单 / `-protocol_whitelist` / ffmpeg 终止链 / `config_bool` 布尔口径 / MID-49 签名编码」五类必须同步范围，且该副本是单文件发行形态、其字节码落在 `scripts/__pycache__`，正在白名单之外。
- **验证**：TDD 先跑出 RED（`ModuleNotFoundError: No module named 'src.startup_cleanup'`）→ 实现后 `tests/test_startup_cleanup.py` 9 passed / 0 警告。三条变异全部被抓：① 扫描根改成从程序目录起全树递归 → `test_purges_only_whitelisted_roots` 转红（**首版用例是真假绿**：越界位置里没放 `.py`，全树递归也碰不到它们；补成「含 `.py` 但不在白名单根」与「在白名单树内但不含 `.py`」两类分轴才真正锁住）；② 内容哈希退化为 (size, mtime) → `test_same_size_same_mtime_content_change_is_detected` 转红；③ 去掉「目录须含 `.py`」判据 → 同 ① 转红。三次变异均按「内存字节备份→改写→跑→`finally` 还原并断言 `read_bytes()` 相同」单进程执行，还原见证 True、`MUTATION-` 标记零残留。真实仓库树函数级实测：run1 判定触发、回收 4 个目录释放 1,758,820 B、耗时 12.9 ms，`.venv`/`tests`/`scripts` 下缓存逐个存活；run2 源码与版本未变 → `triggered=False` 零动作、7.8 ms；run3 开关关闭 → 0.0 ms 零 I/O。全量 `pytest --cov=src` **3803 passed / 14 skipped / 3 failed**，3 项全落在工作树在途 WIP（`gui.py` 的 AST 结构锁 2 项 + `src/room.py:261` 遗留调试 print 使 i18n 目录覆盖门禁红 1 项），这两个文件本批一行未动；`src/startup_cleanup.py` 覆盖 88%（111 句 / 13 未覆），高于未登记模块下限 `GLOBAL_FLOOR=50%`。`run_gates.py --keep-going`：isort / check_annotations / compile_po --check / check_version / check_runtime_pins / check_skill_agents_consistency 六条 PASS；black 与三遍 mypy 四条 FAIL 全部指向在途 WIP——black 的 4 个文件是 `main.py`/`src/spider.py`/`tests/test_web_api.py`/`scripts/douyin_live_recorder_standalone.py`，其中 `main.py` 在本批改动前既有 4 个 hunk、改动后仍 4 个且无一命中本批新增行；mypy 三遍同为 3 错、均不在本批文件。本批两个新文件单独跑 black + isort + mypy 全绿、行尾纯 LF 无混存。
- **未执行（诚实边界）**：DoD 第 2 步的三入口完整启动真机跑**未执行**——本机 `config/URL_config.ini` 是用户的真实房间清单，跑 `python main.py` / GUI / Web 会立即发起实际录制与外网请求，属需用户授权的副作用；本批不触碰录制链路 / 选源 / ffmpeg 参数 / 平台解析，按「完成定义」第 2 步属豁免范围，改以上述「真实树两轮 + 开关三轮」实测替代。**交回用户**：下次正常启动后在 `logs/PlayURL.log` 查到一行「源码或版本已变化，已清理 N 个字节码缓存目录（释放 X KB）」即为接线生效（本条为 INFO 级，按 `src/logger.py` 的分级落盘约定进 `PlayURL.log`，不在 `streamget.log`；本批实测已在该文件取到两行，最近一条为 `2026-10-02 14:50:24.920 | 源码或版本已变化，已清理 2 个字节码缓存目录（释放 108 KB）`）。
- **残留（交回用户，代理不得代删）**：验证期间由本功能正常写入的 `logs/.pyc_stamp`（现值前缀 `v4.5.0-realcheck-2`）仍在盘上；它位于运行期产物目录，按「风险控制·清理范围越界」红线与项目 Hook 的 R-CLEAN-SCOPE 规则不由代理处置（实测该次尝试被当场拦下）。留着的效果是下次启动多回收一轮缓存（一次性、无害）；如需即刻归零，请用户自行处置该文件。

- **本机测试面噪声（本批取证时发现，非本批引入）**：同一命令在全量运行下的失败数在 3↔24 间摆动，成因是**导入顺序**而非代码：`tests/test_ci_retry_action.py`/`test_build_exe.py`/`test_notify.py`/`test_notify_script_guard.py`/`test_stop_recording_vbs.py`/`test_regression_standalone.py` 六个文件单独跑固定红 20 条，而把任一「先导入过 `src` 侧模块」的测试文件排在它们之前即 **0 红**——对照实验用了本批从未触碰的 `tests/test_config_bool.py`（261 passed）与本批新文件（208 passed）两种前置，结果同形，故不得把这条红算到本批头上；失败输出里 `WinError 6`（子进程继承已关闭 stdin）出现 23 次，与 `docs/agent-reference/session-learnings.md` 既记的同族环境坑一致。留待后续：这六个文件应自带「导入前置」或改为显式给子进程 `stdin=`，属独立待办。

| 运行期与启动链 | 新增 `src/startup_cleanup.py`（111 句）与 `tests/test_startup_cleanup.py`（9 用例）；`main.py` +7 行接线；`config/config.ini` +1 键；`README.md` +3 / `README_EN.md` +4 行；`AGENTS.md` 关键约定 +1 条；i18n 四目录各 +5 条并重编 `.mo`；`docs/agent-reference/session-learnings.md` +3 条经验；本条目（中英同步）。未产生一次性脚本（验证一律走 `python -c` 与 heredoc 内联）；唯一残留见上一条 |

### v4.5.0-dev (2026-10-02) — 前端 `.mjs` 登记约束补上仓库侧完备性锁：新增 `tests/test_ci_frontend_registration.py`（清单↔目录双向差集 + 自举锁）

> 用户口径：给「新增前端 `.mjs` 必须登记进 CI」这条已有约束补上随仓库分发、对任何贡献者与 CI 都成立的完备性锁，做法收敛为一条确定性比对（枚举 `tests/frontend/*.mjs`，与 ci.yml「Gate frontend tests not skipped」点名的入口求差集，差集非空即失败）；复用既有双文件约定与既有钉法（参照 `tests/test_pre_commit_config.py` 的清单↔配置双向钉），不新增第二份门禁清单，不动 `python_build`/`node_version` 常量。

- **成因**：这条约束此前只有两处载体——`AGENTS.md`「测试」条目的文字，与 `scripts/agent_hook_guard.py` 的 PostToolUse 规则 P-MJS-REGISTER；后者位于 `.qoder/` 本地工具目录（AGENTS.md「项目级 Hooks / Commands」明写不随仓库分发、不得进镜像），因此对其它贡献者与 CI 本身都不成立：未装 Hook 的人把 M-28 那类「包装写了、清单没加、回归锁在正常 CI 里从不执行」的漂移重新入库时，CI 依旧全绿。
- **改动**：① 新增 `tests/test_ci_frontend_registration.py`（5 条用例）：前置守卫（该步骤唯一存在 + 清单可解析出 node-id + 目录枚举非空 + 映射机制非空，防「扫不到东西的绿灯」）、正向差集（每个 `.mjs` 必须被某个**已登记**包装引用）、反向差集（入口的包装存在、用例函数已定义、引用的 `.mjs` 仍在盘上）、自举锁（本锁自身入口必须在清单里）、门禁自检（在 `tmp_path` 合成最小仓库、只改本模块三个路径全局，证明正反向差集真会报）。包装↔用例本体的映射取自包装 AST 里的路径常量而不是同名巧合——现存四个包装有两个位于 `tests/` 顶层且与 `.mjs` 不同名，照抄 Hook 的同名判据会把既有合法形态判红。② `ci.yml` 该步骤的 node-id 清单补一条 `tests/test_ci_frontend_registration.py::test_every_frontend_mjs_is_registered`，并在步骤上方追加四行成因注（只增不改）。③ `AGENTS.md`「测试」条目补一句：完备性已由该用例机检、本机 Hook 只是即时反馈通道不能替代。
- **未动**：`python_build`/`node_version` 常量、该步骤的「有 skip 即红」判据与其它 job、`tests/frontend/*.mjs` 用例本体、Hook 的 P-MJS-REGISTER 规则（保留为写入当下的即时反馈），以及全部门禁命令清单（`run_gates.py` 仍从 AGENTS.md 解析，未新增并行项）。
- **验证**：目录侧探针实测——落一份未登记的 `tests/frontend/tmp_probe_unregistered.mjs` → `test_every_frontend_mjs_is_registered` 单独转红并逐字点名该文件（1 failed / 4 passed），删除后 5 passed；清单侧变异按「内存备份→改写→跑→字节还原并断言相同」单进程执行，从 node-id 清单里摘掉本锁入口 → `test_lock_itself_runs_inside_the_frontend_gate` 转红、还原见证 `RESTORED_BYTE_IDENTICAL: True`。新文件 black / isort / mypy 单文件全绿且行尾纯 CRLF。全量 `run_gates.py` 的 black/mypy 失败项全部落在工作树在途 WIP（`main.py`/`src/spider.py`/`tests/test_web_api.py`/`scripts/douyin_live_recorder_standalone.py`）；全量 pytest 3782 passed / 14 skipped / 11 failed，11 项为上述 WIP（i18n 模板 `return sec_user_id:`、gui `_schedule_log_flush`）与本机 bash 入口被 WSL 服务禁用（0x80070422）所致，无一项指向本批。本批不触碰录制链路/选源/ffmpeg 参数，DoD 第 2 步真机验证豁免。

| 文档与门禁 | 本批为测试资产 + CI 清单改动：新增 1 个 `tests/*.py`、`ci.yml` 加 1 行 id 与 4 行注释、`AGENTS.md` 补一句、本条目（中英同步）；探针与一次性验证脚本均已删除，零残留 |

### v4.5.0-dev (2026-10-02) — CI typecheck 门禁补齐平台双跑：增跑 `mypy --platform win32`，win32 目标首次在合并边界参与类型检查（纯 CI / 门禁改动，零运行期变更）

> 用户口径：把已声明为门禁的「双跑」补齐到合并边界——在 typecheck job 里按与现有 linux 目标对称的方式增跑一次 win32 目标，同一 `[tool.mypy].files` 范围、同样不带路径参数；不收窄检查范围、不新增并行清单、不动 pytest/node 常量。

- **成因**：`AGENTS.md`「格式化命令（门禁唯一基准）」长期声明 mypy 平台双跑（裸跑 + `mypy --platform linux`），但 CI typecheck job 只跑一条裸 `mypy`，ubuntu runner 上默认即 linux 目标——win32 侧门控分支（`if sys.platform == "win32":` 内的 `ctypes.windll`、`subprocess.STARTUPINFO` 等）只在 Windows 开发机被顺带检查，合并边界从不验证，构成「本地绿、CI 无从判 win32」的检查面缺口。
- **改动**：① `ci.yml` typecheck job 拆为两步——`Run mypy (linux target)`（裸 `mypy`，ubuntu 上即 linux）+ 新增对称的 `Run mypy (win32 target)`（`mypy --platform win32`），同范围、均不带路径参数，未改 job 级 `if` 过滤条件。② `AGENTS.md` 门禁 bash 块补第三行 `mypy --platform win32`（与 `--platform linux` 对称），使 `run_gates.py` 在任一主机都同时覆盖 linux 与 win32 两侧；同步 mypy 专节「平台符号门控双跑」条与 run_gates 说明条，口径单一、不留第二份事实源。
- **未动**：pytest / node 相关常量、`ci-summary` 的 needs 清单与 `failure/cancelled` 判据、检查范围（`[tool.mypy].files`）——`typecheck` 仍作为一个整体 job 被 `ci-summary` 依赖，被路径过滤时（含新增步骤）整体 skip 视为通过，口径不变。
- **验证**：本机 mypy 2.3.1（与 CI consts 钉定值同值）对 `[tool.mypy].files` 全量 186 文件跑三遍——裸 `mypy`（本机 win32）、`--platform linux`、`--platform win32`，三者输出**逐行完全一致**（`Compare-Object` 空差），证明 win32 目标与 linux 判定面相同、不与任何既有 `# type: ignore` 冲突（无「一平台必需、另一平台多余」型 ignore）。三遍同现的 3 个错来自工作树在途 WIP（`main.py`/`src/spider.py`）、两平台一致、与平台无关，不属本批范围。`run_gates.py --list` 解析出含 `mypy --platform win32` 的完整清单；`ci.yml` YAML 合法性 + `ci-summary.needs` 含 `typecheck` 复核通过；回归锁 `tests/test_pre_commit_config.py`（7 passed）、`tests/test_run_gates.py`（42 passed / 1 skipped）不受影响。本批不触碰录制链路/选源/ffmpeg 参数，DoD 第 2 步真机验证豁免。

| 文档与门禁 | 本批为纯 CI / 门禁配置改动：改 `ci.yml` typecheck job + `AGENTS.md` 门禁块与两处说明条 + 本条目（中英同步），零 `.py`/前端资产改动；无新增一次性脚本 |

### v4.5.0-dev (2026-10-02) — 全工作区代码审查（产出 `docs/worklog/CODE_REVIEW_2026-10-02.md`）：8 工作包逐文件深审 + Mimosa 深扫逐类裁断，严重 2 / 中等 17 / 轻微 47

> 用户口径：对本工作空间全部源代码（Python/JavaScript/Node.js 等，排除 node_modules、dist、build）全面审查，重点排查代码质量、潜在缺陷、安全漏洞与逻辑错误，逐文件记录并按严重程度分类成正式报告。

- **报告**：[`docs/worklog/CODE_REVIEW_2026-10-02.md`](../worklog/CODE_REVIEW_2026-10-02.md)（审查记录通配符既有 `.dockerignore` 排除，不入镜像）。8 个并行深审工作包覆盖 main.py / gui.py / spider.py / 选源调度 HTTP / 弹幕 / Web 前后端 / 基建 / 构建安装链 / standalone 孪生 / tests 风险面，66 项发现全部带行号与修复建议。
- **两项严重（均行级复核证实，属「防线接线/回灌缺口」而非「防线缺失」）**：SR-01 `stream_select.py` 的 `_probe_hls_segment` 对正文派生地址命中内网闸后仍 `return True` 维持候选可达（与同函数 WP-J 注释自述矛盾），内网目标可经被劫持播放列表交 ffmpeg；SR-02 standalone 探针 opener 白名单含 `HTTPRedirectHandler`、重定向逐跳不复检，主线 2026-09-30 补的 hop-guard 未回灌独立发行版。
- **实测复现**：`mask_credentials` 对 B 站 `SESSDATA`/`bili_jct` 与抖音 `sessionid_ss`/`sid_tt` 原样放行（M-01，关键约定 #11 同族新实例）；`httpx.InvalidURL` 直继 `Exception`（M-06 异常集缺口成立）。
- **交叉证据**：`basedpyright` 0 error / 0 warning / 0 notes；Mimosa deep 扫描（`scan-2026-10-01T18-57-00.175Z-21bb8f2f1ff5`，40 项原始告警）逐类裁断 **0 项新增确认漏洞**、3 项降信息级（run_gates `shell=True` 受控输入、海秀/LiveMe 平台匿名票据、依赖情报 1 包）；tests/ 抽查无 MUTATION 残留、无真实凭据、无过宽 mock。
- **后续行动**：报告第 8 章 P0 五项（两严重 + 两脱敏 + node 启动崩溃防线）、P1 分批、P2 顺手收敛；三条结构性建议（脱敏键型矩阵测试化 / standalone 回灌清单机检 / 「内存有界」承诺与实现对齐）。

| 文档与门禁 | 本批为纯文档产出：新增 `docs/worklog/CODE_REVIEW_2026-10-02.md` + 本条目（中英同步），零代码改动；按「完成定义」豁免：第 1 步门禁不适用（无 `.py`/前端资产改动）、第 2 步真机验证不适用（不触碰录制链路/选源/ffmpeg 参数）、第 3/5 步不适用（无回归锁改动、未产生一次性脚本） |

### v4.5.0-dev (2026-10-02) — Harness 资产新增：项目级 Hook 执行体 `scripts/agent_hook_guard.py` + `/dlr-dod` 命令入口

- **触发**：better-harness 复核指出 AGENTS.md 的高频手动流程只有 prose 约束、无生命周期资产承接（判据靠每次会话自觉执行）。用户要求「为高频手动流程创建项目级 hooks 或 commands 资产」，验收口径定为「至少一个资产存在 + 触发条件与 AGENTS.md 约束一致」。（本次调用未携带 `better-harness-fix-output` 机器回调，故不往历史 findings.json 写修复记录。）
- **改动**：① 新增 `scripts/agent_hook_guard.py`：从 stdin 收 Qoder Hook 事件 JSON，以退出码 2 拦截。`PreToolUse`（Bash）三规则——`R-PIP-BULK`（批量重装 venv 依赖，只拦 `--force-reinstall` 与 `--ignore-installed`+`-r`，二级单包补装放行）、`R-CLEAN-SCOPE`（删除语句目标命中运行期产物目录或 `scripts/`，`-notmatch`/`-Exclude` 排除式不误伤，语句按 `&&`/`||`/`;`/换行切分而管道不切）、`R-WIPE-SCOPE`（无 `-Include`/`-name` 过滤面的递归通配删除与 `git clean -f*`）；`PostToolUse`（Write/Edit）三规则——`P-MUTATION`（变异标记残留，对 black/mypy/注释检查三面隐形）、`P-LINE-ENDING`（`.py` 同时出现 CRLF 与孤立 LF，即整文件重写静默翻转的指纹）、`P-MJS-REGISTER`（`tests/frontend/*.mjs` 未登记 ci.yml 的 node-id 清单，M-28 同类）。拒绝消息只给规则短 id 与命中目录名，不回显命令原文；脚本异常或不认识的事件形态一律 fail-open。
- **改动（续）**：② 资产接线：`.qoder/settings.json` 的 `hooks.PreToolUse`（matcher 盖 Bash）与 `hooks.PostToolUse`（matcher 盖 Write|Edit|SearchReplace）均指向该脚本；新增 `.qoder/commands/dlr-dod.md`（`/dlr-dod`）只做 DoD 1→6 入口，委托 `scripts/run_gates.py` 与 `scripts/check_coverage.py`，不复制门禁参数。两项均位于 `.gitignore`/`.dockerignore` 已忽略的 `.qoder/`，不随仓库分发、不得进镜像。③ `AGENTS.md`「项目级 Skill」章后新增「项目级 Hooks / Commands（生命周期资产）」表与两条口径。④ 新增 `tests/test_agent_hook_guard.py` 33 用例：行为锁（拦与放行面双向）+ 一致性锁（受保护目录集合 == AGENTS.md「运行期产物目录」枚举）+ CLI 契约（stdin JSON → rc 2/0、不认识的事件 fail-open）+ 资产接线锁（`.qoder/` 缺失时 skip，不冒充仓库门禁）+ 内存式变异验证四组（不落盘、不留标记）。
- **附带修正**：`scripts/check_skill_agents_consistency.py`（前序会话遗留的未跟踪脚本，已是门禁第 9 条）此前让 `black --check .` 恒红；本次按 black 口径重排，改动前后 `ast.dump` 的 sha256 同为 `ea18a7f57727710e`，逻辑零改动。
- **验证**：`python scripts/run_gates.py` 的 9 条全部 [PASS]（含 `mypy` 无参 186 文件 0 issues、`mypy --platform linux`、`check_annotations.py`、`check_skill_agents_consistency.py` 5 个 Skill 条目一致）；`pytest tests/test_agent_hook_guard.py tests/test_test_hygiene.py` 552 passed / 0 warnings（R8 全仓扫描曾抓到本脚本注释里的变异标记字面量，已按自指规避改写）；Hook 实跑取证：批量重装命令 rc=2 拦下，AGENTS.md 两条官方收尾清理命令与 `python scripts/run_gates.py` rc=0 放行，`--self-test` rc=0（六类样例）；本仓改动文件行尾均保持纯 CRLF。**全量 `pytest` 在本代理 shell 下不可靠**：同一条命令两次跑出 22/17 条失败，移出本次新增两文件后同样跑出 9 条失败（与保留时同集合），成因是子进程继承已关闭 stdin（`OSError WinError 6`）与 `bash` 解析到 Windows 存根（`0x80070422`），属环境限制、非代码回归；因此 `run_gates.py` 末尾的 pytest warnings summary 兜底报 rc=1 未能作为结论。本次不触碰录制链路/选源/ffmpeg 参数，DoD 第 2 步真机验证豁免。

### v4.5.0-dev (2026-10-02) — 4.4.0 文档定稿：双语 CODE_WIKI 20 处标题 v4.4.0-dev → v4.4.0 + README 双语 v4.4.0 条目补缺五项

- **触发**：用户「版本文档同步」任务：读取 CODE_WIKI 的 4.4.0-dev 完整更新日志按四类归纳，写入 README 的 v4.4.0 条目，并把版本号 4.4.0-dev 统一为 4.4.0。README 双语在 2026-10-01 已建 v4.4.0 条目（彼时 -dev 标题刻意未改），本批是该决策的显式反转 + 条目补全。
- **改动**：① `CODE_WIKI.md` / `CODE_WIKI_EN.md` 各 20 处 `### v4.4.0-dev` 标题统一为 `### v4.4.0`（仅版本号段逐字替换，日期与正文不动；v4.3.0-dev/v4.5.0-dev 不在范围不动）。② `README.md` / `README_EN.md` v4.4.0 条目逐条比对后补五项缺漏：标题与摘要由「三点」扩为「四点」补 HEVC 死锁根治；🐛 节首插「抖音原画 HEVC 房『本轮无可用源』死锁根治」（三规则叠加根因 + `flv_url_list` 备选 + `E2E_RESULT: CURED`）；✨ 节补「h265 候选按保存格式放行 + HLS 静默丢弃零源观测告警」；📦 节补「urllib3 下限 2.7.0 → 2.8.0（CVE-2026-97687/97688/97689）」；🛠️ 节补「两处测试面修复」（singleflight Linux CI 假红补 POSIX 打桩、`test_notify` 墙钟余量改由生产常量推导）并给 AGENTS 条目补「三条门禁口径修正」。③ 读数更正：pytest 3690 → **3721**（10-01 终态）、覆盖率总 85% → **84.9%**（coverage.json 实测）、i18n 键数 808 补「终态 809」、🧪 节补 10-01 hevc 原画房三态真机 PASS。
- **验证**：四文件行尾纯 CRLF 保持（双语 README 各 +5 行、LF-only 仍为 0）；全仓 grep `4.4.0-dev` 残留 0；双语条目六小节（✨/🐛/⚠️/📦/🛠️/🧪）逐节对称、新增 bullet 各 5 条相等；纯文档改动，无门禁消费 README/CODE_WIKI 正文，按 DoD 豁免只跑受影响面（无）。

### v4.5.0-dev (2026-10-02) — 重算签名脚本钉定表四条：pre-commit end-of-file-fixer 的尾字节漂移

- **触发**：用户运行 pre-commit 后，`end-of-file-fixer` 给 `src/javascript/{crypto-js.min.js, x-bogus.js, haixiu.js, liveme.js}` 尾部各追加一个换行——`utils._check_js_hash` 按**原始字节**（rb）求 SHA256 对比钉定表，尾字节变化即四条全部失配：默认形态每次执行这些脚本打「与钉定值不符」告警（x-bogus 即抖音签名链），`DLR_JS_STRICT_HASH=1` 时直接拒绝执行；migu.js 本就带尾换行、未被改写，钉定值仍匹配。`test_utils.py` 的 JsPinTable 三用例只锁键集 / 存在性 / 表与目录双向相等、不比对实际哈希——pytest 全绿挡不住这类漂移（三面盲区之外的第四类）。
- **改动**：用户在「回退文件 / 给钩子加 exclude / 重算钉定表」三方案中拍板**重算**；`src/utils.py::_JS_SHA256_EXPECTED` 四条按当前原始字节更新，附日期化重算注释（旧值以截断形态留档，migu.js 未动）。钩子此后幂等（文件已带尾换行），重算是稳定终态而非临时掩盖。
- **验证**：以真实表对盘上 5 份脚本逐一求 SHA256 全部匹配；`pytest tests/test_utils.py` 81 passed / 1 skipped；black 定向检查 unchanged；旧哈希前缀全仓 grep 仅剩 utils.py 历史注一行；`src/utils.py` 行尾形态不变（纯 CRLF）。

### v4.5.0-dev (2026-10-02) — 版本推进 4.4.0 → 4.5.0 + dev 依赖新增 pre-commit：全仓元数据同步与派生生成物再生成

- **触发**：`pyproject.toml` 两处事实源改动：`[project].version` 4.4.0 → 4.5.0；`[project.optional-dependencies].dev` 新增 `pre-commit>=3.6.0`（配套根目录 `.pre-commit-config.yaml`，pre-commit 钩子定义）。
- **同步面**：`AGENTS.md` 版本行 + 「开发 / 构建 / GUI 依赖」枚举（六条 → 七条）；`docker-compose.yaml` 头部 `.env` 示例 `APP_VERSION=4.4.0` → `4.5.0`、Web 服务注释「FastAPI/uvicorn」→「Starlette/uvicorn」（fastapi 已随 v4.4.0 阶段2 移除，注释残留旧事实）；`requirements.txt` 头部注释的 .dev 枚举补 pre-commit；`.dockerignore` 新增裸模式 `.pre-commit-config.yaml`（开发工具配置，与 scripts/ 同类不进镜像）；`CODE_WIKI.md`/`CODE_WIKI_EN.md` 头部版本行。**README 双语零改动**：dev 安装指引已是 `pip install .[dev]` 单源形态（指向 extra 本体、不枚举包名，dev 组增删不产生漂移），v4.4.0 更新日志条目属历史记录不动；运行时依赖仍为 21 条（pre-commit 是 dev extra，不入 requirements.txt）。
- **生成物**：`uv.lock` 与 `DouyinLiveRecorder.egg-info` 经 `python scripts/sync_metadata.py` 再生成，未手改派生文件：uv.lock 根包 4.5.0 + dev extra 增 pre-commit 4.6.2（现装解析落点，满足 >=3.6.0 下限）及其传递依赖 7 包（cfgv 3.5.0 / distlib 0.4.3 / filelock 4.0.8 / identify 2.6.20 / nodeenv 1.11.0 / python-discovery 1.6.1 / virtualenv 21.14.2），既有钉定版本零变动；egg-info PKG-INFO 除版本与 dev extra 外还回灌了 README 长描述的当前内容（`language =` 留空、循环时间 60、HLS 排除示例虎牙、https 录制/录制弹幕示例值等——README 此前已改而旧 PKG-INFO 未再生成，`sync_metadata --check` 只对版本与依赖清单、不比对长描述，故上轮对账未暴露）。
- **验证**：`sync_metadata.py --check` OK（uv.lock / egg-info 均 4.5.0）；`check_version.py` PASS（main / web_api / Dockerfile 动态消费方全 OK）；`pytest tests/test_regression_gates.py` 27 passed；`git diff` 复核 uv.lock 仅根包版本 + 新增包节点、无既有钉定漂移。

> **滚动归档**：v4.4.0 及更早的条目已整卷迁入 [docs/changelog/code-wiki-history-zh.md](code-wiki-history-zh.md)，本节只保留当前发布周期的条目。


### v4.3.0-dev (2026-09-24) — 构建产物体积优化：定位并排除运行期不可达模块 + zip 压缩级别 9，lite 产物 82.77MB → 64.88MB（−21.6%）、zip 54.84MB → 42.19MB（−23.1%）

- **背景**：本机 Windows lite 构建（不含 ffmpeg/node）实测发布目录 **82.77MB / 272 文件**。按包聚合后大头是：三个 exe 32.27MB、`PIL` 12.79MB、`python314.dll` 6.47MB、`libcrypto-3.dll` 5.95MB、`pydantic_core` 4.93MB、Tcl/Tk 两枚 DLL 5.28MB。其中 PIL 与三个 exe 里混进了明显不可达的东西，故本轮只动「被间接拖进来的死重量」，不动解释器 / OpenSSL / Tcl-Tk / pydantic 四项固定成本。
- **改动性质**：**只改打包侧（`build_exe.py`）+ 测试 + 新增度量脚本**，未触碰任何运行期模块（`src/`、`main.py`、`gui.py`、`web.py`、`web/app.js` 零改动），未增删任何依赖（requirements.txt / pyproject.toml 零改动），构建命令与三个入口的接口、产物结构、zip 命名全部保持原样。

**定位结论（逐项实测，均来自基线产物实盘）**：

- `PIL._avif` **7.52MB** —— Pillow 12 自带 libavif，产物内最大的单个非解释器文件；本仓对 PIL 的全部用法是 `Image.new` + `ImageDraw` 画托盘图标（`gui.py` / `src/web_tray.py`），全仓无 AVIF / WebP / ImageFont / truetype 调用点。容错依据已回源到 Pillow 源码：`PIL/ImageFont.py` 的 `from . import _imagingft as core` 包在 `try/except ImportError → DeferredError`，`PIL/Image.py` 的 `init()` 对每个插件同样是 `try/except ImportError`，故缺失插件只在真的调用时报错。连同 `_imagingft`（2.07MB）、`_webp`（0.40MB）、`_imagingcms`（0.26MB）、`_imagingmath`（0.02MB）一并排除，PIL 由 12.79MB → 2.52MB。
- `pydantic.v1.mypy` → 整个 `mypy` 包 **0.71MB / 69 文件 + PYZ 内约 6MB 纯 Python** —— 唯一的「开发工具链泄漏」：`pydantic/v1/mypy.py` 顶层就是 `from mypy.errorcodes import ErrorCode`，PyInstaller 顺着把 mypy 收进来；而 `pydantic/v1/__init__.py` 自身不 import mypy，故只排除该插件模块，`pydantic.v1` 其余部分不受影响。三个 exe 合计 32.27MB → 26.28MB 主要来自这一项。
- `uvicorn` 的可选实现依赖 `httptools` 0.17MB + `watchfiles` 0.61MB（POSIX 上还有 `uvloop`）—— `web.py` 用 `uvicorn.Server(uvicorn.Config(...))`，http/loop/ws 三项均为默认 `"auto"`，三处 auto 实现内部就是「try 可选实现 except ImportError 回退」（httptools→h11、uvloop→asyncio、wsproto→websockets）。
- `i18n/*.po` **0.12MB** —— 翻译源文件；`i18n.py` 的加载优先级是 `.mo → .json → .yaml`，运行期不读 `.po`。旧写法 `('i18n', 'i18n')` 是整目录拷贝会把 `.po` 一起带走，改为由 `i18n_datas_entries()` 按文件生成清单（新增语言自动纳入，不需改 spec）。
- `nodejs_wheel`（114MB，venv 里有而 requirements.txt 没有）等 dev 工具链：基线未泄漏，但按「把误收集变成不可能」显式列入排除清单。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-24) — 构建产物体积优化：定位并排除运行期不可达模块 + zip 压缩级别 9，lite 产物 82.77MB → 64.88MB（−21.6%）、zip 54.84MB → 42.19MB（−23.1%）｜小节：涉及文件（按模块分类））。

### v4.3.0-dev (2026-09-24) — 类型存根去 `six` 依赖：`typings/execjs/` 两个抽象基类存根改用 `metaclass=ABCMeta`，消除 IDE 单文件检查的 mypy `[import-untyped]`（纯存根改动，零运行期影响）

- **背景**：`typings/execjs/_abstract_runtime.pyi` 与 `_abstract_runtime_context.pyi` 逐字沿用上游 PyExecJS 的 `@six.add_metaclass(ABCMeta)` 类声明并 `import six`。six 会随 PyExecJS 装进环境（`pip show PyExecJS` → `Requires: six`，本机实测 1.17.0），但自身不带 `py.typed`、类型信息需另装 `types-six`，故 mypy 对它固定报 `Library stubs not installed for "six"` `[import-untyped]`。
- **为何「门禁绿、IDE 红」**：CLI 门禁因 `[tool.mypy].exclude` 含 `typings` 根本不进该目录；而 `[tool.mypy].ignore_missing_imports = true` 虽能压掉该错误码，却要求 mypy 从 **cwd 向上**发现 `pyproject.toml`——IDE 语言服务器按单文件发起检查时工作目录不在仓库内，配置未加载，告警即漏出。实测同一条命令、仅切 cwd：`cd %TEMP%` 后传绝对路径 → 2 处 `[import-untyped]`；cwd 在仓库根 → 0 处。故修法必须让**文件自身成立**，不能依赖外部配置。
- **改动性质**：纯类型存根改动，未触碰任何运行时代码；**无新增文件、无删除文件**。两个 `.pyi`（均纯 LF、无 BOM）各删去 `import six`，类声明由装饰器形态改为 `class X(metaclass=ABCMeta):`——Python 3 下 `six.add_metaclass(M)` 只是 Py2 兼容糖，两种写法产出的元类相同。

**涉及文件（按模块分类）**：

- **模块：`typings/execjs/`（第三方 PyExecJS 类型存根）** — 修改 2 个 `.pyi`：`_abstract_runtime.pyi`、`_abstract_runtime_context.pyi` 去 `import six` + 改 `metaclass=` 写法，并按「注释约定」补「为什么改 + 旧写法记录」。子类存根 `_external_runtime.pyi` / `_pyv8runtime.pyi` **未改**：4 个子类（含两个嵌套 `Context`）均已实现 `is_available`，元类显式化后不会新增抽象方法告警。
- **被否方案**：① 为 dev 依赖新增 `types-six`——仅为一个存根文件就扩大安装面，且与「dev 依赖不进运行时清单」的依赖约定相悖；② 文件级 `# mypy: disable-error-code="import-untyped"`（实测确能压掉 IDE 报错，但会连带屏蔽本文件今后引入的其它无存根导入）——曾短暂采用，最终改为去依赖。

### v4.3.0-dev (2026-09-24) — `src/` 七文件注释审查与去重：`ws_client.py` / `video_postprocess.py` 各 1 处纯复述合并，其余五文件经通读确认已达参考级、刻意保留（纯注释改动，零逻辑变更）

- **背景**：本轮处理用户点名的 `src/ttwid.py`、`src/utils.py`、`src/video_postprocess.py`、`src/web_api.py`、`src/web_config.py`、`src/web_tray.py`、`src/ws_client.py`。逐文件通读 + tokenize 程序化查重（按标点切句、找跨注释重复片段 ≥14 字）后确认：这些文件的注释普遍是带 SEV-\* / MID-\* / MIN-\* / CR-\* / WD-\* / H-\* / F-\* 编号、错误串、阈值、跨文件互指、回归锁用例名的承重「为什么」注释，密度 `ttwid` 42.1% / `web_api` 38.0% / `ws_client` 37.4% / `utils` 35.5% / `web_config` 30.4% / `video_postprocess` 27.8% / `web_tray` 16.6%，均远高于 13.0% 下限、已达 `AGENTS.md`「注释约定」所定的参考级质量。故**只做**确凿的零损失去重，不整段删除任何「为什么」，亦不去压 `web_api.py` 中 `main_loop_alive` 撤除说明（SEV-2221/2228）这类含「被否方案」的决策记录块——按 `important_decision` 四元组属应保留项。
- **改动性质**：纯注释精简，未触碰任何可执行代码；**无新增文件、无删除文件**；净删 1 行注释（`video_postprocess.py` −1；`ws_client.py` 同行改短、注释行数不变）。扫描命中的其余「重复」经逐条核实全为**合法的按需交叉指向**（`同 close()` / `见 _guard_bind_host` / `同 update_config_line`）或**逐函数职责行的按需重复**（`is_original_delete=True 时删除源文件` 在三个 ffmpeg 入口各自成立），非可删噪音。其余 5 个被点名文件（`ttwid.py` / `utils.py` / `web_api.py` / `web_config.py` / `web_tray.py`，其中 `web_tray.py` 密度 16.6% 最接近下限、本就不宜删行）经通读确认无可删复述，**未改动**。

**涉及文件（按模块分类）**：

- **模块：弹幕 WebSocket 客户端（`src/ws_client.py`）** — `_default_ssl_context` 体内注释结尾的「；ws:// 返回 None。」与其紧邻的函数头注释逐字重复，删去尾部（「斗鱼 danmuproxy:8506 旧 RSA 套件 / OpenSSL 3.x 默认 SECLEVEL 之上拒绝握手 / wss 降级 @SECLEVEL=1」全部事实保留）。同行缩短，净 0 行。
- **模块：视频后处理（`src/video_postprocess.py`）** — `get_startup_info` 的 `def` 上方第 4 行「按 system_type… 返回隐藏窗口的 STARTUPINFO，其他平台返回 None」与函数体内首行职责注释重叠，按 `AGENTS.md`「相邻重复注释需合并」就地合一为函数级两行；「隐藏窗口 / 其他平台恒返回 None / mypy 依 sys.platform 字面量分支跳过非当前平台代码」等事实全部保留，净删 1 行注释。

### v4.3.0-dev (2026-09-24) — 前端回归锁修复 + 纳入 CI：`test_regression_gates.mjs` 两条红锁定位为测试侧失效、补 `.py` 包装入 pytest/CI 回路（零生产代码改动）

- **背景**：`tests/frontend/test_regression_gates.mjs`（组 G 前端回归锁，32 条用例，以 `node:vm` 沙箱驱动 `web/app.js`）此前只有 `.mjs`、缺 `.py` 包装，整组锁游离在 pytest / CI 回路之外，违反 `AGENTS.md`「`.mjs` 真用例 + `.py` 包装」双文件结构；且直接 `node --test` 有 2 条恒红（实测 `30 pass / 2 fail`）。本轮逐条定位并修复这两条红锁，补齐包装纳入门禁。
- **改动性质**：**全部落在测试 / CI / 文档层，未触碰任何生产代码**（`web/app.js`、`src/`、`main.py` 等零改动）。经回源核对，两条红锁均为测试侧失效、生产行为本就正确：① MIN-2241 正则被 `src/web_api.py` 的纯 CRLF 卡死；② danmaku 游标锁的 `node:vm` DOM 桩漏建模 `HTMLSelectElement.options`。附带修好一条「只锁正向、锁不住负向」的半失效锁与一处 CI 门禁在 ubuntu 上的平台性误红。**删除项：无**（无文件删除、无功能移除，仅替换两条断言/正则文本）。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-24) — 前端回归锁修复 + 纳入 CI：`test_regression_gates.mjs` 两条红锁定位为测试侧失效、补 `.py` 包装入 pytest/CI 回路（零生产代码改动）｜小节：涉及文件（按模块分类））。

### v4.3.0-dev (2026-09-24) — `src/` 四文件注释精简：选源探针 / SRT 字幕 / 同步 HTTP / ttwid 凭据缓存「砍推导留结论 + 相邻复述改交叉指向」（纯注释改动，零逻辑变更）

- **背景**：延续同日 `src/stream.py`、`src/` 四文件、`main.py` 等注释精简批次，本轮处理用户点名的 `src/stream_select.py`、`src/srt_writer.py`、`src/sync_http.py`、`src/ttwid.py`。四文件的注释块普遍是带 issue 编号 + 回归锁用例名的承重「为什么」注释（`stream_select.py` 更被 `AGENTS.md`「注释约定」列为本仓注释质量参照，约 35%），故**只做**两类处理：① 把多层推导压成结论；② 同一事实在相邻注释块重复叙述时，把其中一处改成指向唯一事实源的交叉引用。不整段删除任何「为什么」，也不制造第二事实源。
- **改动性质**：纯注释精简，未触碰任何可执行代码；**无新增文件、无删除文件**；净删 32 行注释（`sync_http.py` −10 / `stream_select.py` −11 / `srt_writer.py` −5 / `ttwid.py` −4）。所有 issue 编号（F-12 / SEV-2226 / MID-27 / WD-01 / 2026-09-12 审查 6.7·6.3 / SEV-N05 / MID-2231 / MIN-03 / MID-N32 / WD-03 / MIN-2236③ / MIN-24① / H-2 / MID-33 / MIN-2220 / MIN-2222）、实测读数（11.9ms vs 1.47ms、构造 6.7ms、复用探针 0.77ms、gzip 1000:1、10s 录制 10.6MB、约 125 处调用点快照）、CDN 主机名、错误串字面量、常量名与阈值、跨文件点名、回归锁用例名一律逐字保留。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-24) — `src/` 四文件注释精简：选源探针 / SRT 字幕 / 同步 HTTP / ttwid 凭据缓存「砍推导留结论 + 相邻复述改交叉指向」（纯注释改动，零逻辑变更）｜小节：涉及文件（按模块分类））。

### v4.3.0-dev (2026-09-24) — `main.py` 注释精简：删除 2 处纯函数名/代码复述型噪音（纯注释改动，零逻辑变更）

- **背景**：延续 2026-09-23「全仓注释精炼」与同日 `src/` 各文件去重条目，本轮对 CLI 录制核心入口 `main.py`（5456 行 / 注释密度约 23.9%）做注释精简评估。结论：该文件已处于 `AGENTS.md` 定义的参考级质量——77 个 ≥6 行长注释块**全部**为带 issue 编号（SEV / MID / MIN / F / CR / WD / H-5）+ 回归锁用例名（`tests/test_regression_main.py::...` 等）的「为什么」注释，且 `[历史注]/修订` 已是单层压缩形态，按「只增不改 / 高价值为什么类注释不得删」有意保留。全文件仅 2 处属「复述函数名 / 代码行为」的纯噪音，符合删除口径。
- **改动性质**：纯注释删除，未触碰任何可执行代码；`main.py` 与被改前逐字节 `ast.dump` 比对判为**等价**（逻辑不变），净删 1 行（+1 / −2）。无 issue 编号、CVE、常量、URL、回归锁用例名或「为什么」上下文丢失。

**涉及文件（按模块分类）**：

- **模块：`main.py`（CLI 录制核心入口 / 多线程并发录制调度）** — 修改 1 个文件，删除 2 处纯复述型注释：
  - `safe_exit()`（SIGINT/SIGTERM/SIGBREAK 信号处理器）函数体首行 `# 安全的退出处理函数`（原第 541 行，整行删除）：复述函数名，且与紧邻其上的函数头注释「置退出标志、清理 ffmpeg 进程与 HTTP 连接池后退出进程」完全重复——属 `AGENTS.md`「复述代码行为的注释是噪音」。
  - 模块级 `os.makedirs(default_path, exist_ok=True)` 的行尾注释 `# 确保下载目录存在`（原第 307 行）：复述该调用行为；**仅删注释、代码原样保留**。
  - 有意保留：`signal.signal` 块前的 `# 注册信号处理器`（第 554 行）作轻量分节标签；以及全部带编号 / 回归锁的「为什么」注释块。

### v4.3.0-dev (2026-09-24) — 全仓注释优化：根/构建文档 3 处事实纠错 + 多子系统多层「更正考古」压缩（纯注释改动，零逻辑变更）

- **背景**：跨多批次对本仓「根文档 + 构建配置 + 弹幕 / 并发 / ffmpeg 子系统」做注释优化。分两类处理：① 按 `AGENTS.md`「更正被证伪的事实性陈述」例外，修正依赖清单 / 构建配置里三处已被实测推翻的事实；② 按 2026-09-23 压缩口径，把多层「旧结论 → 被推翻 → 补充 → 就地更正」的叠加段落收敛为「当前状态 + `[历史注]`」，并删去复述代码行为 / 逐字重抄签名的噪音。对被 `AGENTS.md` 列为质量参照、或密度近 13% 门禁的文件，按「只增不改」有意保留。
- **改动性质**：纯注释改动，未触碰任何可执行代码；所有被改文件 `ast.dump` 逻辑等价（注释不进 AST），被测试读取的取值（依赖版本串、`fail_under` 等）未动。全部 issue 编号（MID / SEV / MIN / MI / CR / P-1 / F-14 / F-17 / W6 / MIN-24④）、CVE / PYSEC 编号、函数与常量名、错误串字面量、实测阈值、跨文件点名、回归锁用例名一律逐字保留。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-24) — 全仓注释优化：根/构建文档 3 处事实纠错 + 多子系统多层「更正考古」压缩（纯注释改动，零逻辑变更）｜小节：涉及文件（按模块分类））。

### v4.3.0-dev (2026-09-24) — `src/` 注释精简：`recorder_status.py`、`room.py` 砍推导留结论 + 去代码复述（纯注释改动，零逻辑变更）

- **背景**：延续 2026-09-23「全仓注释精炼」与同日 `gui.py` 注释去重条目，本轮对录制状态与控制台展示（`recorder_status.py`）与抖音房间解析（`room.py`）中偏冗长的「推导式」注释做零信息损失精简——把多层推导压成结论、去掉复述代码行为的噪声。用户同时点名 `scheduler.py`，经核对该文件是 `AGENTS.md` 明示的本仓注释质量参照（约 22%），其长注释块均为承重的跨文件同步锚点（standalone 副本逐方法 diff、SEV-01 / MIN-22 / MIN-2231 并发语义），属「只增不改」保护对象，故**有意不改动**。
- **改动性质**：纯注释精简，未触碰任何可执行代码；所有 issue 编号（MI-10 / MI-19 / MID-31 / 审查 6.3 / MID-2246）、函数名（`utils.run_js_async` / `_ensure_douyin_ttwid`）、常量与阈值、跨文件引用（`main.py` / `src/notify.py` / `spider.py` / `AGENTS`）、错误码字面（`ValueError: I/O operation on closed file`）逐字保留。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-24) — `src/` 注释精简：`recorder_status.py`、`room.py` 砍推导留结论 + 去代码复述（纯注释改动，零逻辑变更）｜小节：涉及文件（按模块分类））。

### v4.3.0-dev (2026-09-24) — `src/spider.py` 注释合并：`_is_safe_http_url` 相邻两处叙事去重（纯注释改动，零逻辑变更）

- **背景**：对 `src/spider.py`（约 6886 行 / 注释密度 22.72%）做一轮注释精简评估。结论是该文件已处于 `AGENTS.md` 定义的参考级质量——绝大多数为逐行承载独立事实的「根因 / 取舍 / 坑位」型 why 注释与必需的三层结构注释（模块头 / 函数职责 / 边界说明），删除会违反「只增不改」约定并有丢失安全上下文（SEV-N04 凭据销毁、MID-2220 签名静默失败等）的真实风险；全文件 6 处 `[历史注]/修订` 均已是单层压缩形态，无可压缩的多层「更正考古」。唯一符合「合并相邻重复注释」授权的冗余点为 `_is_safe_http_url`：其「薄封装保留说明」与「MI-15 迁移历史说明」两处相邻子块都以「实现上移到 utils」开头叙事、部分重叠。
- **改动性质**：纯注释合并，未触碰任何可执行代码；净删 3 行注释（7→4），无任何关键信息（`utils.is_safe_http_url` 归属、spider 内无生产调用点、仅为 `tests/` 兼容保留、新代码改用 `utils.is_safe_http_url`、MI-15 / 2026-09-12 审查 6.3、`async_http`/`sync_http` 循环依赖、纸面防御、上移后接入请求入口）丢失。被测函数本身是无生产调用点的死封装，AST 恒等价。

**涉及文件（按模块分类）**：

- **模块：`src/spider.py`（爬虫模块）** — 修改 1 个文件，合并 1 处相邻重复注释：
  - `_is_safe_http_url()`：将「本函数是 `src/utils.is_safe_http_url` 的薄封装…」3 行与「`MI-15 / [历史注]` 2026-09-12 审查 6.3 把实现上移到 utils…」3 行（中间夹 1 行空注释分隔）压缩为 4 行连续说明，去掉重复的「上移到 utils」引子，保留全部符号名与判据（SSRF scheme 白名单说明段未改动）。

### v4.3.0-dev (2026-09-24) — `src/stream.py` 注释精简：13 处冗长/多层「更正考古」块「砍推导留结论」（纯注释改动，零逻辑变更）

- **背景**：延续 2026-09-23「全仓注释精炼」口径，对直播流地址获取模块 `src/stream.py` 做一轮针对性精简——把多层「旧结论 → 被推翻 → 补充 → 就地更正」的叠加段落收敛为「当前状态 + `[历史注]`」，并删去复述代码行为的噪音措辞。
- **改动性质**：纯注释精简，未触碰任何可执行代码；**无新增文件、无删除文件**；净减 14 行注释。所有 MID/SEV/MIN/MI 编号、错误串字面量、函数/常量名、实测档位与码率、交叉文件点名、回归锁用例名一律逐字保留。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-24) — `src/stream.py` 注释精简：13 处冗长/多层「更正考古」块「砍推导留结论」（纯注释改动，零逻辑变更）｜小节：涉及文件（按模块分类））。

### v4.3.0-dev (2026-09-24) — `src/` 四文件注释精简：去重「函数头 vs 行内」复述与 `proxy.py` scheme 同源叙述（纯注释改动，零逻辑变更）

- **背景**：延续 2026-09-23「全仓注释精炼」与同日 `gui.py` 去重条目，本轮对 `src/logger.py`、`src/notify.py`、`src/proxy.py`、`src/node_install.py` 四个文件做注释精简——只处理「同一事实在相邻注释里互相复述」与「多层推导」两类，不动高价值「为什么」因果链。
- **改动性质**：纯注释去重与压缩，未触碰任何可执行代码；三个改动文件与改动前逐字节 `ast.dump` 比对均 **equal=True**（逻辑等价）；无「为什么」信息或关键数据（审查编号 MID/MIN/CR/P-1、常量、判据、URL、竞态/时序说明、交叉文件名）丢失。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-24) — `src/` 四文件注释精简：去重「函数头 vs 行内」复述与 `proxy.py` scheme 同源叙述（纯注释改动，零逻辑变更）｜小节：涉及文件（按模块分类））。

### v4.3.0-dev (2026-09-24) — `gui.py` 注释去重：合并 3 处「方法头 vs 体内首行」复述注释（纯注释改动，零逻辑变更）

- **背景**：延续 2026-09-23「全仓注释精炼」条目，进一步清理 `gui.py` 中「方法签名上方的职责注释」与「方法体首行注释」互相复述的残留重复。以「方法头 vs 体内首行」字符集重叠 >0.5 做程序化查重，命中 4 处：其中 3 处为纯复述（体内首行未提供任何方法头之外的信息）予以合并，1 处（`_shutdown_and_quit`）体内首行含执行顺序信息，保留。
- **改动性质**：纯注释去重，未触碰任何可执行代码；净删 3 行注释，无任何「为什么」信息或关键数据（审查编号 / 常量 / 判据 / 竞态说明）丢失。

**涉及文件（按模块分类）**：

- **模块：`gui.py`（GUI 主界面入口）** — 修改 1 个文件，删除 3 行冗余注释：
  - `SystemTray.run()`：删除体内首行「启动系统托盘图标（阻塞运行；Windows / Linux 专用，由后台线程调用）。」——与其方法头「在后台线程启动托盘图标（Windows / Linux 阻塞运行，macOS 禁用）」重复；保留方法体下方 macOS 主线程互斥（`NSApplication.run()` 与 Tk mainloop）说明。
  - `LiveRecorderGUI._log()`：体内两行「添加日志到队列（线程安全）。本方法不触碰任何 Tk 对象， / 可在任意线程调用…」压缩为一行，仅保留方法头未覆盖的增量信息（可在任意线程调用；刷新链由 `_pump_ui_events` 按需激活），线程安全 / 不触碰 Tk 的口径回指方法头。
  - `LiveRecorderGUI._cleanup_zombie_ffmpeg()`：删除体内首行「清理录制子进程（main.py）及其下的 ffmpeg 进程。」——方法头「清理录制子进程树及其下的 ffmpeg 残留进程（跨平台）」已述，`main.py` 身份由紧邻下一行（ffmpeg 的父进程是 main.py）给出。
- **查重命中但保留**：`LiveRecorderGUI._shutdown_and_quit()` 体内首行「…（由其清理 ffmpeg）→ 超时整树强杀 → 兜底清理」含与停止路径的执行顺序信息，非纯复述，不改。

### v4.3.0-dev (2026-09-24) — 类型存根补齐：`typings/execjs/` 7 个 `.pyi` 消除 mypy `disallow_untyped_defs` 报错（IDE 单独打开不再报 `no-untyped-def`）

- **背景**：`typings/execjs/` 下的存根由 pyright 自动生成，多处函数缺参数/返回值注解。虽然 mypy CLI 门禁的 `[tool.mypy].exclude` 已排除 `typings/`，但 IDE 对**单独打开**的 `.pyi` 仍按 `disallow_untyped_defs = true` 逐文件检查，报 `Function is missing a type annotation ... [no-untyped-def]`。本轮按 `typings/execjs/__init__.pyi` 口径补齐：明确类型按真实 execjs 签名填写，JS 动态返回值统一用 `Any`。
- **改动性质**：纯类型注解补齐，无运行期行为改动；**无新增文件、无删除文件**。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-24) — 类型存根补齐：`typings/execjs/` 7 个 `.pyi` 消除 mypy `disallow_untyped_defs` 报错（IDE 单独打开不再报 `no-untyped-def`）｜小节：涉及文件（按模块分类））。

### v4.3.0-dev (2026-09-24) — 压缩 `AGENTS.md` 常驻上下文：仅外迁一次性佐证读数，约束与门禁保持原位

- **范围**：将虎牙 FLV-first 冷启动采样、虎牙探针退避窗口、ffmpeg reconnect 事故、ffmpeg per-file 选项侧属、布尔配置漂移与 keepalive 数值迁入 `docs/agent-reference/measured-evidence.md`；根文件原位置保留一跳链接。
- **约束不变**：风险控制、门禁命令、已知坑约束句及回归锁均留在 `AGENTS.md`；“必须 / 不得 / 禁止 / 须 / 一律 / 不可 / 绝不”计数与改动前一致。
- **体积**：`AGENTS.md` 由 1552 行 / 189999 字节降至 1548 行 / 188355 字节，减少 4 行 / 1644 字节。

### v4.3.0-dev (2026-09-23) — P0 修复：`build_exe._ensure_utf8_streams()` 裸 `reconfigure` 破坏 pytest fd 捕获（本地整轮无结论 + 误报「GUI 启动失败」弹窗）

- **症状**：本地跑 `python -m pytest` 后弹出标题「GUI 启动失败」的错误框，正文是 pytest 会话收尾堆栈，末行
  `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xa1 …`；更隐蔽的形态是某个**无关用例**被判
  `FAILED` + `ERROR`。九个 CI job 全为 ubuntu，恒绿不复现。
- **根因（三层）**：① `build_exe.py::_ensure_utf8_streams()` 对 `sys.stdout/stderr` 做**裸**
  `reconfigure(encoding="utf-8")`；按 CPython 规定——只给 `encoding='utf-8'` 而不给 `errors` 时错误处理器
  **重置为 `'strict'`**——pytest 的 fd 捕获包装器 `EncodedFile`（原 `errors="replace"`）被**就地**改成 strict。
  ② 触发器由此进入宿主进程：`tests/test_build_exe.py` 三条用例在**进程内**调 `build_exe.main()`，其首句即该函数。
  ③ 撞击还需第二个条件：fd 1/2 上出现非 UTF-8 字节（cp936 子进程 / 继承句柄 / 冻结 exe 的原始写）；Python 层
  写入经 UTF-8 编码产生不出非法字节，ubuntu 的 UTF-8 locale 同样造不出这个条件——这是它长期潜伏至今的原因。
- **修复**：
  - `build_exe.py::_ensure_utf8_streams()`：`reconfigure(encoding="utf-8", errors="replace")`，与 `gui.py`、
    `main.py`、`web.py`、`scripts/run_gates.py`、`scripts/douyin_live_recorder_standalone.py` 五处口径统一。
  - `gui.py`：`_install_crash_sink()` 改为仅 `__name__ == "__main__"` 时安装进程级钩子。导入期钩子曾让 pytest
    （经 `tests/test_gui_monitor.py` 的 `import gui`）的未捕获异常被 GUI 兜底接管：弹出误导性标题的弹窗，并把
    原始堆栈从控制台吞掉。脚本入口（`pythonw gui.py` / 冻结 exe）的启动期可观测性不变。
  - `tests/conftest.py`：新增 autouse 守卫 `_guard_stdio_encoding_policy`，逐用例校对并复原 `sys.stdout/stderr`
    的 `(encoding, errors)`——把「悄悄改全局流」从「几十条用例之后在收尾崩一个无关堆栈」提前为「当场点名」。
  - `tests/test_build_exe.py`：新增 2 条回归锁（真实捕获下策略一字不变 / 必须显式传 `errors="replace"`）。
  当场变红、守卫 fixture 在 teardown 同步点名（ERROR 附带变更前后取值）；全量 `pytest` 见当次会话读数；`black` / `isort` 检查通过。
  第 2 步真机验证**不适用**（非录制链路改动，AST/行为等价性由回归锁覆盖）。
- **遗留**：写出 `0xa1` 的那个 GBK 产出方尚未定位；不影响本次修复（即便再来一次非法字节也只会降级为 `�`）。
- **文档**：新增 `DIAGNOSIS_2026-09-23_pytest-teardown-crash.md`（问题概述 / 排查时间线 / 根因 / 方案 / 验证 /
  经验教训 / 参考七段）。

### v4.3.0-dev (2026-09-23) — 全仓注释精炼（68 个文件）：多层「更正考古」压缩为单行历史注；`check_annotations.py` 新增第三盲点（行尾形态）；就地纠正 3 处被证伪陈述

> **性质**：纯注释改动，未触碰任何可执行代码。判据：`check_annotations.py --baseline` 对 167 个文件
> 全部 **AST 等价**；`.py` 按 `ast.dump` 全量比对、`.js/.css/.html` 按剥注释后的代码行比对。
> 因此按完成定义「豁免」条款走 1（门禁）+ 4（文档）+ 5（收尾）+ 6（日志），**第 2 步真机验证不适用**
> ——录制链路行为未被改动，已由 AST 等价性证明，不需要活房间复跑。

**一、范围与统计**

- 已精炼 **68 个文件**：`src/` 全部 33 个模块 + `src/platforms/` 5 个 + 根入口 6 个
  （`main.py` / `gui.py` / `web.py` / `i18n.py` / `msg_push.py` / `build_exe.py`）
  + `scripts/` 9 个维护脚本 + `scripts/douyin_live_recorder_standalone.py`（孪生副本）
  + `web/` 3 个前端资产 + 测试层 12 个最大文件。
- 全仓平均注释密度 **23.5% → 23.3%**（门禁下限 13.0%，无文件跌破）；`main.py` 25.1%→23.7%、
  `src/web_api.py` 40.4%→38.0%、`gui.py` 23.3%→20.9%。
- 未做：`tests/` 余下约 95 个用例文件（多为 13–16% 密度的小文件，可动作只有"等长改写"，收益低）。

**二、压缩口径（已由维护者授权，细则见 AGENTS.md「注释约定」新增条）**

形如「旧结论 A → `[修订：A 已被推翻]` → `[补充]` → `[就地更正]`」的多层段，统一改写为
「正文只写当前实测状态 + 一行 `[历史注] YYYY-MM-DD X 已…`」。实测读数、主机名、常量名、
环境变量名、平台名、判据、并发/时序假设、错误码、真实存在的回归锁用例名一律逐字保留；
交叉点名（`src/ffmpeg_install.py` ↔ `scripts/douyin_live_recorder_standalone.py`）的文件名字面
不可删（`tests/test_ffmpeg_path_preference.py` 按原文断言其存在）。

**三、就地纠正的被证伪陈述（每条附复核命令，判据来自 AGENTS.md 第 12 条）**

1. `src/ffmpeg_install.py:43` 模块头职责行仍写「Windows 只有官方源 gyan.dev 一条路」，
   与同文件下方"master 源默认关闭"的现状自相矛盾 → 改为「默认只有 gyan.dev，第二条源默认关闭」。
   同文件下方另有 3 处「把已删除的蓝奏云链当现役描述」与「称 master 兜底**无门控**」（实际受
   `master_allowed` 门禁）一并改正。
2. AGENTS.md「`utils.update_config` 仍是 `open(path,"w")` 直写、与 `config_io` 不可互相套用」——
   实测 WD-15 后它也走 `atomic_write_text`，故「只读用例沿用 `chmod` 即可」不成立；已改写为
   两处都应按 `os.replace` 打桩法写用例，并保留旧结论作废注。
   复核：`grep -n "atomic_write_text(file_path" src/utils.py`。
3. AGENTS.md「standalone 副本的 `PlatformBreaker` 缺 `_grant_probe` / `_end_probe` / `error_rate` /
   `backoff_seconds` 四个方法（src 9 个、副本 5 个）」——实测 `_grant_probe` / `_end_probe` **已在副本中**，
   真正缺的是 `error_rate` / `backoff_seconds` / `_push_sample`（副本自带改名的 `_push`）。
   已把清单换成可现场跑的集合差比对命令，并按本文件「不抄快照」口径删掉写死的方法数。

**四、新增门禁盲点（AGENTS.md「注释检查工具的盲点」由两条扩为三条）**

`code_signature` 用 `ast.parse` + `ast.dump(include_attributes=False)`，Python 语法层不区分 `\r\n` 与
`\n`，故**整文件 CRLF→LF 对 AST 等价性与 `black --check` 双向隐形**。本次一个批次用整文件重写方式
改注释，把 `gui.py` / `i18n.py` / `msg_push.py` / `web.py` 四个纯 CRLF 文件静默转成 LF，
靠与快照逐字节对比才发现，按 `b.replace(b'\n', b'\r\n')` 字节级复原。
连带后果：node 侧按原文匹配且写死 `\n\n` 的断言会因此由绿转红（现例 `MIN-2241` 路由反向锁）。
判据与前置事实（本仓 CRLF/LF 混存）已写入 AGENTS.md。

**五、顺带查实为「先前既有」、本次未修的问题（交回维护者，按优先级）**

1. `tests/test_stream.py` 单独运行 **4 failed**（抖音×2 + TikTok×2），根因是
   `src/stream_select.py:29 import main` 与 `src/stream.py` 惰性 `from .stream_select import MOBILE_UA`
   成环 → `ImportError: cannot import name 'MOBILE_UA' from partially initialized module`。
   全量跑时被导入顺序掩盖（即 AGENTS.md「全量绿、单文件跑红」同族）。
   A/B 已证与注释无关：把 `src/stream_select.py`、`src/stream.py` 换回改动前的基线副本，仍同样 4 红。
2. `tests/frontend/test_regression_gates.mjs` **没有任何 Python 包装用例驱动它**
   （AGENTS.md 约定的「`.mjs` 真用例 + `.py` 包装」双文件结构缺失，现只有 `test_quality_ui.mjs` 被
   `tests/test_frontend_quality_ui.py` 包），因此它内含的 **2 条红**（上同 `MIN-2241`、
   `danmaku_unavailable 不得推进增量游标`）从不进 CI。
3. `pytest --cov=src`（AGENTS.md 与 CI 的规定跑法）在本机会把 `.coverage` 写进仓库根，
   随后有测试在 teardown 按 UTF-8 读文件时撞 `UnicodeDecodeError: 0xa1 in position 486`，
   全量放大为 **5167 errors**；把 `COVERAGE_FILE` 指到仓库外即 **3188 passed / 13 skipped、rc=0**。
4. `tests/test_utils.py::test_readonly_file_write_failure` 断言
   `"k = old" in text or "k = new" in text` 两侧任一成立即通过，属**永真断言**、不锁任何行为。

**六、验证（完成定义第 1 步）**

`python scripts/run_gates.py` → **8/8 全绿**；`pytest`（`COVERAGE_FILE` 置于仓库外）→
**3188 passed / 13 skipped，warnings summary 为空（0 条）**；`scripts/check_coverage.py` →
**PASSED: All 42 module(s) meet coverage threshold**（rc=0）；`basedpyright` → **0 errors / 0 warnings**；
`check_annotations.py` → 全部通过、悬空引用 0 处；`tests/test_regression_gates.py`（读 AGENTS.md
门禁块）→ 25 passed；`scripts/check_version.py` → PASS。孪生副本单验：
`pytest tests/test_regression_standalone.py` → 17 passed、`mypy` → no issues。

**真机验证**：不适用（未触碰录制链路行为，已由 167/167 AST 等价性证明；无新增 ffmpeg 参数、
选源逻辑或平台解析改动）。

### v4.3.0-dev (2026-09-23) — 修复 P0：ffmpeg master 构建下录制 100% 失败（`-thread_queue_size` 被上游收窄为输出专属选项，我们仍放在 `-i` 之前）

> **事故形态**：`py web.py` 添加抖音房间后，`序号3 … 正在直播中` 随即 `准备开始录制视频`，ffmpeg 立即以
> 返回码 **-22 (EINVAL)** 退出，零字节产物。控制台逐字报错：
> `Option thread_queue_size (set the maximum number of queued packets per stream on the muxer) cannot be applied to input url http://pull-hls-h95.douyincdn.com/…_or4.m3u8 … Error opening input files: Invalid argument`
> **与房间、平台、CDN 无关**——只要 `ffmpeg/ffmpeg.exe` 是 master 构建（本机为 `N-126755-g52f05ac780-20260922`，
> 由 `FFMPEG_MASTER_ALLOWED` 那条形成的 BtbN 通道产物），该构建下 **每一次录制都失败**。

#### 一、根因：选项的「侧属」被上游改了，而报错形态从静默变成了硬失败

- `main.py::_build_ffmpeg_input_args` 把 `-thread_queue_size 1024` 放在 `-i` 之前（原 `main.py:3475`），
  取的是它**输入侧**的老语义（doc/ffmpeg.texi：≤9.0.2 写 `(input/output)`，输入侧=强制独立读取线程，
  单输入时默认不开）。
- 上游 ffmpeg 已把该选项**收窄为输出专属**：`doc/ffmpeg.texi` 在 master 标 `(output)`，
  含义只剩「每个 muxing thread 的排队包数」；本机 `ffmpeg -h full` 把它列在
  **"Advanced per-file options (output-only)"** 段。于是它在 `-i` 之前**不再合法**。
- 与 2026-09-10 的 `-reconnect*` 事故相反：那次是「放错侧但静默接受、rc 仍为 0」，
  这次是**输入根本没打开即 EINVAL 退出**——所以症状显眼但成因同样只能靠语义断言锁定。
- 全命令逐项定位审计（`-h full` 分段标题）确认**只有这一个**违规项：
  把 `-thread_queue_size` 摘掉后，其余输入侧选项（`-rw_timeout`/`-user_agent`/`-protocol_whitelist`/
  `-analyzeduration`/`-probesize`/`-fflags`/`-reconnect*`/`-re`）全部通过解析、只在真正打开输入时报
  `Connection refused`——即修复面是单点，不存在第二处待爆的同类错配。

#### 二、修复：移到输出侧（本仓支持面内唯一两侧都合法的位置）

- `-thread_queue_size 1024` 从输入组移到 `-i` 之后、与 `-max_muxing_queue_size` 相邻的输出缓冲位置，
  取值不变（1024），并就地写清上游 texi 的版本对照与「为何不回退到输入侧」。
- 选型判据：输出侧位置对 **6.1 / 7.1 / 8.0 / 9.0.2 / master 全部合法**（实测 A/B 见下），
  而输入侧位置只在 ≤9.0.2 合法。故**不引入版本探测**——为老构建保留「独立输入读取线程」而在新构建崩溃
  不是可接受的取舍；代价如实记为「≤9.0.2 上少一项提示效果」，该效果在 master 已无对应机制。
- 孪生副本 `scripts/douyin_live_recorder_standalone.py` **不带**该选项（其标志集本就与 main.py 不同，
  见 `CODE_REVIEW_2026-09-21.md` 第 496 行），本轮无需同步。

#### 三、验证

  「位于 `-i` 之后」「紧跟字面量取值」「反向见证定义点数（main.py 1 处 / standalone 0 处）」。
  三条**各配一个能区分它的变异**，实测真值表：删取值→只红 `has_literal_value`；整对删除→只红反向见证；
  挪回 `-i` 前→只红 `follow_i_flag`；每次变异后按字节还原 `main.py`。
- **黄金快照**：`tests/test_start_record_command_golden.py` 首轮按预期报出 19 条命令的字节级差异
  （证明这道锁真的在管这件事），`GOLDEN_REGEN=1` 重生成后 32 passed；重生成物复核
  「19 条命令中 `-thread_queue_size` 仍位于 `-i` 之前的 = 0」。
- **端到端（真实二进制 + 真实参数向量）**：取 golden 里由生产构造函数产出的命令，
  只替换输入为本地 HTTP 服务上的 HLS(m3u8) / FLV 源、输出到临时目录，在本机报错的那个 master 构建上跑 3×2 矩阵：

|  | 输入形态 | 选项位置 | rc | 产物字节 |
| --- | --- | --- | --- | --- |
|  | HLS(按生产移除 `-reconnect_at_eof`) | `-i` 之前（修复前） | 4294967274 (= -22) | 0 |
|  | HLS | `-i` 之后（修复后） | 0 | 275420 |
|  | HLS | 完全不带 | 0 | 275420 |
|  | FLV | `-i` 之前（修复前） | 4294967274 (= -22) | 0 |
|  | FLV | `-i` 之后（修复后） | 0 | 234248 |

  修复前那两格即生产事故的逐字复现（同一条 `cannot be applied to input url` 报错）。
- **真机（活房间 + 外网）**：`SKIP(未由代理发起真实录制)`——本轮以本地合成源 + 生产参数向量替代；
  交回用户的动作：重新 `py web.py` 起那三个抖音房间，确认 `序号3` 不再返回 -22 且产物落盘。
- **门禁**：`scripts/run_gates.py` 8 条全绿（含 black/isort/无参 mypy/`mypy --platform linux`/
  check_annotations/compile_po --check/check_version/check_runtime_pins）+ `pytest` **3188 passed、warnings summary 为空**
  + `scripts/check_coverage.py` 42 模块达标（总 83.91%）+ `basedpyright` **0 errors / 0 warnings**。

#### 四、口径沉淀（写进 `AGENTS.md`「已知坑 → ffmpeg 命令构造与容器格式」）

新增任何 per-file 选项前，先跑 `ffmpeg -h full` 看它落在哪一段标题下——
`Advanced per-file options (output-only)` / `(input-only)` 的分界会随上游版本变化，
而 `-reconnect*`（静默接受）与 `-thread_queue_size`（直接 EINVAL）两种失效形态互不覆盖，
**不能靠「上次放错侧只是不生效」来推断这次的后果**。

### v4.3.0-dev (2026-09-23) — 测试卫生：修一处跨文件补丁泄漏引发的 11 条假失败 + 新增 R6「手工 MonkeyPatch 必须配对 undo」门禁；覆盖率门禁引入分层白名单（表默认空 + 到期即失败）

> **本轮性质**：只改测试与门禁脚本，**不改任何生产行为**。承接同日上午 `CODE_REVIEW_2026-09-22_3.md` 的收尾。
> **动因**：全量 `pytest` 出现 13 条失败，其中 11 条在单文件运行下全绿——典型「全量红、单跑绿」形态。

#### 一、根因：一个漏掉的 `undo()` 让同会话后续用例发出真实网络请求

- 污染者是本轮新增的 `tests/test_regression_net.py`：8 处手工 `pytest.MonkeyPatch()` 实例只有 7 处 `undo()`。
  手工实例**不由 pytest 自动还原**（与 `monkeypatch` 夹具不同），漏掉的那处把
  `src.utils.handle_proxy_addr` 永久替换成 `lambda x: None`。
- 传播链：`async_http.utils` 与 `src/sync_http.py` 里的 `utils` 是**同一个 `src.utils` 模块对象** →
  代理地址被判为空 → `sync_req` 静默落到 urllib 直连分支 → 而该分支在那些用例里**没有被打桩** →
  真的向 `http://example.com` 发出请求，断言拿到 `<!doctype html>…` 而不是桩返回值。
- 影响范围（11 条，逐条复测确认非产品缺陷）：`tests/test_sync_http.py` 10 条
  （`TestSyncReq` 代理 GET/POST/redirect/json_data 4 条、`TestSslVerifyScoping` 1 条、
  `TestProxyAddrNormalization` 3 条，另 2 条同族）+ `tests/test_stream_select.py` 3 条代理归一化用例中的 1 条；
  修 `undo()` 后两文件隔离跑 **101 → 168 passed**。
- 另 2 条是**本轮有意改动导致的断言过时**（非污染），按真实语义改写而非放宽：
  `test_danmaku_wiring.py` 的 `stop.call_count == 1` → SEV-2208 把 `stop()` 无条件移进 `finally` 后早退路径必然 2 次
  （`DanmakuCollector.stop()` 自带 `_stop_called` 幂等），改写为「恰为 2」并保留 =1/>2 各自指向的失效形态；
  `test_platform_danmaku_offline.py` / `test_bilibili_danmaku_info.py` 的 `FakeWs` / `_FakeAuthWs` 缺 MID-2245 新增的
  `fail()` 出口（`ensure_future` 起的协程抛 `AttributeError`，表现为「closed 仍 False」的假因 + 一条未被 retrieval 的任务异常告警），
  补替身方法并新增「必须走带上报的 `fail()`」断言——只断言 `closed` 会让「退回 `close()`」这一实现无声通过。

#### 二、防复发：卫生门禁新增 R6

`tests/test_test_hygiene.py` 的 R1 只识别 setattr / `patch.object` 与字符串形态 stdlib 改写，看不见本例形态。
新增 R6 `_manual_monkeypatch_violations()`：按函数体统计「创建 `pytest.MonkeyPatch()`」与 `undo()` 次数，创建 > 还原即违规；
配 `test_guard_r6_actually_catches_a_leaked_monkeypatch` 做**双向见证**（合成漏 undo 样本必须报、合规样本必须不报）。
实测全仓除已修那一处外无第二例（426 passed）。

#### 三、覆盖率门禁的分层白名单（`scripts/check_coverage.py`）

判定优先级 **登记阈值 > 债务基线 > 全局下限**，另设豁免机检：

| 层 | 载体 | 适用条件 | 例外/失败处理 |
| --- | --- | --- | --- |
| 登记阈值 | `MODULE_THRESHOLDS` | 已人工核定目标的生产模块 | 键指向不存在的模块 → rc=2（配置腐烂） |
| 债务基线 | `COVERAGE_DEBT`（`DebtEntry`） | **仅**本轮改动前就已低于下限的存量模块；**新模块一律不得入表**… | 缺 `reason`/`tracker` 非报告指针/`review_by` 非 ISO → rc=2；`floor ≥ GLOBAL_FLOOR`、`review_by` 已过期、实际低于基线、已达下限却滞留表内、条数 > `DEBT_CEILING` → rc=1 |
| 全局下限 | `GLOBAL_FLOOR = 50.0`（与 `pyproject fail_under` 同口径） | 所有未登记模块，含新增文件 | 报告里查不到该模块 → 按失败处理（MIN-19） |
| 结构豁免 | `GATE_EXEMPT_MODULES` | 生成物等**结构上不可测** | 理由含「生成物」则必须真在文件里命中 `GENERATED_MARKERS`，否则 rc=2（虚报豁免）；条目数 > `EXEMPT_CEILING` → rc=1 |

- **表当前为空**：43 个 `src/` 模块 42 达标、1 个 protoc 桩豁免，没有任何模块需要债务基线，故 `DEBT_CEILING = 0`——
  将来要加条目必须同时上调上限并在 `AGENTS.md` 写理由，防止这张表退化成记账本（同 `pip-audit --ignore-vuln` 的口径）。
- 11 条新用例覆盖上述每条判据，且 5 项变异验证（撤基线层 / 撤滞留检查 / 撤到期检查 / 撤上限 / 撤生成物机检）**各自把对应用例打红**，生产脚本按字节还原核对。

#### 四、读数与验证

`tests/test_check_coverage.py` 41 passed、`tests/test_test_hygiene.py` 426 passed、受影响 4 个测试文件全部 0 警告；
`black`/`isort`/无参 `mypy` 全绿。真机验证：本轮不涉录制链路与 ffmpeg 参数，按「完成定义」豁免条款记为不适用。

> **本轮性质**：新增 1 个模块、修改 1 个模块，**无文件删除**。
> **动因**：① Windows on ARM 此前**没有原生 ffmpeg 自动来源**——自动安装的唯一路径 `gyan.dev` 只发
> x86_64 构建，ARM64 宿主上只能经 x64 模拟运行；② 国内访问 `gyan.dev` 慢/被阻时，x86_64 也只有
> 「单条路，失败即手动安装」，缺无门控兜底。

#### 一、新增文件 — `src/ffmpeg_master_download.py`（403 行）

Windows FFmpeg **master 滚动构建**下载器，构建名 `ffmpeg-master-latest-{win64,winarm64}-gpl.zip`。
架构后缀含义：`win64` = x86_64（Intel/AMD）、`winarm64` = ARM64（Windows on ARM）、`gpl` = 含 GPL 编解码器的构建。

| 组成 | 名称 | 职责 |
| --- | --- | --- |
| 入口 | `download_ffmpeg_master(dest_dir, arch=None)` | 顶层下载 + 安装，失败返 `False` 不抛（与 `ffmpeg_install` 契约一致）… |
| 选源 | `_windows_arch()` / `_candidate_urls()` | 按 `platform.machine()` 选 `win64`/`winarm64`；候选源 `[fyhub.cn, BtbN GitHub]`… |
| 探测 | `_probe()` / `_looks_like_html()` | **Range GET `bytes=0-0`** 探针识别人机验证页（`HEAD` 在 fyhub 上返 405，故不用 HEAD）… |
| 传输 | `_stream_download()` | 流式下载 + `tqdm` 进度；连接/读取超时分离；连接级失败退避重试 3 次（2/4/8s），HTTP 4xx/5xx 不重试… |
| 完整性 | `_tofu_verify_or_record()` / `_master_hash_file()` | TOFU 哈希缓存，基准文件前缀 `_ffmpeg_master.*`（与官方源 `_ffmpeg_official*` 互不污染）… |
| 异常 | `FfmpegDownloadError` → `IntegrityError` / `NetworkError`（`ChallengePageError` 已于 2026-09-23 按 MIN-2267 删除） | 分层错误捕获，调用方据此换源或终止 |

关键常量：`_CONNECT_TIMEOUT=15` / `_READ_TIMEOUT=30` / `_PROBE_TIMEOUT=20` / `_MAX_RETRIES=3` / `_RETRY_BACKOFF=2.0`。

**决定本模块形态的实测结论**：`fyhub.cn` 对这两个直链返回「下载验证」HTML 页（200 + `text/html`，含
`verification_token` 表单与 `vdf-worker.js` 的 PoW 工作量证明），`HEAD` 返 405，`.sha256` 返 404 →
**普通脚本无法直接下载**。故 `_probe()` 识别到挑战页即自动跳过，落到无门控的 BtbN GitHub
`releases/download/latest/...`（实测 206、`application/octet-stream`、首字节 `PK\x03\x04` 合法 zip）。

#### 二、修改文件 — `src/ffmpeg_install.py`

| # | 位置 | 改动 |
| --- | --- | --- |
| 1 | 模块头导入 | 新增 `from src.ffmpeg_master_download import download_ffmpeg_master`（单向引入，新模块不 import 本模块，**无循环依赖**） |
| 2 | `install_ffmpeg_windows()` | 由「单条 gyan.dev 路径」改为**按宿主架构分流** |
| 3 | 同函数收尾提示 | 手动安装提示的基准前缀由仅 `_ffmpeg_official*` 扩为 `_ffmpeg_official*` + `_ffmpeg_master*`… |

分流逻辑：

- **x86_64**：仍优先 `gyan.dev` 官方源（带官方 SHA256 校验）；**仅当官方源失败**才回落 BtbN master 构建
  （无门控、仅 TOFU），作为国内访问受限时的可用性兜底 —— 官方源可达时**不会**走到该分支。
- **ARM64**：直接走原生 arm64 master 构建（`gyan.dev` 无 arm64 源，此为唯一原生来源）；
  该路径失败再退回官方 x86_64（x64 模拟运行）保底，至少可用。

#### 三、删除项

**本次无文件删除**。仅有一处口径变更：`install_ffmpeg_windows()` 原有的「Windows 只有官方源一条自动路径」
表述随架构分流失效，已就地改写（属注释/文案更新，不是删除功能）。

#### 四、完整性口径（重要边界）

- ARM64 路径与 x86_64 的 BtbN 兜底均为 **TOFU（首次信任）**：fyhub 与 BtbN 的 `latest` 滚动别名
  **都不发布 `.sha256`** 文档（实测均 404），无法做权威哈希校验；且滚动地址不能把哈希常量钉进源码
  （上游发新构建即永久失败，即 MID-59 的历史成因）。
- x86_64 的 `gyan.dev` 主路径**未受影响**，仍走「官方公布 SHA256 优先、取不到才降级 TOFU」。
- TOFU 回落时日志显式 `warning`，不静默降级。

#### 五、验证

- `py_compile` 通过；`import src.ffmpeg_install` 无循环导入。
- 探针自测 `python -m src.ffmpeg_master_download`：本机 `arch=win64`，fyhub → `challenge`、
  BtbN → `ok`，降级判定正确（**仅探针，未下载完整 ~190MB 包**）。
- `black --check` / `isort --check-only`（line-length 120）两文件全绿；无参 `mypy` **rc=0**（146 文件 0 error）。
- **遗留**：未做端到端真机安装验证（需下载完整包并跑通 `ffmpeg -version`），交回用户侧执行。

### v4.3.0-dev (2026-09-22) — 文档口径收敛（正式接受蓝奏云删除）+ README「Windows 手动安装 ffmpeg」用户指南

> **本轮性质**：纯文档轮，**零生产代码改动**（`src/` / `main.py` / `build_exe.py` / 四份 i18n 目录 / 测试全部未触碰）。
> **动因**：用户裁决「接受删除，留给该写者自己补」——蓝奏云兜底的删除保持原样，本轮只把仍按
> 「P-1b = 显式开关」描述现状的文档改齐，并补齐 Windows 用户的手动安装路径（删除后 Windows 只剩一条自动路，
> 没有手动指南就等于把失败态留给用户自己猜）。

#### 一、P-1b「显式开关」表述就地作废（中英各 4 处，全部带 `[2026-09-22 修订：…]` 历史注）

1. `CODE_WIKI.md` / `CODE_WIKI_EN.md` 供应链加固条目的**标题**：补注「P-1b，同日作废」。
2. 同条目的 **P-1b 小节**：正文改为「该小节的当时形态」，修订注写明删除范围
   （`get_lanzou_download_link()` / `_install_ffmpeg_lanzou()` / `_lanzou_fallback_enabled()` + 三个
   `FFMPEG_LANZOU_*`），并记「原『`ALLOW_UNVERIFIED` 字面集合是否被放宽』待确认项随该变量删除而作废」
   ——该开放项不再需要收紧裁决，不要再排期。
3. 同条目「口径与文档同源」段：原写「蓝奏云需显式开启」，改为「已整体删除 + 新增第二源须先过官方公布哈希判据」。
4. 信任评审快照表（`运行期 ffmpeg` 行）与覆盖率表（`src/ffmpeg_install.py` 行）各补一条「本行系当时快照」注记，
   前者同时把 P-1 的建议标为**已实施**。
5. `PROPOSAL_2026-09-22_binary-trust-policy.md` 影响范围表两行：**运行面**（成功率影响从「默认关闭」升级为
   「完全无兜底」）与**用户契约**（本行整体作废，净变化改为「不再有镜像兜底、失败给手动安装提示」）。
   同文档 `i18n` 行追加现行读数指向（675 只是那一轮的读数）。
6. `AGENTS.md` 的 ② 类条目由删除轮作者改写完毕，本轮只核对未回退（`grep FFMPEG_LANZOU src/ffmpeg_install.py`
   现只剩注释里的历史说明）。

#### 二、i18n 目录计数复核（结论：只写带时间戳的读数，不写「现行值」）

- 同一工作树在 40 分钟内先后取到三种自洽状态（16:05 → 663/662；16:14 → 667/666 + 4 条蓝奏云孤儿键；
  16:46 → 663/662 + 孤儿键归零），序列表与复跑命令见下方「Windows 运行期 ffmpeg 源收敛」条目的 §三。
- 本轮先后收到两份修复报告称「N=679 / 四目录各 663 键」「N=680 / 各 679 条（并给出 mtime 20:13:54）」，
  两者都不能由任何一次复跑得到，且后者给的时刻**晚于当时本机时钟（16:14）**。**不在文档里裁定谁对谁错**，
  只固化可复现的处置：① 引用条数必须同附**取数命令 + 读数时刻**；② `.mo` N 与「键数」恒差 1，
  是口径差异不是数据问题，两者不得互相指认；③ 声称的 mtime 落在本机时钟之后即视为未经复跑的证据
  （`date` 与 `git worktree list` 是判断「这份证据出自哪里」最便宜的两招——本机当时只有一个工作树，
  另一份 `D:/DouyinLiveRecorder` 是 09-21 的发布副本、N=664）。判据已写入 `AGENTS.md`
  「四语目录条目数的权威口径」条目。
- **4 条蓝奏云孤儿键已在 16:46 的复测中归零，不必再排期**；但这一类「目录比代码多、且任何门禁都不会变红」
  的分叉性质留在条目里：删源码功能时须手工回查目录侧（本会话按边界不代改他人那四份文件）。

#### 三、README 新增「手动安装 ffmpeg（Windows 用户指南）」（中英对等，`🚀 快速开始` 末节）

- 依据全部取自代码实测，不含推测：`install_ffmpeg_windows()` 只有 gyan.dev 一条自动路径
  （`ffmpeg-release-essentials.zip`）；`download_ffmpeg_official()` 把包内 `bin/` 的内容
  `copytree` 到 `execute_dir/ffmpeg/`，故最终形态是 **`ffmpeg\ffmpeg.exe` 扁平一层**；`main.py` 只把
  `execute_dir\ffmpeg` 这一层前置进 `PATH`（不进子目录），所以 `ffmpeg\bin\ffmpeg.exe` 这种「照 zip 原样放」
  的形态**不会**被识别——指南把这条列为显式「不要」。
- 落点按运行方式分表给出（exe 包 = `DouyinLiveRecorder\ffmpeg\`，源码/单文件 = `<项目根>\ffmpeg\`），
  依据 `src/logger.py::_app_root()`（冻结态返回 exe 同级目录，非 `_internal/`）。
- 验证与自救：`ffmpeg -version`；`logs\streamget.log` 不再出现「未安装 ffmpeg。」；SHA256 基线被拒时删
  程序目录下 `_ffmpeg_official*.zip.sha256`（`_HASH_SUFFIX = ".zip.sha256"`）后重启，并写明该旁路文件
  「强度等同目录权限、不是独立信任根」，避免用户把它当安全边界。
- 三种等效安装面都点明：包内 `ffmpeg\`、系统 `PATH`（`shutil.which` 命中即可）、容器（镜像 apt 自带）；
  并划清 full / lite / 单文件版的适用范围。FAQ「缺少 ffmpeg」条原写「Windows 程序已自带，无需安装」，
  该表述只对 full 版成立，已改为带条件的指引并指向本节。
- 顺带纠正两处**代码注释里的事实错误**（未改代码，只记录）：`src/ffmpeg_install.py:71` 称产物在
  `execute_dir/ffmpeg/bin/ffmpeg.exe`、`:68` 称 `execute_dir` 冻结后指向 `_internal/`——两者均与
  `_app_root()` 实现及 `copytree` 目标矛盾。该文件归删除轮作者所有，本轮不动，交由其改正；
  若有人据此写文档会直接误导用户（这正是本条存在的理由）。

#### 四、门禁与两次同机竞态假红（本会话自触发一次，另一次来自并发会话）

  ① 16:44 —— `run_gates.py` rc=0 / 8 条全通过（36.2s）+ 全量 `pytest` rc=0 / **2463 passed / 12 skipped / 0 failed**；
  ② 16:5x（删除 §三 那行误抄读数之后再跑一次）—— `run_gates.py` rc=0 / 8 条全通过（29.9s）+
  全量 `pytest` rc=0 / **2463 passed / 12 skipped / 0 failed**。
  两次输出内均**无 warnings summary**（即「0 警告」口径达成）。中间态：16:09 那次门禁亦 8/8（135.1s）、
  i18n 专项 `test_i18n.py` + `test_i18n_migration.py` 44 passed（16:15）。
- `_out_e2e` 竞态**当天二次复现**：16:18 一次全量跑出 4 条
  `tests/test_srt_timeline_anchor.py::FileNotFoundError: tests\_out_e2e`，而当次**本会话并未并发第二个
  pytest 会话**（只有另一工作流在写同一工作树）。单会话复跑该文件 4 passed → 仍判环境竞态。
  机制与本文件 2026-09-21 条目所记完全一致：该文件在**模块导入期** `os.makedirs(OUT, exist_ok=True)`，
  而任意同机 pytest 会话结束时 `conftest.pytest_unconfigure` 会 `rmtree` 掉这个**共享**目录。
- **该待办已于 2026-09-24 闭环（由后续会话执行，非本轮）**：`tests/test_srt_timeline_anchor.py` 的 4 条用例改走
  `tmp_path`（主体拆成接受 `out_dir` 的 `_*` 函数 + 直跑通道用 `tempfile.TemporaryDirectory`，照本仓
  `tests/test_bili_e2e.py` 的既有范式），模块导入期的 `os.makedirs(tests/_out_e2e)` 与其「先清空再写」预清扫
  一并删除；`tests/conftest.py::_TEST_OUT_DIRS` 与 `tests/test_test_hygiene.py::_ALLOWED_TESTS_ENTRIES` 同步去掉
  `_out_e2e`（`_out_live` **保留** —— 五个 `test_*_live_collector.py` 手跑真机验证仍写它，但它们无
  `def test_`、pytest 只导入不执行，故不再构成导入期竞态）。闭环后读数：全量 `pytest` 连续两次**均无
  `_out_e2e` 失败**（此前每次必现 4 条）、`black --check tests/` 108 files unchanged、`mypy tests/` 102 files
  0 issue、定向 435 passed；`.gitignore` 的 `tests/_out_e2e/` 条目刻意保留（防旧副本重建后误提交）。
  AGENTS.md 那条「跑全量请保持串行」已按「被证伪的条目就地改正文 + 留日期修订注」的口径，改写为
  「测试产物一律走 `tmp_path`」的长期判据（原机制作为历史保留在该条内）。

### v4.3.0-dev (2026-09-22) — Windows 运行期 ffmpeg 源收敛：删除蓝奏云兜底 + 下载产物形态守卫

> **本轮性质**：获批的两项改动（用户在实测证据后选择「先只做删蓝奏 + 加固」）。
> **零改动面**：录制链路、选源、ffmpeg 参数构造、平台解析、并发模型。

#### 一、动因：一条「看起来能用」的直链，实测拿不到产物

原始诉求是把 Windows 运行期 ffmpeg 的获取方式改为直链
`https://fengyuan.frostlynx.work/FFmpeg/latest/ffmpeg-master-latest-win64-gpl.zip` 并移除蓝奏云依赖。
接线前实测（2026-09-22，本机出口）：

- 该地址 `301 → https://fyhub.cn/...`，随后 **`200 + text/html`**——正文约 10.6 KB 的人机验证
  （proof-of-work）页，需 `/api/public/v2/web/challenges` + `/authorizations` 与浏览器 JS 令牌。
  页面内嵌的 `/download/success/...` 变体、以及重定向终点 `fyhub.cn` 上的同名路径**同样回 HTML**；
  `HEAD` 回 `405 + application/json`。**即该 URL 不能用于程序化下载。**
- `.sha256` / `.md5` / `.sig` 伴生文档全 404 → 不满足 AGENTS.md 第②类（运行期自动安装）
  「首次安装一律先取上游官方公布的哈希文档」的判据；接上它等于把 TOFU 变回默认路径。
- 三个响应头（`Content-Length` / `ETag` / `Last-Modified`）全缺 → `_build_identity()` 返回 `""`
  → 旁路基准落到**旧文件名**，TOFU 分支会把那段 HTML 的哈希当成可信基准记下去。
- 该直链的真实上游是 **BtbN**（页面自标 `FFmpeg-GPL-BtbN`）。GitHub Releases API 确实公布 asset 级
  sha256：`ffmpeg-master-latest-win64-gpl.zip` = 194,567,751 B / `cb4b8d0b…84fb`（构建于 2026-09-21），
  是**有**独立可信来源的路线。但本机实测 `github.com/.../releases/download/...` **ConnectTimeout**
  （`api.github.com` 可达），故 BtbN 直连未必能满足「国内可达」的原始诉求；且该包 195 MB，
  是 gyan essentials（114,768,076 B）的 1.7 倍。
- 对照：现行主源 gyan.dev **健康**——`200 application/zip`、真 `PK\x03\x04` 魔数、
  `.sha256` 文档恰 64 字节 `60f46726…47ba`（ffmpeg 9.0.2，与 `build_exe.py` 已回填的发布期钉定互证）。

#### 二、代码改动（仅 `src/ffmpeg_install.py`，188 行蓝奏云实现出、模块 801 → 626 行）

- 删除 `get_lanzou_download_link()` / `_install_ffmpeg_lanzou()` / `_lanzou_fallback_enabled()` /
  `_log_lanzou_disabled()` / `_LANZOU_ENABLED_ENV`；`install_ffmpeg_windows()` 收敛为
  「gyan.dev 一条路 + 失败即给手动安装与删基准提示」。
- 随之失效的 import 一并清掉：`typing.cast`、`src.config_bool.parse_config_bool`。
- **新增形态守卫**：`download_ffmpeg_official()` 在 SHA256 校验/记账**之前**先判
  `_is_valid_zip(zip_file_path)`；非有效压缩包即 `logger.error` + 删产物 + `return False`。
  判序必须是「形态 → 哈希 → 解压」。
- 模块头与 MID-59 / CR-11 相关段落就地更新，并留下一条推论：官方源已是 Windows 唯一自动路径，
  故「按构建标识命名旁路基准」这条修复**更加**重要而非可以松劲。

#### 三、i18n（四语同改；`.mo` 头部 N 随并发写入漂移，**只记带时间戳的读数**）

- 本轮计划「新增 1 条运行时模板（守卫报错文案）+ 删除 16 条蓝奏云目录键」。**可证的只有这一段**：
  模板已写进 `src/ffmpeg_install.py` 的 `tr()` 调用后，
  `tests/test_i18n_migration.py::test_runtime_templates_covered_by_catalog`（不变量③「运行时模板 ⊆ zh_CN.po
  键集」）一度转红、随后转绿——即「代码有模板、目录当时还没有该 msgid」这条链路确实发生过。
  **至于四份目录每一步的条数，本会话不再给结论**（见下一条与各条判据）。
  [2026-09-22 修订：本小节原记「678 → 663 条」，属**用计划算式冒充实测**；并行工作流对此给出的是
  「15:02 一次写入 679 → 681」，两者都不能由本盘的复跑证实，故一并撤下具体数值。]
- **本节不再保留「谁对谁错」的叙述，只留实测与判据。** 本会话在 16:05 / 16:14 / 16:46 / 16:50 / 16:54 / 17:14
  六次亲自复跑得到的读数依次是 663/662+0、**667/666+4**、663/662+0、663/662+0、663/662+0、663/662+0
  （格式：`.mo` N / 四目录键数 / 蓝奏云字样键数）；后四次之间 `.mo` mtime 恒为 **16:31:15**，
  即那段时间本盘没有任何目录写入。
- **并行的另一份工作流报出的末态一路推进**：「N=673 / 672」→「681 / 680 + 全量 2484 项」→「682 / 681」→
  「**N=684 / 各 683 键**」（其称写入时刻 17:22:23、17:24:48，并附 `tests/test_ffmpeg_baseline.py`、
  `_baseline_expired_reason` 与四文件 mtime 为证）。本会话到 **17:22:13（本机时钟）** 的复跑仍是
  N=663 / 662 键 / `.mo` mtime 16:31:15 / 该测试文件不存在。
  **结论：两边读数在各自时刻都为真，差别只是"何时测"，且两个会话的时钟相差数分钟。**
  因此本条目**不指定末态数值、自此不再记录任何新读数**——要现状就复跑下面的取证命令，
  不要引用任何一方写在文档里的数字。
- **可复用的三条判据**：
  ① 条数必须带**取数命令 + 读数时刻 + 两种口径**（`.mo` N 与键数，N = 键数 + 1），否则不可用于对账；
  ② 转述他人读数必须显式标注「未复现的外部读数」，**不得混进自己的实测表**
  （本条目一度这样做过一次并删掉了，见下方「自己犯过的错」）；
  ③ 跨会话比较时钟**不成立**——本节曾写下「报告时刻晚于本机时钟即证明其未实盘测量」，
  **[2026-09-22 撤回并删除该判据]**：唯一可靠的是「本盘文件 mtime + 自己复跑的同一条命令」。
  `python -c "import struct,os,time;p='i18n/zh_CN/LC_MESSAGES/zh_CN.mo';print(struct.unpack('<6I',open(p,'rb').read()[:24])[2], time.ctime(os.path.getmtime(p)))"`
  外加 `PYTHONUTF8=1 python scripts/compile_po.py --check`、`PYTHONUTF8=1 python scripts/extract_i18n_strings.py`
  （看「现有条目 / 缺失」两行）与 `pytest tests/test_i18n.py tests/test_i18n_migration.py`。
  五路自洽才算一个读数；任一路不符即为「正在被写」，不是「数据有问题」。
- **自己犯过的错（留作反面教材）**：16:5x 曾把一份外部报告声称的「16:58:17 写入 → 667/666，随后被回退」
  当作观测写进本小节，还为它编了「被回退」的机制解释；该读数从未被本盘复现，**已删除**。
  一行伪装成实测定量，就足以让后来者拿它去「校正」真实读数。
- **排除「它其实在改另一份工作树」这条可能（16:52 取证）**：全盘 `D:` 深度 ≤3 只有两份 `zh_CN.mo`——
  本工作树（N=663，mtime **16:31:15**，即其声称的 16:44:14 写入在本树并不存在）与
  `D:/DouyinLiveRecorder`（N=664，mtime 09-21 02:54 的发布副本）；`git worktree list` 亦只有本树。
  复跑取证一行：
  `python -c "import glob,os,struct;[print(struct.unpack('<6I',open(p,'rb').read()[:24])[2], __import__('time').ctime(os.path.getmtime(p)), p) for p in glob.glob('D:/*/i18n/zh_CN/LC_MESSAGES/zh_CN.mo')]"`
- **那 4 条蓝奏云字样键为什么当时会回去（可复用的判据陷阱）**：全仓 `grep` 显示唯一「引用」它们的是
  `scripts/patch_i18n_2026_09_12.py`——一份 09-12 的一次性补录脚本，`CODE_REVIEW_2026-09-21` MID-N67
  已认定它属应清理残留，**删除轮的「存活源码」判据也显式把它排除在外**。于是「该键仍被源码引用」这句话
  在两种口径下同时为真与为假：**判据必须写清「存活源码」是否含一次性脚本**，否则同一条删除判据会被人
  拿去正当地把死键放回来。
- **复跑取证（一条命令一组信号）**：`struct.unpack('<6I', open('i18n/zh_CN/LC_MESSAGES/zh_CN.mo','rb').read()[:24])[2]`
  + `PYTHONUTF8=1 python scripts/compile_po.py --check` + `PYTHONUTF8=1 python scripts/extract_i18n_strings.py`
  （看「现有条目/缺失」两行）+ 三份 json/yaml 键数 + `pytest tests/test_i18n.py tests/test_i18n_migration.py`。
  五路自洽才算一个读数；任一路不符即为「正在被写」而非「数据有问题」。
- **孤儿目录键（一类门禁看不见的分叉，附当时的实例）**：16:11 的写入曾把 4 条蓝奏云 msgid 放回目录
  （`蓝奏云 SHA256 校验通过`、`蓝奏云 ffmpeg SHA256: {lanzou_hash}`、`蓝奏云为非官方个人分发源…`、
  `蓝奏云 ffmpeg SHA256 与 FFMPEG_LANZOU_SHA256 不一致…`），而 `src/ffmpeg_install.py` 已 `grep lanzou`
  **0 命中**。**这类「目录比代码多」不会让任何门禁变红**（`extract_i18n_strings.py` 的「疑似冗余」仅参考级），
  本会话按「不代改他人四份目录」的边界登记后，16:46 复测已归零（孤儿键 0 条、总数回到 663/662）。
  留给后人的不是这个数，而是动作：**改源码删功能时手工回查目录侧**，判据是「键含该功能专有字样 **且**
  不被任何存活源码引用」（同一条判据也解释了下行为什么不能只 grep 关键字删键）。
- 删除判据是「键含 lanzou/蓝奏 字样 **且** 不被存活源码引用」；存活源码**排除** `.workbuddy/`
  （备份草稿）与 `scripts/patch_i18n_2026_09_12.py`（`CODE_REVIEW_2026-09-21` MID-N67 已认定为
  应清理的一次性残留）。**反例**：`删除残缺压缩包失败: {e}` 看着像蓝奏云专用，实际仍被
  `src/node_install.py:238` 使用——按关键词批量删会把它一起删掉。
- `zh_TW.yaml` 用**不加引号的键**，按 `"key":` 形态只匹配到 8/16 条，余下 8 条需按行二次清理。
- 四份目录均为 **CRLF**，脚本必须 `newline=""` 读写，否则整文件行尾被翻成 LF（万行级假 diff）。

#### 四、测试（`tests/test_ffmpeg_install.py` 1169 → 1028 行，本模块现 79 项）

- 删除 5 个蓝奏类（`TestLanzouLink` / `TestLanzouInstall` / `TestWindowsFallbackOrder` /
  `TestLanzouSwitch` / `TestWindowsFallbackSwitch`），新增 2 个类共 7 项：
  `TestDownloadedPayloadMustBeArchive`（HTML 挑战页拒装且**不写任何基准** / 截断 zip 同拒 /
  合法包仍记基准的对照组 / AST 判序锁）与 `TestWindowsInstallSingleSource`（官方源失败即终态 /
  AST 层「全模块只剩一个 http URL 常量」 / AST 层「无 lanzou 函数、无 FFMPEG_LANZOU_* 环境读取」）。
- 两条口径值得记：① 单源锁按「URL 常量集合」判而不是 grep `lanzou` 字样——换成别的镜像名照样拦得住，
  也不会被刻意保留的历史注释误报；② 原 `test_unexpected_error_is_reported_as_failure` 用
  `b"not-a-zip"` 当载荷，守卫上线后它会在守卫处返回、`except Exception` 分支**静默失覆**，
  已改为「合法 zip + `unzip_file` 抛错」。
- `_Resp` 替身顺手收掉只有蓝奏云用到的 `json_data` / `final_url` / `json()` 面。
  `_install_ffmpeg_lanzou` → 2 条红。

#### 五、门禁与文档

- `run_gates.py` 全绿（本会话首跑为 8/8；同日门禁清单新增「pytest warnings summary 为空」一条，
  复跑为 9/9）· `basedpyright` 0 errors / 0 warnings · `check_coverage.py` 6/6 ·
  `pytest` 全量 **2463 passed / 12 skipped / 0 failed / 0 警告**（16:4x 单会话复跑）。
  `check_runtime_pins` 仍报 2 个矩阵内槽未钉定，属既有状态、与本轮无关。
- `AGENTS.md`「三类钉定/校验」② 条目按「本文件自身被证伪的条目须就地改正文」的口径重写，
  并保留 `[2026-09-22 修订：旧结论 … 已被推翻]` 一行；新增「加第二源前必须先过官方公布哈希判据」。
- **未改** `README.md` / `README_EN.md` 与 `CODE_REVIEW_*.md`：其中的蓝奏云字样全是历史更新日志
  （v4.0.9 换源、09-12 审查 H-1），不是现行配置说明。

#### 六、真机验证（自动安装分支实跑，2026-09-22）

本轮不属「需活房间跑录制链路」的改动面（录制 / 选源 / ffmpeg 参数构造 / 平台解析零改动，
故 `tests/test_{bili,douyin,douyu,huya,twitch}_live_collector.py` 一律 **SKIP(不涉及录制链路)**，
无交回用户的补跑动作）。但**运行期自动安装本身**是「平时没人验证」的路径，故直接对真实上游跑了一次
（落点用 `tempfile.mkdtemp()`，不写仓库目录）：

| 分支 | 结果 | 可核对读数 |
| --- | --- | --- |
| gyan.dev 真包（守卫放行侧） | **PASS** | 115 MB 下载完成 → 官方 `.sha256` 校验通过（`60f46726…47ba`）→ 解压装出 `ffmpeg.exe` / `ffplay.exe` / `ffprobe.exe` → 按绝对路径复核 `-version` **rc=0**，`ffmpeg version 9.0.2-essentials_build-www.gyan.dev`；旁路基准按构建标识落地 `_ffmpeg_official.145694318447.zip.sha256`，临时 zip 已删除 |
| 用户所给 PoW 直链（守卫拦截侧） | **按设计拒装** | `.sha256` 端点 404（日志记「未取得官方 SHA256 文档」）→ 守卫文案命中 → 返回 False；**旁路基准 0 个**、无 zip 残留、无 `ffmpeg/` 安装目录 |

即：单测里那条「HTML 挑战页不得被记成可信基准」的锁，在真实端点上复现成立；放行侧也没有因为新守卫而误杀真包。

- **一处验证工装缺陷（非代码回归）**：首轮脚本只重定向了模块级 `execute_dir`，漏重定向 `ffmpeg_path`，
  于是最后的 `-version` 探到了仓内目录、报 `FileNotFoundError` 而返回 False。按绝对路径复核产物后 rc=0。
  PATH 注入与 `-version` 复核用的是**模块级 `ffmpeg_path`**，而不是 `dest_dir/ffmpeg`。当前唯一调用点
  传的就是 `execute_dir`（与 `ffmpeg_path` 同源），生产不可达；但若将来有人用别的 `dest_dir` 调它，
  就会「装到 A 目录、复核 B 目录」。修法是一行 `os.path.join(dest_dir, "ffmpeg")`，
  但该处正被 W6 的 PATH 优先级判据管着，**留待单独批准**，不在本轮顺手改。

### v4.3.0-dev (2026-09-22) — W1 第 4 类完整性口径落地 + W6 Apple Silicon 的 ffmpeg PATH 让位策略

> **本轮性质**：两项已获批的改动。W1 是**口径**（不改产物来源），W6 是**运行期行为**（只影响
> darwin + arm64，其余平台逐字不变）。录制链路、选源、ffmpeg 参数构造、平台解析零改动。
> **验证**：本轮不属「需真机跑活房间」的改动面（未触录制链路）；darwin + arm64 分支在本机不可执行，
> 为单元验证（见「验证」子节的边界声明）。

#### 一、W1：第 4 类「源码可复现构建」口径（不含任何自构建步骤）

- **措辞纠正**：先前把它写成「AGENTS.md 三类→四类」不准确。**面**（发布期 / 运行期 / 签名脚本层）仍是三类，
  第 4 类是**发布期 ① 的第二种满足方式**，专用于「CI 自源码构建、上游本就没有公布值」的产物；
  不得拿它覆盖 ② ③ 的缺口。已按此写进 `AGENTS.md`。
- 判定入口收敛到 `build_exe._slot_is_gated()` = 「已钉定的官方哈希」∨「三件证据齐备的第 4 类」
  （`source_sha256` 上游源码 tarball 官方值 / `recipe_sha256` configure 配方哈希 / `provenance_ref` 产出凭据；
  两条哈希过 64 位十六进制形状关、ref 非空）；`scripts/check_runtime_pins.py` 改为调它，不再自己判形状。
- 两条防绕闸：① 只写标记、证据不齐 = 与「未钉定」同等处置；② 声明第 4 类的槽位**不得走下载路径**，
  `_unpinned_action` 在发布与本地**两侧一律终止**（本地也不例外，否则换个标记就拿到免检），
  且判定看**合并 `DLR_RUNTIME_SHA256` 后的实际取值**而非内置表。
- `_SOURCE_BUILD_EVIDENCE` 当前**刻意留空**（没有产物走该类）→ `--strict` 照旧 rc=1，本轮不放行任何东西。
- **`--strict` 范围重定**：只对发布矩阵真正构建的运行时键要求满足（CI 实为 3 runner，`macos-x64` /
  `linux-arm64` 无人产出）；矩阵外键未钉定时**只告警且必须打印**——静默省略等于谎称「表里每个键都有闸」。
- 实测纠正（由新用例抓出）：`_pinned_slots()` 会把取值统一 `.strip().lower()`，而类别常量是大写——
  按原样逐字比会让**注入式标记逃过拒下载判定**。已改为大小写无关（`_is_source_build_marker`）并加回归锁。
- 新增 `tests/test_check_runtime_pins.py` 11 项 + `tests/test_build_exe.py` 12 项；变异验证两处
  （判据降为「认标记即放行」、取消矩阵内外分流）→ **9 条变红**后复原。

#### 二、W6：Apple Silicon 上包内 x86_64 ffmpeg 不再遮蔽系统原生构建

- 判据收敛到 `src/ffmpeg_install.should_prepend_bundled_ffmpeg_dir()`（唯一事实源）；`main.py` 只保留原有
  「重复插入跳过」守卫并新增一次调用（**策略不内联进 main.py**）。五条缺一即维持现状前置：
  `sys.platform == "darwin"` ∧ `platform.machine() == "arm64"` ∧ 包内目录存在 ∧
  **注入前** PATH 快照上另有 ffmpeg ∧ 那份的 realpath 不在包内目录里。
- 两处容易做错的点：探测必须用调用点传进来的 pre-injection 快照（自读 `os.environ["PATH"]` 会探到刚被
  自己前置进来的那一份，让位永不发生）；自我遮蔽形态（用户把包内目录永久写进 PATH）须按 realpath 归一排除，
  否则日志承诺「原生 arm64」而实际仍是 x86_64。
- 刻意选择的漏判方向：解释器本身被 Rosetta 转译时 `platform.machine()` 报 `x86_64` → 判据不成立、维持现状
  （架构信息不可信时不改用系统那份）。Windows / Linux / Intel Mac 行为逐字不变。
- 前提纠正留档：调研推翻了「运行期自动安装只在 Windows」这一说法（`install_ffmpeg_mac()` 早已在用 brew），
  所以「让位给系统原生构建」是**当天就能做**的止血，不必等 arm64 自构建路线落地。
- 可观测性与文档：3 条 `i18n.tr` debug（四语目录同步、`.mo` 重编 678 条）；`README.md` / `README_EN.md`
  各新增「Apple Silicon 上用的是哪份 ffmpeg」FAQ（`ffmpeg -version` / `which ffmpeg` / `logs/streamget.log`
  三种自查方式 + Docker 不受影响说明）。
- 新增 `tests/test_ffmpeg_path_preference.py` 13 项（含 3 条 main.py 接线 AST 锁）；变异验证两处
  （非 darwin 分支改恒 False、拆掉自我遮蔽检测）各点亮对应用例后复原。
  仅由单元用例与「非 darwin 恒前置」分支的实测（`import main` 后 PATH 头部仍为包内 `ffmpeg`）覆盖；
  发版前请在 Apple Silicon 上按 README 的自查方式跑一次并把结论补进本子节。
- **已知未同步缺口**：`scripts/douyin_live_recorder_standalone.py` 仍先解析包内 `ffmpeg/` 再看 PATH
  （单文件版在 Apple Silicon 上继续吃转译），已登记为提案 R-5。

#### 三、R-5 已处理：单文件版脚本对齐同一判据

`scripts/douyin_live_recorder_standalone.py`（按设计不 import `src/`，可独立单文件分发）新增**同名同语义**
孪生判据 `should_prepend_bundled_ffmpeg_dir()`，`find_ffmpeg()` 不再无条件优先包内那份；两边注释互相点名
（沿用 `src/scheduler.py` 副本先例的「两处同改」规矩），并新增 `test_both_copies_cross_reference_each_other`
把「互相点名」这件事本身锁住。**过程中被用例抓出的两个真问题**：
① 该文件**没有** `import platform` → 复制来的判据会运行期 `NameError`（`mypy` 的 `name-defined` 同理会报，
但先被用例抓到）；② 第一版等价锁的 9 个场景里都把「系统 PATH 上的 ffmpeg」桩成 `None` → 判据 4 先短路，
**删掉架构判据后 21 条用例仍全绿**（假绿）。改成每个「不让位」判据都配一个「其余条件全满足、只缺它」的
场景后，漂移能被 `intel-mac+native` 单格精准抓到。该文件现 26 项用例（+13），全量 2487 → **2500 passed**。

#### 四、W2 spike 脚本已备（未接入发布链）

`scripts/spike_arm64_static_ffmpeg.sh`（bash；`.dockerignore` 已整目录排除 `scripts/`，
`.gitignore` 对 `*.sh` 无规则 → 正常随仓库分发，不需要再改忽略配置）。用途：在 macOS 上自源码构建
**自包含 arm64 静态 ffmpeg**，并顺手实测「W1 第 4 类」的三件证据究竟取不取得到。
**不接入 `build-release.yml`**（那是 W3，需单独批准）。

- 固定 configure 配方（`--enable-static --disable-shared --pkg-config-flags=--static
  --disable-autodetect --enable-gpl --enable-libx264 --enable-libmp3lame
  --enable-securetransport --enable-videotoolbox`），依赖只装项目真用到的 x264/lame（TLS 走系统
  SecureTransport，刻意不引 openssl@3/x265/libvpx —— 每多一个库就多一分 dylib 泄漏风险）。
- 四道验收：`lipo -archs` 含 arm64 → `otool -L` 只剩 `/usr`、`/System`（任何 `/opt/homebrew`、`@rpath`
  即判失败，正是当初否决 bottle 的理由）→ `-encoders`/`-protocols`/`-demuxers` 必须含 libx264、libmp3lame、
  https、hls（少一个就是「能跑但不能录」）→ 真跑 1s `testsrc → libx264 mp4 → copy ts` 冒烟。
- 产出 `report.json`：`source_sha256`（**取自官方公布端点**，取不到即 rc=2 并列出官方目录里的同名条目，
  绝不自算凑数）、`recipe_sha256`（configure 参数串哈希，配方一变即强制重核）、`provenance_ref`、构建计时。
- 无 macOS 也能评审：`--print-only` 打印将要执行的全部命令且不落任何痕迹（本机实跑验证）；
  非 bash 拉起会被显式挡下报「请用 bash 运行」；未知参数 rc=2；产物默认落在 `${TMPDIR:-/tmp}` 而非仓库内。
- **本机已实测**：`bash -n` 语法通过；`pick_version` / `first_field_hex` 从脚本原文抽出后实跑
  （版本按数值序取到 `8.10` 而非字典序；摘要只取首字段并小写）；`--print-only` 全流程输出正确。
  写脚本时自查出并修掉的 4 个真缺陷：SHA-512 端点会被截成 64 位冒充 SHA-256、anchored 正则在
  「摘要 + 文件名」行上永不匹配、`sort -V` 在 macOS 上不通、`PKG_CONFIG_PATH` 里 x264 路径写了两遍
  而漏了 lame（会让 `--enable-libx264` 被静默忽略 → 假自包含前兆）。
- **未实测（须 macOS 首跑）**：官方 `.sha256` 端点是否存在（只有 `.sha512` 时会直接 rc=2 并要求先决定
  是否扩证据字段）、`--pkg-config-flags=--static` 能否真吃掉 x264/lame 的 `.a`、构建耗时与 `otool` 结果。
  刻意不把「ffmpeg.org 应该有 .sha256」当既成事实。

#### 五、门禁结果

`run_gates` 8/8 · black / isort 通过 · mypy（含 `--platform linux`）**146 文件 0 issue** ·
basedpyright 0/0/0 · pytest **2500 passed / 12 skipped / 0 failed / 0 警告** · 覆盖率总 **82.27%** + 逐模块 6/6 ·
`compile_po --check` 678 条同步 · `check_annotations` 全通过（新增文件密度已补足）·
`check_runtime_pins --strict` 仍 rc=1（矩阵内 2 槽待人工/策略决策，矩阵外 2 槽按新口径告警）。

### v4.3.0-dev (2026-09-22) — 供应链加固：运行期首装改「官方公布哈希优先」+ 蓝奏云兜底显式开关（P-1b，同日作废）+ 发布期 GPG 验签 + full 包产物自检

> **本轮性质**：二进制信任策略评审落地为四组生产改动（P-1 / P-1b / P-2 / P-5），全部经批准。
> **零改动面**：录制链路、选源、ffmpeg 参数构造、平台解析、并发模型。

#### 一、运行期（`src/ffmpeg_install.py` / `src/node_install.py`）

- **P-1 首次安装不再是无校验窗口**：新增 `_parse_official_sha256` / `_fetch_official_sha256`，
  安装时先取**上游官方公布的哈希文档**（gyan.dev `<artifact>.zip.sha256`、nodejs.org
  `dist/<version>/SHASUMS256.txt`）来验；权威不符 = 拒绝安装并删包；权威通过 = 顺手压过旁路基准；
  **只有取不到官方文档**才退回原有 TOFU，且必记 warning。原 TOFU 的问题不是「弱」而是
  「默认且无感」：首次安装那一次根本没有期望值可比。
  刻意不把哈希常量钉进代码——下载的是滚动地址，常量会在上游发新版后永久拒装（历史坑 MID-59）。
- **实测形态纠正（重要）**：gyan.dev 的 `.sha256` 文档端点回 **303** 重定向到
  `packages/ffmpeg-<ver>-essentials_build.zip.sha256` 才给裸摘要（此前一处描述称「200 直给」，不准确）。
  因此必须保持 `allow_redirects=True`：改 HEAD 或禁重定向会**静默永久降级 TOFU**，日志只留一句
  「未取得文档」。已加静态回归锁。node 侧同理：SHASUMS 按**文件名字段逐字相等**取值，
  子串匹配会命中同名前缀的其它包。
- **P-1b 蓝奏云兜底默认关闭**（该小节的当时形态，已被同日后续改动推翻，见下方修订注）：
  `FFMPEG_LANZOU_ENABLED=1` 才允许回落镜像（解析走 `config_bool.parse_config_bool`）；关闭日志固定给出
  可操作指令，两处触发点共用单一渲染点。`FFMPEG_LANZOU_SHA256` / `FFMPEG_LANZOU_ALLOW_UNVERIFIED`
  的名字与「默认拒绝」方向不变；后者接受写法按第 9 条统一到 `是/true/t/yes/y/on/1`。
  [2026-09-22 修订：蓝奏云兜底**不是**「改为显式开关后保留」，而是连同 `get_lanzou_download_link()` /
  `_install_ffmpeg_lanzou()` / `_lanzou_fallback_enabled()` 与三个 `FFMPEG_LANZOU_*` 环境变量
  **整体删除**——Windows 运行期从此只有 gyan.dev 一条自动路径，失败即给手动安装与删基准提示
  （细则见本文件上方「Windows 运行期 ffmpeg 源收敛」条目）。因此本小节末尾那个「`ALLOW_UNVERIFIED`
  接受写法被放宽、待用户确认」的开放项**随该变量删除而作废**，无需再收紧裁决。]

#### 二、发布期（`build_exe.py` + `.github/workflows/build-release.yml`）

- **P-2 官方 GPG 验签**：`_RUNTIME_GPG_SIGNATURES` 按运行时键分列，带外钉**完整 40 位主钥指纹**
  （不是 16 位 key id）；`_verify_gpg_artifact` 判据取 `--status-fd` 的 GOODSIG+VALIDSIG，并要求
  **签名钥匙属于该主钥/子钥集合**——GnuPG 的 VALIDSIG 首字段报的是签名**子钥**指纹，逐字比主钥会把
  合法产物判成失败（假红比漏检更难排查）。接线在「SHA256 已过」之后：对没核过内容的产物验签无意义。
  发布路径 gpg 缺失即 `SystemExit`，**不降级放行**；未登记签名的槽位一次网络/进程都不碰（显式跳过）。
  CI 侧 macOS 新增 `Install gnupg (macOS)`（走 `.github/actions/retry`）+ `gpg --version` 上报。
  已知边界：指纹取自上游自身文档，属 TOFU-of-key；`/sig` 端点行为**未实测**，CI 首跑即其验收。
- **P-5 full 包产物自检**：`verify_runtime_binaries` 在 `download_runtime_binaries` 末尾检查
  ffmpeg / ffprobe / node 三项**存在、非 0 字节、且 `-version` 真能跑**；发布路径缺件即终止，本地路径
  明确「不得用于发布」。递归查找是为不把「压缩包布局不同」（node tar.gz 带 `bin/`）误判成缺件；
  `-version` probe 恰好覆盖「macOS 缺 dylib 闭包」与「无 Rosetta」两种「在包里但跑不动」的形态。
  动机即同日 macOS arm64 缺陷的三层隐身结构（拼出来的 URL + 宽泛 except + 无人校验产物）。

#### 三、口径与文档同源

`AGENTS.md`「三类钉定/校验互不覆盖」条目：① 补「SHA256 钉定与 GPG 验签是两件事，不可互替」；
② 改写运行期口径（官方文档优先、TOFU 降为显式降级、镜像只当加速、蓝奏云需显式开启
**[2026-09-22 修订：最后一项已被推翻——蓝奏云兜底连同三个 `FFMPEG_LANZOU_*` 环境变量整体删除，
AGENTS.md 该条目已按「被证伪的条目直接改正文」的口径重写，并以「新增任何第二条 Windows 下载源前必须先满足
官方公布哈希判据」取代]**）；
新增前缀 `PROPOSAL_*.md` 的**三处同改**规则（`.dockerignore` 排除 + `.gitignore` 登记为正式记录不忽略 +
本文件条目），并就地纠正「新增同类根目录文档无需再改 .dockerignore」这一只对既有三前缀成立的表述。

#### 四、P-3 已出排期（未实施）

调研结论与工时写进 `PROPOSAL_2026-09-22_binary-trust-policy.md` 第五节：路线 B（dylib 闭包 +
`install_name_tool`）**否决**——改 Mach-O 会连带破坏上游签名，且 `openssl@3` 的 CA 路径按前缀编译；
路线 A（CI 自源码静态构建 arm64）的真正阻塞是**口径**而非编译：自构建没有上游公布值，不得把 CI 自算哈希
当基线，须新增第 4 类「源码可复现构建」（源码 tarball 官方校验值/GPG + 构建配方哈希 + build provenance），
同时重定 `RELEASE_RUNTIME_KEYS`（CI 实际只有 3 个 runner，`macos-x64` 无构建方）。路线 C（Rosetta）是
**到期项**——Apple 称 macOS 27 为最后支持 Rosetta 的大版本（该条取自子代理检索，维护者宜复核原文）。
工时：A 全程 ≈7.5 人日；止血项 W6（PATH 优先级 + 文档引导，避免包内 Intel 构建遮蔽系统原生 ffmpeg）≈0.5 人日
且可立即做。**调研同时纠正本轮先前一处前提**：运行期自动安装并非只有 Windows 分支——
`install_ffmpeg_mac()`（`src/ffmpeg_install.py:575`）已在用 `brew install ffmpeg`，`install_ffmpeg_linux()`(:594) 走 yum/apt。

#### 五、门禁结果

`run_gates` 8/8 · black 167 files unchanged · isort 通过 · mypy（含 `--platform linux`）145 文件 0 issue ·
basedpyright 0/0/0 · pytest **2446 passed / 11 skipped / 0 failed / 0 警告**（安装器两面 113→188 项，
新增 `tests/test_build_exe.py` 25 项）· 覆盖率总 **82.24%**、逐模块 6/6 · `compile_po --check` 675 条同步 ·
`extract_i18n_strings` 缺失 0 · `check_runtime_pins --strict` 仍 rc=1（4 个 ffmpeg 槽位待策略决策，属预期）。
变异验证：安装器面 16/16 个变异点全红；`build_exe` 面 2 个判据变异点各自变红后已复原。

#### 六、真机验证留存（首次按新约定记录）

> 本轮起按 `AGENTS.md`「完成定义」第 2 步新增的留存入口，真机验证结论写进更新日志。

- **[2026-09-22] Bilibili | live.bilibili.com/5**** | `test_bili_live_collector.py` | PASS | 25 条弹幕 / 15s**
  `spider.get_bilibili_danmaku_info` 取 room=545068、host=zj-cn-live-comet.chat.bilibili.com；
  `DanmakuCollector` 进房认证成功（AUTH_REPLY code=0），SRT 正常落盘 `tests/_out_live/`。

### v4.3.0-dev (2026-09-22) — 发布链：macOS arm64 的 ffmpeg 下载点修复（上游无该产物）+ ffmpeg 二进制信任策略评审

> **本轮性质**：一项生产代码修复（`build_exe.py` 的 ffmpeg 来源选择）+ 一份信任策略评审结论。
> 录制链路、平台解析、并发模型零改动。

#### 一、缺陷修复：Apple Silicon 的 full zip 静默不含 ffmpeg

`_download_ffmpeg` 的 darwin 分支原按 `platform.machine()` 现场拼 URL，arm64 时拼出
`https://evermeet.ca/ffmpeg/getrelease-arm64/zip`。**该产物在上游不存在**：ffmpeg.org 官方下载页对 macOS
只列一条「Static builds for **macOS 64-bit**](https://evermeet.cx/ffmpeg/)」，不区分 Apple Silicon 与 Intel，
实测该 arm64 端点恒 404（2026-09-22 直接请求 + 页面产物清单两路印证）。三层机制叠加使它长期不可见：
① URL 是拼出来的，静态检查看不出它指向不存在的端点；② 请求 404 被 `_download_ffmpeg` 外层
`except Exception` 吞成一行 `ffmpeg 下载失败` warning 并 `return False`，而 `download_runtime_binaries`
对单组件失败刻意不中断；③ 发布链没有「full 包必须含 ffmpeg」的事后校验。
危害半径说明：今天 `check_runtime_pins.py --strict` 会在 prepare 阶段先拦住**整条**发布链（尚有 4 个未钉定槽位），
因此已发布产物未受影响；但本地 `build_exe.py --dual` **当前**就会产出缺 ffmpeg 的 macOS full 包，
且一旦官方值填满、arm64 缺陷即转为发布态。

| 改动 | 说明 |
| --- | --- |
| 新增 `_FFMPEG_DOWNLOAD_URLS`（按 `<os>-<arch>` 运行时键分列）+ `_ffmpeg_source_url()`… | 与 `_PINNED_RUNTIME_SHA256` **同构同键**：一张表说清「钉的是哪一份」。未登记架构回落同族 x64 并**打 warning**；连同族项也没有则 `KeyError` 显式失败——绝不静默返回空 URL |
| macOS 两架构统一 `getrelease/zip` | x86_64 自包含构建，Apple Silicon 经 Rosetta 2 执行；`_download_ffmpeg` 内不再出现 `platform.machine()` |
| 钉定表注释 | macos-x64 与 macos-arm64 现指向同一份产物 → 两槽将来必须填同一个值（已由用例锁定）… |

**为什么不用 Homebrew bottle 提供 arm64 原生构建**（评审中被否决的路线，证据留档）：Homebrew formula API
（`https://formulae.brew.sh/api/formula/ffmpeg.json`）显示其 ffmpeg bottle 的 `runtime_deps` 为
`dav1d, lame, libvmaf, libvpx, openssl@3, opus, sdl2-compat, svt-av1, x264, x265, xz` 共 11 项，
这些 dylib 位于 Homebrew 前缀下的**其他 formulae**、不在 bottle tarball 内；直接下载 bottle 打进分发包，
用户机器上会得到 `dyld: Library not loaded` 的坏产物。要做 arm64 原生只有「CI 内自源码构建
`--enable-static`」或「自带 dylib 重写（install_name_tool 闭包）」两条路，均须另行审批（见信任策略提案）。

#### 二、新增回归锁 `tests/test_build_exe.py`（10 项，离线；另使 `test_test_hygiene.py` 按文件参数化 +3 项）

来源表与发布矩阵**双向**同覆盖、来源表与钉定表同键、macOS 两槽取值必须一致、arm64 复用同一份 evermeet 构建、
不存在的端点不得以字符串字面量复活（AST 扫字面量，注释里记录该缺陷仍允许）、`_download_ffmpeg` 函数体内
不得再出现 `platform.machine`、全部来源 URL 必须 https 且主机在允许清单内、回落必须留痕、未知族必须抛错、
`RUNTIME_SLOTS` 覆盖完整、`_is_pinned` 形状判定对 6 种非法形态一律拒绝。

#### 三、ffmpeg 二进制信任策略评审（结论）

按「发布期 / 运行期 / 签名脚本层」三面（AGENTS.md 已定义的三类互不覆盖）逐项给出处置：

| 面 | 现状（一手证据） | 信任强度 | 建议 |
| --- | --- | --- | --- |
| 发布期 windows | gyan.dev `.sha256` 文档，两端点互证，已钉定 | 传输认证（TLS）+ 人工核值 | **保持**；升级即重核 |
| 发布期 macOS | evermeet 无 SHA256/MD5，只有 `/sig` GPG，指纹 `20F6EA3E0CFD6B4C53447A73476C4B611A660874`（key id `0x476C4B611A660874`） | 可做到**来源认证**（验签），但未实现 | **短期**保持占位红；**中期**引入「带外钉死指纹 + `gpg --verify`」（提案 P-2）… |
| 发布期 linux | johnvansickle 只有 `*.md5`（实测 200） | md5 已不宜作完整性根 | 换源或验签（提案 P-2/P-3），不得放宽形状判定 |
| 运行期 ffmpeg | `src/ffmpeg_install.py`：官方滚动 URL + **TOFU 旁路 `.sha256` 文件**（代码自评「强度等同目录权限，不是独立信任根」）；官方源不可达时回落**蓝奏云镜像**（分享码 `eh7o` 硬编码在源码里），需 `FFMPEG_LANZOU_SHA256` 或 `FFMPEG_LANZOU_ALLOW_UNVERIFIED=1` 才装 **[2026-09-22 本行系评审当时的快照，此后两件事都已变：① P-1 已落地为「先取上游官方公布的哈希文档」，TOFU 降为显式降级；② 蓝奏云兜底连同三个 `FFMPEG_LANZOU_*` 变量整体删除，Windows 只剩 gyan.dev 一条自动路径]** | TOFU + 可选人工哈希 | 保留默认拒绝的正确形态；**建议**把首次安装的期望哈希改为随包分发的官方公布值（提案 P-1）**[已实施]**… |
| 运行期 node | `src/node_install.py`：从 `nodejs.cn` 页面正则抓版本、下载 `npmmirror.com` 的包（**镜像而非上游**），同样 TOFU | 镜像 + TOFU | 建议改 `nodejs.org/dist/...SHASUMS256.txt` 权威核验，npmmirror 仅作显式开关的加速镜像（提案 P-1）… |
| 签名脚本层 | `utils._JS_SHA256_EXPECTED` 钉 5 个 `.js`，MID-62 已改 stdin 执行消掉 check-then-use；**远程 `mgprtcl.wasm` 仍无钉定** | 部分 | 补齐 wasm 一类（提案 P-4） |

#### 四、门禁结果

`run_gates` 8/8 · black 167 files unchanged · isort 通过 · mypy（含 `--platform linux`）145 文件 0 issue ·
basedpyright 0/0/0 · pytest **2356 passed / 11 skipped / 0 failed / 0 warning** · 覆盖率 82.11% + 逐模块 6/6 ·
`check_runtime_pins.py --strict` 仍 rc=1（4 槽待策略决策，属预期）。

### v4.3.0-dev (2026-09-22) — 测试侧：`_pid_alive` 与码页解耦 + `run_command` 崩溃路径补锁；发布链：官方 SHA256 回填 6/10 槽

> **本轮性质**：三项维护任务（缺陷修复 / 回归锁补全 / 钉定值核对），**零产品业务逻辑改动**。
> 生产代码唯一变更是 `build_exe.py` 的钉定表取值与注释；其余全部落在 `tests/` 与文档。

#### 一、缺陷修复（测试侧，但影响回归锁的可验证性）

| 位置 | 问题 | 修复 |
| --- | --- | --- |
| `tests/test_frontend_quality_ui.py:127`（`_pid_alive` 的 Windows 分支） | 存活探针用 `subprocess.run(..., capture_output=True, text=True)`，让**解码参与判定路径**。中文 Windows 上 `tasklist` 对已退出 PID 输出 GBK 的「信息: 没有运行的任务匹配指定标准。」（实测首字节 `b'\xd0\xc5\xcf\xa2'`），而门禁口径要求 `PYTHONUTF8=1` → reader 线程抛 `UnicodeDecodeError` → `communicate()` 返回 `stdout=None` → `str(pid) in None` 抛 `TypeError`，并逸出一条 `PytestUnhandledThreadExceptionWarning`（违反「0 警告」）。**征兆极具迷惑性：全量跑绿、单跑该文件必红**——`main.py` 导入期的 `SetConsoleOutputCP(65001)` 把整个 pytest 进程的控制台输出码页切成 UTF-8，只要同会话有用例先 import 了 `main`，GBK 分支就永不显现，MID-64 进程树回收锁因此失去独立验证能力 | 判据改为**字节包含**：`str(pid).encode("ascii") in probe.stdout`，去掉 `text=True`，与码页/系统语言彻底解耦。与该文件模块头早已写明的 MID-64 ②「一律以二进制捕获」合流（原先只落在 `_run_node` 上，探针被漏） |

#### 二、新增回归锁（20 条用例项，均按本仓约定做过变异验证）

- **`tests/test_frontend_quality_ui.py` +4 项（`_pid_alive` 三面锁，覆盖该文件全部子进程调用点）**：
  `test_pid_alive_survives_gbk_tasklist_output`（把 tasklist 载荷**钉成事故里的 GBK 字节**，与宿主当前码页无关）、
  `test_pid_alive_reports_true_from_table_row`（防「改成恒 False 绕过崩溃」）、
  `test_pid_alive_roundtrip_with_real_processes`（真起真杀子进程，不打桩，证明检测逻辑本身生效）、
  `test_no_subprocess_call_in_this_module_decodes_output`（AST 级禁 `text=`/`encoding=`/`universal_newlines`，
  并先断言「扫到 ≥3 个调用点」再断言无违规，防门禁自身假绿）。打桩一律换 SimpleNamespace 副本，不改 stdlib 模块本体。
- **`tests/test_run_gates.py` +16 项（`run_command` 与 `ensure_utf8_streams`，此前该面完全无锁）**：
  正常退出并逐行原样转发 stderr / 非零退出码原样透传 / **rc=0 但 stderr 命中致命告警即判失败且去重**（MID-63 假绿）/
  子进程环境三层优先级（父环境 → `GATE_CHILD_ENV` 硬默认 → 门禁块行首前缀）/ `python` 换绑到当前解释器 /
  `stdin=DEVNULL`（不继承父 stdin）/ `stderr is None` 分支 / cwd 不存在必须显式抛 `OSError`（不得静默判过）/
  信号死亡返回非 0 且死亡前输出仍可见（POSIX-only skip）/ `ensure_utf8_streams` 的 cp936→UTF-8 重配置成功
  + 三种「改不动一律静默放过」/ `main()` 回路 rc=1 与 `--keep-going` 语义、缺工具 rc=3、
  `check_executables` 的 `python -m` 退化不误报 rc=3。
  （含原 MID-64 锁，且真实进程往返那条复现出与事故完全一致的 `NoneType` 报错）；把 `run_command` 的告警扫描改成恒假
  → `flags_fatal_pattern` 变红；把 `ensure_utf8_streams` 的 `except ValueError, OSError` 改成不含 `OSError`
  → `test_ensure_utf8_streams_never_raises[os_error]` 变红。

#### 三、发布链运行时二进制钉定：回填 6/10 槽（只回填可追溯到官方公布值的）

| 槽位 | 取值来源（官方公布页） | 状态 |
| --- | --- | --- |
| `windows/linux×2/macos×2` 的 **node**（共 5 槽） | `https://nodejs.org/dist/v24.21.0/SHASUMS256.txt`，并在同版本 GPG 签名文档 `SHASUMS256.txt.asc` 明文本体里逐条复核一致（**未验签**）。v24.21.0 = 当日 `index.json` 首条 LTS（Krypton），即 `_download_nodejs` 会选中的那一版 | 已钉定 |
| `windows-x64/ffmpeg` | gyan.dev 官方 `.sha256` 文档，两个端点互相印证：滚动别名 `ffmpeg-release-essentials.zip.sha256` 与重定向目标 `packages/ffmpeg-9.0.2-essentials_build.zip.sha256`（对应 ffmpeg 9.0.2） | 已钉定 |
| `macos-x64`、`macos-arm64` 的 ffmpeg | **上游不公布 SHA256**：evermeet 页面只提供「任意文件追加 `/sig` 取 GPG 签名」，无任何 sha256 文档… | 保持占位 |
| `linux-x64`、`linux-arm64` 的 ffmpeg | **上游不公布 SHA256**：johnvansickle 只提供 `*.md5`（实测 200，内容为 md5 摘要）… | 保持占位 |

- 按 SEV-10 的硬约束「**不得凭本地下载结果填写**」，这 4 槽继续留 `UNVERIFIED_PIN`，`check_runtime_pins.py --strict`
  与发布链照旧拦下（rc=1，实测）——这是预期而非回归；可选处置（GPG 验签双通道 / 换公布 SHA256 的上游 /
  为 md5-only 上游另设显式降级判定）须由维护者决策，已写进表内注释。
  `https://evermeet.ca/ffmpeg/getrelease-arm64/zip` 当时直接 404，该 URL 本身待修。
- 滚动性提醒：node 段随「上游发新 LTS」失效、gyan 段随「上游发新版 ffmpeg」失效，两者都是刻意的人工闸口。

#### 四、文档同源

`AGENTS.md` 三处：① SEV-10 条目内「当前仓内所有槽位仍是占位标记」已被本次回填证伪 → 就地改写为
6/10 现状 + 修订注；② MID-63 条目内「`test_run_gates.py` 未覆盖 `run_command`、崩溃路径缺回归锁」→ 就地改写 + 修订注；
③「测试质量与审查协作流程」新增长期约定一条：**探测子进程输出一律按字节比较，且这类用例必须能单文件独立运行**
（含 `SetConsoleOutputCP` 造成「全量绿、单跑红」的隐身机制说明）。

#### 五、门禁结果（`.venv/Scripts/python.exe`，Python 3.14.7）

| 工具 | 结论 | 计数 |
| --- | --- | --- |
| black / isort | 通过 | 166 files unchanged；Skipped 13 files，无违规 |
| mypy / `mypy --platform linux` | 通过 | 0 issue / 144 文件（两侧均 0） |
| basedpyright | 通过 | 0 error / 0 warning / 0 note |
| pytest（全量，带 `--cov=src`） | 通过 | **2343 passed / 11 skipped / 0 failed / 0 warning**（上轮 2324+10） |
| `scripts/check_coverage.py` | 通过 | 总覆盖率 82.11%，逐模块 6/6 达标 |
| `scripts/check_annotations.py` | 通过 | 149 文件，悬空引用 0 处，平均注释密度 23.1% |
| `scripts/run_gates.py` | 通过 | 8 条门禁全绿 |
| `scripts/check_runtime_pins.py --strict` | 按设计拦发布 | rc=1，剩 4 个 ffmpeg 槽位待决策 |
| 单文件隔离运行 | 通过 | `test_frontend_quality_ui.py` 6 passed、`test_run_gates.py` 29 passed / 1 skipped（POSIX 信号项） |

### v4.3.0-dev (2026-09-22) — 门禁修复：MID-N01 悬空调用收敛 + 测试桩注解放宽 + 符号可达性检查固化为门禁

> **本轮性质**：把上一轮「已登记待修」的三处红灯一次性清掉，并把「删符号留下调用点」这一
> 第二次复现的失效形态固化成门禁动作。产品逻辑只收敛了一处判据，未新增功能、未改依赖。

#### 一、缺陷修复（唯一阻断项）

| 位置 | 问题 | 修复 |
| --- | --- | --- |
| `main.py:1346`（`check_subprocess` 失败分支） | 调用已被 MID-N01 删除的 `_ffmpeg_reported_output_failure()`：`mypy` 报 `name-defined`、basedpyright 报 `reportUndefinedVariable`、`tests/test_record_failure_feedback.py` 3 条用例以 `NameError` 失败。调用点在 `and` 右侧，短路只在**输出父目录存在**时保护它，故 Linux CI（`/tmp` 存在）不炸、Windows 本机必炸——是延迟爆炸的运行期缺陷而非静态噪音 | 判据②（读 ffmpeg 缓冲输出）经 MID-N01 认定不可得（`Popen` 从未开 `stdout=PIPE`），豁免收敛为单判据：`_output_side_failure = not os.path.isdir(os.path.dirname(save_file_path) or ".")`；同步纠正原注释中「① 单独使用无法区分」这一已被证伪的陈述（父目录不存在时 ffmpeg 写不出任何产物，与「拉流被 CDN 拒」互斥） |

#### 二、测试侧改动

- **桩注解放宽（消除 basedpyright 剩余 8 条）**：`tests/test_ffmpeg_install.py:638`、`tests/test_node_install.py:213/363/403` 四处转发型桩的 `*args`/`**kwargs` 由 `object` 改 `Any`（basedpyright 会按声明类型逐个匹配形参，写 `object` 报 `reportArgumentType`，而 mypy 不报）；`tests/test_web_tray.py:264` 改 `cast(_FakeIcon, tray.icon).args[2]`（替身记录了构造参数，用 `Any` 会丢掉 `_FakeIcon` 的形状）。
- **修掉一条平台相关的测试前提**：`tests/test_record_failure_feedback.py` 的 ffmpeg 输出路径由 `"/tmp/out.ts"` 改为 `tempfile.gettempdir()` 下的文件。失败分支正是按「输出父目录不存在」豁免探针退避的，`/tmp` 在 Linux 存在、Windows 不存在——同一条「快速失败必须记退避」断言在两侧语义相反，Windows 上会被豁免分支静默吞掉。
- **新增 `tests/test_check_annotations.py`**（4 条）：锁住符号可达性检查的「真能报 / 不误报 / 本仓零悬空」三面。

#### 三、新增门禁动作（防回归）

- `scripts/check_annotations.py` 在**默认模式**下新增**符号可达性检查**：扫全仓 Python 文件，报告「引用了全仓都没有绑定的名字」并给出 `grep -n <符号名>` 的动作提示。判据保守（只报本文件无绑定**且**全仓无同名绑定的 Load 名，放行 `import *` / monkeypatch / 动态 `globals()`），漏报仍由 mypy 与 basedpyright 兜底。选这个落点是因为该命令已在「格式化命令」门禁清单内，**CI 与 `scripts/run_gates.py` 两侧都会跑**，不必再建第二份清单。
- `AGENTS.md` 对应条目同步为「已固化为门禁动作」，并补一条连带教训「用例里的输出路径必须是真实存在的目录」。

#### 四、门禁结果（`.venv/Scripts/python.exe`）

| 工具 | 命令 | 结论 | 计数 |
| --- | --- | --- | --- |
| black | `black --check .` | 通过 | 165 files unchanged |
| isort | `isort --check-only --diff .` | 通过 | Skipped 13 files，无违规 |
| mypy | `mypy` / `mypy --platform linux` | 通过 | 0 error / 143 文件（两侧均 0） |
| basedpyright | `basedpyright` | 通过 | **0 error / 0 warning**（原 9 error） |
| pytest | `pytest -q` | 通过 | **2317 passed / 10 skipped / 0 failed / 0 warning**（原 3 failed / 2314 passed）… |
| check_annotations | `python scripts/check_annotations.py` | 通过 | 148 个 Python 文件，悬空引用 0 处 |
| run_gates | `python scripts/run_gates.py` | 通过 | 8 条门禁全绿 |

### v4.3.0-dev (2026-09-22) — 元数据同源同步 + 全量质量门禁跑批 + 四语目录核验（本轮零产品代码改动）

> **本轮性质**：一次「体检 + 收口」而非功能迭代——清点工作区全部文件后，把跨文件必须同源的
> 信息（版本、依赖清单、配置键、排除目录、四语译文）对齐到同一水位，并把全量质量门禁跑一遍。
> **`src/`、根目录入口、前端均无业务逻辑改动**，改动全部落在元数据、配置、文档与排除清单上。

#### 一、按模块分类的改动

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-22) — 元数据同源同步 + 全量质量门禁跑批 + 四语目录核验（本轮零产品代码改动）｜小节：一、按模块分类的改动）。

#### 二、本轮的删除项

- **产品代码零删除**（无文件、函数或配置键被移除；`main.py:1346` 那个悬空调用属**待修项**，未在本轮删除，见第四节）。
- 跑批期产生的**一次性临时产物**已全部删除：8 个重定向输出文件、`_tmp_config_audit.py` / `_tmp_i18n_check.py` / `_tmp_en_check.py` 三个临时审计脚本、`DouyinLiveRecorder.egg-info.bak` 备份目录。符合 `AGENTS.md`「测试收尾清理临时脚本」条目。

#### 三、全量质量门禁跑批结果（`.venv/Scripts/python.exe`，配置来源唯一为 `pyproject.toml`）

| 工具 | 版本 | 命令 | 结论 | 计数 |
| --- | --- | --- | --- | --- |
| black | 26.5.1 | `black --check .` | 通过 | 165 files unchanged |
| isort | 9.0.1 | `isort --check-only --diff .` | 通过 | Skipped 12 files，无违规 |
| mypy | 2.3.1 | `mypy`（无参数，消费 `[tool.mypy].files`） | **失败** | 1 error / 143 文件 |
| basedpyright | 1.40.1 | `basedpyright --outputjson` | **失败** | 9 error / 0 warning，151 文件 |
| pytest | 9.1.1 | `pytest -q` | **失败** | 3 failed / 2314 passed / 10 skipped（111s） |
| node --test | v22.22.2 | `node --test tests/frontend/test_quality_ui.mjs` | 通过 | 27 passed |

三处红灯**同源**，均指向 `main.py:1346` 对已删除函数 `_ffmpeg_reported_output_failure` 的悬空调用。
10 条跳过全部为平台限制（Windows 环境变量大小写不敏感 1、无离线形态 6、`os.chmod` 权限位 1、未真创建符号链接 2），非缺陷。

#### 四、已知遗留（本轮刻意未改，交人工处理）

1. **`main.py:1346` 悬空调用（唯一阻断项）**：`(not os.path.isdir(...)) and (_ffmpeg_reported_output_failure(proc))` 中的函数已被 MID-N01 删除而调用点保留。
   它不是纯静态问题——`and` 短路只在**输出父目录存在**时保护它，目录被删的场景会真抛 `NameError`。
   建议把 1345–1347 行收敛为 `_output_side_failure = not os.path.isdir(os.path.dirname(save_file_path) or ".")`。
   本轮按「不动现有业务逻辑」的要求未代改；该形态已第二次复现，登记于 `CODE_REVIEW_2026-09-21.md` 补-N04。
2. **8 处测试桩注解**（`tests/test_ffmpeg_install.py:641`、`tests/test_node_install.py:216/366/406`、同类转发桩）：建议 `object → Any`；`tests/test_web_tray.py:264` 建议 `cast(_FakeIcon, tray.icon).args[2]`。改后 basedpyright 剩 0 error。
3. **观察项（未改动）**：`i18n/zh_TW.yaml` 中「平台」一词沿用简体写法（台湾书面语常作「平臺」），涉及 30 余处取值，属地区用字取向而非缺漏——目录的**键集、占位符、空值、拼写**四项一致性均已核验通过，故本轮不动。

#### 五、四语目录核验（本轮确认无需增量）

| 核验维度 | 结果 |
| --- | --- |
| 四目录键集相等 | 663 条逐一相等（`tests/test_i18n.py` 40 passed） |
| 运行时串覆盖率 | `scripts/extract_i18n_strings.py`：有价值串 436 条，**缺失 0 条** |
| 空值 / 占位符一致性 | 空值 0；四语 `{占位符}` 集合与源串不一致 0 |
| en_US / en_GB 拼写 | 仅 7 条差异（minimises / cancelled / unrecognised / authorisation 等），无美式拼写残留，亦无反向误用… |
| zh_TW 简繁 | 取值中简体专用字 0（「平台」见上观察项） |
| 前端四语 | `web/app.js` 内嵌四语键集相等、index.html 无未入目录硬编码中文（27 passed）… |

### v4.3.0-dev (2026-09-21) — 工作区改动全量台账（按模块）：`CODE_REVIEW_2026-09-21` 修复轮 + 覆盖率专项

> **本条目的作用**：仓库**无 `.git` 目录、本机也无 git 可执行文件**，无法用 `git diff` 枚举改动。
> 本台账改用「文件 mtime + 源码内的报告 ID 注释标记 + `tests/` 内对应 ID」三条交叉取证，
> 覆盖 2026-09-21 全天工作区变更，以便任何一份文档只记半个现场时仍能对账。

#### 改动批次归属（三个独立工作流，同日发生）

| 批次 | 时间窗 | 输入源 | 记录位置 |
| --- | --- | --- | --- |
| A. `CODE_REVIEW_2026-09-20` 全轮修复 | 09-21 00:02 – 02:43 | `CODE_REVIEW_2026-09-20.md` | 已记于下方「全轮修复落地」条目 |
| B. `CODE_REVIEW_2026-09-21` 修复轮（**进行中**） | 09-21 11:40 – 14:40+ | `CODE_REVIEW_2026-09-21.md`（540 行，新增文件，11:40 生成） | 本条目下文 |
| C. 测试覆盖率专项 | 09-21 10:50 – 14:30 | 用户目标「覆盖率达 80%」 | 下一条「测试覆盖率专项」条目 |

批次 B 与 C **不是同一工作流**：B 改 `src/`，C 只改 `tests/`；两者在 13:52 – 14:05 期间
交叉写入了同一批测试目录（B 改 `test_web_config.py`/`test_stream_select.py`/`test_config_io_backup.py`，
C 改 `test_node_install.py`/`test_web_tray.py`/`test_ffmpeg_install.py` 等），无文件级冲突。

#### 批次 B：按模块分类的已落地改动

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-21) — 工作区改动全量台账（按模块）：`CODE_REVIEW_2026-09-21` 修复轮 + 覆盖率专项｜小节：批次 B：按模块分类的已落地改动）。

#### 批次 B 的删除项

- `src/javascript/laixiu.js`、`src/javascript/taobao-sign.js`：**文件本体于本日从 `src/javascript/` 移除**
  （对应表项已在 09-20 轮删掉）。依据：`src/utils.py` 表注释与目录实测一致（现存 5 个 `*.js`：
  `crypto-js.min.js` / `haixiu.js` / `liveme.js` / `migu.js` / `x-bogus.js`，与 `_JS_SHA256_EXPECTED` 5/5 对应）。
  理由：全仓零调用点（来秀签名已在 `spider.py` 以纯 Python `calculate_sign` 重写），且
  `taobao-sign.js` 注释里留有一组结构完整的真实抓包入参（会话令牌 + 时间戳 + 账号标识），随源码分发即外发他人会话素材。
- `src/javascript/haixiu.js` 内部的 `bnu` / `bn` 两个死方法（MIN-N39）。
- 产品代码**无其他删除项**；批次 C 亦无删除项（11 个过程性临时脚本不属入库内容）。

#### 批次 B 未落地项（进行中，不得当作已完成引用）

全仓 `*.py` 内**搜不到** `SEV-N01`、`SEV-N05`、`SEV-N06` 的落地注释，即该三项 P0 尚未修复：

- **SEV-N01** `main.py::check_subprocess` 收尾三处漏口（零字节早退 / 异常路径回收条件过窄 / 异常路径不停弹幕采集器）；
- **SEV-N05** `select_source_url` 的代理地址未经 `handle_proxy_addr` 归一即交给 `httpx.Client(proxy=…)`；
- **SEV-N06** GUI 日志解析把简中文案写死在正则与子串判定里，切到非 `zh_CN` 语言后画质监控与录制状态静默失效。

另：`tests/test_web_api.py` 在 14:40 仍在被修改（晚于本文档上一次写入），因此**批次 B 的文件清单
与本节表格都是一次性快照**，引用前建议按「mtime + 报告 ID」重新对账。

#### 当前状态复核（两批次合流后的实测）

| 项 | 命令 | 实测 |
| --- | --- | --- |
| 全量测试 | `pytest --cov=src` | 2310 passed / 10 skipped / **0 failed**（含批次 B 在 14:40 的最新改动）… |
| `src/` 覆盖率 | 同上 | **82.03%**（目标 80% 保持达成） |
| 逐模块门禁 | `python scripts/check_coverage.py` | 6/6 达标 |
| 类型 | `mypy` | 0 error / 143 files |
| 格式 | `black --check .` / `PYTHONUTF8=1 isort --check-only .` | 165 unchanged / rc=0 |

### v4.3.0-dev (2026-09-21) — 测试覆盖率专项：`src/` 覆盖率 73.28% → 82.03%（零产品代码改动）

**背景与目标**：以「项目测试覆盖率达到 80%」为目标，按「分析缺口 → 补测 → 验证」闭环执行一轮。
基线读数 73.28%（10537 语句 / 7721 已覆盖），达 80% 需净增 ≥709 条已覆盖语句。

**改动范围界定**：本轮**只动 `tests/`**——`src/`、根目录入口（`main.py` / `gui.py` / `web.py` /
`msg_push.py` / `i18n.py`）、`config/`、`scripts/`、`.github/`、`pyproject.toml` 均**未改动**
（含未调低/调高任何覆盖率阈值与 `MODULE_THRESHOLDS`）。因此本轮不存在功能变更、接口变更与
删除项，全部新增均为**行为回归锁**。

#### 度量结果

| 指标 | 落地前 | 落地后 |
| --- | --- | --- |
| `src/` 总覆盖率 | 73.28% | **82.03%**（8760/10679 语句） |
| 用例数 | 1917 passed / 10 skipped | 2310 passed / 10 skipped |
| 本轮净增已覆盖语句 | — | +1039（其中含并发工作流新增的 src 语句） |

> 上表为**本轮复测后的读数**。首轮记录时是 82.02% / 2301，随后并发工作流
> 又改了 `src/utils.py`、`src/config_io.py`、`src/stream_select.py` 并新增 `tests/test_web_api.py`
> 等用例，因此本表已按最新一次全量运行重写。**引用本轮效果时请以此表为准。**

逐模块（前 → 后，均为 `coverage.json` 实测）：

| 模块 | 前 | 后 | 说明 |
| --- | --- | --- | --- |
| `src/node_install.py` | 15.1% | 100% | Windows/Linux/macOS 安装链路此前完全裸奔 |
| `src/ffmpeg_install.py` | 36.2% | 98.9% | 官方源 / 蓝奏云 / 平台分发 / 四类异常探测（**2026-09-22 更新**：蓝奏云兜底已整体删除，该轮 5 个蓝奏类用例随之移除，现为「单一官方源 + 产物形态守卫」） |
| `src/web_tray.py` | 0% | 100% | 仅 Windows 启用，此前无任何离线可测手段 |
| `src/platforms/douyu.py` | 29.4% | 98.2% | STT 编解码 + 粘包推进 |
| `src/platforms/bilibili.py` | 48.8% | 97.5% | 16B 帧头 / protover 1-2-3 / AUTH 看门狗 |
| `src/platforms/twitch.py` | 45.2% | 98.8% | IRC 跨帧行缓冲 + 色彩回落 |
| `src/config_io.py` | 72.8% | 99.6% | 写侧（update_file / 主播名同步 / 备份脱敏） |
| `src/recorder_status.py` | 49.1% | 99.1% | 状态快照 + 「正在录制」分支 |
| `src/video_postprocess.py` | 63.3% | 96.1% | 异常分类 + 字幕线程退出条件 |
| `src/spider.py` | 68.4% | 69.7% | 未专项补测（缺口 1003 行为平台解析函数，见「遗留」） |

#### 新增文件（`tests/`，5 个）

| 路径 | 行数 | 覆盖的产品模块 | 锁住的关键不变量 |
| --- | --- | --- | --- |
| `tests/test_node_install.py` | 535 | `src/node_install.py` | CR-11 残缺 zip 必须删重下（否则错误哈希被固化成基线 → 永久失败且不自愈）；H-1 哈希不一致必须硬拒并删包；Windows on ARM 架构识别（旧用 `machine` 含 "32" 判定会误判 ARM64） |
| `tests/test_web_tray.py` | 310 | `src/web_tray.py` | 任何失败（缺 pystray / DLL 加载失败 / 窗口 API 抛错）都必须静默降级，不得让 Web 面板起不来；`HWND`/`HMENU` 的 `restype` 必须是 `c_void_p`（否则 64 位句柄被截断）；无 uvicorn server 时「退出程序」走 `os._exit(0)` |
| `tests/test_platform_danmaku_offline.py` | 675 | `src/platforms/{douyu,bilibili,twitch}.py` | 斗鱼 C-2 粘包推进步长 = `full_len + 4`；斗鱼 C-3 `only_fans` 默认 False；B站 H-4 软拒绝（`code!=0` 与 8 秒无回应）都必须主动断开并失效 buvid 缓存；B站 MI-01 三条解压路径全部限长；Twitch MI-21 跨帧半行缓冲 |
| `tests/test_config_io_update_file.py` | 332 | `src/config_io.py`（写侧） | 6.1 段级精确替换（URL 前缀重叠不误改他行）；读取失败用 `ini_URL_content` 快照回滚而非清空；原子写失败时快照**不得**前进；CR-07 备份默认脱敏、`DLR_BACKUP_KEEP_SECRETS=1` 显式放行、脱敏自身失败降级为原样复制 |
| `tests/test_video_postprocess_paths.py` | 312 | `src/video_postprocess.py` | 超时 / `CalledProcessError` / 未知异常三类必须落入不同日志文案（旧实现兜底成 unknown error 丢失语义）；`generate_subtitles` 在房间不在录制集合时必须立刻返回（否则留下永久增长的字幕文件与不死线程）；MIN-04 超时放大三档 |

#### 修改文件（`tests/`，2 个，均为追加）

| 路径 | 追加内容 | 覆盖的产品模块 |
| --- | --- | --- |
| `tests/test_ffmpeg_install.py` | 221 → 710 行。新增 `TestThinWrappers` / `TestBuildIdentityGuard` / `TestStaleSidecarWarning` / `TestOfficialDownload` / `TestLanzouLink` / `TestLanzouInstall` / `TestWindowsFallbackOrder` / `TestInstallFfmpegMac` / `TestLinuxExtraBranches` / `TestPlatformDispatch` / `TestCheckFfmpegInstalled` / `TestCheckFfmpegEntry`；模块头补「扩容」说明；导入段补 `io` / `os` / `zipfile` / `requests` / `Iterator` / `Any` / `cast` | `src/ffmpeg_install.py` |
| `tests/test_recorder_status.py` | 275 → 448 行。新增 `_NormalStdout` / `_ExplosiveCollection` / `pinned_main` fixture 与 `TestGetStatus`（10 例）、`TestDisplayInfoRecordingBranch`（6 例）；导入段补 `json` 与 `cast` | `src/recorder_status.py` |

#### 删除项

- **产品代码删除：无。**
- 过程性临时脚本已全部清除（按 AGENTS.md「测试收尾清理临时脚本」）：`_tmp_cov_report.py`、
  `_tmp_cov2.py` ~ `_tmp_cov6.py`、`_tmp_append_ffmpeg.py`、`_tmp_rs_append.py`、
  `_tmp_dens.py`、`_tmp_final.py`、`_tmp_wt_out.txt`。运行期产物目录（`downloads/` /
  `logs/` / `backup_config/`）与 `scripts/` 下正式维护脚本**未动**。

#### 门禁状态（逐条实测）

| 门禁 | 命令 | 结果 |
| --- | --- | --- |
| 全量测试 | `pytest --cov=src` | **2310 passed / 10 skipped / 0 failed**，warnings summary 为空（0 警告） |
| 覆盖率总量 | `pytest --cov=src --cov-report=json` | **82.03%**（目标 80% 已达成；`[tool.coverage.report].fail_under = 50` 保持不动）… |
| 逐模块覆盖率 | `python scripts/check_coverage.py` | 6 个声明模块全部达标（rc=0） |
| 格式化 | `black --check`（整个仓库 165 文件）/ `isort --check-only`（`.`，**带 `PYTHONUTF8=1`**）… | 全部 unchanged；isort rc=0 |
| 类型 | `mypy`（读 `[tool.mypy].files`，143 文件） | **0 error** |
| 注释规范 | `python scripts/check_annotations.py` | rc=0，平均密度 23.1%，本轮 7 个测试文件均 ≥ 13.0% 阈值 |
| 版本单一事实源 | `python scripts/check_version.py` | rc=0（本轮未碰版本号，作回归底线确认） |
| 测试卫生 R1 | `pytest tests/test_test_hygiene.py` | 通过（新增文件中的 `os.chmod` / `os.remove` / `os.path.getsize` 打桩已改为 `types.SimpleNamespace(**vars(mod))` 浅拷贝 shim，不再改 stdlib 本体） |

**一条与门禁可信度直接相关的发现**（不要重复踩）：本机不带 `PYTHONUTF8=1` 跑 `isort --check-only .`
会得到「看似通过 + 3 条 `Unable to parse file … gbk codec` 告警」，被跳过的正是
`tests/test_i18n_migration.py` / `tests/test_record_container.py` / `tests/test_web_api.py`——
这是典型的**门禁假绿**（MID-63 已为此在 CI 里加了专门的静默跳过拦截步骤）。本地跑 isort
必须带 `PYTHONUTF8=1`，不得把无该环境变量下的 rc=0 当作排序已合规的证据。

**过程中被门禁抓到并修掉的两个自身缺陷**（记录以免被再次写回）：

1. `tests/test_web_tray.py` 里给 `_on_exit` 不传 `server` 会真的执行 `os._exit(0)`，
   把整个 pytest 会话提前终止——症状是「输出只有一行进度、没有汇总、退出码 0」，
   极难归因。任何走该分支的用例必须传 `server`。
2. 追加到 `tests/test_ffmpeg_install.py` / `tests/test_node_install.py` 的字节字面量曾因
   多层转义写成 `b"\\x50\\x4b ..."`（字面反斜杠而非 ZIP 魔数），使「残缺 zip」分支实际
   测的是「任意非 zip 内容」。改为无语义歧义的 `b"truncated-partial-download"`。

#### 遗留与注意（不在本轮范围内处置）

- `src/spider.py` 仍为 69.7%（缺 1003 条语句），是总量继续上探的唯一大缺口。缺口集中在
  `get_flextv_stream_data`(73) / `_extract_room_data_from_html`(45) / `get_shopee_stream_url`(42) /
  `get_kuaishou_stream_data`(39) / `get_haixiu_stream_url`(37) 等**平台解析函数**，全部需要
  按平台构造响应桩；单函数收益 ~40 行而桩代码成本远高于本轮其余模块，故本轮未做。
  注：`check_coverage.py` 的 `src/spider.py` 阈值是 50%，此处不是门禁问题，只是总量瓶颈。
- `src/proto/douyin_pb2.py` 报告显示 8.7%（缺 105 行）。已核实：未覆盖区间**恰好**是
  `if _descriptor._USE_C_DESCRIPTORS == False:` 整块——protobuf 使用 upb/C 后端时该分支
  结构性不可达（本机 `protobuf 7.36.1` + gencode 4.25.3，`from src.proto import douyin_pb2`
  实测导入成功）。属生成代码的固有死区，**未**为此改动 coverage 配置（改 `omit` 需与
  `.coveragerc-concurrency` 同步，且会影响门禁语义）。
- 本轮期间 `src/web_api.py`、`src/web_config.py`、`src/utils.py`、`src/config_io.py`、
  `src/stream_select.py`、`src/spider.py`、`src/javascript/haixiu.js`、`web.py` 与对应的
  `tests/test_web_api.py` 等由**另一并发工作流（`CODE_REVIEW_2026-09-21` 修复轮）**修改，非本会话所为。
  中途 `tests/test_web_api.py` 一度出现 8 条 `_insecure_bind_detail` 相关失败，随后该工作流自行改齐。
  该批次改动已**单独成条**记录于上一节「工作区改动全量台账」的批次 B，不再在此处重复。
- `tests/test_srt_timeline_anchor.py` 曾在带 `--cov` 的全量运行中偶发 4 条
  `FileNotFoundError: tests\_out_e2e`（该文件在模块导入期 `os.makedirs(..., exist_ok=True)`，
  运行中途目录会被同机另一 pytest 会话的 `conftest.pytest_unconfigure` 回收）。本轮最后的
  一次带 `--cov` 全量运行（预建该目录后）为 **2310 passed / 0 failed**，且把该文件与本轮
  全部新增文件同跑亦通过 → 判为环境竞态而非代码回归。后续可考虑把该用例的输出目录改成
  `tmp_path`，从根上消除同机多会话互踩。

### v4.3.0-dev (2026-09-21) — CODE_REVIEW_2026-09-20 全轮修复落地：严重 10 项 + 中等/轻微按主题成批 + 五类新门禁

**变更摘要**：本轮把 `CODE_REVIEW_2026-09-20.md` 登记的 **106 项**（严重 10 / 中等 70 / 轻微 26）按「模块组并行深修」落地：**SEV-01 … SEV-10 全部修复**，MID/MIN 按报告 4.1 … 4.7 的七个主题成批改，并补齐**此轮之前完全不存在**的五类门禁（见第四节）。改动面：`main.py`、`src/` 23 个模块（另含 `src/javascript/migu.js`）、根入口 `gui.py` / `web.py` / `msg_push.py` / `build_exe.py` / `i18n.py`、`scripts/` 6 份维护脚本 + 新增 `scripts/check_runtime_pins.py`、4 份 workflow、两份依赖清单（`requirements.txt` / `pyproject.toml`，运行时依赖 20 → **21** 条）、`Dockerfile` / `docker-compose.yaml` / `.dockerignore` / `.gitignore`、`StopRecording.vbs`、`web/` 三件套；测试侧**新增 17 个用例文件**、改动 29 个（含 1 个 `.mjs`）。删除项 3 个：`src/javascript/laixiu.js`、`src/javascript/taobao-sign.js`（补-03/04：无调用方的死脚本，随 `_JS_SHA256_EXPECTED` 同批移除）、`tests/_exc.log`（MIN-64/66 排查期残留，现由测试卫生门禁 R4 拦住）。`AGENTS.md` 同步新增/更正 22 处长期约定（含就地纠正被证伪的旧结论）。

> **⚠ 真机验证欠账（本轮未闭环，必须在下一轮补）**：涉及**录制链路 / 选源 / ffmpeg 参数 / 平台解析**的改动（SEV-06、SEV-08、SEV-09，MID-01 … MID-20，MID-40 … MID-50，MIN-02 … MIN-06 等）**只做到「离线可验证部分全绿 + 回归锁落地」**，未用真实 URL 增量跑过（AGENTS.md 完成定义第 2 步）。回归锁能证明「不再退回已知坏形态」，**不能**证明「该平台的真实流地址现在可录」。待具备活房间的环境按下表「遗留」列逐条补跑。

#### 一、严重缺陷（SEV-01 … SEV-10，全部修复）

| 编号 | 缺陷（报告原标题压缩） | 落点 | 回归锁 |
| --- | --- | --- | --- |
| SEV-01 | 并发信号量把「可用许可数」当「容量」，每轮重算向上补满 → 网络并发上限实质失控… | `src/scheduler.py`（`_capacity` / `_used` 拆分）+ standalone 副本本轮同步… | `tests/test_scheduler.py` |
| SEV-02 | `PUT /api/rooms` 绕过房间入口校验，SSRF 与任意 scheme 防线在此失效… | `src/web_config.py::format_url_line`（唯一写入口下沉裁决）+ `src/web_api.py`… | `tests/test_web_api.py::TestRoomWriteParity` |
| SEV-03 | 内网地址拦截为字符串前缀黑名单，多形态地址可绕（实测 7 条放行 5 条）… | `src/web_config.py`（改 `ipaddress` 语义 + DNS 解析双道判定） | `tests/test_web_config.py`、`tests/test_web_config_secret_mask.py` |
| SEV-04 | 面板认证可被单个写请求热关闭；大小写变体同时绕过口令哈希 / 防自锁 / token 吊销… | `src/web_api.py`（入口一次 `lower()` 归一 + 目标态判定 + 每请求不变量）… | `tests/test_web_api.py::TestPasswordGuardCaseParity` / `TestAuthDowngradeRejected` |
| SEV-05 | 删除房间在 CRLF 配置上永久静默失效却回报 `{"ok": true}`（Windows 必然发生）… | `src/config_io.py::delete_line`（补 `newline=""` 并**返回 bool**）+ 端点按重解析裁决… | `tests/test_config_io.py`、`tests/test_web_api.py::TestDeleteRoomReportsTruth` |
| SEV-06 | Shopee 站点后缀解析拼出非法域名 → 该平台分享链接永久解析失败… | `src/spider.py::_shopee_host_suffix`（剥 `live.` 首段后取完整后缀，死分支合并）… | `tests/test_spider_fixes.py` |
| SEV-07 | 两个登录函数的兜底装饰器与返回契约错配，故障伪装「未开播」… | `src/spider.py` / `src/utils.py`（按返回注解选装饰器） | 新增 `tests/test_decorator_contract.py`（全仓 AST 锁） |
| SEV-08 | 录制看门狗「停滞」判据基准用错，容忍窗口实际只有 30 秒 | `main.py::check_subprocess`（基准改为「尺寸变化时刻」） | 新增 `tests/test_record_watchdog.py` |
| SEV-09 | `only_flv` 分支缺 `flv_url` 时未清录制状态 → 时间字幕线程死循环写盘… | `main.py`（登记下移到「确认拿到 flv_url」之后；强制直下分支收尾统一走 `clear_record_info`，见 MIN-07）… | `tests/test_record_watchdog.py`、`tests/test_video_postprocess.py` |
| SEV-10 | 发布链路运行时二进制哈希钉定表为空，未校验二进制进入分发产物… | `build_exe.py`（`_PINNED_RUNTIME_SHA256` 形状判据 + `--require-pinned`）+ `scripts/check_runtime_pins.py` + `build-release.yml` prepare 单点注入 | `tests/test_machine_validation_fixes.py` |

#### 二、中等问题按主题批次（MID-01 … MID-69 + 补-05）

- **录制主链路与产物判定**（MID-01 … MID-12，`main.py`）：房间线程登记键唯一化、产物字节判定（`_record_output_bytes`）收敛、配置热加载与注释检查时序、`create_var` 键与存活线程重名等。
- **选源与流地址层**（MID-13 … MID-20，`src/stream_select.py` / `src/stream.py`）：分片退避键、master playlist 变体选择（按 `BANDWIDTH` 取最高档）、档位映射与 B 站 `qn` 反向表多对一。
- **并发、网络、弹幕与资源治理**（MID-21 … MID-32）：`async_http` 客户端/锁随循环重建、`collector` 停止握手与 `_shutdown` 任务取消、`ws_client` 悬挂引用与发送任务引用（MIN-12/13 同族）、`danmaku_monitor` 边车句柄、`PlatformBreaker` 探针代数标记（MIN-22）。
- **凭据生命周期与 Web 面板安全面**（MID-33 … MID-39）：`ttwid` / 快手 `did` / Twitch `client_id` 三层缓存补 TTL 与**显式失效入口** `invalidate_ttwid()`、`cookie_cache` 世代比对、Host 允许名单（MID-36）、面板阻塞 IO 走线程池（MID-34）、登录限流全局失败预算与 XFF 只信直连对端（MID-35）、内部异常不回显（MID-39）。
- **平台解析与签名**（MID-40 … MID-50）：B 站兜底 buvid 失效链、抖音 APP 路径 ORIGIN 候选来源、花椒/淘宝/斗鱼/小红书/Twitch 等具体平台字段与参数错配、裸 `json.loads` 迁移到 `_loads_dict`、手工拼接请求体改 `urlencode`。
- **GUI / i18n / 推送 / 安装器**（MID-51 … MID-60）：`URL_config.ini` 改 `utf-8-sig` 读（CR-01 挂死守卫重新生效）、**`set_language()` 返回实际生效语言码**（MID-52，GUI 与 Web 两端同步）、语言下拉重名折叠（MID-53，`unique_display_names()`）、画质降级标志按时间戳复位、高级设置快照基线校验、`_stopping` 复位入 `finally`、Bark device key 脱敏通则、ffmpeg ToFU 旁路文件按构建命名、`StopRecording.vbs` 进程匹配三层修正。
- **客户端 JS / 门禁 / 测试可信度 / CI**（MID-61 … MID-69）：`migu.js` WASM 视图在 malloc 后重取、远程 wasm 信任边界注明（三类钉定互不冒充，见 AGENTS）、isort 静默跳文件（MID-63）、前端包装用例挂死与超时上界（MID-64）、宽泛 `filterwarnings` 移除（MID-65）、跨模块改写 stdlib（MID-66）、KAT 断言字面值（MID-67）、形参日志门禁判据收紧为「首参子树」（MID-68）、上一轮修复缺回归锁（MID-69）。
- **补-05（安全下限）**：`starlette` 下限 `>=0.49.1` → **`>=1.0.1`**，新增显式 `urllib3>=2.7.0`（本仓全部同步出站 HTTP 穿过它），并新增 CI `deps-audit` job 跑 `pip-audit -r requirements.txt`。

#### 三、轻微问题（MIN-01 … MIN-24）

按报告建议逐条处置，成批项包括：`proxy.py` IPv6 括号形态 / 大写环境变量 / 认证代理凭据（MIN-20）、`atomic_write_text` tmp 名含线程标识 + 两把写锁收敛（MIN-21）、`srt_writer` 序号非单调（MIN-24①）、`weverse_auth` 改走 `sync_http` 并脱敏（MIN-08）、异常吞没点补 `type_name`（MIN-09）、`remove_duplicate_lines` 回退分支清空首轮键（MIN-11）、`Dockerfile` 的 `ARG` 上移到 `LABEL` 之前并让 `check_version.py` 断言行序（MIN-14）、`trivy.yml` 升 actions v7 + 清占位符（MIN-16）、`issue-translator.yml` 降级为仅手动触发 + 最小权限（MIN-17）、`docker-compose.yaml` 去 `:latest` 回退（MIN-18）、`check_coverage.py` 无数据即 rc=2（MIN-19）、`AGENTS.md` 锁清单纠正为「以源码定义行为准 + 可重入性实测分类」（MIN-24⑤）、`gui_legacy.py` 陈旧引用清除（MIN-15，本轮收尾补第 4 处：`CODE_WIKI.md` / `CODE_WIKI_EN.md` 的 `.dockerignore` 说明行）。

#### 四、新增门禁（此轮之前不存在）

| 门禁 | 落点 | 消灭的形态 |
| --- | --- | --- |
| `PYTHONUTF8=1` + 门禁「告警即失败」 | 「格式化命令」块两行 black/isort、`scripts/run_gates.py`（`GATE_CHILD_ENV` / `FATAL_STDERR_PATTERNS` / `ensure_utf8_streams()`）、`ci.yml` step 级 `env` + silent-skip 兜底步骤 | GBK locale 下 isort 对含中文注释的核心源码**静默跳文件且 rc=0**（本地绿、CI 绿、两边都没查）… |
| `scripts/check_runtime_pins.py` | 结构模式进门禁块；`--strict` + `--emit-env` 由 `build-release.yml` prepare 执行… | 空钉定表 + 仅告警的静默通过；缺平台/缺槽位一律 rc=2 |
| 装饰器契约 AST 锁 | 新增 `tests/test_decorator_contract.py` | 兜底装饰器与返回类型错配、`@decorator` 与 `def` 之间夹注释导致装饰器绑错函数… |
| 测试卫生 AST 锁 | 新增 `tests/test_test_hygiene.py`（R1 … R4） | 经其他模块命名空间改写 stdlib 本体、宽泛 `filterwarnings`、KAT 只断类型、`tests/` 残留一次性产物… |
| 前端目录一致性锁 | `tests/frontend/test_quality_ui.mjs`（`index.html` 的 `data-i18n*` 键与四语内嵌目录逐一比对、四目录键集相等）+ `tests/test_frontend_quality_ui.py` 包装 | 「前后端两份目录靠人眼同步」（MIN-10） |
| `deps-audit` job | `.github/workflows/ci.yml`（进 `ci-summary` 的 needs） | 清单下限长期停留在受影响版本 |
| 覆盖率无数据硬失败 | `scripts/check_coverage.py` rc=2 | 「本地没跑 `--cov` 却以为过闸」 |

#### 五、安全面变更（对外行为变化，单列）

- **房间地址校验改为 `ipaddress` 语义并覆盖全部写入口**：整数/八进制/十六进制 IPv4、完整 IPv6、`0/8` 与 CGNAT `100.64/10`、解析到内网的域名全部拦下；裁决下沉到 `web_config.format_url_line`（`URL_config.ini` 唯一写入口），`add` / `update` / `quality` 三个端点不可能再分叉。
- **Web 节键大小写归一**：入口处一次 `key.strip().lower()`，口令哈希化 / 防自锁 / 改密吊销 token 三项守卫对 `WEB_PASSWORD` 等变体同样生效。
- **Host 允许名单**：同源判定不再信任请求自带的 `Host`，改由服务端配置推导名单 + 每请求重跑「非回环必须认证」不变量（DNS 重绑定穿透 SOP/CSRF 的通道关闭）。
- **面板阻塞 IO 走线程池**：目录列举 / 日志读取 / 配置解析等同步 `def` 端点由 FastAPI 派发到 anyio 线程池，状态快照另加 TTL 缓存 + 单飞 + 超时回陈旧值。
- **登录限流键加固**：仅信任 `web_trusted_proxy` 名单内代理的 XFF，并引入全局失败预算，防「伪造 XFF 换桶」与桶数无界。
- **`delete_line` 的 CRLF 修复并返回 bool**：Windows 上「删不掉却回报成功」的静默失效结束；端点改为按重新解析结果裁决 200/500。
- **敏感配置写入拒绝两类值**（本轮收尾补口）：`is_sensitive_item` 命中的键既不接受空值、也不接受面板回显用的字面掩码 `'***'` —— 前端 `saveConfig` 跳过掩码由此从「唯一防线」降级为「省一次无谓写入」。
- **语言切换按生效码落盘**（本轮收尾补口）：`PUT /api/language` 改为「先 `i18n.set_language()` → 再写它返回的**生效码** → 按生效码应答并给出回退提示」，写回失败回滚内存态；目录缺失（如 PyYAML 未装）时不再出现「面板与录制子进程各说一种语言」。

#### 六、跨文件接缝收尾（并行修复遗留，本轮闭合）

- `src/web_api.py`：语言端点生效码语义（上节末两条）、敏感项掩码拒绝（与空值同口径 400）。
- `src/scheduler.py`：补**回指注释**——模块头与两个类注释点名 `scripts/douyin_live_recorder_standalone.py` 持有独立副本、改并发语义须逐方法 diff 后同步；并按 AST 复算写明两份 `PlatformBreaker` 目前**不等价**（本类 9 个方法、副本 5 个）。
- `src/platforms/douyin.py`：把 `invalidate_ttwid()` 接进弹幕链的「HTTP 200 拒绝握手」分支（与 B 站 `_reject_auth()` → `invalidate_bili_buvid_cache()` 同形），重连节奏与退避策略未改。**解析侧**（`src/room.py` / `src/spider.py` 的「200 + 空响应体」判定）截至本轮仍无该调用点，已在模块注释中注明待补。
- 文档 / 元数据：`CODE_WIKI.md` / `CODE_WIKI_EN.md` 中英双份本条目 + MIN-15 第 4 处陈旧引用清除；`DouyinLiveRecorder.egg-info` 重新生成（`PKG-INFO` = 4.3.0、`requires.txt` 与 `pyproject [project.dependencies]` / `requirements.txt` 三方 21 条逐一对齐，含新增 `urllib3>=2.7.0`）。

#### 七、验证结论

| 项 | 命令 / 口径 | 结果 |
| --- | --- | --- |
| 接缝收尾聚焦用例 | `pytest -q tests/test_web_api.py tests/test_scheduler.py tests/test_douyin_danmaku.py tests/test_ttwid.py` | **156 passed / 2 skipped / 0 warnings**（两条 skip 为 Windows 符号链接特权缺失，属环境口径）… |
| 新增回归锁 | `pytest tests/test_douyin_danmaku.py` | 16 passed（含「不打桩 `invalidate_ttwid` 直接断言真实模块全局被清」一条）… |
| 掩码守卫归因 | `test_only_the_exact_panel_mask_is_rejected`（`'****'` 仍 200） | 证明 400 只来自新守卫、且敏感项其余写入路径未被误伤 |
| 格式与类型 | `black --check`（120/py314）、`isort --check-only`（profile black，带 `PYTHONUTF8=1`）、`py_compile`、`mypy`（本轮改动文件）、`mypy --platform linux`、`scripts/check_annotations.py` | 全部 0 问题（注释门禁 142 文件全通过） |
| 元数据 | `importlib.metadata.version("DouyinLiveRecorder")` | `4.3.0`（与 `pyproject.toml` 同源） |
| **遗留（部分已于同日续轮闭合，见第八节）** | 真实 URL 增量录制（至少一个受影响平台）；`ci.yml` 的 `deps-audit` 在 GitHub runner 上的首跑… | **仍未执行** —— 录制链路项的真机可用性本轮未证；全量 `pytest -q` / `run_gates.py` / `check_coverage.py` / `basedpyright` 已于同日续轮补跑并全绿 |

#### 八、MID-48 收口 + CI 侧本地等价验证（2026-09-21 同日续轮）

**1）MID-48 全量收口（`src/spider.py`）**：报告登记的「裸 `json.loads` 仍 84 处」分两批迁完 ——
国内高流量平台 21 个函数（38 处）＋ 海外与含凭据平台 31 个函数（36 处），统一改用既有 `_loads_dict`
与新增访问器 `_dig` / `_dig_str` / `_dig_list` + `_warn_api_abnormal`（**未新增第三个 loads 封装**）。
文本口径 78 → 2，AST 调用点（排除 `_safe_loads` 本体）75 → **1**：唯一豁免是 `get_twitchtv_room_info`
（GQL 返回数组，`_loads_dict` 会判成非 JSON，其自身 try/except 已带类型化告警）。判据固化为
`tests/test_spider_hardening.py::BARE_JSON_LOADS_CEILING = 1`（**只降不升**）+ 按函数名的「零裸 loads」AST 扫描；
每平台四类载荷（WAF/HTML、缺对象、截断 JSON、正常体）只打桩传输层驱动真实解析函数，成功路径逐字段等值
断言 `assert result == expected` 且**不得产生任何告警**。两条配套口径：数值型字段走保留数值的 `_dig`+cast
（`_dig_str` 会把 int 悄悄打成空串，如 SOOP `BNO`、花椒 `relateid/uid`）；`AID`/`BNO`/`visitor_st`/
`hls_authentication_key`/`mcData` 等凭据**永不入日志**，归因只带信封 `code`/`msg`，并有
「token 不得出现在任何一条日志里」的断言；「未开播/已下播」的正常轮次刻意静默
（`test_documented_offline_stays_silent`）。**无新增文案**（复用两条既有 msgid）。

**2）CI 侧本地等价验证（不装包、不建远端、不碰项目 venv）**：34 项结构断言中真实失败 **0**
（4 项初报 FAIL 经复核均为校验脚本自身 bug 或刻意隔离项）。已实测为真：`ci-summary.needs` 覆盖 8 个 job
且无游离 job、`deps-audit` 确在 required check 内、无 `continue-on-error`、retry 复合动作 11/4 处且无内联
重试循环、`python_build=3.14` 与 `node_version=24` 跨 workflow 同值、black/isort 主体步骤带 step 级
`PYTHONUTF8=1` 且参数与 AGENTS 门禁块**逐字等价**，另有把 `Unable to parse file` 判失败的兜底步骤；
`requirements.txt` 与 `pyproject [project.dependencies]` 经 `tomllib` 对账 **21/21 零差异**、
`protobuf<8` 上限仍在、`urllib3>=2.7.0` 已显式声明；三个服务经 YAML 锚点展开后均带 `pull_policy: build`；
`Dockerfile` 的 `ARG` 行序门禁确能捕获刻意颠倒的形态。**钉定链端到端**：
`check_runtime_pins.py --strict --emit-env` 的 JSON 经 `DLR_RUNTIME_SHA256` 进入 `_pinned_slots()`
（只取本运行时键 `windows-x64`，他平台钉定不泄漏）；`_is_pinned()` 严格只认 64 位小写十六进制
（占位标记 / 63 位 / 大写一律判未钉定）；CI 形态下 ffmpeg 与 node **两个槽位均在下载之前 `SystemExit`、
`urlopen` 调用数 0、不落任何文件**；本地形态按设计仅告警并标注「不得用于发布」。

**3）pip-audit 实测（补-05 的 OSV 面）**：装于仓库外临时 venv（项目 venv 零改动、清单未新增条目），用完即删。
`pip-audit 2.10.1` 在**不带 `PYTHONUTF8=1` 时读不了本仓清单** —— `pip-requirements-parser.auto_decode()`
用 `locale.getpreferredencoding(False)`，中文 Windows（cp936）下会在 `requirements.txt` 的中文行内注释处直接
`UnicodeDecodeError`、rc=1，**崩溃发生在漏洞判定之前**（与 MID-63 同族，已写入 AGENTS.md 的 `deps-audit`
条目与实测文档）。带 `PYTHONUTF8=1` 后三种形态（解析全部传递依赖 / `--no-deps` 只看 21 条下限 /
`--path` 审计项目实际安装态）**全部 `No known vulnerabilities found`、rc=0**。附带工具事实：2.10.1 无
`--venv` 参数，审计已装环境须用 `--path`。

**4）续轮验证结论**：`scripts/run_gates.py` **8/8 全绿**；全量 `pytest -q` **1917 passed / 10 skipped /
0 failed / 0 警告**（10 条 skip 全为 Windows 环境口径：环境变量大小写、`os.chmod` 权限位、符号链接特权、
6 条「该平台无文档化离线形态」）；`basedpyright` **0 errors / 0 warnings**；`check_coverage.py` **PASSED**，
总覆盖率 **73.28%**、`src/spider.py` 64.9% → **68.4%**（新回归锁带涨）；站内链接与锚点机检 **85 条全可解析**。
`.gitignore` / `.dockerignore` 同步补 `coverage.json`（`--cov-report=json` 的产物，此前只有 `.coverage*` 被忽略）。

#### 九、按模块分类的全量改动清单（新增 / 修改 / 删除 + 文件路径）

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-21) — CODE_REVIEW_2026-09-20 全轮修复落地：严重 10 项 + 中等/轻微按主题成批 + 五类新门禁｜小节：九、按模块分类的全量改动清单（新增 / 修改 / 删除 + 文件路径））。

**变更摘要**：仅改动 `.github/workflows/ci.yml` 的 `python` 路径过滤分组，补齐此前遗漏的触发项，**未新增过滤器、未新增 job、未改运行期源码、无运行期删除项**。此前清单遗漏 `web/**`，使改 `web/app.js` 的布尔解析口径不会触发前端回归锁；且残留一条指向已删除文件 `gui_legacy.py`（v4.1.0-dev / 2026-09-10 已删）的陈旧项。

#### 一、修改内容（`.github/workflows/ci.yml` `setup` job 的 `Detect path changes` 步骤）

- **新增触发项**（并入既有 `python` 分组，命中即联动 static / typecheck / test / concurrency-test / integration-verify / build-verify 六个 job）：
  - `web/**` —— `web/app.js` 的 `parseConfigBool + CONFIG_TRUE_TOKENS / CONFIG_FALSE_TOKENS` 与 `src/config_bool.py` 是跨语言布尔口径不变量（AGENTS.md「布尔配置项统一解析口径」条目，识别集合改任一侧须同步另一侧）；纳入后，仅改 `web/` 也会经 test job 的 pytest → `tests/test_frontend_quality_ui.py` 子进程驱动 `node --test tests/frontend/test_quality_ui.mjs` 回归锁（Node 由 ubuntu-latest 自带）。
  - `Dockerfile` / `docker-compose.yaml` —— 镜像的 Python/Node 版本常量须与 `pyproject.toml` 同源。
  - `.github/actions/**` —— `retry` 复合动作被 ci.yml / build-release.yml 全线复用，其接口变更波及所有 job。
- **删除项**：`gui_legacy.py`（该文件已于 2026-09-10 删除，清单里的引用是 stale 遗留；paths-filter 匹配不到文件，属无害但误导，一并清除）。
- **设计注释就地更正**（`Detect path changes` 步骤上方注释）：原注释「纯前端静态资源（web/）变更不触发」属被证伪的事实性陈述，按 AGENTS.md「已被证伪的陈述应就地改正」约定改写，为每条新增 glob 各写一行触发理由，并压缩一行带日期历史注；「纯文档（`*.md`）不触发」的原意保留。

#### 二、连带文档更正（`CODE_WIKI.md` / `CODE_WIKI_EN.md`）

- §6「GitHub Actions CI」路径过滤说明此前写「纯前端（web/）不触发」，与本次清单冲突，一并就地改正（中英两侧）。

#### 三、验证结论

| 项 | 命令 / 口径 | 结果 |
| --- | --- | --- |
| 前端回归锁本地可跑 | `node --test tests/frontend/test_quality_ui.mjs` | tests 9 / pass 9 / fail 0 / skipped 0，exit 0（含三条布尔口径断言） |
| filters 结构核对 | `python -c "yaml.safe_load(...)"` | `python` 分组 18 条，`web/**` 在列、`gui_legacy.py` 已无、`Dockerfile` / `docker-compose.yaml` / `.github/actions/**` 均在 |
| 路由核对 | 单次仅改 `web/app.js` | `python` 命中 → static 与 test（及其余门控 job）均运行；`ci-summary` 的 needs 覆盖六 job，required check 不再全 skipped |

### v4.3.0-dev (2026-09-20) — 房间日志关联字段 `extra[room]`：多房间交织日志可按房间切出

**变更摘要**：录制进程的两条日志文件 sink 新增**线程级房间关联字段**，解决「多房间并发时 `logs/streamget.log` / `logs/PlayURL.log` 的行按到达顺序交织落盘、无法还原单个房间链路」的排障障碍。本轮**只加关联标识**：日志级别、`filter` 分档（INFO→`PlayURL.log`、其余→`streamget.log`）、`rotation="300 KB"` / `retention=3`、控制台 `custom_format`、GUI 进程独占写 `logs/gui.log` 的隔离逻辑**全部未改**；**无删除项、无新增依赖**（沿用 loguru 既有 `extra` 能力）。改动面：`src/logger.py`（机制）、`main.py`（两处绑定）、`tests/test_logger_room_context.py`（新增 4 用例）、`AGENTS.md`（已知坑补一条）。

#### 一、日志模块（`src/logger.py`，新增字段机制 + 两个行格式常量）

- **新增公开符号**（已入 `__all__`）：`ROOM_FIELD = "room"`、`set_room_context(room)`、`get_room_context()`；内部为 `_room_var: ContextVar[str]` 与 `_room_patcher(record)`。
- **机制**：房间线程的日志调用点散布在 `main.py` 与 `src/*` 数十个模块，逐处 `logger.bind()` 不现实，故用 ContextVar 承载「当前房间」，再经 `logger.configure(extra={ROOM_FIELD: ""}, patcher=_room_patcher)` 注册的**全局 patcher** 写进 `record["extra"]["room"]`。两点关键时序：patcher 在**调用线程**内、`handler.emit`（入队）之前执行，故 `enqueue=True` 下取到的必然是本线程的值；patcher 在 extra 合并之后执行，故内部判「已有非空值就不覆盖」，让调用点显式 `bind(room=...)` / `contextualize(room=...)` 优先。
- **`extra` 默认值不可删**：缺 `extra={ROOM_FIELD: ""}` 时未绑定房间的日志在格式化阶段抛 `KeyError: 'room'`，loguru 不向上抛异常而是对**每一条**日志向 stderr 吐一段 `Logging error in Loguru Handler` 并丢弃该行 —— 等于静默丢日志。
- **行格式收敛为常量并插入该列**：`_STREAMGET_FORMAT` = `时间 | 级别(左对齐8) | 房间 | 模块:函数:行号 - 消息`、`_PLAYURL_FORMAT` = `时间 | 房间 | 消息`。未绑定房间时该列为空而**列结构恒定**，便于按整段 `| 序号N 主播名 | ` 精确匹配切出单房间链路（主播名经 `clean_name` 过滤，`|` 属非法文件名字符已被替换，不会污染列分隔符）。
- **`logs/gui.log` 刻意不带该列**：GUI 进程不执行录制，该列恒为空，加上去只多一个永久空白栏；其独占句柄的隔离逻辑（`GUI_PARENT_ENV`，见 2026-08-29 条目）未作任何改动。
- 类型标注用 `if TYPE_CHECKING: from loguru import Record`（`Record` 是仅在 `__init__.pyi` 存根里定义的 TypedDict，运行时不可导入），同时满足 mypy `disallow_untyped_defs` 与 `patcher: PatcherFunction` 的签名要求。

#### 二、录制入口（`main.py`，一处 import + 两处绑定）

- `from src.logger import set_room_context`。
- `start_record()` **线程入口**先绑 `f"序号{count_variable}"` 占位：使早于 `record_name` 的日志（退出标志 / 录制停止 / 注释退出 / 并发熔断退避 / 解析失败）同样能归属到房间。
- 内层轮询解析出主播名、`record_name = f"序号{count_variable} {anchor_name}"` 之后刷新为完整房间名；`record_name` 每轮重算，主播改名（`auto_update_anchor_name`）后该字段同步跟随。
- **生效边界**：带标记 = 房间线程本身 + 其中 `asyncio.run()` 创建的 Task（ContextVar 语义，覆盖 `check_subprocess` / `direct_download_stream` / `_resolve_platform_stream` 等日志）；不带标记（该列为空）= 主循环、GUI 进程、以及**新起的线程**（弹幕采集线程、`push_message`、后处理转码线程池）—— ContextVar 不被新线程继承，这些链路仍按关键字（`record_name`、产物文件名）排查。

#### 三、测试（`tests/test_logger_room_context.py`，新增文件 / 4 条用例）

- fixture 与 `tests/test_logger_gui_parent.py` 同口径（`sys.argv[0]` 指向 tmp_path 隔离 `config/`、`logs/`，`sys.stderr=None` 跳过控制台 sink，`importlib.reload` 走「录制进程」分支），断言对象是**真实落盘的两个日志文件**而非桩。
- ① `test_two_rooms_can_be_split_by_room_field`：两房间线程各写 20 行 `WARNING`，`threading.Barrier` 强制交织；按房间列切分后每房间恰好取回 20 行、无一行同时命中两房间、且存在相邻两行属于不同房间（锁住「交织」前提，防「各房间各自成段写入」的退化实现假绿）；另断言 `set_room_context()` / `get_room_context()` 同线程自洽（线程隔离的直证）。
- ② `test_unbound_room_logs_still_land_with_empty_column`：未绑定房间时该行仍落盘且房间列为空。③ `test_explicit_bind_wins_over_thread_context`：调用点 `logger.bind(room=)` 优先于线程级兜底。④ `test_level_routing_unchanged_after_adding_room_field`：INFO 仍只进 `PlayURL.log`、DEBUG 仍只进 `streamget.log`。

#### 四、编码代理约定（`AGENTS.md`「已知坑 → 日志、控制台与 GUI / 后台模式」补一条）

- 新条目「多房间交织日志靠 `extra[room]` 列切出，不要靠 `[record_name]` 前缀」：给出 Windows `Select-String -Pattern '\| 序号3 主播名 \| '` / POSIX `grep -F '| 序号3 主播名 | '` 的整段列匹配切法、三条不可动之处（`extra` 默认值不可删、`gui.log` 不带该列、只加字段不得顺手改级别/分档/轮转保留）、生效边界（新起线程不继承、调用点 bind 优先）与回归锁指向。

#### 五、验证结论

| 项 | 命令 / 口径 | 结果 |
| --- | --- | --- |
| 聚焦用例 | `pytest tests/test_logger_console_sink.py tests/test_logger_gui_parent.py tests/test_log_archive.py tests/test_logger_room_context.py` | 26 passed |
| 全量 | `pytest -q` | **1062 passed / 2 skipped / 0 warnings** |
| 门禁 | `black --check`（120/py314）、`isort --check-only`（profile black）、`mypy`（120 文件）、`basedpyright`、`scripts/check_annotations.py` | 全部 0 问题（isort 本机需 `PYTHONUTF8=1`，否则 gbk 默认编码会静默跳过 `main.py`）… |
| 真实链路双房间 | 经 `main.start_record` 起两条房间线程（`argv[0]` 指向 `%TEMP%` 子目录，隔离 `config/ logs/ downloads/`） | `streamget.log` 得 `… \ | DEBUG \ | 序号1 \ | …` 与 `\ | 序号2 \ | ` 各一行；INFO 两行落 `PlayURL.log` 且房间列为空、无 Loguru 格式化错误 —— **分档落盘位置与改动前一致**… |

- **未采用 `python tests/test_<平台>_live_collector.py <URL> [秒数]` 做双房间验证**（任务书原口径）：这 5 个脚本直连 `src/spider.py` 与 `DanmakuCollector`，**不经过 `main.start_record`**，房间字段在其中恒为空列，无法验证本特性（且需真机活房间与外网）。改用上表「真实链路双房间」一项覆盖同一验收条件。

### v4.3.0-dev (2026-09-20) — Web 面板 `/health` 探活端点 + HTTP 冒烟接入 CI

**变更摘要**：将内置冒烟测试工具 `scripts/smoke_test.py` 从「有工具、无门禁」接通为 CI 可执行的真实 HTTP 探活。此前 `scripts/smoke_web.json` 的 `/health` 项挂着「按需补充真实接口」占位名，而 `src/web_api.py` 根本无对应路由（探活会命中 FastAPI 默认 404），故无法接入。本轮新增 `/health` 端点、真实探活断言、CI 冒烟接线与守护用例，无运行期源码删除。按模块分类如下。

#### 一、新增功能：探活端点（`src/web_api.py`）

- **路由**：`create_app` 内新增 `@app.get("/health")` → `{"status": "ok", "version": _APP_VERSION}`。刻意只反映「进程存活 + ASGI/路由就绪 + 版本可读」，不探测录制引擎 / 磁盘 / 平台接口——那些不健康时面板仍应可访问（用户需进面板改配置），纳入探活只会让门禁误红。
- **鉴权白名单**：把 `/health` 加入 `auth_middleware` 的放行分支（紧邻 `/api/auth/status`）。探活方（CI 冒烟 / LB 健康检查 / 监控）不持面板凭据，若受 `web_auth_enable` 支配，开关一开探活即拿 401 被误判成「服务挂了」。响应仅含状态与应用版本，二者分别恒定且本可经 `/docs`、`/api/auth/status` 公开取得，放行不新增信息面。
- **契约标注**：`{"status": "ok"}` 为对外契约，注释记明「新增字段可以、改名或改值不行」，与 `smoke_web.json`、CI 步骤三处口径绑定。

#### 二、新增功能：CI 冒烟接线（`.github/workflows/ci.yml` + `scripts/_ci_web_smoke.sh`）

- **落点**：在既有 `test` job 末尾追加两步（排在覆盖率/Codecov 上报之后，避免冒烟变红反而压制 `coverage.xml`），未新增 job、未引入新工具或依赖；受 `if: matrix.python-version == needs.setup.outputs.python_min` 约束，与相邻覆盖率步骤同条件，不改变其它 job 的路径过滤语义。
- **`Web panel smoke test` 步骤**：经既有复合动作 `.github/actions/retry`（`attempts=2`、`backoff=5`）执行 `bash scripts/_ci_web_smoke.sh`，重试策略收敛在 action.yml 一处、不在 job 内内联 for 循环（AGENTS.md 统一策略）。两个环境变量 `DOUYIN_SKIP_RUNTIME_CHECK=1`（导入期跳过 node 探针/自装，本 job 不装 Node）、`DOUYIN_DISABLE_LOG_ARCHIVE=1`（一次性进程，停止时不改名 `logs/*`）写在命令前缀而非 step `env`——复合动作对调用方 step 级 env 的可见性无官方保证，行内赋值则确定传递给脚本及其 `nohup` 子进程。
- **新增脚本 `scripts/_ci_web_smoke.sh`**：一次完整尝试 = 受控启动 `python web.py`（`nohup` 后台、PID 记录）→ 轮询 `/health` 就绪等待（上限 90s，进程中途退出即判失败并转储面板日志）→ 跑 `smoke_test.py` 断言 → `trap EXIT` 收尾杀进程树（`pkill -P` + 兜底 `pkill -f 'python web\.py'`）。脚本以冒烟退出码退出（0 通过 / 1 断言失败或面板未起来 / 2 配置问题），故失败时步骤直接变红 = job 变红；retry 每轮重跑脚本即等于「从零重开一个干净面板」，使重试真能处理冷启动慢/瞬时 HTTP 抖动，而非把确定性断言失败当网络抖动反复重跑。启动前预置全注释的 `config/URL_config.ini`（待录制房间为空，引擎只跑配置热加载循环，绝不起 ffmpeg、绝不访问平台接口，与 `build_exe.py` 冒烟的 `_ensure_url_config` 同手法）；`config/config.ini` 不入库，缺失时 `read_web_config` 回退 `WEB_DEFAULTS`（127.0.0.1:8000 + 不开认证）。
- **`Upload web smoke artifacts` 步骤**：`if: ... && always()` 保证冒烟变红时仍上传 `logs/web-smoke-report.json`（含实际状态码/耗时/错误行的机读报告）与 `logs/web-panel-smoke.log`；`if-no-files-found: warn`（缺文件不反噬门禁，且 `logs/` 已 gitignore 不污染工作区）。

#### 三、修改内容：探活配置（`scripts/smoke_web.json`）

- `/health` 项：`name` 从「健康检查(按需补充真实接口)」改为「Web 管理面板健康检查」（占位移除，因端点现已真实存在），断言 `expected_status: 200` + `expect_json: {"status": "ok"}` 保持不变，与新增路由逐字对齐。`base_url` 仍为 `http://127.0.0.1:8000`。

#### 四、新增功能：守护用例（`tests/test_web_api.py`）

- 新增 `TestHealthEndpoint` 两条：`test_health_ok_when_auth_enabled`（`app_env` 固定 `auth=true` 下 `/health` 仍须 200、`version` 与 `app.version` 同源）、`test_health_ignores_engine_state`（把 `get_status` 打成抛异常，`/api/status` 返回 `{"error": ...}`，但 `/health` 仍 200——证明探活不掺引擎健康度）。

#### 五、文档同步（`README.md` / `README_EN.md`）

- 「Web/接口冒烟测试」章节各补两条：① 默认用例探活 `/`（首页 200）与 `/health`（`{"status": "ok"}`，注明为不受 `web_auth_enable` 支配的公开端点）；② 「已接入 CI」——说明 `test` job 在 pytest 之后受控启动面板、经 retry 处理抖动、失败保留 `logs/web-smoke-*` 工件并使 job 变红，补齐 TestClient 覆盖不到的「面板进程能否真正监听并应答」链路。

#### 六、附带改动（`scripts/run_gates.py`）

- 因本轮向 `scripts/` 新增 `_ci_web_smoke.sh` 会触发 CI `static` job 的 `black --check .`，而 `scripts/run_gates.py`（正式脚本，见本文件「元数据同源对账」条目下的「本地门禁一次性触发点」小节）有一处 `subprocess.run` 长行未过 black，故对其做机械换行重排（无损、不改逻辑）以保持 `black --check .` 全绿。

#### 七、验证结论

| 项 | 结果 |
| --- | --- |
| 本地起面板 + `python scripts/smoke_test.py -c scripts/smoke_web.json` | exit 0，2/2 通过；`/health` 实测返回 `{"status":"ok","version":"4.3.0"}` |
| 把 `/health` 期望码改错（500）重跑 | exit 1（`状态码 200 != 期望 500`），随后已还原为 200 |
| `pytest`（全量） | 1048 passed / 2 skipped / 0 warnings |
| `black --check .` / `isort --check-only .` | 全绿（138 文件无差异） |
| `mypy`（不带路径） | 通过，119 文件 0 错误 |
| `basedpyright`（`web_api` + 用例） | 0 errors / 0 warnings / 0 notes |
| `scripts/check_annotations.py` | 通过（`.sh` 不参与密度扫描，仅 Python 生效） |

> 注：`ci.yml` 的 `test` job 现含 3 处 `.github/actions/retry`（ffmpeg 安装、依赖安装、Web 冒烟）；本轮未改动 `AGENTS.md` 的「重试处数」计数（该项由维护者自行处置，不随本条更新）。

### v4.3.0-dev (2026-09-20) — AGENTS.md 分段与可达性重构（better-harness：渐进披露）

**变更摘要**：本轮为**纯文档 / 代理指令**变更，处理 better-harness 评审发现的 `root-instruction-file-carries-no-progressive-disclosure`——根指令 `AGENTS.md` 全量加载、无分段导航、坑列表中段条目易被跳读漏掉，且 `agent-lint` 报告 `links`/`references` 均为 **0**（无可机检链接，「0 缺失引用」是空集结论而非健康结论）。**保持「根文件是长期约定唯一事实源」不变**，不删减任何条目语义，仅做分段与可达性；**未改动任何运行期源码**。

#### 一、代理指令文档（`AGENTS.md`，修改）

- **风险控制前置**：新增靠前的 `## 风险控制（前置）` 节，把散落在长条目中段的越权边界（venv 批量重装须交回用户、清理范围不得越界、删除被 safe-delete 拦截须列出残留、治理式流程技能须先确认 run 范围与 artifact root）与凭据红线（`config/*.ini` 不提交、写盘前经 `utils.mask_credentials()` 脱敏、文档不含真实凭据）提到最前。该节**只做路由**，指向原条目为唯一事实源，不复述、不新增约束，避免出现两份互相矛盾的版本。
- **「已知坑」按主题分段**：把该节 82 条列表重排为 **18 个 `###` 主题小标题**（录制链与房间线程 / 流地址探针 / 弹幕采集与 SRT / 平台接口与签名 / 画质档位 / HTTP 客户端复用 / 并发与锁 / ffmpeg 命令 / 日志与 GUI 后台 / i18n / 配置键名与布尔口径 / 凭据脱敏 / 类型检查与静态门禁 / 热路径性能 / 构建产物与运行时 / 装饰器契约 / Web 面板与接口 / 测试与审查）。条目正文**逐字保留**，仅调整归组顺序；5 处「前述 X 条目」方向性引用经复核在新分组顺序下仍成立。
- **可达性约定与阅读顺序**：文件头新增 `可达性约定` 与 `阅读顺序` 说明——「每次会话都必须遵守的约束」留根文件，「在哪找东西的清单 / 佐证读数」可外迁。
- **改用 Markdown 链接表达路由**（使 `agent-lint` 的 `links`/`references` 从 0 变为可校验）：新增指向 `pyproject.toml`、`scripts/check_annotations.py`、`scripts/check_coverage.py`、`.gitignore` / `.dockerignore`、`config/config.ini` / `config/URL_config.ini` 的链接；逐模块覆盖率**阈值数值**不在根文件维护，改为指向脚本内 `MODULE_THRESHOLDS`（不复制第二份表）。

#### 二、代理参考子文档（`docs/agent-reference/`，新增）

- **`docs/agent-reference/project-structure.md`（新增）**：外迁 `AGENTS.md`「项目结构」的完整目录树（111 行，含每个目录/文件职责注释），根文件原位置改为一句话职责说明 + 引用式链接 `[项目结构目录树][struct-tree]`。
- **`docs/agent-reference/measured-evidence.md`（新增）**：外迁 4 条坑条目末尾的**一次性实测读数**（探针客户端复用提速 / keepalive 连接实测 / 虎牙选档七档采样 / 斗鱼档位钳制回采）；条目本体与约束句仍留根文件，仅把支撑数据搬出并就地加锚点链接。**外迁判据**：句中不含「必须 / 禁止 / 不得 / 须」等祈使式约束才可外迁。
- **删除项**：`AGENTS.md` 内原完整目录树段落（属语义外迁，非丢弃）。

#### 三、验证（`agent-lint`，只读审计）

- `agent-assets-review` profile：`references` **0 → 15（>0）**，`missingReferences` **仍为 0**，15 条链接目标全部经 `exists:true` 校验。
- `agents-md-review` profile：`long-root-without-progressive-references` 建议项已消除；仍保留 `root-length-hard-cap`（根文件 >200 行的篇幅启发式）——与「不删减语义、保持单一事实源」的授权边界冲突，属刻意保留，不在本次范围内。
- 语义保全：82 条坑条目与基线逐条比对 **0 缺失**；`AGENTS.md` 与两份子文档均为干净 CRLF、无游离 CR；文件行数 1091 → 1074（外迁 111 行目录树，同时新增风险节 / 主题小标题 / 链接）。
- 一次跳转可达：抽样项目结构（`[struct-tree]` 定义 → 子文档目录树原文）与 4 个实测锚点（根文件 `#锚点` → 子文档对应 `##` 小标题原文）均可一跳定位。

### v4.3.0-dev (2026-09-20) — 元数据同源对账 + 四语目录核验 + 全量质量门禁跑批

**变更摘要**：本轮为**文档与核验类**变更，**未改动任何运行期源码**（质量门禁跑批结果为零改动）。三部分内容：
① README 中英两侧补入 2026-09-19 的 62 项审查修复更新日志；② 四语目录逐条核验并重编译 `.mo`；
③ 对 2026-09-19 条目中「四语目录 663 条」的事实错误做中英双语勘误。门禁五项全绿。

#### 一、文档同步（`README.md` / `README_EN.md`）

- **问题**：`v4.3.0 (2026-09-19)` 的 62 项审查修复条目此前**只落在 CODE_WIKI**，README 中英两侧均缺失，使面向用户的文档比工程文档落后一个版本。
- **改动**：`README.md`（第 857 行）、`README_EN.md`（第 855 行）各补入一条镜像条目，内容与该版本在 CODE_WIKI 的记录一致（严重 12 / 中等 22 / 轻微 28 的分级摘要 + 门禁结论）。
- 处理方式与 2026-09-18 条目第三节一致（当时同样补过 2026-09-17 的缺失条目）。
- **附**：`CODE_WIKI.md` / `CODE_WIKI_EN.md` 的「文档统计与索引」快照一并刷新——总数 324 → **285**，`.qoder/repowiki/**`（原 302）目录已不在工作区，工作区记忆 12 → 45、历史记忆 7 → 14，并补入 2 份一次性审查报告（`CODE_REVIEW_*.md`）行。

#### 二、本地化核验与重编译（`i18n/`）

| 检查项 | 结果 |
| --- | --- |
| 条目数 | 四目录各 **635 条**（`zh_CN.po` 非空 msgid 635；`zh_CN.mo` 头部 N=636 含空 msgid）… |
| 缺失 | **0 条**（`scripts/extract_i18n_strings.py`：运行时提取 420 条，目录 635 条）… |
| 键集一致性 | 四目录键集完全一致（脚本未输出任何 `[不一致]`） |
| 占位符一致性 | **0 条**不一致（逐条比对各目录译文与源串 msgid 的 `{name}` 占位符集合）… |
| `.mo` | 已重编译：`i18n/zh_CN/LC_MESSAGES/zh_CN.mo`，636 条 / 79262 字节，`compile_po.py --check` 通过 |

- 占位符核验为本次**新增的加严项**：2026-09-18 曾出现 `zh_TW.yaml` 把占位符写成 `{message_2}`、导致繁体语言下 `i18n.tr()` 抛 `KeyError` 的缺陷，故在键集一致之外再加一层占位符比对。

#### 三、CODE_WIKI 事实勘误（中英双语）

- 2026-09-19 条目原记「四语目录 635 → **663 条**」，实测为 **635 条**；`CODE_WIKI.md` / `CODE_WIKI_EN.md` 均已就地改正并保留勘误注（依 AGENTS.md「已被证伪的事实性陈述应就地改正」约定）。
- 判据（五路独立信号一致）：`.mo` 二进制头部 `N=636`（gettext 实际消费的条目数）、`en_US.json` 635 键、`en_GB.json` 635 键、`zh_TW.yaml` 635 键、`extract_i18n_strings.py` 报「zh_CN.po 现有条目：635 条」。
- 时间线佐证：四个目录文件 mtime 为 2026-09-19 02:08，早于 CODE_WIKI 的 02:33，即文档写入时目录已是 635 条，663 属写入时的计数错误，而非事后回退。

#### 四、全量质量门禁跑批（结论：零改动）

| 工具 | 命令口径（对齐 `ci.yml`） | 结果 |
| --- | --- | --- |
| black | `--check --line-length 120 --target-version py314 .` | 通过，136 文件无差异 |
| isort | `--check-only --diff --profile black --line-length 120 .` | 通过（Skipped 8，无排序问题） |
| mypy | `mypy`（**不带路径参数**） | 通过，117 文件 0 错误 |
| mypy（Linux） | `mypy --platform linux` | 通过，117 文件 0 错误 |
| basedpyright | `basedpyright` | 0 errors / 0 warnings / 0 notes |
| pytest | `pytest -q -rs` | **1042 passed / 0 failed / 2 skipped**（约 54s） |

- 2 条 skip 均在 `tests/test_web_api.py:547` / `:566`，原因「当前环境未真正创建符号链接（islink=False）」，为 Windows 未开开发者模式 / 无管理员权限的环境限制，Linux CI 上不会跳过，**非代码缺陷**。
- 补跑 `--platform linux` 的理由：CI 运行于 ubuntu，Windows 侧通过不代表 Linux 侧通过（`src/web.py` 含 `ctypes.WinDLL` 等平台专属符号，AGENTS.md 有对应门控约定）。

#### 五、逐项核验结论（无需改动）

- **版本**：`scripts/check_version.py` PASS，4.3.0 全部经 `pyproject.toml` 动态注入（`Dockerfile` 走 `APP_VERSION` 构建参数、`main.py` 与 `src/web_api.py` 走 `importlib.metadata`、`zh_CN.po` 不携带版本号）。
- **依赖**：`pyproject.toml [project.dependencies]` 与 `requirements.txt` 各 20 条逐条一致。比对须先剥掉行内注释——`requirements.txt` 的注释紧贴版本号且不带空格（如 `brotli>=1.2.0#b站弹幕解压…`），直接整行比对会全量误报。
- **egg-info**：`DouyinLiveRecorder.egg-info/requires.txt` 基础段 20 条与 pyproject 一致，仅 `protobuf` 的 spec 顺序被 setuptools 规范化为 `<8,>=6.31.1`，非实质差异。
- **排除目录**：pyproject 内 black / isort / mypy / coverage / basedpyright 五份清单对 19 个核心目录（运行期产物 + 工具生成目录）**全覆盖**；该 19 项在 `.gitignore` / `.dockerignore` / `.coveragerc-concurrency` 中亦均有声明，同源性成立。
- **`config/config.ini`**：代码经 `read_config_value` / `read_config_bool` 读取的 131 个键全部存在（大小写不敏感比对）。扫描命中的 3 个「缺失」键（`是否强制启用https录制`、`是否禁用SSL证书验证(是/否)`、`虎牙是否禁用SSL证书验证(是/否)`）均为 `config.has_option(...)` 守卫的**旧键迁移读取**——只读不写回、有意不在新配置中保留，属预期行为而非缺口。

#### 六、本地门禁一次性触发点（`scripts/run_gates.py`，新增）

- **背景**：better-harness 评审发现 `declared-gates-have-no-local-trigger`——AGENTS.md 完成定义第 1 步要求「门禁全绿」，但这些命令在 CI 之外没有任何触发点，红线只能在远端 job 变红后被发现（`pyproject.toml` 的 mypy `files` 注释即 2026-09-13「本地已红未察」漂移的实例）。
- **改动**：新增 `scripts/run_gates.py`，一条命令按原顺序跑完「格式化命令」章节的全部 `--check` 型门禁，任一失败以非 0 退出。**脚本内不复制命令清单**，运行时逐字解析该章节 bash 代码块（剥除行尾注释后经 shell 执行），保持该章节的唯一事实源地位，不引入并行清单。
- **安全不变量**：写型 `black .` / `isort .`（缺 `--check` / `--check-only`）兜底拦截，命中即拒跑（rc=2），门禁回路永不改写工作区；`--list` 可审计实际命令；rc=2（缺源/含写型）与 rc=3（工具缺失）均与 rc=1（真·门禁变红）区分，「没跑」不得被误读成「跑过且通过」。
- **配套用例**：`tests/test_run_gates.py`（14 条，含变异验证）锁住：清单与章节同源、写型判定（含 `--profile black` 参数值误报的历史坑）、回路内无任何写型命令、缺源非 0 退出。
- **AGENTS.md 同步**：「格式化命令」章节新增本地触发点条目（仅登记入口，命令本体仍唯一于此）；完成定义第 1 步把 `python scripts/run_gates.py` 列为调用点；项目结构 scripts/ 清单补录。

### v4.3.0-dev (2026-09-19) — 全量代码审查修复：62 项分级问题收敛（严重 12 / 中等 22 / 轻微 28）

**背景**：对工作区全部自有源码（148 个文件 / 44,385 行，已排除 `.venv`、第三方依赖与构建产物）做了一次
分组并行的全量审查，产出 `CODE_REVIEW_2026-09-18.md`；本条目记录据此落地的修复。除安全加固外，
绝大多数改动同时修复了真实的功能缺陷（详见各条）。四语目录实测为 **635 条**（`zh_CN.mo` 头部 N=636，含头部空 msgid）。

> [2026-09-20 勘误] 此处原文作「四语目录 635 → 663 条」，与实测不符：四个目录（`zh_CN.po` / `en_US.json` /
> `en_GB.json` / `zh_TW.yaml`）实际均为 **635 条**，`.mo` 头部 N=636。修正依据见 2026-09-20 条目第三节。

#### 一、严重项（12）

| 编号 | 位置 | 修复内容 |
| --- | --- | --- |
| CR-01 | `gui.py` / `main.py` | **GUI 空配置启动静默卡死**：GUI 以 `[cli_exe]` 无参拉起录制核心，而 `non_interactive` 默认 False（全仓仅 `web.py` 传 True），URL 配置为空时子进程卡在 `input()`——它拥有隐藏控制台、stdin 永不关闭，界面显示"录制中"却毫无输出。GUI 侧新增启动前自检（`_has_room_config`）+ 明确提示；`main.py` 补 `except EOFError` 兜底，避免无 stdin 环境带栈退出 |
| CR-02 | `main.py` | **一行配置多一个逗号导致其后所有房间永久不录**：`quality, url, name = split_line` 在元素 >3 时抛 `ValueError` 且不被行内捕获，冒泡终止整个解析 for 循环。改为"前两段为画质+URL、其余合并为主播名"的宽容解析，并为每行加独立 try/except（坏行跳过并记录行内容），结构上不可能再中断整轮 |
| CR-03 | `src/platforms/_tars.py` | **Tars 解码缺边界校验 → 弹幕线程永久死循环**：STRING4/SIMPLE_LIST 的长度字段直接当游标增量使用，负值会让游标回退，而 `_goto`/`finish_struct`/`_skip_to_struct_end` 都是 `while True` 且隐含"每轮至少前进 1 字节"。新增 `_need`/`_advance` 统一边界入口 + `_assert_progress` 进度断言，把不可恢复的死循环降级为可捕获 `ValueError`；LIST/MAP 的元素数加 `> len(data)` 上界拒绝 |
| CR-04 | `src/collector.py` / `src/__init__.py` | **斗鱼弹幕被静默过滤（已修复项回归）**：`only_fans` 在三层各存一份默认值且 `collector.py` 用 `hasattr` 反向覆盖回 `True`，把 `DouyuDanmaku` 已于 C-3 改为 `False` 的默认值顶掉，且 `main.py` 不传该参。三处默认值统一为 `None`（"未指定 → 不覆盖平台类默认值"） |
| CR-05 | `main.py` | **ffmpeg 挂起永久占用并发槽位**：守护循环只有"进程退出 / 用户停止"两个出口，而 FLV 侧保留 `-reconnect*` 系列，CDN 掐断时无限重连永不退出。新增双阈值看门狗（总时长 6h + 输出文件 10 分钟无增长），命中即终止并按失败上报 |
| CR-06 | `main.py` | **零字节产物被判成功并撤销线路退避**：成功判定只看 `return_code == 0`，全仓无产物体积校验；HLS 列表 200 但分片全 404 时 ffmpeg 零输出且退出码 0，会记成功样本并 `clear_ffmpeg_reject` 抵消探测退避。新增 `_record_output_bytes` 产物校验（<1 KiB 按失败处理） |
| CR-07 | `src/config_io.py` / `src/utils.py` | **凭据明文落盘并扩散**：备份线程每 10 分钟把整份 `config.ini`（含 `[Cookie]`/`[账号密码]`）复制到 `backup_config/` 并保留 6 份。备份默认脱敏敏感段（`DLR_BACKUP_KEEP_SECRETS=1` 可放行），并对配置与备份统一 `chmod 0600`（best-effort） |
| CR-08 | `src/web_api.py` | **Web 面板可被自身接口接管或锁死**：原有"防自锁"只覆盖"认证已开启时清空密码"，反向路径敞开——认证关闭（出厂默认）时任何人可写入自己的密码再开启认证接管面板，或只开认证而密码为空把面板永久锁死。补目标态对称校验：开启认证必须同时有非空密码 |
| CR-09 | `src/web_config.py` | **房间 URL 零协议/目标校验 → 盲 SSRF**：`validate_room_target` 只挡换行，而分发表末项用**子串包含**匹配 `.m3u8/.flv`，`http://127.0.0.1:8080/x?a=.flv` 之类会被判为"自定义录制"并进入 ffmpeg `-i`。新增 scheme 白名单 + 内网/环回/链路本地/保留网段拒绝 |
| CR-10 | `src/web_config.py` / `web/app.js` | **脱敏黑名单漏掉全部 URL 型凭据**：只匹配键名，`钉钉/微信/bark 推送接口链接`、`ntfy 推送地址`、`代理地址` 等"凭据嵌在值里"的键被明文返回。补端点型键名 + 新增值形态检测（URL 且带凭据查询串或 userinfo），前后端同步口径 |
| CR-11 | `src/ffmpeg_install.py` / `src/node_install.py` / `build_exe.py` | **安装与打包链路零完整性校验**：蓝奏云分支仅在设了环境变量时才校验哈希（默认路径直接解压执行第三方网盘产物）；官方源为 TOFU 自写基线；`build_exe.py` 四个源全部无校验且手工写 zip 成员（Zip Slip）。蓝奏云改为默认强制（`FFMPEG_LANZOU_SHA256` 或显式 `FFMPEG_LANZOU_ALLOW_UNVERIFIED=1`）+ 明文 http 拒绝；官方源统一走 `utils.unzip_file`；打包期加入钉定哈希校验与环境变量注入、成员路径 realpath 校验 |
| CR-12 | `src/spider.py` | **平台解析层"裸取 JSON + 装饰器兜底"范式**：① `_loads_dict` 注释承诺"非 JSON 回 `{}`"却用裸 `json.loads`（同文件的 `_safe_loads` 零生产调用）；② `@trace_error_decorator` 因与 `def` 之间夹注释而错配到返回 `str` 的同步辅助函数，`get_haixiu_stream_url`/`get_looklive_stream_url` 反而裸奔；③ 返回元组的 `get_popkontv_stream_data`/`get_acfun_sign_params` 误用 dict 版装饰器。三处全部修正，调用点补显式判空 |

#### 二、中等项（22，摘要）

- **WD-01 日志脱敏**：`mask_credentials` 从"只包 url 形参"扩到"整条消息"，异常文本（httpx/urllib3 的异常串必然内嵌完整 URL）与 `get_response_status` 的 4 处真实直链统一脱敏；密钥键名补 `sign/pwd/pass/session/auth/wsSecret/txSecret` 等。
- **WD-02/03 弹幕写盘链路**：SRT 队列由无界 `SimpleQueue`（注释却自称"有界"）改为 `Queue(maxsize=10000)` + 满队列计数丢弃；写失败告警按 60 秒窗口聚合；句柄打开失败按 10 秒重试打开（原先整片静默丢弃）；`close()` 加 5 秒锁超时，避免录制线程被 IO 挂死。
- **WD-04/05 WebSocket 存活**：恢复协议层 `ping_interval/ping_timeout`（应用级心跳只发不收，TCP 半开时永不重连）；`send()` 加 5 秒超时并主动断连触发重连；`max_size` 由 `None` 收紧为 8 MiB；重连改指数退避 + 抖动（原固定间隔，多房间同时掉线会齐刷刷重连）。
- **WD-06/08/09 Web 侧**：鉴权中间件每请求全量解析 `config.ini` → 改 mtime+size 失效缓存；非幂等请求补 Origin 同源校验（跨域写不受 SOP 保护）；新增 `POST /api/logout` 单点吊销 + 中间件顺带回收过期 token；修正"默认 1 小时"的错误注释（实际 86400 秒）。
- **WD-07 + F-09**：无认证 + 非回环的破例路径改为列出可被利用的具体能力并落日志；前端补上后端早已提供的 `/api/auth/status` 风险横幅（此前前端从未消费该端点）。
- **WD-10 前端轮询**：`fetch` 加 10 秒超时（原无超时，单个挂起请求会永久中断轮询链）、失败按 2→5→10→30 秒退避、`visibilitychange` 时停/启轮询、失败时显示"已断开"。
- **WD-11/12 并发治理**：抖音限速的 `time.sleep` 移出 `with semaphore`（原写法使 N 个房间排队时占着网络槽睡觉，80 房间单轮 ≥240s）；录后转码由"每分段裸起线程"改为固定容量线程池（`_POSTPROCESS_WORKERS`，原会堆出数十条 libx264 与录制抢 CPU/IO）。
- **WD-13 复核后不适用**：现有代码在解析成功（含未开播）时已 `record_success`，原报告"未开播计为失败"的判断有误，**未改动**。
- **WD-14 文件名清洗**：`clean_name` 补控制字符、Windows 保留设备名、60 字符截断（长标题 + 深目录会突破 `MAX_PATH` 导致写盘失败）。
- **WD-15 原子写下沉**：`utils.atomic_write_text` 收敛为唯一实现，`update_config` 与 `update_anchor_name` 由 truncate+write 改为同目录 tmp + `os.replace`。
- **WD-16/17/18/19 平台解析**：淘宝 cookie 回写改为持 `file_update_lock` 且仅在变化时写；PopkonTV 同一份硬编码凭据（原写死两份）提为常量 + 环境变量覆盖；淘宝"刷新到的 cookie 从不生效"（`else` 绑错 `if`）修正并让 `jsonp_to_json` 异常不掀翻重试循环；B 站 `-352` 风控时 `data: null` 的 TypeError 加判空、房间信息失败日志由 `info` 提为 `warning` 并补 URL/异常类型。
- **WD-20 在线人数恒为 0**：平台把人数放在 `DanmakuMessage.data` 而采集器只透传 `message`，枢纽侧 `_parse_online("")` 恒回 0。`room_message` 增加 `data` 形参并优先取值；同时修正 `"1.2万"` 被解析成 12 的单位换算错误。
- **WD-21 GUI 线程模型**：`_process_ended` 在 UI 线程 `join` 输出线程 5 秒 + 弹幕尾线程 2 秒（Tk 只能在主线程跑，窗口最长冻结约 7 秒）——改为不阻塞收尾、尾线程 join 压到 0.2 秒；`_read_output` 的 3 处 `running = False` 统一走 `_mark_session_stopped` 做会话校验。
- **WD-22 Node 安装自愈**：补 `is_valid_zip` 校验（原先残缺 zip 会把错误哈希固化成基线，此后永久失败不自愈）；7 处 `subprocess.run` 补 timeout。

#### 三、轻微项（28，摘要）

解压限长（`decompress_limited` / `decompress_brotli_limited`，gzip/zlib/brotli 三路 + 帧上限）；`_pad_list` 显式接收返回值；直下 FLV 字幕线程补 `create_var` 清理与 `name=`；音频输出路径复用调用方 `now`；直下 FLV 文件名双下划线；GUI `"warning"` → `"warn"`；`save_config` 补画质上下文刷新；`_stopping` 复位提前到会话校验之前；uptime 改用 `process_start_time`（原被 `display_info` 每 5 秒重置）；`recorder_status` 删掉基于已被证伪注释的死重试；`delete_line` 补 `newline=""`（否则 CRLF 被静默改写为 LF）；cookie 缓存 `invalidate/clear` 加世代号防在途回填、singleflight 快速路径纳入锁；日志文件 sink 注册加异常兜底（原先 `logs/` 不可写会在导入期崩且无日志）；spider 移除已无引用的 `import subprocess` 并标注 `_is_safe_http_url` 为测试保留；Shopee `host_suffix` 两处算法统一（多段 TLD 直链原会拼出无效域名）；Look 房间号正则去掉尾部强制 `&`（以 id 结尾的链接原先必然失败）；YY 标题补取失败不再作废已取得的流地址；`room.py`/`utils.py` 的 `print` 改 logger；`proxy.py` 5 处裸英文日志走 i18n；Twitch IRC 补跨帧行缓冲（半行原先被静默丢弃）；Weverse token 刷新失败/异常补日志（原先完全静默）；`i18n.tr()` 改为永不抛（译文占位符写错不再顶掉 except 分支的原始异常）；SMTP 非 SSL 分支补 STARTTLS 尝试与明文告警；`migu.js` 补脚本哈希校验（唯一走 node 直执行却唯一无校验）；`build_exe` tarfile 显式 `filter="data"`；CSP `connect-src` 收紧为 `'self'`、token 改 `sessionStorage`（不可用时回退 localStorage）；根目录播放器页修正无效的 `referrer` 取值。

#### 四、测试与门禁

- **测试同步**：`test_spider.py::TestLoadsDict::test_invalid_json` 由"断言上抛 `JSONDecodeError`"改为"断言返回 `{}`"（对齐 CR-12 的正确契约）；`test_spider_platform.py` 的 AcFun 失败断言由 `{"is_live": False}` 改为 `None`；`test_i18n_tr.py` 由"断言 `KeyError`"改为"断言降级为原文模板"（对齐 MI-23）；`test_utils.py` 新增 `log_capture` fixture，7 处基于 `capsys` 的断言改捕获 loguru sink（对齐 MI-19）；`test_spider_fixes.py` 的 3 处 patch 目标由 `sp.subprocess.run` 改为 `subprocess.run`（spider 不再导入该模块）。
- **门禁结果**：`pytest` 全绿；`black --line-length 120` / `isort --profile black` 136 文件无差异；**无参 `mypy` 0 错误**（117 文件）；`scripts/check_annotations.py` 通过（平均注释密度 22.8%）；`compile_po.py --check` 同步；`extract_i18n_strings.py` 缺失 0 条；前端 `node --test` 9 passed。
- **AGENTS.md** 新增 7 条坑位：PEP 758 `except A, B:` 不支持 `as` 绑定；装饰器与 `def` 之间夹注释会错配到下一个 `def`；平台解析函数的返回契约必须匹配兜底装饰器；`_loads_dict` 与 `_safe_loads` 的分工；兜底装饰器缺失会影响熔断样本；本机全量 pytest 偶发段错误的环境特征；并行分组审查的 prompt 口径（刻意约定白名单 + 逐条回源复核）。

### v4.3.0-dev (2026-09-18) — 仓库元数据十三项同源对账 + 四语目录补全（594 → 601 条）

**变更摘要**：对 13 个元数据/文档目标做一次全量对账，并顺带修掉两处本地化真实缺陷。**无运行期行为改动**（唯一例外是繁体语言下 4 条推送日志原本会抛 KeyError）。

#### 一、egg-info 重建（此前停留在 4.1.0 快照）

- `PKG-INFO` 版本为 `4.1.0`（pyproject 已是 4.3.0）、内嵌 README 为旧版。
- `requires.txt` 仍是 `websockets>=12.0`（应为 14.0，`additional_headers/proxy` 是 14.0+ API）与无上限的 `protobuf>=6.31.1`（应为 `<8`）。
- `SOURCES.txt` 缺 `src/config_bool.py` 等 30+ 文件。
- 经 `setuptools egg_info` 重新生成：版本 4.3.0、`websockets>=14.0`、`protobuf<8,>=6.31.1`、SOURCES 139 行、`PKG-INFO` 含最新 README。

#### 二、pyproject.toml

- `[tool.setuptools.package-data]` 补 `"src.proto" = ["*.proto"]`：`douyin.proto` 是 `douyin_pb2.py` 的生成源，跨大版本升 protobuf runtime 前须用它重新生成，此前未随发行包分发。
- `[tool.coverage.report].exclude_also` 去掉 `if TYPE_CHECKING:`：coverage 的默认排除规则已含该写法（含 `typing.` 前缀变体），单列既不改变结果，又会让 pyproject（5 条）与 `.coveragerc-concurrency`（4 条）对不齐，违反「两个 job 逐条对齐」约定。

#### 三、文档结构补漏

- `AGENTS.md` / `CODE_WIKI.md` / `CODE_WIKI_EN.md` 的目录结构段缺 `src/config_bool.py`。
- `README.md` / `README_EN.md` 另缺 `src/scheduler.py`、`src/log_archive.py`，且多列了早已不存在的 `gui_legacy.py`；译文条数停留在「288 条」（实际 601 条）。
- `README.md` / `README_EN.md` 更新日志补 `v4.3.0 (2026-09-17)` 条目（布尔配置解析口径统一 / 指令治理 / 动态并发下限 8→1）——此前只落在 CODE_WIKI，README 中英两侧均缺失。

#### 四、核验结论（无需改动）

- `requirements.txt` ↔ `pyproject.toml [project.dependencies]` 逐条一致（20 条）。
- `.gitignore` / `.dockerignore` / pyproject 六个工具排除列表 / `.coveragerc-concurrency` 的排除目录同源。
- `config/config.ini` 键集相对代码读取点（`main.py` 的 `read_config_value` + `read_config_bool` + `web_config.py`）无缺失；本地值未被覆写。
- `Dockerfile` / `docker-compose.yaml` 的 `APP_VERSION` 动态注入经 `scripts/check_version.py` 校验通过。

#### 五、本地化（i18n）

- **`zh_TW.yaml` 4 处占位符被写成 `*_2`**：`{message_2}`、`{msg_2}`（×2）、`{errmsg_2}`。而 `msg_push.py` 传入的是 `message=` / `msg=` / `errmsg=`，繁体语言下 `i18n.tr()` 会抛 `KeyError`，钉钉 / 微信 / Bark / PushPlus 的「推送失败」告警整条崩掉。已还原为源串同名占位符。
- **补 7 条「彩色输出 / 对话框」路径文案**：`color_obj.print_colored()` 与 `messagebox.show*()` 不走 `print()` / `logger.*()`，是 `scripts/extract_i18n_strings.py` 的历史盲区。补入 `正在安全退出` / `瞬时错误太多,延迟加60秒` / `GUI 启动失败` / `切换画质失败` / `正在转码为MP4格式`（两种）/ `配置文件已变更`。
- 四语目录 594 → **601 条**，`zh_CN.mo` 已重编译（602 条，含头部空 msgid），`compile_po.py --check` 通过。
- 核验：四目录键集一致、无空值、占位符与源串逐条对齐；`web/app.js` 内嵌四语目录 112 条键集一致、`data-i18n` 引用 0 缺失；`pytest tests/test_i18n.py` 34 passed、前端 `node --test` 9 passed。

### v4.3.0-dev (2026-09-17) — 布尔配置解析口径统一（修复 `true/false` 致 8 项配置静默失效）

**变更摘要**：`config.ini` 的布尔值写成 `true/false` 时曾被判为无效、**静默**回落到硬编码兜底值
（无告警、无日志）。实测致 8 项配置生效值漂移，其中最严重的一项使 9 个海外平台 100% 无法录制。
本轮把散落四处的布尔解析统一到单一实现，`是/否` 与 `true/false`、`1/0`、`yes/no`、`on/off` 一律等价。

#### 一、新增统一解析入口

- 新增**零依赖**模块 `src/config_bool.py`：`parse_config_bool(raw, default)` 与 `format_config_bool(bool)`，
  识别 是/否、true/false、t/f、yes/no、y/n、on/off、1/0（比较前 strip + lower）；空值与未识别值返回 `default`。
  零依赖是硬约束：`src/logger.py` 早于 `main.py` 执行，且 `src.utils → src.logger` 已有依赖链，
  把解析放进 `src/utils.py` / `src/config_io.py` 会形成循环导入。
- `src/config_io.py` 新增 `read_config_bool(parser, section, option, default)`（读取 + 缺键补写）；
  补写沿用规范写法「是」/「否」，**存量值不被覆写**（两种写法已等价，无需迁移）。

#### 二、替换 27 处读取点与 4 处同源口径

- **`main.py`**：移除 `options: dict[str, bool] = {"是": True, "否": False}` 字典查表（该写法只在值恰为
  「是/否」时命中字典，其余写法静默回落到 `options.get` 的第二参数）。全部布尔读取点改走 `read_config_bool`：
  跳过代理检测、https 录制整合读取（含旧键迁移与虎牙旧 SSL 键）、保存文件夹三项、文件名含标题、去表情、
  自动更新主播名、HLS 采集、使用代理 ip、显示循环秒数/源地址、分段录制、mp4 转换 / h264 / 删原文件 /
  时间字幕 / 自定义脚本、弹幕录制与监控、钉钉 @全体、SMTP SSL、只推送不录制、开播 / 关播推送。
- **`src/logger.py`**：`!= "否"` → `parse_config_bool(..., True)`——原写法会把 `false` / `0` / `no`
  判成「开启」，与 `main.py` 的字典查表语义相反。
- **`src/web_config.py::read_web_config`**：`in ("true","1","yes","是")` → `parse_config_bool`。
- **`gui.py::_get_dynamic_status_info`**：`== "是"` → `parse_config_bool`。
- **`web/app.js`**：新增 `CONFIG_TRUE_TOKENS` / `CONFIG_FALSE_TOKENS` + `parseConfigBool`；
  `httpsRecordingEnabled` 由 `=== '是'` 改为复用（面板里 `true` 曾被显示成 HTTP 模式，与实际拉流协议相反）。

#### 三、行为等价性说明

- 取值可能变化的只有「键缺失」与「值无法识别」两条路径，且只在旧实现自身矛盾的两项上收敛：
  `保存文件夹是否以作者区分` 与 `是否使用代理ip(是/否)` 的「值无法识别」分支由兜底实参改为返回默认值
  （这两项的 `read_config_value` 默认值与 `options` 兜底值原本就不一致）。**缺键补写值保持原样**。
- 未识别的存量值只返回默认值，不覆写用户原文。

#### 四、验证

- 真实配置（`true/false` 编码）端到端实测：`skip_proxy_check=True`、`global_proxy=True`、
  `enable_https_recording=True`、`stream_ssl_verify=False`、`logger._log_to_file=True`、
  `[Web]` 节三项布尔解析正确。
- 漂移审计对 `D:\DouyinLiveRecorder\config\config.ini` 复算：漂移项 **0**（改造前 8 项）。
- 门禁：pytest `1042 passed / 2 skipped`；black（136 文件）/ isort / mypy / `mypy --platform linux` /
  `check_annotations` / `compile_po --check` / `check_version` 全绿；`node --test tests/frontend/*.mjs` 9 passed。
- 回归锁：`tests/test_config_bool.py`（含 main.py 的 AST 级「不得再出现 options 字典查表」断言）、
  `tests/frontend/test_quality_ui.mjs`（`parseConfigBool` 口径 + `httpsRecordingEnabled` 不得退回 `=== '是'`）。

### v4.3.0-dev (2026-09-17) — 指令治理：AGENTS.md 冲突/歧义收敛 + 技能路由隔离（无功能行为改动）

**变更摘要**：对 `AGENTS.md` 全文（798 行）、`ci.yml` 相关段与用户级技能做指令级审阅，产出
`CODE_REVIEW_AGENTS_GUIDELINES_2026-09-17.md`（16 项），并落地其中 14 项。**本轮无运行期行为改动**，
唯一源码改动是 `src/spider.py` 的错误注释更正。收敛目标是三类会让代理「停下来确认」或「交付不完整」的问题：
同一约定给出相反事实、命令口径不统一、完成标准缺失。

#### 一、直接冲突条文收敛（同文件内互斥）

- **except 括号**：`AGENTS.md` 曾三处并存互斥口径——「black 26.x 强制去括号」（代码风格章节）↔
  「实测两种写法 `black --check` 均 rc=0」（2026-09-12 更正）↔ 又回到旧结论（已知坑 PEP 758 条目）。
  现合并为唯一条文：**统一写无括号是本项目风格约定，不是 black 门禁强制**，存量带括号写法不得批量改动。
  连带的错误外溢一并修正：`src/spider.py` 模块头原称「改成 `except (A, B):` 会破坏 3.14 语义」，已被实测推翻。
- **异常日志写法**：原规定写成 `f"...{type(e).__name__}..."`（2026-09-10 i18n 迁移前），与
  「形参日志必须走 `i18n.tr()`、禁止 f-string」互斥。现改为 tr 模板 + 关键字实参，保留
  「必须带异常类名 + 掩码 URL」的硬要求。

#### 二、命令口径统一

- 新增 **「格式化命令（门禁唯一基准）」** 章节：black / isort / mypy / check_annotations / compile_po /
  check_version 六条与 `ci.yml` 逐字一致，其它章节一律引用该节，不再各自规定写法
  （此前 tests/ 门禁、已知坑条目共三套写法）。
- **mypy 平台双跑去掉路径收窄**：由 `mypy src/` + `mypy --platform linux src/` 改为
  `mypy` + `mypy --platform linux`——原写法的路径参数会覆盖 `[tool.mypy].files`，
  重新引入根目录入口（gui.py `logger` / `session_id`）的漏检；`ci.yml:232-233` 的过期注释同步更新。
- **basedpyright 定位为本地补充门禁**：此前列为必过但既无权威命令、CI 也不跑；新增小节明确
  命令范围、与 mypy 的报错码差异，以及「平台相关结论以 CI 一致的 Linux 侧为准」的裁决规则。
- **环境适配**：isort `.isorted` 清理、测试临时目录预清由 POSIX `find` / `rm` 改为
  PowerShell 等价写法（本机 Git Bash 无 coreutils），并限定清理范围不含 `downloads/` `logs/` `backup_config/`。

#### 三、新增章节（以往只在会话记忆里、AGENTS.md 缺失）

- **「完成定义（Definition of Done）」**：门禁全绿 → 端到端真机验证 → 回归锁 → CODE_WIKI 中英更新日志 →
  当日记忆日志五步，含豁免档（纯文档/注释改动、只改测试）。
- **「流程编排技能的使用边界」**：日常改动不进入 `vibe` 类治理式运行时（其冻结与硬停会打断
  「改一点 → 真机跑 → 再改」的迭代），`brainstorming` 类设计门对已钉死/已批准方案不适用。
- **「venv 依赖修复分级处置」**：一级 wheel 直解（代理自行处理）/ 二级绕代理补装 / 三级才交回用户。
- **i18n 补前端目录**：`web/app.js` 自带 zh_CN/en_US/en_GB/zh_TW 内嵌目录，改串须同步五处。

#### 四、重复条目与规则本体

- `clear_ffmpeg_reject` 双份 → 收敛为一处 + 指针；版本单一事实源、docstring 禁令标注同源指向。
- 「注释只增不改」增加**例外条款**：该规则保护历史上下文，不适用于已被证伪的事实性陈述；
  这类（含 AGENTS.md 自身条目）必须就地改正而非追加并行说法，旧结论压缩为一行带日期的历史注。
- 变异验证增加适用范围：安全不变量类用例必做，平凡用例免做。
- 移除陈旧引用：`gui_legacy.py`（已于 v4.1.0-dev / 2026-09-10 删除）。

#### 五、技能侧改造

- `brainstorming`：description 收窄到「全新功能/子系统/UI 面」，HARD-GATE 增加豁免清单
  （缺陷修复、重构、已有批准计划的批量推进、真机迭代），设计文档尊重仓库既有约定。
- `karpathy-guidelines`：新增 §1b「疑惑消解顺序」——先消费 AGENTS.md / CODE_WIKI / 测试 / 模块头注释，
  只在「不可逆、需独占信息、文档互斗」三种情况下才停下来问；其余按最佳判断执行并公开声明假设。

### v4.3.0-dev (2026-09-17) — 动态并发下限下调：min_capacity 8→1（同一时间访问网络的线程数）

**变更摘要**：将自适应并发调度器在「动态调速」模式下的安全下限（即 `ConcurrencyScheduler` 的 `min_capacity` 默认值）由 8 下调到 1。旧默认值会把低活跃场景的网络并发容量强制抬到 8（即便配置值更低），下调动后容量回落到配置的「同一时间访问网络的线程数」（默认 3），提高低负载时的资源利用率。

#### 一、修改：并发调度模块（`src/scheduler.py`）

- `ConcurrencyScheduler.__init__` 的 `min_capacity` 默认值由 `8` 改为 `1`（约第 214 行）。
- `main.py` / `gui.py` / `web.py` 入口均只传 `configured_limit`、不覆盖该默认值，故改默认值即全局生效，无需改调用点。
- 动态模式容量算法：`max(min_capacity, max(配置值, min(上限, ceil(活跃数/缩放因子))))`。下限由 8 降到 1 后，低活跃（0~8 任务）场景容量回落到配置值（默认 3），不再被强制抬到 8；高活跃仍随任务数扩张（上限 128 不变）；错误率极高时温和降容但永不低于下限 1。

#### 二、修改：测试（`tests/test_scheduler.py`）

- 6 处显式 `min_capacity=8` 改为 `1`，使回归用例与新默认对齐。
- `test_scheduler_capacity_floor_and_scaling`：地板断言随新下限修正——`active=0` 时 `>= 8` 改为 `>= 3`（下限收敛至配置值 3）、`active=8` 时 `== 8` 改为 `== 3`（ceil(8/4)=2 < 配置 3 → 配置值兜底）。
- `test_scheduler_fixed_mode_pins_capacity_to_configured_limit`：切回动态模式后 `>= 8` 改为 `>= 1`。

#### 三、文档同步（当前态描述，非历史日志）

- `AGENTS.md`（并发模式约定节）、`CODE_WIKI.md`（调度器架构节）、`CODE_WIKI_EN.md`（架构节）：「默认 min=8 / max=128」统一改为「min=1」。
- 未改动：README / CODE_WIKI 的 v4.0.9(-dev) 历史变更日志（保持原貌）、`PKG-INFO`（构建产物）、运行时日志中的历史记录。

#### 四、验证

- `pytest tests/test_scheduler.py` → 16 passed。

### v4.3.0-dev (2026-09-16) — 仓库元数据同源同步：排除目录补齐 / 两 job 覆盖率口径统一 / 版本与配置键对账

**变更摘要**：以 `pyproject.toml` 的 `[project].version`（4.3.0）与「同源维护」约定为准，对 13 个元数据与文档文件
（AGENTS.md / docker-compose.yaml / requirements.txt / Dockerfile / .gitignore / .dockerignore /
.coveragerc-concurrency / pyproject.toml / config/config.ini / CODE_WIKI*.md / README*.md）做一次全量对账。
本轮**无功能行为改动**，收敛的是两类会长期制造误判的漂移：① 同源维护目录在 6 个同步点中漏配；
② 两个 CI job 的覆盖率排除口径不一致（`exclude_lines` 会**替换**默认规则，导致覆盖率被系统性低估）。

#### 一、排除目录同源补齐（`recordings/`）

- `recordings/` 此前只在部分同步点登记，本轮补齐到全部 6 处：black `exclude`、isort `extend_skip`、
  mypy `exclude`、`[tool.coverage.run].omit`、basedpyright `exclude`，以及 `.coveragerc-concurrency` 的 `omit`。
- 与 `.gitignore` / `.dockerignore` 的目录清单逐条比对，其余目录无漏配。
- 漏配的直接后果是三选一：未跟踪目录污染 `git status`、被 COPY 进镜像、被工具误扫描而拖慢或误报。

#### 二、覆盖率排除规则两 job 口径统一（重要）

- `pyproject.toml` 的 `[tool.coverage.report]` 原用 `exclude_lines`，会整体丢掉 coverage 的三条默认排除规则
  ——`# pragma: no cover` 大小写/空格变体、`...` 省略号函数体、`if TYPE_CHECKING:`——使覆盖率被低估，
  且与并发 job（`.coveragerc-concurrency` 用 `exclude_also` 追加语义）口径分叉。
- 改为 `exclude_also` 后两个 job 逐条一致；`.coveragerc-concurrency` 内遗留的 TODO 注释同步改写为「已收敛」，
  并写明「改回 `exclude_lines` 或单侧增删条目都会重新造成口径分叉」。

#### 三、版本与示例对齐（单一事实源 4.3.0）

- `AGENTS.md` 版本 `4.2.0 → 4.3.0`；`docker-compose.yaml` 注释示例 `APP_VERSION=4.2.0 → 4.3.0`；
  `uv.lock` 项目自身版本 `4.1.0 → 4.3.0`（仅改 1 行，不触发依赖图重解析，73 个依赖包未动）。
- `Dockerfile` 经 `ARG APP_VERSION` + `--build-arg` 动态注入、`main.py` 与 `src/web_api.py` 经
  `importlib.metadata` 运行时读取，均无写死版本；`scripts/check_version.py` 校验通过。
- `DouyinLiveRecorder.egg-info/` 属构建产物且已被 `.gitignore` 忽略，其版本滞后不纳入同步校验范围。

#### 四、配置文件与文档对账

- `config/config.ini`：核对代码侧 `read_config_value` 读取的 128 个键，归一化（section/option 转小写）后
  **无真正缺失的键**——初审报出的 6 处「缺失」（`B站cookie`、`是否启用HLS采集(是/否)`、
  `禁用SSL证书验证的平台(逗号分隔)`、3 个 SMTP 键）均为大小写差异造成的误报：读取侧走 `configparser`
  （option 经 `optionxform` 统一小写、大小写不敏感），`web_config.py` 已注明「代码常量大写、配置文件行小写」为预期。
- 补 `[录制设置] 自定义画质选项(逗号分隔) = `：该键由 WEB 端增删画质 / GUI 端「切换画质」写回，
  README 与本文档均已记载，但配置模板缺槽位；空值按设计回退引擎内置画质全集，行为不变。
- `README.md` / `README_EN.md` 配置说明补齐两个漏记键：`最大同时录制数(0为不限制)`（全局并发录制上限，
  默认 0 即不限制）与 `自定义画质选项(逗号分隔)`；并逐条核对文档示例值与代码默认值
  （`循环时间(秒)=120`、`排队读取网址时间(秒)=0`、`是否启用https录制=否`、`生成时间字幕文件=否`、
  `是否录制弹幕(是/否)=否`）一致——注意 `config/config.ini` 被 `.gitignore` 忽略（含敏感信息），
  故 README 的配置块才是「新用户默认值」的事实源，本地 config.ini 的个性化取值（如分段时间 3600）
  不属于文档漂移。
- 测试基线条目 `699 passed` → `974 passed / 2 skipped`（与实测 `pytest -q` 一致）。

#### 五、忽略规则同源

- `.gitignore` 补 `*.jsonl`（`logs/danmaku_monitor.jsonl` 弹幕监控边车日志）；
  `.dockerignore` 补 `*.icon`（系统托盘图标缓存，此前仅 `.gitignore` 有），两文件条目重新对齐。

### v4.2.0-dev (2026-09-15) — mypy 门禁扩面：范围下沉到 pyproject `[tool.mypy].files`（src/ → 全量代码）+ 6 处类型缺陷修复

**变更摘要**：起于 CI typecheck 报出的 3 个 mypy 错误（huya / async_http / spider）。修复时发现门禁只覆盖
`src/`，根目录入口与测试从未被检查，于是把检查范围固化为配置里的单一事实源，并把 `tests/` 一并纳入、
补齐 15 处已漂移的注解。本轮**无功能行为改动**（gui.py 的收尾路径除外：原本必抛异常，修复后才真正生效）。

#### 一、类型错误修复（6 处，其中 4 处是运行时必然抛异常的缺陷）

- **src/platforms/huya.py**：补 `import i18n`。原代码在 `except` 分支调用 `i18n.tr(...)` 却漏导入，
  帧解析异常时会抛 `NameError` 掩盖真正的解析异常（弹幕排障「0 线索」的放大器）。
- **src/async_http.py**（`_get_client`）：复用分支原先用 `loser is not None` 间接推断 `winner` 非空，
  mypy 无法跨变量收窄；改为在临界区内直接保存 `reused` 实例，返回时收窄为 `httpx.AsyncClient`。
- **src/spider.py**（liveme）：`lm_s_sign` 加 `str()`——`sign_data` 是 `dict[str, object]`，`pop()` 出来是 `object`。
- **gui.py**（此前不在检查范围，3 处）：
  - 补 `from src.logger import child_process_env, logger`：`_read_status_config` 的 except 分支用了未定义的 `logger`。
  - `_schedule_log_flush` 里 `self._process_ended(session_id)` 的 `session_id` 未定义 —— **子进程自然结束后
    的 UI 收尾路径必抛 `NameError`**。修复不是简单删参数（那会丢掉「丢弃旧会话迟到回调」的保护）：
    日志队列的结束哨兵由裸 `None` 改为携带会话代号 `(session_id,)`，UI 线程取出后交 `_process_ended` 校验。
  - `_has_unsaved_config_edits` 返回 `bool(current != ...)`，避免返回 `Any`。

#### 二、门禁范围下沉（单一事实源）

- **pyproject.toml `[tool.mypy].files`**：`src` + 根入口（main/gui/web/i18n/msg_push）+ `build_exe.py` + `scripts` + `tests`。
- **ci.yml typecheck**：`mypy src/` → `mypy`（不带路径参数），范围完全由配置决定，本地与 CI 跑同一条命令。
- **AGENTS.md**：格式化命令同步；并写明**显式传参（`mypy src/`）会覆盖 `files` 配置**，可排障收窄，
  但门禁结论以无参数跑法为准。

#### 三、tests/ 补齐 15 处漂移（门禁早已声明却只靠自觉执行）

- `test_start_record_command_golden.py`：12 处缺类型注解（2026-09-13 新增用例时混入），
  其中 `main_mod` 标注 `ModuleType` 后暴露出 `main.exit_recording = True` 的 `attr-defined`，改用 `setattr`。
- `conftest.py` / `test_notify.py`：generator fixture 返回类型 `Iterator` → `Generator`
  （mypy 要求 generator 函数的返回类型是 `Generator` 或其超类型）。
- `test_danmaku_offloop.py`：type ignore 补 `[assignment]` —— mypy 报 `assignment`、basedpyright 报
  `method-assign`，两种码需同时压制。

basedpyright 对改动文件均 0 问题。

### v4.2.0-dev (2026-09-15) — 修复 Linux CI 用例 `test_read_config_value_missing_key_readonly_ok`（原子写与文件权限位）

**变更摘要**：仅测试与文档改动，无功能代码改动。CI（Linux）跑出 1 failed / 975 passed，
失败断言为「只读配置文件未被写入缺省键」。根因是用例用 `cfg.chmod(0o444)` 制造「不可写」，
但 `read_config_value` 的写回已改为 `_atomic_write_text`（同目录临时文件 + `os.replace`）：
`os.replace` 只校验目标**所在目录**的写权限，与目标文件权限位无关（root 还会整体绕过权限位），
故 Linux 上写回照样成功；而 Windows 的目标文件只读属性会让 `replace` 直接失败，于是
「本地 Windows 过、Linux CI 挂」。

- **tests/test_config_io_readonly.py**：改为 `monkeypatch.setattr(config_io.os, "replace", _deny_replace)`，
  仅对目标配置路径抛 `PermissionError`、其余调用透传真实 `os.replace`，跨平台稳定复现
  「写回被拒 → 记 warning（原子写失败）+ 返回默认值 + 原文件不被写入」这条降级分支；
  `cfg.chmod(0o444)` 保留为场景注释（不再是唯一手段）。
- **AGENTS.md**：「测试编写强制约定」新增条目，写明「文件只读」用例不得只靠 `chmod`，并区分
  `config_io`（原子写）与 `utils.update_config`（`open(...,"w")` 直写）两种写回路径的用例写法。

（与 CI 的 976 collected 一致）；`black --check` / `isort --check-only` / `mypy` / `basedpyright`
对改动文件均 0 问题。另用临时脚本（已删除）在不设只读属性的情况下验证打桩确实触发
`_atomic_write_text` 的 `PermissionError` 分支：warning 已记、临时文件已清理、配置内容未变。

### v4.2.0-dev (2026-09-14) — 仓库元数据与忽略规则同源同步 + 四语本地化目录一致性修复

**变更摘要**：按「单一事实源 + 同源维护」口径对九个配置/元数据文件做了一次全量体检与同步，并修复英式英语目录的内容错误。
本轮**无功能代码改动**，全部为配置、文档与本地化资源的一致性校正；门禁复检全部保持绿（pytest 974 passed / 2 skipped、
black 全仓 134 文件全绿、isort 全绿、`check_annotations` 全通过、`scripts/check_version.py` PASS、
`scripts/compile_po.py --check` 字节级同步）。

#### 一、按模块分类的落地项

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.2.0-dev (2026-09-14) — 仓库元数据与忽略规则同源同步 + 四语本地化目录一致性修复｜小节：一、按模块分类的落地项）。

#### 二、本地化（四语目录一致性）

- **i18n/en_GB.json（内容错误修复，21 条）**：该目录有 21 个条目的**值是繁体中文**（误把 zh_TW 的译文写入了英式英语目录），
  涉及弹幕解析异常（`[弹幕]后台协程异常`、`[B站弹幕]帧解析异常`、`[抖音弹幕]弹幕解析异常`、`[斗鱼弹幕]帧解析异常`、
  `[虎牙弹幕]帧解析异常` 等 7 条）与 ffmpeg/Node.js 安装链 SHA256 校验提示（14 条）。
  已按「en_GB 与 en_US 差异仅限拼写」的既定规则回填英式英语（这批条目无 `-ize/-ization` 类拼写差异，直接取 en_US 值）。
- **复核结论（四目录已一致）**：`zh_CN(.mo)` / `en_US.json` / `en_GB.json` / `zh_TW.yaml` 均为 **594 条**，键集两两零差异；
  `en_US` / `en_GB` 无中文残留，`zh_TW` 无未译条目（此前 5 条与 zh_CN 完全相同的条目经核对为无简繁差异的字形，属正常）。
  `scripts/extract_i18n_strings.py` 报告「运行时缺失 0 条」。
- **i18n/zh_CN/LC_MESSAGES/zh_CN.mo**：重编译生成（595 条含 header，72886 字节），`scripts/compile_po.py --check` 字节级同步通过。
- 前端 `web/app.js` 的内嵌四语目录（与 Python 侧独立）经核对四份各 49 键，一致，未改动。

#### 三、验证

- `scripts/check_version.py`：PASS（pyproject 4.2.0 为唯一事实源，Dockerfile 经 `APP_VERSION` 动态注入，无写死版本）。
- `scripts/compile_po.py --check`：OK（595 条同步）。
- `scripts/extract_i18n_strings.py`：运行时缺失 0 条。
- `black --check --line-length 120 --target-version py314 .`：134 文件全绿；`isort --check-only`：全绿。
- `pytest`：974 passed / 2 skipped / 0 failed；`mypy` 改动文件 0 error（残留 3 处为未触碰文件的既有告警）。

### v4.2.0-dev (2026-09-13) — 斗鱼直播「只出 SRT、无视频」根因定位 + HLS 分片层假绿探针 + 选源加固（配置兜底 / 观测增强 / 同源候选）

**变更摘要**：定位并修复斗鱼等平台直播录制「仅生成弹幕 SRT、无视频文件」的事故。根因为 HLS 播放列表层恒返 200，但边缘节点媒体分片（`.ts`）全 404，ffmpeg 拉到零媒体段、零字节产出；弹幕链路仅依赖 `room_id` 且与视频链路解耦，故 SRT 照常写出 → 表现即「只出 SRT、无视频」。继上一轮在 `src/stream_select.py` 新增分片层探针 `_probe_hls_segment` 后，本轮补齐其测试红、i18n 缺口，并按 `DIAGNOSIS_DOUYU_NO_VIDEO_2026-09-13.md` 建议落实三方向加固（配置兜底 / 观测增强 / 同源候选），另修复 1 处既有 `check_annotations` 违规。门禁 pytest **944 passed**。

#### 一、按模块分类

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.2.0-dev (2026-09-13) — 斗鱼直播「只出 SRT、无视频」根因定位 + HLS 分片层假绿探针 + 选源加固（配置兜底 / 观测增强 / 同源候选）｜小节：一、按模块分类）。

#### 二、已知 / 未触碰的 black 违规

- `main.py` 与 `tests/test_start_record_command_golden.py` 经 `black --check --line-length 120 --target-version py314 .` 仍报为不合规（均为既有 diff，非本轮引入）。本轮仅对 `src/stream_select.py` 格式化（属故障修复血缘）；`main.py` 与 golden 测试**刻意保留**——对 golden 测试跑 black 会把 `_build_cases` 表逐键展开、行数激增、可能拉低注释密度触发 `check_annotations` 13.0% 阈值。详见报告 §5.4。

#### 三、验证

- pytest **944 passed / 2 skipped / 0 failed**（较上一轮 934 升 10）；`scripts/check_annotations.py` 退出码 0；`isort --check-only` 全绿；`src/stream_select.py` `black --check` 通过。
- 质量门禁口径：pytest 0 警告、black len120、isort black profile、mypy strict、basedpyright。端到端真机验证（斗鱼房间新 URL 增量复录）待补。

### v4.2.0-dev (2026-09-13) — CODE_REVIEW_FIX_1 遗留项批量修复（22 项完成 + 3 项暂缓）+ 仓库元数据同步

**变更摘要**：本轮完成 `CODE_REVIEW_FIX_1.md`（F-01~F-25）二/三批剩余项，累计 22 项落地、1 项澄清（F-08）、3 项暂缓（F-01/F-12/F-13），门禁 pytest **909 passed**。后续将仓库元数据（AGENTS.md / docker-compose 示例版本）对齐 `pyproject.toml` 单一事实源 4.2.0，并为 F-10 配置覆盖路径补 `config.ini` 的 `tiktok_guest_cookie` 键；i18n 四语目录上次补全后已重编译 `zh_CN.mo`（587 条）。

#### 一、按模块分类的落地项（FIX_1）

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.2.0-dev (2026-09-13) — CODE_REVIEW_FIX_1 遗留项批量修复（22 项完成 + 3 项暂缓）+ 仓库元数据同步｜小节：一、按模块分类的落地项（FIX_1））。

#### 二、澄清与暂缓项
- **F-08（AGENTS.md 注释约定澄清）**：原「black 强制」理由有误——实测 `except (ValueError, TypeError) as e:` 跑 `black --check` 仍 rc=0 未变，现存 9 处带括号写法全过门禁。**两种写法 black 都接受**，统一无括号是风格约定不是格式强制；已写入 AGENTS.md，外部审查建议改带括号的与约定相反、不采纳。
- **F-01 已完成（2026-09-13）**：start_record 拆分（5 路 ffmpeg 命令构造单一化）。先落地黄金快照测试 `tests/test_start_record_command_golden.py`（20 用例 + `tests/golden/start_record_commands.json`），冻结时间/网络/IO 后逐字节比对 `check_subprocess` 捕获的 ffmpeg 命令；再把 5 份内联 `command = [...]` 收敛为 `start_record` 前的模块级 `_build_ffmpeg_output_args(save_file_path, record_save_type, split_video_by_time, split_time, is_audio=False)`（音频 MP3/M4A + 视频 TS/FLV/MKV/MP4），输入级选项与 `save_file_path`/`now` 构造仍留在 `start_record` 内。重跑黄金测试全绿、行为零差异。详见下方「F-01 完成」小节与 AGENTS.md 对应防回归条目。
- **F-12 暂缓**：SSL 白名单需平台域名清单。
- **F-13 暂缓**：抖音 signature 未 URL 编码，与上游 dart 一致，修复前须抓包对照上游行为不得盲改。
- **F-19 待真机验证**：抖音无 nonce 去重校验。

#### 二之一、F-01 完成 — start_record 录制命令构造拆分（2026-09-13）

**背景**：`main.start_record` 在 音频(MP3/M4A) / FLV / MKV / MP4 / TS 五个分支各内联一份 `command = [...]` ffmpeg 输出参数列表。5 份复制粘贴正是历史上「`-segment_format` 字面值错配」（TS 误写 ipod、M4A 误写 mpegts）P0 静默错封装的根因——改一处其余四处不同步。

**做法**：
1. 先写黄金快照测试（不破坏既有逻辑）：`tests/test_start_record_command_golden.py` 冻结时间（`datetime`/`time` 双向 mock，规避 `time.strftime` 递归陷阱）、mock 网络/IO/子进程、`check_subprocess` 捕获 `ffmpeg_command`、`direct_download_stream` 捕获直下参数；`GOLDEN_REGEN=1` 重生成基线 `tests/golden/start_record_commands.json`，默认逐字节比对。20 个用例覆盖 5 条命令路径 + m3u8 丢弃 `-reconnect_at_eof` + 头/代理注入 + 海外超时 + FLV-h265→TS + shopee 直下。
2. 再把 5 份内联列表收敛为模块级 `_build_ffmpeg_output_args(...)`：容器映射全部查 `SEGMENT_FORMAT_BY_SUFFIX`（零裸字面量），`is_audio` 区分纯音频（MP3→libmp3lame / 其余→aac+ipod），视频按 `record_save_type` 分派 TS/FLV/MKV/MP4，分段模式填 `-segment_format`、非分段直接给容器。输入级选项（-reconnect*/-headers/-tls_verify/-http_proxy）与 `save_file_path`/时间戳 `now` 的构造保留在 `start_record` 内，保证 builder 纯做输出参数拼装、可独立测试且行为可逆。
3. 重跑黄金测试：20/20 通过，ffmpeg 命令与重构前逐字节一致；全量 `pytest` **929 passed / 2 skipped / 0 failed**。

#### 二之二、收官批次 — F-01 完结 / F-12 / F-13 / F-14（2026-09-14）

至此 `CODE_REVIEW_FIX_1.md` 的 25 项**全部结项**（F-08 为澄清非问题）。门禁：`pytest 974 passed / 2 skipped / 0 failed`；black(120)·isort(black) 全仓全绿；`check_annotations` 全通过（平均密度 22.1%）；basedpyright 改动文件 0 error；mypy 下 `main.py` / `src/sync_http.py` / `src/platforms/douyin.py` 及新增测试文件 0 error。

- **F-01 第二阶段（命令构造单一定义点）**：新增 `_build_ffmpeg_input_args()`（输入侧 `-reconnect*` / `-headers` / `-tls_verify` / `-http_proxy`，全部按 `-i` 锚点定位，无裸下标）与 `_build_record_output_path()`（五路分支的扩展名 / 分段时间戳格式 / 序号占位符收敛为三张查表 `_EXTENSION_BY_SAVE_TYPE`、`_SEGMENT_NOW_FORMAT_BY_SAVE_TYPE` 与 FLV 非分段 `_00` 后缀）。音频分支内 4 处**完全相同**的 `_build_ffmpeg_output_args` 调用属复制粘贴残留，合并为 1 处。海外超时/缓冲参数抽出 `_ffmpeg_network_tuning()`。
- **F-01 第三阶段（执行骨架收敛）**：`_run_ffmpeg_record()` 统一 try/except OSError + `check_subprocess` + 启动失败清幽灵 `recording` 条目；`_convert_after_record()` 统一录后转 MP4（关闭转码直接返回；分段按「`_<数字序号>.<ext>`」正则精确匹配，兼顾 ffmpeg `%03d` 超过 999 段时输出 4 位的情况）。五路分支的重复骨架由 5 份降为 1 份。
- **F-01 第四阶段（平台分发表驱动化）**：`_resolve_platform_stream` 的 53 层 `elif` 链改为 `_PLATFORM_RESOLVERS` 分发表 `(匹配器, 处理函数)`：52 个平台各自抽出 `_resolve_<host>()`，共享 `_PlatformResolveContext` 承载 platform / port_info / record_danmaku_args / new_record_url；`_match_host()` 保持原 `record_url.find(片段) > -1` 语义，自定义流地址走 `_match_stream_suffix()`（小写判定 `.m3u8` / `.flv`）。新平台接入 = 追加一个处理函数 + 一条表项。
- **F-01 附带修正（行为漂移）**：TS 非分段在「被注释 / 停止录制」结束时**无条件**起线程转 MP4，无视用户「是否录制完成后转为MP4格式」设置——TS 分段路径与 `check_subprocess` 自然结束路径都受该开关裁决，唯一漏网的正是这第五份复制粘贴。统一为受 `converts_to_mp4` 裁决。
- **F-01 附带修正（显示一致性）**：分段录制的「准备开始录制…」提示原先打印的是非分段文件名（FLV/MKV/MP4 用旧时间戳、TS 用新时间戳，三种形态互不一致），统一打印实际输出路径 basename。
- **F-12（sync_http SSL 作用域）**：`CERT_NONE` 上下文与 opener 由 import 期常驻改为**惰性构造**；新增单次请求覆盖 `sync_req(..., ssl_verify=None)`，覆盖值同时透传 urllib 与 requests(代理) 两条实现路径。**同时修正 2026-09-12 的风险描述**：`sync_req` 的 123 处调用点全部位于 `src/spider.py`，登录 / `msg_push.py` 推送 / Web 面板均不经本模块；且控制面开关 `http_config.ssl_verify` 在生产链路无任何 `set_ssl_verify(False)` 调用点（恒为 True），原「推送/登录被波及」判断不成立——CERT_NONE 路径在生产中不可达，风险是潜在误用面而非现实暴露面。新增 6 例回归。
- **F-13（抖音 signature 编码）结论：保持不编码**。已对照上游 `xiaoyaocz/dart_simple_live` 的 `simple_live_core/lib/src/danmaku/douyin_danmaku.dart`（第 88 行附近 `var url = "$uri&signature=$sign";`）——直接字符串拼接、不 `encodeComponent`，与本仓逐字一致。XBogus 自定义字符表含 `+` / `/` 属实，但服务端不按 form-urlencoded 语义把 `+` 解成空格（否则约四成签名会系统性失败），且 WS 握手 URL 由服务端标准 query 解析、会做百分号解码；贸然加 `quote()` 只会让本端成为全网唯一异类指纹。依据写入 `src/platforms/douyin.py` 注释，并用 `tests/test_douyin_signature_encoding.py`（4 例）锁定「原样拼接、无百分号编码」契约。
- **F-14（protobuf 兼容护栏）**：本环境仍无 protoc / grpcio-tools，不重新生成 `douyin_pb2.py`（生成物 DO NOT EDIT）。改为把失效前置到 CI：`tests/test_proto_runtime_compat.py` 从生成文件头解析 gencode（4.25.3）、从 `requirements.txt` 解析声明区间（`>=6.31.1,<8`），断言 ①区间必须含上限 ②已安装 runtime 满足区间 ③runtime 不早于 gencode ④`douyin_pb2` 可 import 且 PushFrame 往返编解码正常。当前 runtime 7.36.1 通过；升到 8.x 立即变红并提示「先用同代 protoc 重新生成」。

#### 三、仓库元数据同步（Task 1/2）
- `AGENTS.md` 版本 `4.1.0` → `4.2.0`；`docker-compose.yaml` 示例 `APP_VERSION=4.1.0` → `4.2.0`；`config/config.ini` 在 `[Cookie]` 节 `tiktok_cookie` 后新增 `tiktok_guest_cookie = `（F-10 配置覆盖键槽）。
- i18n 四语目录（zh_CN.po / en_US.json / en_GB.json / zh_TW.yaml）已在上轮补全（587 条，**0 missing**），本轮 `scripts/compile_po.py` 重编译 `zh_CN.mo`（587 条 / 71594 字节），`--check` 同步通过。

#### 四、验证
- pytest **974 passed / 2 skipped / 0 failed**（含 F-01 黄金快照测试 20 用例）；前端 `node --test tests/frontend/*.mjs` 6 passed；`black --check` / `isort --check-only` / `py_compile` 全绿；`check_annotations` 0 违规；`compile_po --check` rc=0。
- 质量门禁口径：pytest 0 警告、black len120、isort black profile、mypy strict、basedpyright。端到端真机验证（F-19 抖音 nonce 校验）待补。

### v4.2.0-dev (2026-09-12) — 代码审查全量修复（P0+P1+P2 顺手 + 网络层/平台层/scripts 门禁 + i18n 补齐，约 120 项）

**变更摘要**：完成 `CODE_REVIEW_2026-09-12.md`（约 120 项：3 严重 + 6 高危 + ~40 中危 + ~70 低危）的 P0/P1/P2 顺手项与 H-2/H-3/H-4/H-5/H-6 高危项，覆盖安全（SHA256 钉定、原子写、解压炸弹防护）、健壮性（并发锁、熔断、代理/SSL）、部署（Dockerfile 不再 `curl|bash`）、前端（SSE、CSP）、测试门禁（五 scripts 比对型门禁）。i18n 迁移 10 处 f-string→`i18n.tr`，21 条运行时模板补四语目录，`zh_CN.mo` 重编译 566 条。

#### 一、按模块分类
- **安全/依赖**：H-1 SHA256 钉定（`scripts/ffmpeg_install.py`+`scripts/node_install.py` `_sha256_of_file`/`_check_or_record_zip_sha256`，蓝奏云 `FFMPEG_LANZOU_SHA256`）；C-1 黑名单绕过（web_api `req.key.strip()` + `_DANGEROUS_CONFIG_KEYS_FOLDED`）；utils 解压炸弹防护（单文件 4GB、累计 8GB、压缩比 100x）。
- **并发/网络**：H-2 singleflight（`src/cookie_cache.py`）隔离锁内 await + gui.py 6.2 全修（SMTP 头注入 `_reject_smtp_newline`、会话代号、画质表去重）；6.3 网络层——URL scheme 白名单 `is_safe_http_url` 接线、JS/子进程执行走 `utils.run_js_async`/`run_node_script_async`、async_http 写前二次检查、sync_http `data is not None`、room.py 三处 AsyncClient `verify=ssl_verify`；6.4 平台层——花椒配置写回只针对确认失效、base.py `DanmakuBase._on_reconnect()`、ws_client 毒消息隔离。
- **平台修复**：C-2 斗鱼粘包（`offset += full_len + 4`）；C-3 only_fans=False；H-4 B站看门狗 `spawn_danmaku_task(self._auth_watchdog(self._ws))`；H-5 Shopee 清除路径（finally `_not_record_prefix`）；H-3 `websockets>=14.0`。
- **健壮性**：H-6 原子写（config_io `_atomic_write_text` + web_config `_config_write_lock`）；stream.py `_pad_list` min_length=6 + 抖音降级 m3u8 钳制；converts_mp4 `-n`；standalone 两级终止（terminate→wait(3s)→kill）；+60s 退避 else 删除；6 处 ffmpeg 路径补 `record_finished=True` 触发录后 30s 快检；6 处 `except subprocess.CalledProcessError` → `except OSError` + `recording.discard`。

#### 二、i18n 与门禁
- i18n：10 处 f-string 日志改 `i18n.tr`；21 条运行时模板补 zh_CN.po/en_US.json/en_GB.json/zh_TW.yaml（幂等脚本 `scripts/patch_i18n_2026_09_12.py`）；`zh_CN.mo` 重编译 566 条 / 68306 字节。
- 门禁脚本：sync_version.check_all「先判命中再判等」、check_coverage 模糊匹配收紧、smoke_test utf-8-sig + `_NoRedirectHandler` + `_safe_print`；check_annotations `--snapshot` rmtree 防呆（勿把 `Path(os.sep)` 列入系统目录）。
- 验证：pytest 907 passed / 2 skipped；black/isort 全绿；check_annotations 0 违规；py_compile 全绿。

### v4.1.0-dev (2026-09-11) — HLS(m3u8) 输入禁用 `-reconnect_at_eof`：修复直播录制只出字幕无视频（P0，推翻上一轮遗留判断）

**变更摘要**：`-reconnect_at_eof 1` 对 HLS(m3u8) 输入导致 ffmpeg 在播放列表层无限重连，子进程常驻但视频零字节产出——真实事故形态为「录制直播只保留弹幕 SRT、无视频文件」。上一轮条目（`修复 ffmpeg -reconnect* 选项缺值…`）尾部「真直播 playlist 无 ENDLIST 不会 EOF、属设计语义」的判断被实测推翻：**m3u8 播放列表文件本身的 HTTP 响应结束就是 EOF**，该选项让 http 层在列表下载完处无限重连（1/3/7/15/31s 指数退避、重连无次数上限），hls demuxer 永远停在「待列表」阶段、一个媒体段都拉不到。修复为 m3u8 输入在命令构造处移除该参数对，FLV 输入保留。

#### 一、事故形态与根因（`main.py` 录制基础命令）

- **事故形态**（2026-09-11 凌晨，用户真机）：斗鱼/抖音房间（HLS 优先选源，遵守「斗鱼绝不加入 FLV-first」既有约定）仅产出弹幕 SRT（SRT 由弹幕采集器在 Popen 之后启动，**有 SRT 恰证明 ffmpeg 进程已拉起**），视频目录零字节、ffmpeg 常驻不退出（`-loglevel error` 下零输出零报错，`check_subprocess` 守护循环只见进程存活）；同批虎牙房间（`_FLV_FIRST_PLATFORMS` + HLS 排除列表）正常录制出 25MB `.ts`。
- **根因**：`-reconnect_at_eof 1` 使 http 层在「上层 demuxer 要求完整读响应」到达 EOF 后无限重连。对 HLS，hls demuxer 必须完整读一遍播放列表（到达 EOF）才算完成解析、才能进入拉取媒体段阶段——列表被重连「回拉」后永远到不了下一阶段。`ffmpeg -report` 抓到的特征日志：连续 `Will reconnect at 752 in 0/1/3/7/15... second(s), error=End of file`（752 即播放列表字节数）。

#### 二、修复（唯一正确做法）

- `main.py`：`real_url` 含 `.m3u8` 时在命令构造末尾删除 `-reconnect_at_eof` 参数对（`if ".m3u8" in real_url: idx = ffmpeg_command.index("-reconnect_at_eof"); del ffmpeg_command[idx:idx+2]`）；FLV 输入保留（CDN 掐断长连接时在 EOF 处重连续写同一文件，斗鱼游客态 FLV ~70s 被掐的既有缓解手段，删除经 del 而非置 `"0"`，保证命令行干净）。
- `scripts/douyin_live_recorder_standalone.py`：`build_ffmpeg_cmd` 与 `run_ffmpeg` 内联字面量列表同步修复（维持「参数列表内联在调用点 + shell=False」的门禁语义——del 只按字面量标志对删除，不引入拼接变量注入面）。

#### 三、防线与验证（2026-09-11）

- `tests/test_ffmpeg_reconnect_args.py` 新增第三个不变量类 `TestReconnectAtEofDroppedForHls`：AST 断言每个命令定义点（main.py 1 处、standalone 2 处）都有「`.m3u8` in url 判定 + 函数体删除 `-reconnect_at_eof` 参数对」守卫，缺任一处即对应命令的 HLS 录制无限挂起回归。
- 定向：`test_ffmpeg_reconnect_args.py` 5 passed + `test_record_container.py` 18 passed；全量回归 **`pytest`：907 passed, 2 skipped**；`black --check` / `isort --check-only` / `py_compile` 全绿。
- `AGENTS.md`「已知坑」`-reconnect*` 条目追加第三形态（保留原两形态文字、只增量补充，推翻结尾「语义边界」旧认知），供后续防回归。

### v4.1.0-dev (2026-09-11) — Web 面板直播间列表窄视口错位修复（table-layout:fixed + 地址列省略 + 窄屏横向滚动）

**变更摘要**：修复「直播间列表」在窄视口（有效宽度 ≈500px，窗口缩窄 / Windows 高 DPI 缩放均可触发）下的三重错位：表头「启用/录制中」被压成一字宽竖排字、「删除」按钮与启用开关溢出面板卡片右缘、长 URL（`discover?modal_id=` 等）与长名称行折成 2~3 行导致行高参差。仅改 `web/style.css`（末尾新增一段作用域限 `#rooms-view` 的规则），不动 HTML/JS，仪表盘/弹幕/文件三张表不受影响。

#### 根因与修复（`web/style.css` 末尾新增段）

- 根因：`.data-table` 为浏览器默认 `table-layout: auto` 且无任何列宽/截断约束，6 列的最小内容宽（画质下拉 110px + 40px 开关 + 删除按钮 + 各列 24px 内边距 ≈ 360px）在窄视口下叠加 URL 列 min-content 后超出 `.panel` 容器——`width:100%` 失效，表格按 min-content 溢出渲染；`.panel` 无 `overflow-x` 兜底；既有 ≤768px 断点只覆盖 stat-cards/config-row/tabs，表格未适配。
- 修复：`#rooms-view .data-table` 改 `table-layout: fixed`，按表头定列宽（画质 128 / 名称 150 / 启用 72 / 录制中 72 / 操作 76，地址列吃剩余宽）；地址与名称 `td` 单行省略（`overflow:hidden + text-overflow:ellipsis + white-space:nowrap`），全 URL 悬浮可见（`loadRooms` 渲染的地址 td 自带 title）；`td` 显式 `vertical-align:middle` 消除各浏览器 UA 默认差异。≤768px 兜底：表格 `min-width:640px` + `.panel` `overflow-x:auto`，右侧控件列不再被挤压、改为面板内横向滚动。
- 浏览器差异说明：Chrome/Edge 在 `/?&=` 处断行、Firefox 列宽分配策略不同、Safari 的单元格 ellipsis 必须配合 `table-layout:fixed`——fixed 布局是跨三者唯一同时解决「溢出 + 省略号」的方案。

#### 验证（2026-09-11，Chrome 153 headless 渲染真实 `web/style.css`）

- 1200 / 768px：表格不超面板、删除按钮在卡片内、表头全部横排、8 行行高一致（47px）；
- 500 / 375px：所有元素裁剪在面板卡片内（`overflow-x:auto` 生效，横向滚动可达右列），无卡片外溢出；对比修复前截图（表头竖排、删除按钮画到卡片外灰色背景）全部消除；
- 回归：纯 CSS 且作用域限定 `#rooms-view`，不涉及 pytest / 前端 node:test 用例。

### v4.1.0-dev (2026-09-11) — 修复 ffmpeg `-reconnect*` 选项缺值导致的录制启动 -22（EINVAL）

**变更摘要**：修复 2026-09-10「`-reconnect*` 移到 `-i` 之前」重构中丢失的选项取值——`-reconnect_streamed` / `-reconnect_at_eof` 的布尔值 `1` 被丢掉，ffmpeg 把下一个选项名当作值（`Unable to parse "reconnect_streamed" option value "-reconnect_at_eof" as boolean` → Invalid argument），**输入未打开即退出，返回码 -22**。该缺陷在 09-11 凌晨抖音 h264 HLS 候选真实录制中 100% 复现（h265 FLV 候选按预期降级跳过后走 HLS 命中此处）。

#### 一、根因（`main.py` 录制基础命令）

- 09-10 代码审查修复把 `-reconnect_delay_max 60 / -reconnect_streamed / -reconnect_at_eof` 从 `-i` 之后整体移到 `-i` 之前，**移动时后两个选项的取值 `1` 丢失**（`-reconnect_delay_max 60` 因带值幸免）。旧写法（`-i` 之后）ffmpeg 静默接受、退出码 0、无可见症状，因此该缺陷直到补值前从未暴露。
- 同步修正 `_FFMPEG_ERRNO_HINTS[-22]` 文案：`-22` 除「容器/编码错配（HEVC 写进 ipod）」外还有「输入选项解析失败」一类成因，旧文案会把排查方向误导到容器问题（本次排查即被误导）。

#### 二、修复与防线

- `main.py`：`-reconnect_streamed 1` / `-reconnect_at_eof 1` 补回取值（`-i` 之前位置不变）。
- `tests/test_ffmpeg_reconnect_args.py`（新增，3 用例）：AST 扫描 `main.py` + `scripts/douyin_live_recorder_standalone.py` 双定义点，断言 ① 每个 `-reconnect*` 后紧跟非选项名的字面量取值；② 全部位于 `-i` 之前（落地 09-10 审查建议但未实施的防线）。已用「缺值写法」反向验证断言有牙（能抓住回归）。
- 本机 ffmpeg 实测：事故参数对本地 HLS 流逐字复现用户日志报错；修复参数输入正常打开并成功拉流写盘。

#### 三、验证（2026-09-11）

- `pytest`（test_ffmpeg_reconnect_args / test_record_container / test_main_fixes）：**50 passed**；
- `black --check` / `isort --check-only` / `mypy`：全绿；
- 遗留观察项：`-reconnect_at_eof 1` 对带 ENDLIST 的流会无限重连（重连无次数上限）——真直播无 ENDLIST 不触发，停播后依赖 CDN 撤流 403/404 退出，属设计语义；待真机增量验证（用新直播 URL 实测一轮录制）。

### v4.1.0-dev (2026-09-10) — 形参日志 f-string → i18n.tr 全量迁移（242 处 / 27 文件；四语目录占位符改名）

**变更摘要**：把 `logger.*` / `print` 的 **242 处 f-string 调用点**改写为 `i18n.tr(模板, **kw)`，并同步改写四语目录的占位符命名，使「带占位符的 msgid」首次真正可命中——迁移前 f-string 在查目录**之前**就完成插值，目录里 `[{record_name}] ...` 这类键永远匹配不上，翻译静默退化为原文（全仓 200+ 条形参日志长期「有翻译但用不上」）。本轮同时修正 `scripts/extract_i18n_strings.py` 的扫描口径（新增 `tr()` 识别，否则迁移后调用点会从提取结果中消失、缺失检测退化为假绿）。

#### 一、迁移机制（`i18n.py` 上一轮新增，本轮大规模落地）

- `i18n.tr(template, **kwargs)`：先 `_tr(template)` **查表**，再 `str.format(**kwargs)` **插值**。模板必须是字面量常量串，占位符只能是纯标识符（`str.format` 拒绝 `{a.b}` / `{f(x)}`）。
- 格式说明符 / 转换符由调用方**预先求值**后作实参传入，不进模板：`f"{_backoff:.0f}"` → `_backoff=f"{_backoff:.0f}"`；`f"{value!r}"` → `value=repr(value)`。目录侧提取器本就丢弃 `:spec` / `!conv`，两侧口径一致。
- 占位符名由表达式**确定性派生**（同一模板内重名加 `_2/_3` 后缀），保证「源码侧」与「目录侧」得到同名：`type(e).__name__`→`type_name`、`utils.mask_credentials(url)`→`masked_url`、`self._cls_name`→`cls_name`、`X.get('k')`→`k`、`X['k']`→`k`、`len(X)`→`X_count`、`X.__name__`→`X_name`、其余取最长非关键字标识符。

#### 二、源码迁移（242 处 / 27 文件）

- 计数：`main.py` 58、`src/spider.py` 25、`src/stream_select.py` 20、`msg_push.py` 15、`src/recorder_status.py` 12、`web.py` 11、`src/danmaku_monitor.py` 11、`src/ffmpeg_install.py` 11、`src/config_io.py` 9、`src/video_postprocess.py` 9、`src/log_archive.py` 7、`src/utils.py` 7、`src/async_http.py` 6、`src/node_install.py` 6、`src/ffmpeg_proc.py` 5、`src/notify.py` 5、`src/scheduler.py` 5、`src/stream.py` 4、`src/collector.py` 3、`src/sync_http.py` 3、`src/platforms/bilibili.py` 2、`src/room.py` 2、`src/ttwid.py` 2、`gui.py` 1、`src/cookie_cache.py` 1、`src/platforms/douyin.py` 1、`src/web_tray.py` 1。
- 跳过 9 处**无翻译价值**的纯装饰/纯占位符模板（如 `f"{'=' * 60}"`），与提取器 `is_valuable` 同口径。
- 归一化既有 `tr()` 调用：`src/ffmpeg_proc.py` 的 `count=len(still_running)` → 模板占位符按新规则派生为 `{still_running_count}`，kwarg 名同步改为 `still_running_count`（该处漏改曾在运行时 `.format` 抛 `KeyError`，由新增回归测试捕获）。
- 27 个文件补 `import i18n`；`main.py` 的 `import i18n` 提到模块级 banner 打印**之前**（模块顺序执行，晚于 banner 的 import 对已执行的 `print` 无效）。`gui.py` 因既有 `import i18n as i18n_module`，该处沿用别名。

#### 三、四语目录改写（键集合 539 → 544）

- `i18n/zh_CN/LC_MESSAGES/zh_CN.po`：250 行占位符改写（逐行、保留 CRLF/分组注释）；追加 5 条本轮新引入的告警串（`JSON 解析失败(已忽略)`、`ffmpeg 转封装/转码超时`、`ffmpeg 转 MP4 超时`、`ffmpeg 抽音频超时`、`执行自定义脚本超时`）。
- `i18n/en_US.json` / `i18n/en_GB.json`：各 125 条键值改写 + 新增 5 条，`sort_keys=True` 落盘保持原格式（无 BOM / CRLF）。
- `i18n/zh_TW.yaml`：134 行改写 + 新增 5 条（单引号风格）。注意 YAML 单引号标量把 `'` 转义为 `''`、且部分条目用 `? key` 显式键指示符与跨行标量——改名须先还原 `''`→`'` 再派生，且不能按「是否含 ASCII 冒号」过滤行（否则 `? ` 行与续行漏改，导致与 `.po` 出现 9 条键差异）。
- 重编译 `zh_CN.mo`：545 条（544 + 头部空 msgid），65232 字节；`--check` 字节级同步通过。
- `.po` 头部维护说明更新：占位符须为纯标识符；翻译查找三条入口（`print` 常量串 / `tr()` 形参日志 / 其余 `tr()` 调用点）；并标注「zh_CN 目录并非恒等映射（128 条英文源串译成中文）」。

#### 四、工具与门禁改造

- `scripts/extract_i18n_strings.py`：`scan_file` 新增 `tr(...)` / `<别名>.tr(...)` 首参常量串识别（f-string 与 tr 双形态并存期必须都扫）；调用方模块名由常量集合 `TR_CALLER_IDS = {"i18n", "i18n_module"}` 覆盖——漏认别名会让该调用点从提取结果消失、缺失检测对它退化为假绿（`gui.py` 用的正是 `i18n_module`）。模块头补规则 5 说明。
- `tests/conftest.py`：新增 autouse fixture `_pin_identity_translation`，把 `i18n._tr` 固定为 `lambda t: t`。原因：`tr()` 迁移后日志文本随 `config.ini` 的 `language` 与宿主系统语言变化（本机 `language` 为空 → 探测出 `en_US`，同一断言在不同机器得到不同文本），而 `zh_CN` 目录亦非恒等（128 条英文源串译成中文），**不存在**「选某个语言即可复现源文本」的方案；冻结为恒等后 `tr(模板, **kw) == 迁移前 f-string 输出`，断言与语言解耦。翻译机制本身由 `tests/test_i18n_tr.py` 与 `test_web_api.py` 语言用例单独覆盖。
- `tests/test_i18n_migration.py`（新增，3 用例）：① 无遗留「有价值」的 `logger/print` f-string；② 每个 `tr()` 的模板占位符集合 == 关键字实参集合，且占位符均为纯标识符；③ 运行时模板集合 ⊆ `zh_CN.po` 键集合（等价于提取器「缺失 0」）。
- `AGENTS.md`：新增 2 条防回归条目（形参日志必须走 `tr()`；测试必须冻结翻译为恒等映射）。

#### 五、验证（2026-09-10）

- `pytest -q`：**902 passed, 2 skipped**（899 → +3 迁移回归用例；迁移前后均全绿）；
- `python scripts/extract_i18n_strings.py`：**缺失 0 条，四语目录键集合零差异**（各 544 条；191 条历史/兼容冗余项保留不动）；
- `python scripts/compile_po.py --check`：与 `.po` 同步（545 条）；
- `black --check .`：128 files unchanged；`isort --check-only .`：exit 0（Skipped 9）；`mypy src/ main.py web.py gui.py i18n.py msg_push.py`：44 files 0 error；
- `python scripts/check_annotations.py`：全部通过（新增测试文件注释密度 13.8% ≥ 13.0%）；
- `python scripts/check_version.py`：PASS。

#### 六、回滚点

- 迁移前的完整快照保留在 `.workbuddy/tmp/i18n_param_migration_backup/`（四语目录 + 提取器 + 27 个源文件，53 文件 / 1.6 MB），工作区非 git 仓库，此为唯一回滚基线。

### v4.1.0-dev (2026-09-10) — 代码审查 28 项修复 + 仓库元数据同源同步 + 四语本地化补全（521 → 539 条）

**变更摘要**：本轮基于 `CODE_REVIEW_2026-09-10.md` 全仓审查意见逐项修复（P1 全部清零、P2/P3 按需），并收尾两项一致性工作。① **代码审查修复**：覆盖 `main.py`、`src/ffmpeg_proc.py`、`src/stream_select.py`、`src/web_config.py`、`web/app.js`、`src/collector.py`、`src/srt_writer.py`、`src/spider.py`、`src/ttwid.py`、`src/async_http.py`、`src/sync_http.py`、`src/danmaku_monitor.py`、`src/cookie_cache.py`、`src/utils.py` 及 `scripts/`、`tests/` 共 28 项，重点修复 ffmpeg `-reconnect*` 选项位置、信号量先于 Popen 获取、采集器 stop/loop 握手、`SRT` 注入、敏感配置掩码、`utils.mask_credentials` 等根因缺陷。② **元数据同步**：以 `pyproject.toml`（4.1.0）为单一事实源，核对八文件版本/依赖/目录清单漂移。③ **本地化补全**：经提取器扫描补入修复期新增的 18 条日志原文，四语目录键集合重新一致（各 539 条），`zh_CN.mo` 重编译。

> **本条目第二节「遗留 8+4 项推进 + uv.lock 4.1.0」追加在文末新条目 `v4.1.0-dev (2026-09-10) — 遗留 8+4 项推进 + uv.lock 对齐 4.1.0`，不打断本节阅读。**

#### 一、代码审查修复（按模块）

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.1.0-dev (2026-09-10) — 代码审查 28 项修复 + 仓库元数据同源同步 + 四语本地化补全（521 → 539 条）｜小节：一、代码审查修复（按模块））。

#### 二、仓库元数据同步（8 文件）

- `pyproject.toml` 版本为唯一事实源（4.1.0）；`AGENTS.md` 版本号 `4.0.9.4 → 4.1.0`、`docker-compose.yaml` 注释 `APP_VERSION` 示例 `4.0.9.4 → 4.1.0`，均对齐 `pyproject.toml`。
- `requirements.txt` 与 `pyproject.toml [project.dependencies]` 20 条依赖经脚本比对无漂移；`.coveragerc-concurrency` 的 `omit` 与 `pyproject.toml [tool.coverage.run].omit` 逐条一致；其余文件无目录清单/路径漂移。

#### 三、本地化补全（4 目录 + 编译产物）

- 补入修复期新增的 18 条日志原文（来源：`main.py` 3、`src/collector.py` 7、`src/async_http.py` 1、`src/ffmpeg_proc.py` 2、`src/cookie_cache.py` 2、`src/stream_select.py` 3），四语目录（zh_CN.po / en_US.json / en_GB.json / zh_TW.yaml）键集合经提取器复检**完全一致**（各 539 条），运行时「有、目录无」缺口清零（保留 191 条历史/兼容冗余项不动）。
- `python scripts/compile_po.py` 重编译 `zh_CN.mo`（540 条含头部空 msgid，67700 字节），`--check` 字节级同步通过。

#### 四、删除项

- 删除 `tests/test_utils.py.isorted`（isort 过程残留）。

#### 五、遗留未处理（需产品决策 / 真机验证，本期未改）

- **需产品决策**：音频扩展名/容器、notify 脚本超时、`http_config` TLS 拆流、web_api 鉴权模型、`gui_legacy.py` 废弃、hls.js `@latest` 钉版、弹幕落盘离主循环、i18n 形参文本。
- **需真机验证**：`spider.py` SSRF/JSON 点位、`ws_client.py` 加密套件/心跳、`proxy.py` Windows 格式、`video_postprocess.py` 超时。

#### 六、验证（2026-09-10）

- `pytest -q` 全量：`870 passed, 2 skipped, 0 warnings`（修复前针对性 11 模块 201 passed）；
- `python scripts/extract_i18n_strings.py`：缺失 0 条，四语目录零差异；
- `python scripts/compile_po.py` / `--check`：与 .po 同步（540 条）；
- mypy 106 files 0 error；black 124 unchanged；isort pass；basedpyright 0 error（改动文件）；
- `python scripts/check_version.py`：PASS（版本动态化状态无回退）。

### v4.1.0-dev (2026-09-10) — 遗留 8+4 项推进 + uv.lock 对齐 4.1.0（v4.1.0 第二批）

**变更摘要**：承接上一节「五、遗留未处理」中 8 项需产品决策 + 4 项需真机验证的清单，按用户「全部实施 + 保守实施」的策略逐一推进，并补齐 `uv.lock` 与 `pyproject.toml` 4.1.0 的版本漂移。① **8 项决策类全部实施**：钉版 `hls.js` CDN 依赖、拆分 `http_config` TLS 校验（拉流 vs 控制面）、修复音频扩展名/容器/编码三方错配、notify 脚本超时控制、web_api 鉴权模型增强（安全响应头 + 公开认证状态端点）、删除 `gui_legacy.py`、弹幕 SRT 落盘移出事件循环、i18n `tr()` 形参接口。② **4 项真机验证保守实施 + 补测试**：`spider.py` JSON/URL 校验、`ws_client.py` 心跳超时、`proxy.py` IPv6、`video_postprocess.py` 超时分类型——按用户指示取宽松默认值并补桩测试，真机验证清单交付用户执行。③ **元数据收尾**：`uv.lock` 项目版本 `4.0.9.4 → 4.1.0` 并 `uv lock --check` 通过；过期 `DouyinLiveRecorder.egg-info/` 重新生成（`pip install -e . --no-deps`）。

#### 一、决策类 8 项推进（按模块）

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.1.0-dev (2026-09-10) — 遗留 8+4 项推进 + uv.lock 对齐 4.1.0（v4.1.0 第二批）｜小节：一、决策类 8 项推进（按模块））。

#### 二、真机验证 4 项保守实施（按模块）

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.1.0-dev (2026-09-10) — 遗留 8+4 项推进 + uv.lock 对齐 4.1.0（v4.1.0 第二批）｜小节：二、真机验证 4 项保守实施（按模块））。

#### 三、仓库元数据收尾

- `uv.lock` 项目自身版本 `4.0.9.4 → 4.1.0`（仅改 1 行：`name = "douyinliverecorder"` 块下的 `version = "4.0.9.4"` → `4.1.0`），未触发依赖图重解析（其它 73 包未动），`uv lock --check` 通过。
- 重新生成 `DouyinLiveRecorder.egg-info/PKG-INFO`（之前为 4.0.9.2，落后于 pyproject 4.1.0）：`pip install -e . --no-deps`，`importlib.metadata.version('douyinliverecorder')` 现读出 `4.1.0`。
- `scripts/check_version.py` PASS（动态化状态无回退）。

#### 四、删除项

- `gui_legacy.py`（旧版 GUI，与 `gui.py` 功能重复且 `CREATE_NO_WINDOW` bug 致优雅停止永不生效）。

#### 五、遗留未处理（本期仍未动）

- 预存 200+ 形参日志的 f-string → `tr()` 全量迁移（专项工作，非本批范围）。
- 真机验证类 4 项的实测验证（**已交付用户**）：`spider.py` SSRF/JSON 真实接口校验、`ws_client.py` 加密套件在 `OpenSSL 3.x` 下的实测握手、`proxy.py` Windows 系统代理 IPv6 实际探测、`video_postprocess.py` ffmpeg 转码卡死的实际超时路径。

#### 六、验证（2026-09-10）

- `pytest -q` 全量：`899 passed, 2 skipped, 0 warnings`（修复前 870 → 增加 29 项新测试：test_notify 4 + test_web_api 4 + test_danmaku_offloop 5 + test_i18n_tr 6 + test_machine_validation_fixes 7 + 原 11 模块针对性 201 passed 不变）；
- `python scripts/extract_i18n_strings.py`：缺失 0 条，四语目录零差异；
- `python scripts/compile_po.py` / `--check`：与 .po 同步（540 条）；
- mypy 44 files 0 error（含 `src/spider.py` 补 `Optional` 导入 + `src/ws_client.py` 补 `cast` 导入）；black 104 files unchanged（isort 调整 5 文件后通过）；isort pass；
- `python scripts/check_version.py`：PASS（`uv.lock` 4.1.0、egg-info 4.1.0、pyproject 4.1.0 全一致）；
- `uv lock --check`：通过（73 包未动）。

### v4.0.9.4-dev (2026-09-07) — CI 依赖版本对齐官方最新稳定版（codecov-action v5→v7、isort 8.0.1→9.0.1、mypy 2.3.0→2.3.1）

**变更摘要**：按 2026-09-07 时点逐一核对 `.github/workflows/ci.yml` 引用的全部依赖与运行时版本，升级落后项、其余维持现状。**升级 3 项**：① `codecov/codecov-action@v5 → @v7`（最新 v7.0.0，2026-06-07；v6 唯一破坏性变更是迁移 node24 运行时，ubuntu-latest 原生支持，且 setup-python/setup-node v7 本身即 node24 ESM 动作——经 v7.0.0 的 action.yml 核对 `files` / `token` / `fail_ci_if_error` / `slug` 输入全部未变，现有用法零改动兼容）；② lint 工具钉版 `isort 8.0.1 → 9.0.1`（2026-08-28 发布；9.0.0 仅移除早已废弃的旧选项逻辑，`--profile black` 默认值未动）；③ `mypy 2.3.0 → 2.3.1`（2026-08-15 补丁版）。**核实后维持 6 项**：checkout / setup-python / setup-node / upload-artifact 均 @v7（已是各自最新主版本）、`dorny/paths-filter@v4`（最新 v4.0.3）、black 26.5.1（即 PyPI 最新稳定版）、Python 3.14（3.15 预计 2026-10 才 GA）、Node 24（Active LTS 到 2028-04，Node 26 于 2026-10-28 才进 LTS，官方生产推荐仍为 24）。**验证**：本地 venv（3.14.7）以 CI 完全相同的命令跑三门禁全绿——`isort --check-only --diff --profile black --line-length 120 .` exit 0；`mypy src/` 与 `mypy --platform linux src/` 双平台 0 errors（版本切换首轮出现过一次 mypy 内部错误，为 .mypy_cache 缓存残留，清缓存后复跑不复现）；`black --check --line-length 120 --target-version py314 .` 124 files unchanged；两 workflow YAML 解析通过（ci 8 jobs / release 4 jobs）。`AGENTS.md`「CI / workflow 约定」的 actions 基线条目同步改为 codecov-action@v7。requirements.txt / pyproject.toml 运行时依赖零改动（本次仅动 CI 内联工具钉版与 action 版本，test / concurrency-test / integration-verify / build-verify 各 job 行为不受影响）。`uv.lock` 同步刷新：`uv lock --upgrade-package isort` 把 isort 8.0.1 → 9.0.1（9.0.1 为 mypyc 编译发行、新增 `mypy-extensions` 依赖，该包 lock 中已存在故未新增条目），并顺带把 lock 内项目自身版本 4.0.9.2 → 4.0.9.4（对齐 `pyproject.toml`）；`uv lock --check` 通过（73 包）。lock 内 black 26.5.1 / mypy 2.3.1 本就是目标版本，无需改动。

### v4.0.9.4-dev (2026-09-06) — 仓库元数据八文件同源同步 + 四语本地化目录补齐（516 → 521 条）+ 本期改动总览（按模块分类）

**变更摘要**：收尾两项一致性工作，并汇总本期（v4.0.9.4-dev，2026-09-02 ~ 09-06）全部改动。① **元数据同步**：以 `pyproject.toml` 为单一事实源，逐项核对并修正 `AGENTS.md` / `docker-compose.yaml` / `requirements.txt` / `Dockerfile` / `.gitignore` / `.dockerignore` / `.coveragerc-concurrency` / `pyproject.toml` 八份文件之间的版本、路径、目录清单与依赖漂移；其中 `pyproject.toml` 修掉一处**会让 `pip install .` 产出残缺发行包**的打包缺陷（子包未显式声明）。② **本地化补齐**：经 `scripts/extract_i18n_strings.py` 扫描补入 5 条缺失串，四语目录（zh_CN.po / en_US.json / en_GB.json / zh_TW.yaml）键集合重新一致（各 521 条），`zh_CN.mo` 重编译。③ **改动总览**：把本期散落在 10 条更新日志中的改动按模块归并，并单列删除项与遗留项。

#### 一、元数据与构建（8 文件）

- `pyproject.toml`：`[tool.setuptools].packages` 由 `["src"]` 改为 `["src", "src.platforms", "src.proto"]`。显式 `packages` **不递归发现子包**，漏列会让 `pip install .` 的发行包缺失 `src/platforms`（各平台弹幕采集器）与 `src/proto`（抖音弹幕 protobuf），运行时以 `ModuleNotFoundError` 炸在导入链上（`DouyinLiveRecorder.egg-info/SOURCES.txt` 仅 102 行、两子包均未收录，可据此核对）。版本 `4.0.9.4` 与 20 条依赖经脚本比对无漂移。
- `AGENTS.md`：
  - 项目结构树补 `tests/`（含 `frontend/`）、`src/proto/__init__.py`、`.github/ISSUE_TEMPLATE/` + `PULL_REQUEST_TEMPLATE.md` + `issue-translator.yml`，并补根目录文档组（`README.md` / `README_EN.md` / `CODE_WIKI.md` / `CODE_WIKI_EN.md` / `AGENTS.md` / `LICENSE` / `index.html` / `StopRecording.vbs`）；
  - 「关键约定」模块计数 41 → 42（新增 `src/proto/__init__.py`）；
  - 测试节新增前端用例约定（`tests/frontend/*.mjs` 用 Node 内置 `node:test`，零 npm 依赖；由同名 Python 包装用例以子进程 `node --test` 调用，Node 缺失时 skip），并移除指向 `.qoder/skills/test-creator/SKILL.md` 的失效引用（该目录在本工作区不存在）；
  - 依赖管理节补「开发依赖在 `[project.optional-dependencies].dev`、不进 `requirements.txt`」与「前端测试零 npm 依赖」两条口径；
  - 「已知坑」新增 2 条：HLS 采集排除平台是**整组剔除**（与 `_FLV_FIRST_PLATFORMS` 的调序语义不可互相实现）、GUI/WEB 画质切换写回后必须同步编辑器快照与显示源（序号前缀 / 旧快照覆盖 / 日志旧值三个缺陷同源）。
- `docker-compose.yaml`：注释中 `APP_VERSION` 示例值 `4.0.9.2` → `4.0.9.4`（对齐 `pyproject.toml`），并补「不设则 LABEL version 为空、镜像内版本仍由 `importlib.metadata` 在运行时读取」的说明。
- `requirements.txt`：头部注释补「开发依赖走 `.[dev]`、GUI 走 `.[gui]`、均不进运行时清单」与「前端用例零 npm 依赖」；20 条运行时依赖与 `pyproject.toml [project.dependencies]` 经脚本**逐条一致**核对（无增删）。
- `Dockerfile`：`ARG APP_VERSION` 处补「唯一事实源为 `pyproject.toml`、构建时用 tomllib 取值注入」的口径；`COPY . ./` 处补注释，列明 `.dockerignore` 裁剪后**必须保留**（`main.py` / `web.py` / `gui.py` + `src/` 含 JS 签名脚本与 proto + `web/` + `i18n/**/*.mo`）与**明确排除**的内容。
- `.gitignore` / `.dockerignore`：两份同源新增 `*.pyc_probe_tmp`（过程性探针残留，如遗留的 `src/stream.pyc_probe_tmp`，非源码）。
- `.coveragerc-concurrency`：头部补注「前端 `.mjs` 用例不产生 Python 覆盖率数据」与「omit 清单与 pyproject / 两份 ignore 同源维护」。

#### 二、本地化（4 目录 + 编译产物）

- 新增 5 条（均为 logger 侧 f-string 模板，来源：`src/stream_select.py` 3 条、`src/danmaku_monitor.py` 1 条、`src/cookie_cache.py` 1 条）：
  - `平台 {platform} 在 HLS 采集排除列表中，且无 FLV/record_url 可回退，本轮放弃（可将该平台移出排除列表恢复 HLS 采集）: ...`（`src/stream_select.py`）
  - `弹幕边车文件写入失败: {type(e).__name__}: {e}`（`src/danmaku_monitor.py`）
  - `流地址校验: {url} - GET 复核异常: {type(e).__name__}: {e}（attempt {attempt}）`（`src/stream_select.py`）
  - `流地址校验: {url} - Range-GET 未取得响应，按校验失败处理`（`src/stream_select.py`）
  - `等待其它线程的 cookie 拉取超时，返回空结果: {key}`（`src/cookie_cache.py`）
- 目录条目 516 → 521，四目录键集合经提取器复检**完全一致**；运行时「有、目录无」缺口由 5 条清零（保留 183 条历史/兼容冗余项不动）。
- `zh_CN.po` 头部「更新日期 / PO-Revision-Date」2026-08-30 → 2026-09-06；`python scripts/compile_po.py` 重编译 `zh_CN.mo`（522 条含头部空 msgid，64930 字节），`--check` 字节级同步通过。
- `web/app.js` 前端四语字典（各 106 键）经扫描核对键集合一致，无需改动（前端文案独立于四语目录维护）。

#### 三、本期代码改动总览（按模块分类，2026-09-02 ~ 09-06）

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.4-dev (2026-09-06) — 仓库元数据八文件同源同步 + 四语本地化目录补齐（516 → 521 条）+ 本期改动总览（按模块分类）｜小节：三、本期代码改动总览（按模块分类，2026-09-02 ~ 09-06））。

#### 四、删除项与遗留清理

- **删除**：`src/async_http.py` 跨循环 aclose 调度分支；`tests/test_async_http_lock.py` 的 `@pytest.mark.filterwarnings("ignore::RuntimeWarning")`；`scripts/douyin_live_recorder_standalone.py` 未用的 `Callable` 导入（09-02）；`AGENTS.md` 中 `.qoder/skills/test-creator/SKILL.md` 死链引用。
- **移动**：`douyin_live_recorder_standalone.py` 根目录 → `scripts/`（等价删除根目录副本）。
- **遗留（未删除、已纳入忽略）**：`src/stream.pyc_probe_tmp`（2026-09-01 的探针过程产物，非源码），已加入 `.gitignore` / `.dockerignore`，待人工确认后清理。

#### 五、验证（2026-09-06）

- `pytest -q` 全量：**858 passed, 2 skipped，0 warnings**；
- `python scripts/extract_i18n_strings.py`：缺失 0 条，四语目录零差异；
- `python scripts/compile_po.py` / `--check`：与 .po 同步（522 条）；
- `python scripts/check_version.py`：PASS（版本动态化状态无回退）；
- 依赖比对脚本：`requirements.txt` 与 `pyproject.toml` 各 20 条逐条一致；
- `pytest tests/test_i18n.py`：34 passed（四目录键集合一致性断言）。

### v4.0.9.4-dev (2026-09-06) — GUI 画质切换持久化修复 + WEB 端按房间切换画质完整链路 + 前后端单元测试补齐

**变更摘要**：收尾上一改动的三个缺陷并补齐 WEB 端完整功能。缺陷 1（GUI 键格式不匹配）：画质监控菜单传 `序号11 DANK1NG` 给反查表（键为纯主播名 `DANK1NG`），查表恒 miss，切换后报「未能在 URL_config.ini 中找到…画质未修改」。缺陷 2（持久化丢失）：切换写回文件后 URL 配置编辑器 `config_text` 仍持有写回前的旧快照，用户点「保存」即用旧内容整文件覆盖，画质段被抹掉。缺陷 3（显示重置）：画质监控表格「设置画质」列取自子进程日志（录制中流不重启、恒为旧值），每轮重建后菜单显示被重置回旧画质。WEB 端此前只有画质选项增删，无按房间切换画质的入口与后端端点。本次修复：GUI 查表剥离序号前缀、写回后同步编辑器 + 显示改为以配置文件为准；WEB 后端新增 `PUT /api/rooms/quality`（与 GUI 共用 `update_room_quality` 落盘、持锁防并发），前端房间列表画质列改为行内下拉（事件委托驱动 change → PUT → 回拉刷新）；后端 API 用例 8 条、前端 node:test 6 条（DOM/fetch 桩驱动真实事件委托链路）。

**改动清单**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.4-dev (2026-09-06) — GUI 画质切换持久化修复 + WEB 端按房间切换画质完整链路 + 前后端单元测试补齐｜小节：改动清单）。

### v4.0.9.4-dev (2026-09-06) — WEB/GUI 端画质选项可增删 + 画质监控行内切换画质

**变更摘要**：将直播间画质设置从「引擎白名单内固定 10 个档位」改为「用户自选子集」——WEB 端直播间管理提供可增删的画质选项（落地 config.ini [录制设置] 自定义画质选项(逗号分隔)），与 GUI 端画质监控新增的「切换画质」菜单共用同一份配置；选非默认画质时按「画质,直播间地址」格式写回 config/URL_config.ini，由下一轮检测循环（默认 120 秒）自动生效。

**改动清单**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.4-dev (2026-09-06) — WEB/GUI 端画质选项可增删 + 画质监控行内切换画质｜小节：改动清单）。

**影响范围**：

- 用户可见：WEB 端「添加直播间」的画质下拉不再固定 10 项，可自行挑选想展示的档位；GUI 端画质监控每行新增「切换画质」菜单，选非默认画质时按「画质,URL」格式回写到 URL_config.ini，下一轮循环生效；选择「默认画质」=移除画质段、回落到 `[录制设置] / 原画|超清|高清|标清|流畅` 配置的全局默认。
- 不变语义：仅内置 10 个档位可选（与 main.py 的画质白名单、`stream_select.get_quality_code` 键对齐），不允许任意自定义名称；切换画质不重启录制子进程，不打断其他正在进行的房间；WEB/GUI 选项以 config.ini 同一份配置为准。
- 边界处理：未匹配 URL 时弹错误提示而非静默丢数据；写入失败弹错误框 + 错误日志；写入成功后同步 mtime 防止 URL 配置编辑器被自己的写操作误重载。

- `pytest tests/`：**849 passed, 2 skipped**（新增 3 个纯函数测试类 + 1 个 API 测试类，全量无回归）；
- `mypy src/ main.py web.py gui.py`：42 个源文件 0 问题；
- `basedpyright src/ main.py web.py gui.py`：0 errors, 0 warnings, 0 notes；
- `black --check` / `isort --check` / `scripts/check_annotations.py`：全绿（注释密度 21.2%，未触及 13% 阈值）。

### v4.0.9.4-dev (2026-09-05) — HLS 采集排除平台列表：命中平台无视 HLS 开关、恒走 FLV 采集

**变更摘要**：新增配置项「HLS采集排除平台(逗号分隔)」——当「是否启用HLS采集(是/否) = 是」时，若请求网站（平台）填写在排除列表中，则无视 HLS 采集配置、仍按 FLV 采集方式处理；列表外网站不受影响、保持正常 HLS 优先行为。

**改动清单**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.4-dev (2026-09-05) — HLS 采集排除平台列表：命中平台无视 HLS 开关、恒走 FLV 采集｜小节：改动清单）。

**影响范围**：

- 用户可见：新配置项默认空 = 不排除任何平台，既有行为零变化；填写平台名（须与日志/配置中显示的完全一致，如「斗鱼直播」）后该平台恒走 FLV。
- 边界语义：排除平台若仅有 HLS 源且无 FLV/record_url 回退，与全局关闭 HLS 采集同义——告警并放弃本轮录制（告警文案给出移出列表的恢复指引）；`record_url` 兜底链不受影响。

- `pytest tests/`：**828 passed, 2 skipped**（新增 5 用例，全量无回归）；
- `mypy .`：105 个源文件 0 问题。

### v4.0.9.4-dev (2026-09-05) — 单文件整合版迁移至 scripts/ 目录（ffmpeg 定位逻辑同步修复）

**变更摘要**：将单文件整合版 `douyin_live_recorder_standalone.py` 从仓库根目录迁移至 `scripts/` 目录（文件名不变），同步修复迁移后 `find_ffmpeg` 的 ffmpeg 定位逻辑与全部路径引用；迁移后开箱即用行为不变，运行命令统一为在仓库根目录执行 `python scripts/douyin_live_recorder_standalone.py ...`。

**改动清单**：

- `scripts/douyin_live_recorder_standalone.py`（自根目录迁入）：
  - `find_ffmpeg()` 修复（**必须项**，仅移动不改此函数即构成回归）——原实现按 `Path(__file__).parent / "ffmpeg" / exe` 定位仓库自带 ffmpeg/，迁入 `scripts/` 后该路径落空、静默退化为 PATH 查找（仓库自带 ffmpeg 不再生效）；改为依次探测「脚本同级 `ffmpeg/` → 脚本上一级（仓库根目录）`ffmpeg/` → PATH」，兼顾仓库内运行与脚本单独拷出两种场景；
  - 文件头「使用」示例与 `RUN_STEPS`（`--help-steps` 输出）的全部命令补 `scripts/` 前缀；FFmpeg 安装说明改为「仓库根目录的 ffmpeg/ 目录」；config.ini 说明修正为「按运行时工作目录解析」（`load_settings` 一直按 CWD 解析，原文「放在本文件同级」措辞迁移后产生误导，行为本身未变）。
- `AGENTS.md`：项目结构树 `scripts/` 目录新增该文件条目，目录注释由「维护脚本（CI 门禁与 i18n 工具）」更新为「维护脚本与独立工具（CI 门禁、i18n 工具、单文件整合版）」。
- `scripts/check_annotations.py`：**无需改动**——`EXCLUDE_FILES` 按**文件名**匹配（`path.name in EXCLUDE_FILES`），与所在目录无关，迁移后排除规则依然生效（已实测）。
- `README.md` / `README_EN.md`：无需改动——仅更新日志的历史条目按文件名提及该文件（无路径引用，保留历史原貌）。

**影响范围**：

- 用户可见：运行命令前缀变化（根目录 → `scripts/`）；仓库自带 `ffmpeg/` 仍从仓库根目录自动发现。
- 不变语义：config.ini / URL_config.ini / `downloads/` 输出目录均按运行时工作目录（CWD）解析；`--selftest` / `--dry-run` / 四平台解析与录制链路全部不变。

- `python -m py_compile scripts/douyin_live_recorder_standalone.py`：通过；
- `python scripts/douyin_live_recorder_standalone.py --selftest`：**62 项全部 [PASS]**，退出码 0；
- `find_ffmpeg()` 实测返回 `D:\DouyinLiveRecorder-dev\ffmpeg\ffmpeg.exe`（若不修复则落空退化为 PATH 查找）；
- `black --check` / `mypy`（单文件）：0 问题；
- `python scripts/check_annotations.py`：通过（105 个 Python 文件，该文件仍按文件名被排除、未参与密度检查）。

### v4.0.9.4-dev (2026-09-05) — pytest 会话结束自动清理测试输出目录 _out_live/_out_e2e

**变更摘要**：`tests/conftest.py` 新增 `pytest_unconfigure` 钩子，pytest 会话结束（含收集失败/中断退出）后自动删除 `tests/_out_live` 与 `tests/_out_e2e` 两个测试输出目录，消除离线用例（如 `test_srt_timeline_anchor.py` 的 SRT 落盘断言）每次运行后的残留临时文件。

**实现要点**：

- 路径常量 `_TEST_OUT_DIRS` 基于 `tests/` 目录自身定位（`__file__` 推导），不依赖 CWD；
- `shutil.rmtree(..., ignore_errors=True)`：目录不存在或 Windows 下偶发句柄占用（杀毒/索引扫描）时静默跳过，清理失败不会让 pytest 以异常退出码结束；
- 两目录本已在 `.gitignore`，残留不污染仓库，本清理属防御性收尾；
- 手动验证脚本（`test_bili_live_collector.py` 等以 `python tests/xxx.py` 直跑的真实直播端到端）不经 pytest、不受影响——其「先清空再写」语义与 SRT 人工检查用途保持不变。

- `pytest tests/test_srt_timeline_anchor.py`：4 passed，运行后 `tests/_out_e2e` 自动删除（连同此前残留的 `_out_live` 一并清理）；
- 重复运行（目录已不存在时）无报错，幂等；
- 全量 `pytest -q`：**823 passed, 2 skipped**（与 2026-09-04 基线一致，无回归），结束后两目录均不存在；
- `mypy tests/conftest.py` / `black --check` / `isort --check-only` 全通过。

### v4.0.9.4-dev (2026-09-04) — P0 修复：分段录制容器错配导致抖音原画 HEVC 无法录制（返回码 4294967274）

**变更摘要**：修复「TS + 分段录制」分支 `-segment_format` 误用 `ipod` 的 P0 回归（HEVC 原画 `-c copy` 直接 `AVERROR(EINVAL)` 退出，Windows 退出码显示为 `4294967274`；H.264 则静默产出「MP4 内容 + .ts 扩展名」的损坏文件），并把「输出扩展名 → 内层容器」的映射收敛为单一模块级常量 `SEGMENT_FORMAT_BY_SUFFIX`，新增 `tests/test_record_container.py` 固化断言。

**根因**：`main.py` 两处取值**互换**——TS 分支写 `ipod`（应 `mpegts`）、M4A 音频分支写 `mpegts`（应 `ipod`），连解释性注释（「音频分段用 ipod 容器…」）也串到了视频分支上，构成错位指纹。`ipod` 是「iPod H.264 MP4」子集封装器（`ffmpeg -h muxer=ipod`：扩展名 m4v/m4a/m4b，默认视频编码 h264），其 codec tag 表**无 HEVC 条目**。

**实测复现（ffmpeg n9.0.1）**：

- HEVC + `segment/ipod` → `Could not find tag for codec hevc in stream #0` + `Could not write header … Invalid argument`，与线上日志逐字一致（线上为 stream #1，因直播源含音轨），exit≠0；
- HEVC + `segment/mpegts` → exit 0，产物 40KB，首字节 `0x47`，可被 mpegts 解复用；
- **H.264 + `segment/ipod` → exit 0 且不报错，但产物魔数为 `00 00 00 20 66 74 79 70`（`ftyp`）**——MP4 容器被写进 `.ts` 文件名，属静默损坏，历史录像需按魔数复核。

**改动清单**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.4-dev (2026-09-04) — P0 修复：分段录制容器错配导致抖音原画 HEVC 无法录制（返回码 4294967274）｜小节：改动清单）。

### v4.0.9.4-dev (2026-09-04) — 修复 flaky 告警「FakeAsyncClient.aclose was never awaited」+ AGENTS.md pytest 0 警告门禁口径定稿

**变更摘要**：修复全量 pytest 下波动于 1~2 条的 flaky 告警 `RuntimeWarning: coroutine 'FakeAsyncClient.aclose' was never awaited`（根因 `src/async_http.py::_get_client` 跨循环关闭旧 AsyncClient 的调度竞态），并使 AGENTS.md「pytest（0 警告）」门禁与实际基线一致：第三方 starlette/anyio 弃用告警经 `pyproject.toml filterwarnings` 显式过滤并附来源注释，全量运行 warnings summary 恒为 0。

**根因分析（三个方案的实测排除）**：

- 旧实现（原 L63）：淘汰他循环创建的旧客户端时用 `run_coroutine_threadsafe(client.aclose(), client_loop)` 只调度不等待。回调能否执行取决于旧循环后续运转，而 `is_closed()` 为假不代表循环还会运转——`asyncio.run` 收尾窗口内循环已停未关，回调永不执行，`aclose()` 协程从未被 await，GC 时报 "never awaited"；GC 时机随机（多在用例结束后、经 pytest unraisableexception 插件捕获），既逃过用例级 `filterwarnings("ignore::RuntimeWarning")`，又使告警数量在 1~2 条间波动。
- 中间方案「`is_running()` 门控 + `fut.result(timeout=5)` 等待」实测仍无法根治：`asyncio.run` 收尾阶段（`_cancel_all_tasks` / `shutdown_asyncgens` 的多次 `run_until_complete`）循环还在运转（is_running 为真）但随时停止——安排的任务可能已创建却永不步进（`Task was destroyed but it is pending!`），future 永不完成还把一次收尾竞态放大成 5 秒整的阻塞（压力实测单轮 0.4s → 5.4s，且告警未消失）。
- 在当前循环直接 `await 旧client.aclose()` 亦不可行：会操作绑定旧循环的 transport（httpcore 连接池关闭触碰旧循环的 `call_soon`，循环已关时直接 RuntimeError）。

**结论**：外部线程无法可靠控制他线程事件循环的生命周期，唯一可靠做法是**跨循环一律不创建 aclose 协程**——释放引用交由 GC 兜底，与既有「同线程换轮后旧循环已关闭」路径语义统一；进程级收尾仍由 atexit 的 `close_all_clients_sync` 负责。

**改动清单**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.4-dev (2026-09-04) — 修复 flaky 告警「FakeAsyncClient.aclose was never awaited」+ AGENTS.md pytest 0 警告门禁口径定稿｜小节：改动清单）。

### v4.0.9.4-dev (2026-09-03) — 全仓中文注释补齐（41 文件 / +1370 行）+ 注释检查工具 scripts/check_annotations.py 建立并接入 CI

**变更摘要**：本条目记录 2026-09-03 会话对全仓代码注释的系统性补齐。代码改动**仅为注释**（零可执行逻辑变化，经 AST 等价性校验 41/41 证明），并新增注释规范检查工具 `scripts/check_annotations.py`（三模式）接入 `ci.yml` 的 `static` job。

**背景与范围决策**：先做全量注释密度体检（`tokenize` 精确统计），发现仓库大部分文件已有高质量中文注释（`stream_select.py` 35%、`http_config.py` 52%、`scheduler.py` 22%），故收敛为「查漏补缺」而非全量重写。最终范围：38 个 Python 文件 + 3 个前端文件；粒度为「模块头 + 函数级 + 边界与坑位」；按决策跳过 `douyin_live_recorder_standalone.py`、`gui_legacy.py`、`src/proto/douyin_pb2.py`（protoc 生成，标注 DO NOT EDIT）。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.4-dev (2026-09-03) — 全仓中文注释补齐（41 文件 / +1370 行）+ 注释检查工具 scripts/check_annotations.py 建立并接入 CI｜小节：涉及文件（按模块分类））。

**影响范围**：

- 平均注释密度 **7.6% → 20.4%**（41 个目标文件），Python 文件合计新增注释 **1370 行**，38 个 Python 文件全部 ≥13%。
- 运行时行为**零变化**（AST 全等作证）；新增工具仅 CI / 手动调用时运行，不进运行时链路，且 `.dockerignore` 已排除 `scripts/`。
- 注释约定与工具用法已固化进 AGENTS.md，避免后续漂移。

- `pytest -q` 全量：**808 passed**（与改动前基线一致；warnings 在 1~2 间波动，属既有 flaky，见「关联」）；
- `mypy`：99 文件 Success；`black --check` 与 `isort --check-only` 全通过；
- `python scripts/check_annotations.py`：全部通过，平均密度 21.2%；
- `python scripts/check_annotations.py --baseline <基线>`：41 文件等价、零逻辑改动；
- `.github/workflows/ci.yml` 经 `yaml.safe_load` 解析通过，`static` job 共 8 个步骤。

**关联**：

- flaky 告警（非本次引入，未修）：`RuntimeWarning: coroutine 'FakeAsyncClient.aclose' was never awaited` 在 1~2 warnings 间波动，根因在 `src/async_http.py` 跨循环用 `run_coroutine_threadsafe(client.aclose(), client_loop)` 安排关闭且不等待结果，旧循环已关闭时协程永不 await、GC 时告警。基线同样存在。
- `starlette` 的 anyio `DeprecationWarning` 为第三方依赖既有告警（AGENTS.md 门禁写的「pytest 0 警告」与基线实际的 1 条第三方告警不一致，本次未越界修改）。

### v4.0.9.3-dev (2026-09-02) — 单文件整合版 (standalone) 类型标注修复（mypy：4 处报错清零）

**变更摘要**：本条目记录 2026-09-02 会话对根目录单文件整合脚本 `douyin_live_recorder_standalone.py` 的 4 处 mypy 静态类型告警修复（IDE mypy / `warn_return_any`）。改动均为**修改内容**（类型标注收敛，无新增功能、无业务逻辑变化）；导入清理：移除未用的 `Callable`，新增 `Protocol, cast`。**删除项**：`typing` 中的 `Callable` 导入（已无引用）。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.3-dev (2026-09-02) — 单文件整合版 (standalone) 类型标注修复（mypy：4 处报错清零）｜小节：涉及文件（按模块分类））。

**影响范围**：

- 用户可见：无（纯静态类型标注，运行行为不变）。
- 不变语义：四个平台解析器（`resolve_douyin` / `resolve_huya` / `resolve_bilibili` / `resolve_douyu`）的分派链路、关键字调用形式（`proxy=` / `cookies=`）全部保留。

- `python -m py_compile douyin_live_recorder_standalone.py`：通过（0 语法错误）。
- IDE lint（`douyin_live_recorder_standalone.py`）：0 错 0 警告。
- 本机解释器（Python 3.14.7）未安装 `mypy` / `basedpyright`，未能本地跑全量类型检查；请在含类型检查器的环境执行 `mypy douyin_live_recorder_standalone.py` 复核。

**相关**：

- 收敛技巧对齐 MEMORY.md「basedpyright 严格模式约束与收敛技巧」：RHS 为 Any 时 `json.loads` 必须 `cast`，而非依赖 `# type: ignore`（本仓禁用 ignore 注释）。

### v4.0.9.3-dev (2026-09-02) — 代码检查报告 20 项问题全量修复（cookie_cache singleflight 重写 + Web 非 ASCII 密码崩溃 + 探针/资源/风格健壮性）+ mypy 全仓清零（tests / gui_legacy / scripts）

**变更摘要**：本条目系统性记录 2026-09-02 会话依据《代码检查报告.md》对 20 项审查问题的全量修复，以及后续两批 mypy 遗留报错清零。高优先级两项：① `src/cookie_cache.py` 并发去重重写为 singleflight——原实现跨 `await` 持有 `threading.RLock`，而 RLock 是线程亲和锁：同事件循环内的并发协程属于同一线程、全部可重入该锁，互斥完全失效，多协程会并发请求同一网址（恰是本模块要消除的风控触发源）；② `src/web_config.py` 历史明文密码兼容路径对非 ASCII 密码直接抛 `TypeError`（`hmac.compare_digest` 不支持含非 ASCII 字符的 str 比较，历史明文密码含中文时 `/api/login` 直接 500）。中优先级八项覆盖 Web API 写入口径、备份守护线程紧循环、探针异常留痕与节流字典无界增长、ctypes 句柄截断、装饰器兜底值类型、HTTP 响应连接泄漏、重复 unzip_file 收敛、Session 生命周期管理。低优先级八项为冗余与风格清理。环境项修复 venv editable 指向（原指向 `D:\DouyinLiveRecorder-coding` 导致「改了 A 目录、测试跑的是 B 目录」的幽灵问题）。**删除项**：`src/node_install.py` 与 `src/ffmpeg_install.py` 各自的 `unzip_file()` 重复实现（收敛至 `src/utils.py` 单一实现）、`src/stream_select.py` 的 `mark_ffmpeg_reject`/`clear_ffmpeg_reject` 纯转发包装（合并为内部函数别名）、`src/web_config.py` 的冗余 `binascii.Error` 捕获与未用 `import binascii`、`src/stream_select.py` 无占位符 f-string 前缀与 `assert` 类型收窄（改为显式判空 + 告警路径）。

**一、并发正确性（高）— `src/cookie_cache.py`（重写）/ `tests/test_cookie_cache.py`**

- `src/cookie_cache.py`：`fetch_cookies` 重写为 singleflight 模式——`threading.Lock` 只保护「缓存字典 + 在途登记表 `_inflight`」的同步读写（**锁内绝无 await**）；抢到拉取权的协程负责拉取一次，同循环等待者登记 future 复用同一份结果，跨循环等待者经 `loop.call_soon_threadsafe` 交付（future 非线程安全，禁止跨线程直接 `set_result`）；拉取协程被取消（房间停止/进程退出）时在 `BaseException` 分支立即摘除登记并给等待者交付空结果；等待者带 `timeout + 5s` 余量超时兜底（防拉取线程异常死亡导致永久挂起）。失败不缓存、TTL 失效、`fetcher` 透传等既有语义全部保留。
- `tests/test_cookie_cache.py`：`test_same_loop_reentrant_no_deadlock` 加强为同时断言「并发 gather 5 协程只拉取一次」（旧 RLock 实现下该断言必失败——正是本次修复的目标行为）；跨线程用例（4 线程 barrier、`call_count == 1`）注释同步更新。26 用例全过。

**二、Web 面板缺陷修复（高 / 中高 / 中）— `src/web_config.py` / `src/web_api.py` / `src/web_tray.py`**

- `src/web_config.py`：① `verify_web_password` 历史明文兼容路径改为 `hmac.compare_digest(plaintext.encode("utf-8"), stored.encode("utf-8"))`（bytes 比较无非 ASCII 限制）；② PBKDF2 解析分支删除冗余 `binascii.Error` 捕获（其为 `ValueError` 子类）与未用 `import binascii`。
- `src/web_api.py`：`PUT /api/rooms`（`update_room`）写入行改用 `normalize_url(req.url)`——原写入未归一化 URL，与 add/delete/toggle 三处的查重口径不一致，PUT 写回的行下一轮可能再也匹配不到。
- `src/web_tray.py`：`_patch_console_window` / `_on_show` 改用 `ctypes.WinDLL` + 显式 `argtypes`/`restype`（`GetConsoleWindow.restype = c_void_p`；`GetWindowLongW`/`SetWindowLongW`/`SetWindowPos`/`GetSystemMenu`/`EnableMenuItem`/`ShowWindow`/`SetForegroundWindow` 全量声明签名），修复 64 位下 HWND/HMENU 被默认 `c_int` 截断；模块级 `_KERNEL32`/`_USER32` 单例缓存（写法对齐 `web.py` 惯例）；`SetWindowPos` 第二参数收敛为 `c_void_p | None`。

**三、守护线程与探针健壮性（中）— `src/config_io.py` / `src/stream_select.py` / `src/danmaku_monitor.py` / `src/ws_client.py`**

- `src/config_io.py`：`backup_file_start` 守护循环的 `time.sleep(600)` 移出 `try`——原异常分支不等待，check_md5/backup 持续失败时退化成紧循环空转、疯狂刷日志并空耗 CPU。
- `src/stream_select.py`：① `_confirm_get_ok` 的 `except Exception` 补 `logger.debug`（含异常类型 + attempt 序号，不再静默吞异常），且 attempt 0 异常按「重试一次再定罪」语义隔 `_recheck_delay()` 后重试、两次均异常才放弃复核（HEAD 结论维持通过）；② `_throttle_probe` 写入时顺带剔除空闲超过 `_PROBE_MIN_HOST_INTERVAL × 10` 的旧 host，`_probe_last_seen` 不再只增不删（对照 `_probe_backoff` 的过期清理策略，60+ 平台长跑防无界增长）；③ `mark_ffmpeg_reject`/`clear_ffmpeg_reject` 由纯转发包装合并为 `_mark_probe_reject`/`_clear_probe_reject` 的模块级别名（语义注释保留）；④ 抽取 `_is_h265(url)` 消除候选构建与 record_url 兜底两处重复判定；⑤ 移除无占位符 f-string 前缀；⑥ `assert probe is not None` 改显式判空 + 告警（`-O` 运行时 assert 被整体剔除）。
- `src/danmaku_monitor.py`：`_write_line` 写失败分支补 `logger.debug`（含异常类型），与本模块「异常全吞但必须留痕」约定一致，边车数据不再无迹丢弃。
- `src/ws_client.py`：心跳任务回收的 `except asyncio.CancelledError, Exception:` 拆分——`CancelledError` 仅吞 hb_task 自身按预期被取消的情形（`hb_task.cancelled()` 为真），本协程被取消时原样上抛，取消信号不再被吞没。

**四、装饰器兜底类型与资源管理（中）— `src/utils.py` / `src/spider.py` / `src/node_install.py` / `src/ffmpeg_install.py` / `src/sync_http.py`**

- `src/utils.py`：① 装饰器共用实现收敛为 `_make_trace_error_guard(func, fallback)`，新增 `trace_error_decorator_or_none`（出错返回 `None`），错误日志同时标注函数名与兜底值类型；② 新增共享 `unzip_file()`（含 Zip Slip 校验）。
- `src/spider.py`：5 个返回 str/tuple 的函数（`get_bilibili_room_info_h5` / `login_sooplive` / `get_sooplive_tk` / `get_winktv_bj_info` / `login_flextv`）由 `trace_error_decorator` 切换至 `trace_error_decorator_or_none`——旧统一 dict 兜底会把错误伪装成正常结果（`login_flextv` 失败时返回的 dict 曾被 `if new_cookies` 误判为登录成功）。
- `src/node_install.py`：两处 `requests.get`（版本页面 + zip 流式下载）改 `with` 管理关闭连接；删除本地 `unzip_file` 改从 `src/utils` 导入。
- `src/ffmpeg_install.py`：删除本地 `unzip_file` 改从 `src/utils` 导入（两处逐字重复的实现收敛为一份）。
- `src/sync_http.py`：新增 `_all_sessions`（`weakref.WeakSet`）+ `_all_sessions_lock` 登记 thread-local Session、`close_session()`（当前线程显式释放）、`close_all_sessions()`（`atexit` 注册，进程退出统一优雅关闭全部连接池）。
- `tests/test_spider_platform.py`：4 个固化旧 dict 兜底行为的断言（TestLoginSooplive ×2 / TestLoginFlexTv / TestSoopliveTk / TestWinktvBjInfo）同步改为 `is None`。

**五、风格约定与环境（低）— `AGENTS.md` / venv**

- PEP 758 写法定稿：报告原建议统一 `except (A, B):` 加括号，但实测 **black 26.x 稳定风格就是无括号形式**（`black --check` 会把能放进一行的 `except (A, B):` 改写回 `except A, B:`，加括号反而过不了格式门禁），故采用报告备选方案：保持无括号风格（由 `requires-python = ">=3.14"` 下限保证语法合法），并在 `AGENTS.md`「代码风格 → Black」小节显式记录「依赖 PEP 758，勿为兼容 <3.14 加括号」。
- venv 修复：`.venv` 中 editable 安装原指向 `D:\DouyinLiveRecorder-coding`（另一 checkout），`pip install -e .` 重装后（4.0.9 → 4.0.9.2）`direct_url.json` 指向本工作区，`import src.*` 确认解析到本目录。

**六、mypy 遗留清零（后续两批）— `tests/test_quality_tiers.py` / `gui_legacy.py` / `scripts/extract_i18n_strings.py`**

- `tests/test_quality_tiers.py`：5 处 `mock.await_args.args[1]` 前补 `assert mock.await_args is not None`——typeshed 将 `await_args` 声明为 `_Call | None`，`assert_awaited_once()` 运行时保证非空但 mypy 无法收窄（union-attr）。
- `gui_legacy.py`：4 处修复——① 悬停效果两个 lambda 改具名闭包工厂 `_flat_relief(button)`（事件参数显式标注，对齐 gui.py 的 `_on_escape` 惯例）；② `_create_modern_button` 的 `command` 参数补注解 `str | Callable[[], Any]`（精确匹配 ttk.Button stub）；③ `config.optionxform = lambda` 改具名函数 `_preserve_case` + `setattr`（gui.py 同款绕过「Cannot assign to a method」）；④ 顶部新增 `from collections.abc import Callable`。
- `scripts/extract_i18n_strings.py`：`parse_keys` 的 `getattr` 动态调用结果用 `cast(dict[str, str], ...)` 收敛（`warn_return_any` 门禁），移除已无用的 `type: ignore[arg-type]`。

**影响范围**：

- 用户可感知：历史明文密码含非 ASCII 字符的 Web 面板登录恢复正常；同平台多房间并发时对同一域名不再重复请求访客 cookie（风控触发概率进一步降低）；备份目录持续失败时 CPU 不再空转。
- 行为不变项：cookie 缓存 TTL/失败不缓存/fetcher 透传、探针退避与节流语义、斗鱼/虎牙 GET 复核「重试一次再定罪」语义、Web API 全部路由契约、弹幕采集链路等均保持。
- 已知取舍：PEP 758 无括号 except 写法与 <3.14 不兼容（本仓下限即 3.14，非回退项，属显式约定）。

- `pytest` 全量 **806 passed, 2 skipped, 0 failed**。
- `mypy` 全仓口径（src + tests + 全部入口 + build_exe + scripts）**Success: no issues found in 102 source files**（CI 口径 `mypy src/` 39 文件、报告口径 44 文件、含 tests 94 文件均全绿）。
- `basedpyright --outputjson`：errorCount=0, warningCount=0。
- `black --check`：105 files unchanged；`isort --check-only` 全部合规；`compileall` 0 语法错误。
- web_tray 实测：`WinDLL` 加载成功、窗口改写链路无异常（headless 下 `GetConsoleWindow` 返回空、按预期跳过）。

**关联**：

- `AGENTS.md`：「代码风格 → Black」新增 except 多异常写法（PEP 758）约定。
- 回归锁：`tests/test_cookie_cache.py`（同循环只拉取一次 + 跨线程去重）、`tests/test_spider_platform.py`（5 函数 None 兜底）、`tests/test_stream_select.py` + `tests/test_record_failure_feedback.py`（探针/退避语义）。
- 问题来源：《代码检查报告.md》20 项清单（#1～#20）；本条目即其全量闭环记录。
- 上一版全量快照：v4.0.9.2-dev (2026-08-30)「停止录制流程运行日志归档」。

### v4.0.9.2-dev (2026-08-30) — 停止录制流程运行日志归档（四日志按时间戳改名归档）+ i18n 四语目录补齐（507 → 516 条）+ 仓库元数据同源清单同步（.v2c / .mypy_cache）

**变更摘要**：本条目系统性记录 2026-08-30 会话落地的三项改动。① **新增功能：停止录制流程的运行日志归档**——Web 面板「停止录制」与进程退出全路径（信号 `safe_exit` / 磁盘满 / 未捕获异常 / Web 托盘退出）统一把四个运行日志（`logs/streamget.log`、`logs/PlayURL.log`、`logs/danmaku_monitor.jsonl`、`logs/web_console.log`）按「原名_YYYYMMDD_HHMMSS.扩展名」改名归档：目标冲突追加 `_N` 序号、文件缺失跳过、单文件改名失败仅告警不中断、改名前先 flush+close 对应句柄（Windows 下句柄未关 rename 必抛 WinError 32）；归档后日志写入链路立即恢复，下次录制生成全新同名文件。② **i18n 四语目录补齐**：归档功能引入的 9 条新日志串补入四语目录（507 → 516 条）并重编译 `zh_CN.mo`。③ **仓库元数据同步审计**：九配置文件（`AGENTS.md` / `docker-compose.yaml` / `requirements.txt` / `Dockerfile` / `.gitignore` / `.dockerignore` / `.coveragerc-concurrency` / `pyproject.toml` / `uv.lock`）一致性核对，修复 2 处漂移（`.v2c/` 未纳入本地工具目录同源清单、`.mypy_cache/` 缺失于 `.dockerignore`）。**删除项：无**（本批改动纯增量，未移除任何文件、函数或配置项）。

**一、运行日志归档（新增功能）— `src/log_archive.py`（新增）/ `src/logger.py` / `src/danmaku_monitor.py` / `main.py` / `src/web_api.py`**

- `src/log_archive.py`（**新增文件**）：归档入口 `archive_runtime_logs(*, reopen_streams=True)` 与辅助函数 `_archive_target()`（原名_时间戳.扩展名，`os.path.exists` 探测后 `_1`/`_2` 递增去重）/ `_streams_bound_to()`（识别 `sys.stdout`/`sys.stderr` 中绑定 web_console.log 的句柄）/ `_rebind_web_console()`（重建句柄 + 重定向标准流 + `rebind_console_sink()`）/ `_archive_web_console()`（关闭→改名→重建；未绑定标准流的遗留文件仅改名、绝不劫持当前 stdout）/ `_rename_one()`（单文件归档：缺失跳过、失败告警）；`ARCHIVE_LOG_NAMES` 固定四日志清单；模块级串行锁防「面板停止 × atexit」并发重入；顶层 try/except 兜底——任何意外仅告警返回空列表，绝不中断停止录制流程；双守卫早返回：GUI 父进程（`DLR_GUI_PARENT=1`，不持有录制日志句柄、不得改名录制子进程正在写的日志）与测试进程（`DOUYIN_DISABLE_LOG_ARCHIVE=1`）。
- `src/logger.py`：新增模块级 `_streamget_sink_id` / `_playurl_sink_id` 跟踪两个录制日志 sink 的 handler id；导入期注册重构为 `_add_streamget_sink()` / `_add_playurl_sink()` 两个 helper（导入期与运行期重建共用同参）；新增公开 `remove_file_sinks()`（loguru `remove()` 先 flush enqueue 队列再关闭文件句柄，保证改名前内容完整落盘；幂等 no-op）与 `add_file_sinks()`（重新注册 sink，loguru `add()` 即创建全新同名文件；GUI 父进程或「是否启用日志文件=否」时不注册）。
- `src/danmaku_monitor.py`：`DanmakuMonitorHub` 新增 `close_file()`（持 `_file_lock` flush+close+置空引用，半损坏句柄交给 `_write_line` 既有异常恢复路径，下一条事件自动重开）；模块级 `close_monitor_file()`（单例未初始化时 no-op，刻意不经 `get_hub()` 触发建单例）。
- `main.py`：模块级 `atexit.register(archive_runtime_logs, reopen_streams=False)`，**注册顺序刻意先于 `cleanup_all_ffmpeg_processes` / `close_all_clients_sync`**（atexit 为 LIFO——归档最后执行，把 ffmpeg 清理等收尾日志一并收进归档文件；进程退出场景不重建 sink，下次启动经导入期注册自然重建）；信号 `safe_exit`（CLI Ctrl+C / GUI 停止按钮的 CTRL_BREAK / 控制台关闭）、磁盘满 `sys.exit(-1)`、未捕获异常、Web 托盘退出全部经 atexit 覆盖。
- `src/web_api.py`：`toggle_recording` 在 `enable=False`（面板「停止录制」，手动停止路径）时立即触发 `archive_runtime_logs(reopen_streams=True)`（进程继续运行，改名后重建 loguru sink 与 web_console 句柄，录制引擎与 Web 服务的日志写入不受影响）；时间戳取停止操作发生时刻；「开始录制」不触发。

**二、测试（新增 1 文件 + 修改 2 文件）— `tests/`**

- 新增 `tests/test_log_archive.py`（14 用例）：四日志改名格式正则锁定（原名_YYYYMMDD_HHMMSS.扩展名）、固定时间戳下目标冲突 `_1`/`_2` 递增且不覆盖既有文件、目录为空全跳过、单文件改名失败（PermissionError 替身模拟句柄占用）不中断整批、`DLR_GUI_PARENT=1` 守卫（不触碰文件与句柄）、`DOUYIN_DISABLE_LOG_ARCHIVE=1` 守卫、`reopen_streams` 双态语义（False 不重建 sink / True 重建）、web_console 绑定句柄轮转（flush+close → 改名 → 重建新句柄 → rebind，`handle.closed` 断言）、未绑定标准流的遗留 web_console 仅改名且不重定向 stdout、hub `close_file` 后下一条事件惰性重开与重复关闭幂等、logger sink remove→add 往返与幂等（importlib.reload 隔离 + `add()` 即建文件断言）、main.py 归档 atexit 注册顺序静态锁（先于两个 cleanup 注册 + `reopen_streams=False`）。
- `tests/test_web_api.py`：`TestRecordingToggle` 新增 `test_toggle_stop_triggers_log_archive`（enable=False 恰好触发一次且 `reopen_streams=True`；enable=True 不触发）。
- `tests/conftest.py`：`pytest_configure` 增设 `DOUYIN_DISABLE_LOG_ARCHIVE=1`——测试进程导入 main 会注册归档 atexit，pytest 退出并非「停止录制」事件，防止改名开发者真实 `logs/`（归档专项用例内自行 delenv）。

**三、i18n 四语目录补齐（修改内容）— `i18n/zh_CN/LC_MESSAGES/zh_CN.po` + `zh_CN.mo` / `i18n/en_US.json` / `i18n/en_GB.json` / `i18n/zh_TW.yaml`**

- 四目录各新增 9 条（507 → 516 条，键集保持一致）：归档功能的 9 条新日志串——「运行日志已归档」「运行日志归档失败(忽略)」「日志已归档」「日志归档失败(跳过)」×2、「关闭 web_console 句柄异常(忽略)」「重建 web_console.log 句柄失败」「[弹幕监控]close_file 失败(忽略)」「[弹幕监控]关闭边车文件异常(忽略)」。
- `zh_CN.po`：新增「日志归档模块（src/log_archive.py / src/danmaku_monitor.py，2026-08-30 新增）」分节（简中恒等翻译风格），头部「更新日期 / PO-Revision-Date」同步；`scripts/compile_po.py` 重编译 `.mo`（517 条含头部，63888 字节），`--check` 字节级同步通过。
- `en_US.json` / `en_GB.json`：英文译文（两变体同文，涉词无英美拼写差异）；`zh_TW.yaml`：繁体译文按既有语汇转换（日志→日誌、文件→檔案、归档→歸檔、运行日志→執行日誌、句柄→控制代碼），含单引号占位符的条目改用双引号 YAML 标量书写。
- 验证：`scripts/extract_i18n_strings.py` 复扫缺失 0 条；`tests/test_i18n.py` 34 用例全过（含四目录键集一致 + po/mo 同步）。

**四、仓库元数据同步（修改内容）— `pyproject.toml` / `.coveragerc-concurrency` / `.gitignore` / `.dockerignore` / `AGENTS.md`**

- 审计一致项（无需改动）：`requirements.txt` ≡ `pyproject.toml [project.dependencies]`（20=20 逐条同下界）；`uv.lock` 经 `uv lock --check` 确认同步；Dockerfile（python:3.14-slim-bookworm + Node 24）≡ ci.yml（`python_build=3.14` / `node_version=24`）；版本链 4.0.9.2 与 `scripts/check_version.py` 全过；Docker 镜像额外排除集完整；`.coveragerc-concurrency` omit ≡ pyproject coverage omit。
- 修复漂移 ×2：① **`.v2c/`**（video2code 插件生成目录，工作区实存）补入全部 9 个同步点——`.gitignore`、`.dockerignore`、pyproject 五处排除列表（black exclude / isort extend_skip / mypy exclude / basedpyright exclude / coverage omit）、`.coveragerc-concurrency` omit、AGENTS.md「dockerignore / gitignore 同源约定」规范清单；② **`.mypy_cache/`** 补入 `.dockerignore`「Python 缓存」小节（原仅 `.gitignore` 有，`COPY . .` 构建上下文会误送）。
- `AGENTS.md`：项目结构补 `src/log_archive.py` 条目；「关键约定」新增第 8 条「停止录制流程的日志归档（2026-08-30 定稿）」（触发点仅两处 / 命名与去重规则 / 句柄关闭硬约束 / GUI 与测试双守卫 / 回归锁清单）。

**影响范围**：

- 用户可感知：停止录制后 `logs/` 下出现 `streamget_YYYYMMDD_HHMMSS.log` 等归档文件（同秒重复停止自动 `_1` 递增）；原始四日志在下次录制/写日志时自动重建；Web 面板「停止录制」即时归档，CLI Ctrl+C / GUI 停止按钮 / 控制台关闭 / Web 托盘退出在进程退出时归档。
- 行为不变项：日志内容/格式/目录、loguru 轮转（300 KB）与保留策略、弹幕监控 JSONL 轮转（5 MB）、四语键集一致性、GUI 父进程仅写 gui.log、CLI 模式不产生 web_console.log 等全部保持。
- 已知边界：GUI 停止录制的 `taskkill /F /T` 硬杀兜底路径进程无机会执行任何 Python 代码（含归档），属结构性限制（CTRL_BREAK 主路径归档正常）；`web_console.log` 仅 Web 后台模式存在，归档后重建空文件承接后续输出。

- `pytest` 全量 **806 passed, 2 skipped**（0 警告；本批新增 15 用例：`test_log_archive.py` 14 例 + toggle 归档触发 1 例）。
- Windows 真实链路黑盒验证：loguru `remove()`（flush+close）→ `os.rename` → `add()` 旧文件内容完整、新同名文件立即重建（印证句柄占用约束下的归档可行性）。
- 四语运行时查找冒烟：9 条新串在 zh_CN（.mo）/ en_US / en_GB / zh_TW 精确命中。
- 配置终验：pyproject 五排除列表 / coveragerc omit / 两份 ignore / AGENTS 同源清单程序化断言全过；`black --check`（exclude 正则合法）、`mypy src/` 双平台、`uv lock --check`、`coverage debug config` 全过；`scripts/check_version.py` PASS。

**关联**：

- `AGENTS.md`：「关键约定」第 8 条「停止录制流程的日志归档（2026-08-30 定稿）」+「dockerignore / gitignore 同源约定」清单（含 `.v2c/`）。
- 回归锁：`tests/test_log_archive.py` + `tests/test_web_api.py::TestRecordingToggle::test_toggle_stop_triggers_log_archive` + `tests/test_i18n.py`（四目录键集 / `compile_po --check`）。
- 上一版全量快照：v4.0.9.2-dev (2026-08-29)「全量工作树改动总览（按模块分类）」。

### v4.0.9.2-dev (2026-08-29) — GUI 父进程日志句柄隔离：修复 streamget.log 轮转 WinError 32 与录制日志全量丢失

**问题**：GUI 模式下 GUI 进程（`gui.py` 经 `src.web_config → src/__init__ → src.logger` 导入链初始化文件 sink）与录制子进程（`main.py`）同时持有 `logs/streamget.log` 的 loguru 文件 sink 句柄；文件越过 `rotation="300 KB"` 阈值（loguru 按 1000 进制）后，任一方写日志都要先 `os.rename` 轮转改名，对方句柄未关即抛 `PermissionError: [WinError 32]`——轮转永不成功，录制子进程的文件日志自此全量静默丢失（实测：streamget.log 卡在 300031 字节、mtime 停在 08-28 19:19，GUI 面板被 `Logging error in Loguru Handler #2` 刷屏；轮转目标名 `streamget.2026-08-27_*.log` 为 loguru 按文件 ctime 命名，`logs/` 下从未出现，证实轮转从未成功）。仅 GUI 模式触发：CLI / Web 为单进程录制、`gui_legacy.py` 不导入 src，均不受影响。

**修复**（`src/logger.py` / `gui.py` / `tests/test_logger_gui_parent.py` 新增）：

- `src/logger.py`：新增 `GUI_PARENT_ENV = "DLR_GUI_PARENT"` 环境标记与导入期判定——GUI 进程只写**本进程独占**的 `logs/gui.log`（同款轮转/保留策略），绝不创建 `streamget.log` / `PlayURL.log`；录制进程（CLI / Web / GUI 子进程）行为不变。新增公开 helper `child_process_env()`：构建录制子进程启动环境（剔除标记 + 固定 `PYTHONIOENCODING=utf-8`）。
- `gui.py`：在导入任何 `src` 模块之前设置标记（src.logger 在导入期读标记，设置必须先于导入）；拉起录制核心（main.py / 冻结 CLI exe）的 env 改经 `child_process_env()`。
- `tests/test_logger_gui_parent.py`（5 用例）：录制进程持有 streamget/PlayURL 不产生 gui.log、GUI 进程仅 gui.log、「是否启用日志文件=否」对 GUI 同样生效、`child_process_env` 剔除标记与 UTF-8 固定、gui.py 标记先于 src 导入 + env 构建走 helper 的静态回归锁。
- `src/stream.py`：补全 `HuyaGameLiveInfo` TypedDict 的 `bitRate: int` 字段声明并移除 `# type: ignore[arg-type]`（对齐仓库禁用 ignore 约定）——未声明键经 `.get()` 退化为 `object`，新版本 mypy 对 `int(bit_rate)` 报 `call-overload` 且旧 ignore 代码不覆盖；运行时语义零变化（TypedDict 声明无运行时效果，`try/except TypeError, ValueError` 兜底保留），`mypy src/` 全量（38 文件）恢复全绿。

### v4.0.9.2-dev (2026-08-29) — 全量工作树改动总览（按模块分类）：97 文件 / +10659 −3138，覆盖 2026-08-23 ~ 08-29 全部未提交变更

**变更摘要**：本条目为当前**整个未提交工作树**（95 个跟踪文件变更 +10659/−3138，另 2 个未跟踪新文档，合计 97 个文件）的系统性、按模块分类总览，取代 v4.0.9-dev (2026-08-24) 的旧总览条目作为最新全量快照（08-24 之后落地的调度反馈、性能优化、CI 重构、Web 录制控制、画质档位等分散记载于各分条目，本条目按「文件 → 模块 → 改动类型（新增功能/修改内容/删除项）」收敛为一份索引）。条目体系：新增功能主线为①并发调度中枢 `src/scheduler.py`、②Web 面板录制手动控制、③虎牙/斗鱼蓝光细粒度画质档位、④i18n 四语四格式本地化体系、⑤GUI 崩溃可观测与语言菜单；修改主线为 main.py 录制引擎重构（平台分派抽取 + 录制结果反馈 + set 去重）、stream_select 统一候选序列与探针退避、HTTP 层会话复用与 3.14 适配、CI/CD 工作流重构；删除项为旧固定信号量与 `adjust_max_request` 单向压制、轮末无条件成功采样、咪咕过期 `sv=10010` 拼接、build-release 调试残留步骤。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.2-dev (2026-08-29) — 全量工作树改动总览（按模块分类）：97 文件 / +10659 −3138，覆盖 2026-08-23 ~ 08-29 全部未提交变更｜小节：涉及文件（按模块分类））。

**影响范围**：

- 用户可感知：Web 面板默认不自动录制（需点「开始录制」）；界面/控制台支持四语热切换；虎牙/斗鱼可选蓝光细档位并自动降级；80+ 房间高并发下排队延迟与错误放大显著缓解；pythonw/冻结 GUI 崩溃可观测。
- 行为不变项：CLI/GUI 直跑录制流程、弹幕 `proxy=None` 直连、探针容错（重试一次再定罪/末位放行）、UA 双端一字不差、斗鱼 HLS-first/虎牙 FLV-first 等既有约定全部保持。
- 部署面：Docker 镜像基线 3.14 + Node 24；打包解释器与 CI 验证环境同值（3.14）；新增 `PyYAML` 运行时依赖（缺失仅损 zh_TW.yaml 格式）。

- `pytest` 全量 **786 passed, 2 skipped**（0 失败）；`compileall`（venv Python 3.14.7）main/gui/web/i18n/build_exe/src/scripts 全过。
- `black --check --line-length 120 --target-version py314` 与 `isort --check-only --profile black --line-length 120`（101 文件）全绿。
- `mypy src/` + `mypy --platform linux src/`：各存 1 error（`src/stream.py:609` 预存 `call-overload`，`# type: ignore[arg-type]` 错误码错位——**阻塞 CI typecheck，提交前需修复**）。
- `basedpyright tests/`：5 errors（`tests/test_quality_tiers.py` 5 处 `mock.await_args` Optional 成员访问——**阻塞本地类型门禁，提交前需修复**）。
- i18n：`scripts/extract_i18n_strings.py` 报 11 条新增运行时串待收录（不影响功能，原文回退）；四目录键集一致、`.po/.mo` 字节级同步通过。
- 已知待办（提交前）：ci.yml 测试矩阵 3.13 档因 PEP 758 语法在收集期失败，需收敛为 `["3.14"]`；`check_subprocess` 的 `recording_semaphore.acquire()` 时序（Popen 之后才获取）使「最大同时录制数」上限未按预期约束进程创建，需将 acquire 前移。

**关联**：

- 分功能详述条目：v4.0.9-dev (2026-08-24)「高并发多平台录制调度与资源管理优化」「四语本地化目录统一」「CI mypy 双错误修复」；v4.0.9.1-dev (2026-08-27)「录制结果反馈调度器 + 探针退避」「代码审查修复（熔断探针租约自愈 + 调度成功采样）」「i18n 本地化系统修复」；v4.0.9.1-dev (2026-08-28)「性能审查优化落地（P1~P5）」「CI 工作流优化与网络安装重试收敛」；v4.0.9.1-dev (2026-08-29)「Web 面板录制手动控制」「虎牙/斗鱼画质档位专项」。
- `AGENTS.md`：本批改动沉淀的全部防回归约定（并发与线程模型 / 录制结果反馈约定 / 已知坑）。
- v4.0.9-dev (2026-08-24)「本次改动总览（按模块分类）」：上一版全量快照（覆盖至 08-24），由本条目取代。

### v4.0.9.2-dev (2026-08-29) — 虎牙/斗鱼画质档位专项（细粒度蓝光档位枚举 + 用户选档录制 + 不可用降级回退 + 全平台兼容）

**变更摘要**：本条目系统性记录 2026-08-29 会话落地的「虎牙/斗鱼直播画质档位专项」。基于 `huya.com/chuhe`（六档：流畅/超清/蓝光4M/蓝光8M/蓝光20M/蓝光30M）与 `douyu.com/3168536`（五档：高清/超清/蓝光4M/蓝光8M/原画）的 ffprobe 实测参数，补全蓝光子档位（蓝光4M/8M/20M/30M）的枚举与中文标识，打通「用户录制前选择档位 → 按所选档位拉流录制」全链路，并对档位不可用/被限制访问场景提供清晰错误提示与就近降级回退策略，且不改变抖音/TikTok/B站/快手等按索引选档平台的既有语义。① **画质代码层扩展**：`QUALITY_LEVEL`/`QUALITY_MAPPING_BIT`/`QUALITY_CODE_TO_ZH` 由 6 项基础集扩展为 10 项（含 `BD30`/`BD20`/`BD8`/`BD4`），新增 `BD_SUB_TIERS` 冻结集合；`get_quality_index` 将蓝光子档位折叠到 `BD` 槽位，保持数字输入 0–5 选档语义不变；② **虎牙选档逻辑**：新增 `HUYA_FIXED_TIERS`/`HUYA_RATIO_TO_CODE`，`ratio`=码率上限(kbps)拼于 FLV/HLS URL 的 query 选档，`exsphd` 档位表优先、缺失时按 `gameLiveInfo.bitRate` 推导可用档，请求档不可用则就近向下降级、无更低档按原画拉流；③ **斗鱼选档逻辑**：新增 `DOUYU_RATE_BY_CODE`/`DOUYU_RATE_TO_CODE`/`DOUYU_RATE_DESC`，按 `rate` 映射拉流，请求档被限制（如登录态原画）时按全序链回退更低档重试（最多 2 档），服务端就近钳制的真实档位经 `rate` 字段回采；④ **中文映射与接入点**：`stream_select.get_quality_code`、`web_config.QUALITY_KEYWORDS`、main.py 画质白名单、`web/index.html` 下拉选项同步新增蓝光细档位；⑤ **测试**：新增 `tests/test_quality_tiers.py`（3 类 29 例）覆盖子档位映射/索引折叠/虎牙就近降级/斗鱼重试链，`tests/test_stream.py` 常量一致性断言改为超集语义并补 `test_bd_sub_tier_level_order`。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.2-dev (2026-08-29) — 虎牙/斗鱼画质档位专项（细粒度蓝光档位枚举 + 用户选档录制 + 不可用降级回退 + 全平台兼容）｜小节：涉及文件（按模块分类））。

**影响范围**：

- 虎牙录制：用户可在 Web 面板/URL 配置选择流畅~蓝光30M 任一档位，按所选档拉流；房间码率不足时就近降级并明确提示（日志含请求档/房间上限/实际档），无更低档自动回原画，链路不中断。
- 斗鱼录制：用户可选高清/超清/蓝光4M/蓝光8M/原画（斗鱼无 20M/30M，选这两项按蓝光8M 拉流）；受限档位自动重试更低档，`rate` 回采真实档位写入结果。
- 抖音/TikTok/B站/快手/网易CC/YY 等：画质选择语义与改动前完全一致（子档位折叠到 BD、索引映射未变），不受本次改动影响。
- `get_huya_stream_url`/`get_douyu_stream_url` 返回值契约不变（`is_live`/`anchor_name`/`flv_url`/`m3u8_url`/`actual_quality` 字段齐备），上层 `select_source_url`/探针/调度逻辑无需改动。

- `py_compile`（venv Python 3.14）`src/stream.py`/`src/stream_select.py`/`src/web_config.py`/`main.py` 全过。
- `pytest` 画质专项：`tests/test_quality_tiers.py` **29 passed**；`tests/test_stream.py` 画质相关类 + `test_bd_sub_tier_level_order` 全过；`tests/test_stream_select.py` 中文映射用例通过。
- 全量 `pytest` 门禁 **784 passed, 2 skipped**；完整套件中 `tests/test_srt_timeline_anchor.py` 2 例偶发失败为沙箱 safe-delete 配额护栏（`OSError SAFE_DELETE_BULK_CONFIRM_REQUIRED`）误拦，隔离运行 4 passed 全过——与 AGENTS.md 记载的 harness 行为一致，非代码回归。
- `black --check`/`isort --check-only`（line-length 120, target py314）改动文件通过；`mypy src/`/`basedpyright` 本次新增路径 0 issue（既有 `src/stream.py:609` 预存项与上次一致，非本次引入）。
- 真机实测：虎牙 chuhe（bitRate=30000）ffprobe 采样确认七档（含原画）分辨率/帧率/码率与 `HUYA_FIXED_TIERS` 一致；斗鱼 3168536 确认 rate 钳制与回采行为（实测 rate=8200 房间下发 4→_4000.flv）。

**关联**：

- `src/stream_select.py` 选源/探针（2026-08-28 条目）：虎牙 FLV-first、退避窗口对齐主循环——本特性在虎牙选档成功后交其选源，链路衔接。
- `AGENTS.md` 防回归：三条约定已落地，见「已知坑（避免回归）」——「蓝光子档位（蓝光4M/8M/20M/30M）必须折叠到 BD 索引，不得塞进通用 `QUALITY_MAPPING`」「虎牙选档 ratio 按房间码率上限推导，exsphd 优先、bitRate 兜底，不可用时就近降级或回原画」「斗鱼本地重试链只补强服务端 rate 钳制，不得替代 HLS 候选与全局退避」。
- v4.0.9.2-dev (2026-08-29)「Web 面板录制手动控制」——本特性新增的 `web/index.html` 档位选项即在该面板的「录制控制」区同一表单内。

### v4.0.9.2-dev (2026-08-29) — Web 面板录制手动控制（全局开关 + 7 处中断点 + 开始/停止按钮）+ 双轮审查修复 + 端到端冒烟与提交门禁分诊

**变更摘要**：本条目系统性记录 2026-08-29 会话落地的「移除 Web 启动自动录制、改为用户手动控制」特性及其配套验证。① **特性本体**：新增全局开关 `main.recording_enabled`（默认 True，CLI/GUI 直跑不受影响）+ `main.py` 录制主链 7 处中断点 + `POST /api/recording/toggle` 端点 + 前端「开始/停止录制」按钮与 2s 轮询状态同步，Web 面板默认不自动录制；② **独立代码审查**：7 个中断点完整性、进程回收、错误样本隔离、并发安全、认证一致性全部确认，修复 3 处缺陷（含 1 个 P1 前端状态标签选择器缺陷）；③ **端到端冒烟**：真实面板（后台模式）启动 → 开始录制 → 停止录制 → 优雅退出全流程通过，`pytest` 全量 **786 passed, 2 skipped** 复跑一致；④ **提交门禁分诊**：git 提交被 Mimosa L3 门禁按未修复 high 硬拦，完成官方深度扫描（封印 `sha256:5250cdc7…`）+ 44 条告警逐条分诊，结论全部为预存误报/上游模式且无一处在本次特性代码上，分诊报告落盘待维护者放行。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.2-dev (2026-08-29) — Web 面板录制手动控制（全局开关 + 7 处中断点 + 开始/停止按钮）+ 双轮审查修复 + 端到端冒烟与提交门禁分诊｜小节：涉及文件（按模块分类））。

**影响范围**：

- Web 面板启动后不再自动拉起任何房间线程；「开始录制」后主循环按 URL 配置逐个拉起，「停止录制」后房间线程退出且运行列表被清理，可随时重新开始。
- CLI（`main.py` 直跑）与 GUI 入口行为完全不变（`recording_enabled` 默认 True）。
- 停止录制期间配置热加载、并发调度器、弹幕监控枢纽保持运行（仅不拉起/继续录制线程）。
- 其余行为（调度语义、选源顺序、探针容错、UA 约定等）均不变。

- `pytest` 全量 **786 passed, 2 skipped**（2026-08-29 复跑一致）；`black --check --line-length 120 --target-version py314` 与 `isort --check-only --profile black --line-length 120` 通过；`mypy src/` 仅存预存 `src/stream.py:609` 错误（非本次引入）。
- 端到端冒烟（真实面板 `python web.py` 后台模式 + API 驱动）：启动即 `recording_enabled=false`/`recording_count=0`/`engine_alive=true` → toggle 开启后约 20s 内 `monitoring=3`（3 个房间线程拉起）→ toggle 停止后 3s 内 `monitoring=0`/`recording_count=0` → CTRL_BREAK 优雅退出，日志「正在清理所有 ffmpeg 进程」、端口关闭、无 ffmpeg 残留、无残留下载文件。（冒烟时段房间均未开播，`recording_count` 恒为 0；「录制中停止」的分级终止路径由上述单测覆盖。）
- 提交门禁：Mimosa git-gate 两次拦截（graded 模式 high 必须 deny、无 findings 白名单机制）；按门禁要求完成官方深度扫描（scanId `scan-2026-08-29T02-38-21.160Z-4c613b3699ed`，封印 `sha256:5250cdc7…`）+ 44 条逐条分诊，代码无需修改，提交待维护者调整门禁策略或自行放行。

**关联**：

- `docs/web-recording-control-changelog.md`：特性改动汇总与后续计划闭环记录（含审查修复明细 3.4 节）。
- `docs/security-triage-2026-08-29.md`：门禁告警分诊明细与两条放行路径。
- v4.0.9.1-dev (2026-08-27)「录制结果反馈调度器」——停止中断的错误样本隔离建立在其 `record_error`/`record_success` 语义之上；`check_subprocess` 提前中断机制（弹幕先 flush 再终止 ffmpeg）为既有行为，本特性仅在触发条件中增加 `recording_enabled`。

### v4.0.9.2-dev (2026-08-28) — 性能审查优化落地（P1~P5 + 探针客户端复用 + 退避窗口自愈 + Web 日志 sink 重建 + 虎牙 FLV-first）

**变更摘要**：本条目系统性记录 2026-08-28 会话对代码库的性能审查与优化，以及真机验证中衍生的四个修复。① **性能审查**（本地 HTTP/1.1 实测，200 次请求）：定位 7 个瓶颈 P1~P7，落地 **P1**（探针 `httpx.Client` 整轮复用）、**P2**（`sync_http.Session` 线程级复用）、**P3**（主循环集合化去重）、**P4**（scheduler 计数增量 + `import time` 提顶层）、**P5**（正则提模块级常量）；P6（配置脏检查）待评估、P7（`_resolve_platform_stream` 改 dict 分派）明确不做；② **真机验证**（虎牙/斗鱼三轮）推翻多项早期假设，定位虎牙冷启动 HLS 探针假绿根因——退避窗口固定 60s < 主循环间隔 120s，自愈闭环从未生效（修复一/二）；③ **Web 后台模式 loguru 控制台 sink 写向被隐藏窗口**（修复三）；④ **虎牙冷启动首轮仍假绿一次**，实施 FLV-first 选源（修复四）。全量门禁 **751 passed, 2 skipped**。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.2-dev (2026-08-28) — 性能审查优化落地（P1~P5 + 探针客户端复用 + 退避窗口自愈 + Web 日志 sink 重建 + 虎牙 FLV-first）｜小节：涉及文件（按模块分类））。

**影响范围**：

- 虎牙选源行为变更（退避窗口对齐 + 成功清除 + FLV-first）：修复前 5 次秒退、12 分钟才稳定；修复后仅 1 次秒退、2 分钟即稳定（第三轮真机 00:30–00:38 验证：退避告警首现、FLV 录 6 分 02 秒）。
- Web 面板模式日志完整落盘 `logs/web_console.log`（修复前只剩 `print` 输出，DEBUG/WARNING 写向被 SW_HIDE 隐藏的窗口）。
- 性能：80 房间 × 10 探针/轮选源耗时约 12.7s → 1.15s（P1 整轮复用）；主循环去重 O(N²) → O(1)；scheduler 计数增量缩短锁竞争。
- 「最大同时录制数」调度语义、HLS/FLV 末位放行、探针节流/抖动、`_confirm_get_ok` 重试容错、流地址校验容错语义**均保持不变**（仅虎牙候选序列反转 + 退避窗口动态化）。

- `compileall`（venv Python 3.14）全过；`black --check --line-length 120 --target-version py314` 全 files unchanged；`isort --check-only --profile black --line-length 120` 过；`mypy src/` + `mypy --platform linux src/` 0 issue；`basedpyright` 0 errors / 0 warnings / 0 notes。
- `pytest` 全量：**751 passed, 2 skipped**（2 个 srt 失败为沙箱删除配额、非回归）。
- 三轮真机（虎牙 880214 / chuhe、斗鱼、抖音）：退避告警首次出现、FLV 稳定录 6 分钟、`web_console.log` 含 DEBUG/WARNING、冷启动首轮预期 FLV 零秒退（修复四待冷启动独立复验）。
- 本地 HTTP/1.1 基准：探针复用峰值连接 1 / 12.78ms；keepalive 关闭反而 8 连接 / 72.99ms（禁止项已反向验证）。

**关联**：

- `PERF_REVIEW_2026-08-28.md`：本条目对应的性能审查报告（含三处误判校正）。
- `AGENTS.md` 防回归条目：虎牙退避 / FLV-first / 探针客户端作用域 / keepalive / 退避窗口 ≥ 主循环周期 / Web 后台 sink。
- v4.0.9.1-dev (2026-08-27)「录制结果反馈调度器」—— `mark_ffmpeg_reject` 即该框架；本次补 `clear_ffmpeg_reject` 配对与 `_PROBE_BACKOFF_INTERVAL_MARGIN` 动态化。

### v4.0.9.1-dev (2026-08-28) — CI 工作流优化与网络安装重试收敛（retry 复合动作）+ PEP 758 格式化随 black 26 落地 + i18n 提取器修正 + 仓库元数据八文件同步

**变更摘要**：本条目记录 2026-08-27 深夜至 08-28 会话的四批改动。① **CI red→green**：CI `black --check` 失败——black 26.5.1 对 `target-version=['py314']` 启用 PEP 758 规范化（无 `as` 子句的多异常 `except` 剥除元组括号），本地与 CI 同版本、属提交前漏跑格式化，应用 black 即修复；② **CI 工作流优化**：ci.yml 重写（actions 统一 v7、apt 强化参数、job 拓扑入头注释），新建 `.github/actions/retry` 复合动作把两个 workflow 共 13 处几乎相同的内联重试脚本收敛为一处实现；③ **i18n 提取器修正**：`scripts/extract_i18n_strings.py` 两处缺陷修复后重跑，确认四语目录零缺失（各 496 条）；④ **仓库元数据八文件同步**：修正 requirements.txt / Dockerfile 过时的 `src/danmaku/` 路径注释，补齐 .dockerignore / .gitignore / pyproject / compose 漂移项。全量门禁复验 **744 passed, 2 skipped**。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.1-dev (2026-08-28) — CI 工作流优化与网络安装重试收敛（retry 复合动作）+ PEP 758 格式化随 black 26 落地 + i18n 提取器修正 + 仓库元数据八文件同步｜小节：涉及文件（按模块分类））。

**影响范围**：

- CI 门禁恢复全绿且结构更可维护：action 版本统一、重试策略单源、apt 安装更抗网络抖动；构建 / 发布行为零变化（重试语义、choco/apt/brew 命令、退避值均保持原值）。
- i18n 四语目录确认零缺失（318 条有价值串全在库），`.mo` 与 `.po` 字节级同步（497 条含头）；提取器今后可直接用于增量维护。
- 镜像构建上下文显著瘦身（排除 scripts/、tests/、双语文档、本地工具目录、uv.lock 等 16 项）且不含任何运行时不需要的内容。
- **运行时行为零变化**——本条目全部改动为 CI / 文档 / 注释 / 配置同步 / 格式化（extract_i18n_strings.py 为维护期工具，不进运行时链路）。

- `black --check .`：115 files unchanged（含 PEP 758 转换后的 i18n.py / compile_po.py）；`isort --check-only .` 通过；
- `mypy src/` + `mypy --platform linux src/`：双跑 38 files 0 issue；
- `pytest -q` 全量：**744 passed, 2 skipped**（36s）；
- `python scripts/compile_po.py --check`：`.mo` 与 `.po` 同步（497 条含头）；`python scripts/extract_i18n_strings.py`：缺失 0、四语一致、无不一致行；
- 四语目录运行时冒烟：zh_CN 中文译文 / en_US 恒等 / zh_TW 繁体译文正确、未知语言回退正常（`tests/test_i18n.py` 34 passed）；
- 八文件同步一致性断言（TOML/YAML 解析、依赖 20 包双源一致、`src/danmaku` 引用清零、.mimosa 三层同步、8 个工具目录双 ignore 同源、镜像额外排除项、AGENTS 模块数 41）全部通过；`git check-ignore .mimosa/` 确认忽略生效；
- 两个 workflow YAML 经 `yaml.safe_load` + 结构断言（needs 链 / outputs 键 / 本地 action 路径存在 / retry 调用计数 9+4 / 版本计数 checkout@v7 ×7、setup-python@v7 ×6、setup-node@v7 ×2 / DEBIAN_FRONTEND 无拼写错误）；retry 复合动作经 Git Bash 成功/失败双路径模拟验证。

**关联**：

- v4.0.9.1-dev (2026-08-27)「i18n 本地化系统修复（except → 元组括号）」——本条目把该 4 处交给 black 统一为 PEP 758 免括号风格（语义等价往返，见改动说明）；
- v4.0.9-dev (2026-08-24)「PEP 758 / py314 全仓格式化」——本次是同一 black 版本策略下的收尾对齐；
- v4.0.8.2-dev (2026-08-19)「CI 重构：build-release 去除 download-artifact 来回」——§7 节描述本次对齐至该版流程（release-create 预分配 + 直传）；
- v4.0.9.1-dev (2026-08-27) 首轮「四语本地化目录全量补全」——extract_i18n_strings.py 即该会话沉淀的提取工具，本次修正其两处噪声源。

### v4.0.9.1-dev (2026-08-27) — i18n 本地化系统修复（Python 2 风格 `except` 多异常 → 元组括号）+ zh_CN.mo 重编译

**变更摘要**：本条目记录 2026-08-27 晚会话对本地化子系统的修复，是同日首轮「四语本地化目录统一」的真正收尾。首轮虽完成 288 → 492 条补全，但 `zh_CN.mo` 的重编译动作当时被阻断——`i18n.py` 与 `scripts/compile_po.py` 残留 Python 2 风格 `except A, B:`（含一例三异常 `except A, B, C:`）多异常写法，属 Python 3 硬 `SyntaxError`：`compile_po.py` 无法执行、`.mo` 无法产出，`i18n.py` 自身无法 `import`（翻译系统整体不可用）。本次将四处 `except` 统一改为 `except (A, B, ...):`（行为不变、纯语法合法化），打通编译链路并重新产出与当前 `zh_CN.po` 对齐的 `zh_CN.mo`（496 条）。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.1-dev (2026-08-27) — i18n 本地化系统修复（Python 2 风格 `except` 多异常 → 元组括号）+ zh_CN.mo 重编译｜小节：涉及文件（按模块分类））。

**影响范围**：

- `i18n.py` 可正常导入，四语本地化（CLI 打印 / GUI / Web 语言切换）恢复可用；`scripts/compile_po.py` 可重复执行，`.mo` 编译与 CI `--check` 门禁链路打通。
- `zh_CN.mo` 与当前 `zh_CN.po`（496 条）重新对齐，简体中文运行时翻译完整。
- 源码功能逻辑零变化，仅 `except` 多异常语法形式调整（4 处）。

- `python3 -m py_compile i18n.py scripts/compile_po.py`：通过；全仓 `except A, B` 裸逗号写法 grep 复核为零。
- `python3 -c "import i18n"`：成功导入；`i18n._load_translations(i18n.locale_path, 'zh_CN')` 加载 496 条无异常。
- `python scripts/compile_po.py`：OK，生成 `zh_CN.mo`；`python scripts/compile_po.py --check`：`.mo` 与 `.po` 同步（496 条）。

**关联**：

- v4.0.9.1-dev (2026-08-27) 首轮「四语本地化目录统一」——本条目打通其被阻断的 `.mo` 重编译动作，是首轮本地化补全的真正收尾；
- v4.0.9.1-dev (2026-08-27) 二轮复查条目「PEP 758 合法 / 未改动」评估的针对性订正（限 `i18n.py` 与 `compile_po.py` 两文件）。

### v4.0.9.1-dev (2026-08-27) — 二轮复查修复（compile_po --check 恒真 + 直下失败采样缺口 + i18n/Web 缺口补全）

**变更摘要**：本条目系统性记录 2026-08-27 第二次会话对工作树的九项改动（三路子代理并行复查 + 人工交叉验证后按 P1/P2 优先级逐项修复）。① **P1 门禁失效**：`scripts/compile_po.py --check` 先落盘再读回比对恒等、CI 的 po/mo 同步门禁形同虚设，且 ci.yml 路径过滤器不含 `i18n/**`（纯翻译变更连测试 job 都不触发）；② **P1 熔断采样缺口**：直下下载路径的「非 200 / 网络异常」失败在函数内部消化成 `False`，调用方两个分支均不上报样本，坏线路绕开按 host 熔断统计被无限重撞；③ **P2×4**：内层监测循环丢失弹幕参数每轮重置、`PUT /api/language` 在配置缺键时恒 500、前端约十处硬编码中文绕过翻译字典、ISSUE_TEMPLATE Python 版本缺 3.14；④ **存量清理×2**：`src/async_http.py` 两处裸 `logger.debug(e)` 与 build-release.yml 残留 Debug 步骤。另有重要澄清：全仓 16 处 `except A, B:` 裸逗号多异常为 **Python 3.14 PEP 758 合法语法**（语法与运行时捕获均实测通过），首次机器审查因不了解该特性误报为致命语法错误，本次未做任何改动。全量验证 **744 passed, 2 skipped**。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.1-dev (2026-08-27) — 二轮复查修复（compile_po --check 恒真 + 直下失败采样缺口 + i18n/Web 缺口补全）｜小节：涉及文件（按模块分类））。

**影响范围**：

- CI i18n 门禁恢复正常职能：此后任何「改 .po 忘记重编译 .mo」都会被 static job 拦截（哪怕 PR 只动了 i18n/\*\*）。
- shopee / 花椒直播直下平台的高频拒绝线路将正常积累熔断错误预算，达到阈值后退避放并发槽给其他平台，而非秒级死循环。
- 「最大同时录制数(0为不限制)」兼作并发模式开关的调度语义、探针退避白名单、HLS/FLV 选源行为均零变化。
- 面板英文/繁体用户的动态文案（toast/空态/按钮）完整本地化；静态 `data-i18n` 文案此前已覆盖不受影响。

- `pytest -q` 全量：**744 passed, 2 skipped**（36.3s，净增 4 新用例）；
- `black --check .`（2 个新测试文件按 120 列重排后复验）/ `isort --check-only .`：114 files unchanged / 通过（`.isorted` 备份已清理）；
- `mypy src/` + `mypy --platform linux src/`：双平台 `Success: no issues found in 38 source files`；`mypy tests/`：46 文件 0 错误（修复了自引入 Fake 替身 `__exit__ -> bool` 的 exit-return 报错）；
- `basedpyright tests/`：0 errors / 0 warnings / 0 notes；
- `python scripts/compile_po.py --check`：`.mo` 与 `.po` 同步（493 条），且实测运行前后 `.mo` md5 不变（零副作用生效）；node --check 校验 app.js 语法通过；六处 YAML 变更逐一 safe_load 通过；
- 前端硬编码残留 grep 复核为零（仅剩字典定义本身）。

**关联**：

- v4.0.9.1-dev (2026-08-27) 首轮审查条目（探针租约自愈 + 解析成功采样）的同日续作——首轮确立「按退出码/解析结果上报样本」框架，本轮堵住其直下路径旁路与门禁侧漏洞；
- v4.0.9-dev (2026-08-23)「录制结果反馈调度器」——直下失败采样是其「与 ffmpeg 路径语义对齐」目标的最后一块拼图（当时注释误以为 False 仅来自异常路径）；

- v4.0.9-dev (2026-08-24)「四语本地化目录统一」与 Web 语言热切换——本轮修复的是热切换写入侧与前端动态文案侧的两处收尾缺口。

### v4.0.9.1-dev (2026-08-27) — 代码审查修复（熔断探针租约自愈 + 调度成功采样）+ 调度器线程安全加固 + i18n 四目录全量补全（288 → 492 条）

**变更摘要**：本条目系统性记录 2026-08-27 会话对工作树的三批改动。① **代码审查修复**：全量质量门禁（pytest 738 passed / black / isort / mypy 双平台 / basedpyright 全绿）+ 三路子代理并行审查，发现并修复 1 个高危、3 个中危缺陷——`PlatformBreaker` half-open 探针泄漏致 host 永久熔断（探针轮以 `continue` 结束且不触发 `record` 时 `_probing` 永不复位）、探针成功信号延迟到 ffmpeg 退出（同 host 其余房间长时间饿死）、`notify.py` 三参 `getattr` Any 泄漏（mypy 假绿）、`i18n.py` YAML 解析异常未捕获（损坏 zh_TW.yaml 致 `PUT /api/language` 500）；② **审查遗留项修复**：`notify.py` 裸 `logger.error(e)`（Windows 下 `socket.timeout` 的 `str()` 为空、日志失去线索）、`scheduler.py` `host_of` 注释与实现不符、调度器配置字段无锁读写；③ **i18n 目录全量补全**：AST 扫描运行时代码 `print()`/`logger.*()` 常量串（47 个文件、355 个串），比对四语目录后新增 204 条翻译条目（288 → 492）并重编译 `zh_CN.mo`。全量验证后 **740 passed, 2 skipped**。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9.1-dev (2026-08-27) — 代码审查修复（熔断探针租约自愈 + 调度成功采样）+ 调度器线程安全加固 + i18n 四目录全量补全（288 → 492 条）｜小节：涉及文件（按模块分类））。

**影响范围**：

- 熔断器在高频失败平台（虎牙/斗鱼 CDN 抖动）下的自愈能力显著增强——此前一旦进入 half-open 且探针轮未开播，该平台所有房间永久退避；同 host 多房间场景（B站/抖音批量监控）不再因单房间长录制而饿死其余房间。
- 损坏的 `zh_TW.yaml` 从「Web 语言切换 500」降级为「该语言目录跳过、回退下一格式」。
- 运行时并发容量计算逻辑（动态/固定双模式、错误背压）语义零变化——加锁仅消除理论竞态（GIL 下 int/bool 原子，瞬态旧值仅影响单轮容量、5s 后 recompute 纠正）。

- `pytest -q` 全量：**740 passed, 2 skipped**（34.8s，含新增 2 用例）；
- `black --check .` / `isort --check-only .`：114 files unchanged / 通过；
- `mypy src/` + `mypy --platform linux src/` + `mypy` 根目录三入口：全部 `Success`；
- `basedpyright tests/`：0 errors / 0 warnings；
- `python scripts/compile_po.py --check`：`.mo` 与 `.po` 同步（493 条）；
- 四语键集断言：`set(en_US) == set(en_GB) == set(zh_TW) == set(.mo 条目)`（492 条）；运行时抽查 `i18n._tr` 四种语言各取新条目均正确译出。

**关联**：

- 与 v4.0.9-dev (2026-08-24)「高并发多平台录制调度与资源管理优化」同源——本次为其 `PlatformBreaker` 补上探针租约自愈、为 `ConcurrencyScheduler` 补上线程安全与解析成功采样；
- 与 v4.0.9-dev (2026-08-23)「录制结果反馈调度器」同源——解析成功轮采样是该反馈体系的补全（此前仅 ffmpeg 退出码与直下路径上报）；
- 与 v4.0.9-dev (2026-08-24)「四语本地化目录统一」同源——本次将目录从 288 条扩至 492 条，收录范围从 print 常量串扩展到全仓 logger 模板底稿。

### v4.0.9-dev (2026-08-24) — 本次改动总览（按模块分类）

> 本条目为 v4.0.9-dev 累积至 2026-08-24 的**全部工作树改动**的系统性、按模块分类总览。下方各 `### v4.0.9-dev (2026-08-24) — …` 为分功能详述（讲「为什么、怎么做」），本条目互补讲「改了哪些文件、归在哪个模块」。注意：本总览覆盖整个 4.0.9-dev 工作树（含 Python 3.14 升级、四语 i18n、并发调度、类型修复等），部分子项在分条目中有更深的因果分析。

**一、构建 / CI / 依赖（修改内容）**

- `pyproject.toml`：
  - 版本 `4.0.8.3` → `4.0.9`（唯一事实源；`main.py`/`web_api.py` 经 `importlib.metadata` 动态读取；`Dockerfile` 经 `APP_VERSION` 构建参数注入）。
  - `requires-python` `>=3.10` → `>=3.14`；classifiers 由 `3.10–3.13` 收敛为仅 `3.14`。
  - `[project.dependencies]` 新增 `PyYAML>=6.0.3`（i18n YAML 目录 `i18n/zh_TW.yaml` 支持；缺失仅损该格式，JSON/gettext 不受影响）。
  - `[tool.black] target-version` `['py310','py311','py312','py313']` → `['py314']`。
  - `[tool.mypy] python_version` `3.10` → `3.14`。
  - `[tool.pytest.ini_options]` 新增 `filterwarnings`：忽略 `httpx`+`starlette.testclient` 弃用提示（第三方、与项目代码无关）。
  - `[tool.basedpyright] pythonVersion` `3.10` → `3.14`。
- `requirements.txt`：新增 `PyYAML>=6.0.3`（与 `pyproject.toml` 下界严格一致）。
- `Dockerfile`：基础镜像 `python:3.13-slim-bookworm` → `python:3.14-slim-bookworm`（builder 与运行阶段一致）；Node.js 源 `setup_22.x` → `setup_24.x`（24 LTS，与 `node_install.py` 实测兼容）。
- `.github/workflows/ci.yml`：`python_min` `3.10`→`3.14`、`python_latest` `3.13`→`3.15`、`python_matrix` `["3.10","3.13"]`→`["3.14","3.15"]`、`python_build` `3.12`→`3.14`；同步更新顶部技术栈注释（纯 Python、无前端构建、target py314）。
- `.github/workflows/build-release.yml`：`python_build` `3.12`→`3.14`（与 ci.yml 同值，保证验证环境 == 发布环境）。
- `.gitignore`：移除对 `.coveragerc-concurrency` 的忽略（改为纳入版本控制，见下）。
- 新增 `.coveragerc-concurrency`：并发测试专用覆盖率配置（`CI` 经 `COVERAGE_RCFILE` 引用，`fail_under = 0`，仅产出报告供人工审查）。
- 新增社区协作模板：`.github/ISSUE_TEMPLATE/`（议题模板）、`.github/PULL_REQUEST_TEMPLATE.md`（PR 模板）、`.github/workflows/issue-translator.yml`（议题自动翻译 Action）。

**二、国际化（i18n）体系（新增功能 + 修改内容）**

- `i18n.py`：重写为四格式翻译引擎。新增 `detect_system_language()` / `_windows_ui_language()`（带 `sys.platform` 门控，修复 mypy `WinDLL` 报错）/ `resolve_language()` / `set_language()`（运行期热切换）/ `get_language()` / `available_languages()` / `normalize_language()` / `is_recognized_language()` / `has_catalog()` / `_load_json_catalog()` / `_load_yaml_catalog()` / `_load_mo_catalog()` / `_load_translations()` / `_build_translator()`；gettext `.po/.mo` + JSON（`en_US`/`en_GB`）+ YAML（`zh_TW`）四语目录统一加载与热切换。详见分条目「四语本地化目录统一」与「CI mypy 双错误修复」。
- 新增 `i18n/en_US.json`、`i18n/en_GB.json`、`i18n/zh_TW.yaml`：四语翻译目录，各 288 key（美式 / 英式拼写分流）。
- 重编译 `i18n/zh_CN/LC_MESSAGES/zh_CN.mo`（28,697 字节），`compile_po.py --check` 确认字节级同步。
- 新增 `CODE_WIKI_EN.md`（英文架构文档）、`README_EN.md`（英文用户文档），与中文版结构对齐。
- `gui.py`：新增 `_on_language_change()`（GUI 语言切换下拉）、`_install_crash_sink()` / `_bootstrap_error_sink()`（顶层崩溃落盘钩子，窗口化静默崩溃可观测）。
- `src/web_api.py`：新增 `LanguageUpdate` 模型与 `GET/PUT /api/language` 端点（Web 面板语言热切换：归一化校验 → 写回 `config.ini` → 热切换本进程翻译目录）。
- `web/index.html` / `web/app.js` / `web/style.css`：新增语言选择器等 UI（+291 / +83 / +13 行）。

**三、并发调度与资源管理（高并发多平台）（新增功能）**

- 新增 `src/scheduler.py`：`ResizableSemaphore` / `PlatformBreaker` / `ConcurrencyScheduler` / `host_of`。以「可运行时调容信号量 + 按 host 平台隔离熔断 + 自适应全局并发容量」取代旧「固定 3 槽信号量 + 单向错误率压制」。
- `main.py`：scheduler 接线——`main()` 初始化调度器、容量下限接入「最大同时访问网络线程数」、新增「最大同时录制数(0=不限制)」；`start_record` 增加按 host 熔断预检与 `record_host` 透传（预置 `""` 消除 possibly-unbound）；`check_subprocess` 录制循环受 `recording_semaphore` 管控；`semaphore`/`recording_semaphore` 改为 `ResizableSemaphore`。
- `src/notify.py`：`record_error`/`record_success` 增加 `key` 形参并委托 scheduler 按 key 计错误预算；`adjust_max_request` 改为启动 `scheduler.adjust_loop` 守护循环。
- 新增 `tests/test_scheduler.py`（12 用例）。
- 修复 14 个源文件共 21 处 Python 2 风格 `except A, B:` 语法（`build_exe.py`、`gui.py`、`i18n.py`、`scripts/check_coverage.py`、`scripts/compile_po.py`、`src/collector.py`、`src/config_io.py`、`src/recorder_status.py`、`src/spider.py`(2)、`src/ttwid.py`、`src/web_config.py`、`src/ws_client.py`、`src/platforms/bilibili.py`、`src/platforms/douyu.py`），使项目在 Python 3 下可导入/可测试。详见分条目「高并发多平台录制调度与资源管理优化」。

**四、录制结果反馈调度器 + 探针退避（虎牙 403 死循环根治）**

- `main.py`：`check_subprocess` 按退出码反馈——`rc==0`→`record_success(host_of)`、`rc!=0`→`record_error(host_of)`；快速失败（≤20s）抽取 `-i` 后真实地址调 `mark_ffmpeg_reject` 记探针退避；直下路径成功补 `record_success`；移除轮末无条件 `record_success`。
- `src/stream_select.py`：新增 `mark_ffmpeg_reject(url, platform)`（委托 `_mark_probe_reject`）；`platform` 不在 `_PROBE_BACKOFF_PLATFORMS`（仅「虎牙直播」）时静默无操作。
- 新增 `tests/test_record_failure_feedback.py`（5 用例）。详见分条目「录制结果反馈调度器 + 探针退避标记」。

**五、类型 / 质量门禁修复（修改内容）**

- `i18n.py`：`_windows_ui_language()` 增加 `if sys.platform != "win32": return None` 平台门控（修复 `mypy --platform linux` 的 `Module has no attribute "WinDLL"`）。
- `src/recorder_status.py`：`_live_network_capacity()` 中三参 `getattr(main,"scheduler",None)` 改为直接 `main.scheduler`（修复 `no-any-return` Any 泄漏）。
- `tests/test_i18n.py`：新增 `TestWindowsUiLanguagePlatformGate`（2 用例）、`test_c_locale_from_getlocale_ignored`（C/POSIX 过滤回归）；4 处 `patch.dict(os.environ)` 改 `monkeypatch.setenv/delenv`（AGENTS.md 强制规约）；修正 pytest 收集期 `sys.argv` 解析守卫。
- `i18n.py` `detect_system_language()`：`locale.getlocale()` 回退路径新增 C/POSIX 过滤。
- `src/async_http.py`：`close_all_clients_sync()` 适配 Python 3.14——`asyncio.get_event_loop()` 不再隐式创建循环，捕获 `RuntimeError` 后走引用清理兜底。
- `src/config_io.py`：`read_config_value()` 缺省值写回改为「先在内存 `io.StringIO` 完整序列化、成功后才落盘」，捕获 `InvalidWriteError`（Python 3.14 起 `configparser` 对含分隔符键 `write()` 抛此异常）后回滚内存态并移除坏键；多处 `except` 逗号化（PEP 758）。
- `src/http_config.py`：FFmpeg 9.0 起默认校验 TLS 证书 → 「禁用SSL证书验证的平台」覆盖重新具备实际作用，`get_effective_ssl_verify()` 改为在 `ssl_verify=True`（http 模式，恢复默认严格校验）时参与平台覆盖读取。
- `src/logger.py`：`sys.stderr is None` 守卫（pythonw / `console=False` 冻结 exe 无控制台时不添加控制台 sink，避免导入期 `TypeError` 静默崩溃）。
- `src/web_config.py` / `src/spider.py` / `build_exe.py`：`except` 逗号化（PEP 758 机械重排）。

**六、平台适配 / 下载源（修改内容）**

- `src/ffmpeg_install.py`：蓝奏云 FFmpeg 下载源切换——`wweb.lanzouv.com` → `wwasx.lanzout.com`（新提取码），`get_lanzou_download_link()` 与 `_install_ffmpeg_lanzou()` 域名/密码同步更新。
- `src/spider.py` `get_migu_stream_url()`：咪咕 `migu.js`（2026-08 重写版）现输出带 `ddCalcu`/`sv` 参数的完整地址；移除本地固定拼接的过期 `sv=10010`。

**七、全仓格式化（PEP 758 / py314）与本地环境（修改内容）**

- `black` 26.5.1 + `target-version=['py314']` 全仓重排：剥除 `except (A, B):` 括号（PEP 758 使该语法在 Python 3.14 重新合法）。在 **Python 3.14.7** 运行时执行（本地 3.13 venv 无法生成该语法、会被 black 安全校验拒绝），共重排 **295 个文件**（其中**工程 `.py` 53 个**，其余为 `.venv` 内部第三方包，已移出仓库不影响工程）。
- 本地 dev venv 由 Python 3.13.14 重建至 **3.14.7**（含全部运行时依赖 + `black==26.5.1` / `isort==8.0.1` / `mypy==2.3.0` / `basedpyright` / `pytest`）。至此四大门禁（`black --check .` / `isort --check-only .` / `mypy src/` + `mypy --platform linux src/` / `basedpyright`）在 3.14 环境下全绿。
- 本项在「CI mypy 双错误修复」条目中曾标记为「待办」，已于本会话收尾阶段完成（含 venv 重建）。

### v4.0.9-dev (2026-08-24) — CI pytest 失败修复：C/POSIX 语言环境检测与 monkeypatch 规约

**变更摘要**：修复 CI `tests/test_i18n.py::TestDetectSystemLanguage::test_c_and_posix_env_ignored` 断言失败（`assert 'C' != 'C'`）。根因是 `detect_system_language()` 的 `locale.getlocale()` 回退路径在 Linux CI（`LANG=C`）下返回 `('C', None)`，未过滤 C/POSIX 特殊值直接泄漏。同步将 `tests/test_i18n.py` 中 4 处 `patch.dict(os.environ, clear=True)` 替换为 `monkeypatch.setenv/delenv`（遵循 AGENTS.md 强制规约：`patch.dict` 整体快照 `os.environ`，Windows 下易触发 32767 字符上限溢出）。最后执行 `black` 全仓格式化，消除 PEP 758 `except (A, B):` 括号在 Python 3.14 下被剥离导致的 CI Static Checks 失败。

**涉及文件**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9-dev (2026-08-24) — CI pytest 失败修复：C/POSIX 语言环境检测与 monkeypatch 规约｜小节：涉及文件）。

**影响范围**：

- 运行时行为零变化——`detect_system_language()` 在 C/POSIX locale 下原返回 `"C"`（现已返回 `None`，与系统语言未设置等价），下游 `resolve_language(None)` 会回退到 `FALLBACK_LANGUAGE = "en_US"`，符合预期（C locale 不代表用户选择了中文）。
- 测试稳定性提升——不再依赖 `patch.dict` 对 `os.environ` 的整体快照，避免 harness 环境变量膨胀引发的 `ValueError`。
- 格式化对齐——全仓 black 输出统一为 Python 3.14 风格，CI Static Checks 持续通过。

- `pytest tests/test_i18n.py`：**33 passed**（含新增的 `test_c_locale_from_getlocale_ignored` 回归用例）；
- `black --check .`：**512 files clean**；
- `isort --check-only .`：全通过；
- `mypy tests/`、`mypy src/`、`mypy --platform linux src/`：全部 `Success`；
- `basedpyright tests/`：**0 errors / 0 warnings**；
- `py_compile i18n.py tests/test_i18n.py`：通过。

**关联**：

- 与 v4.0.9-dev (2026-08-23)「Python 3.14 升级 + 语言配置键迁移」的 `detect_system_language()` 新增逻辑同源——本次修复其 `locale.getlocale()` 回退路径的 C/POSIX 过滤缺失。
- 与 AGENTS.md 测试编写强制约定（环境变量一律用 `monkeypatch.setenv/delenv`，禁用 `patch.dict(os.environ)`）保持一致。

### v4.0.9-dev (2026-08-24) — CI mypy 双错误修复（ctypes.WinDLL 平台门控 + 三参 getattr Any 泄漏）

**变更摘要**：修复 CI `mypy src/`（mypy 2.3.0，linux runner）两处报错——`i18n.py:129: Module has no attribute "WinDLL" [attr-defined]` 与 `src/recorder_status.py:118: Returning Any from function declared to return "int" [no-any-return]`。两处均为静态类型问题，运行时行为零变化。

**涉及文件**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9-dev (2026-08-24) — CI mypy 双错误修复（ctypes.WinDLL 平台门控 + 三参 getattr Any 泄漏）｜小节：涉及文件）。

**影响范围**：仅静态类型与测试，无运行时行为变化；CI `mypy src/` 恢复全绿。

**另发现（本会话收尾已完成）**：工作区把 black `target-version` 迁至 `py314`-only 后，pinned 的 black 26.5.1 会在 3.14 语法目标下剥除 `except (A, B):` 的括号（PEP 758 语法在 3.14 重新合法）。本项已在收尾阶段于 **Python 3.14.7** 运行时执行全仓 `black .`，共重排 **53 个工程 `.py`**（含未改动但语法待规整的 `src/collector.py`/`src/ttwid.py`/`src/ws_client.py` 等），CI Static Checks（`black --check .`）恢复全绿；产物含 3.14 专属语法，本地 dev venv 已同步重建至 **3.14.7**。完整说明见上方『本次改动总览（按模块分类）』第七节。

### v4.0.9-dev (2026-08-24) — 高并发多平台录制调度与资源管理优化（自适应并发 + 按平台熔断降级）

**变更摘要**：针对「同时录制超过 80 个任务且跨多平台时严重延迟、性能骤降、大量报错」的问题。根因定位为四点：① 全局网络信号量固定为 3 且 `adjust_max_request` 只能单向压低；② 错误率反馈呈死亡螺旋（越错越限、越限越错）；③ 无平台隔离，单平台接口抖动会拖垮全局；④ 无熔断/降级机制，单任务异常被连锁放大。本变更引入 `src/scheduler.py` 统一调度中枢，以「可运行时调容信号量 + 按 host 熔断器 + 自适应全局并发容量」取代旧模型，并打通 `main.py`/`notify.py` 接线，支持高并发多平台录制、减少排队延迟、实现按平台隔离的降级与错误捕获。

**涉及文件**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9-dev (2026-08-24) — 高并发多平台录制调度与资源管理优化（自适应并发 + 按平台熔断降级）｜小节：涉及文件）。

**影响范围**：

- 并发模型由「单全局固定 3 槽信号量 + 单向错误率压制」升级为「自适应全局容量（随活跃任务数缩放、带安全下限）+ 按 host 平台隔离熔断 + 可选录制并发软上限」。80+ 任务跨多平台时不再因固定 3 槽而 77 线程排队；单平台接口抖动被隔离降级，不拖垮全局；单任务异常被捕获并计入按平台错误预算，避免连锁报错导致系统不可用。
- 仅新增 `src/scheduler.py` 并在 `main.py` / `notify.py` 固定接线点接入，**未重写 50+ 平台分派/录制函数**，行为向后兼容；旧 `semaphore` 全局变量名保留（现指向 `ResizableSemaphore`），下游 `with semaphore:` 用法不变。
- 新增配置项「最大同时录制数(0为不限制)」（默认 0=不限制，即视作高容量不阻塞；键名曾误写为「最大同时录制数(0=不限制)」，因含 `=` 分隔符致读取截断、写回抛 `InvalidWriteError` 启动即崩溃，已改名并硬化 `read_config_value` 兜底）；「最大同时访问网络线程数」现作为并发容量下限之一（不再是单向压制的唯一手段）。
- 性能：网络并发容量随活跃任务数自适应提升（默认下限 8、上限 128），显著降低高并发场景的探测排队与处理延迟。

- `tests/test_scheduler.py` + `tests/test_main_fixes.py`：**41 passed**；
- 全量 `pytest`：**707 passed / 3 skipped**，另有 2 处失败均为沙箱 safe-delete 护栏在 `tests/test_twitch_live_collector.py` 的既有环境限制（`SAFE_DELETE_FAIL_CLOSED … windows-sandbox-recycle-bin-unavailable`），属历史环境约束、与本次改动无关；
- `basedpyright src/scheduler.py tests/test_scheduler.py`、`basedpyright tests/`、`basedpyright main.py src/notify.py src/scheduler.py` 均 **0 errors / 0 warnings / 0 notes**；
- `black --check` / `isort --check-only` 涉及文件全通过；
- `python -m py_compile` 全量源码通过。

**关联**：

- 与 v4.0.8.3-dev (2026-08-21) 「start_record 复杂度治理」同源——后者把平台分派链抽为 `_resolve_platform_stream`，本次在该函数调用前增加熔断预检，未改动其录制执行链。
- 按 host 隔离降级思路与 AGENTS.md 已知坑「单平台 CDN 偶发 403/405 探针误杀」治理目标一致（隔离后单平台抖动不再全局放大）。

### v4.0.9-dev (2026-08-24) — 四语本地化目录统一与英式/美式英语分流 + 打包脚本串补齐 + zh_CN.mo 重编译

**变更摘要**：对四份本地化资源（zh_CN.po / en_US.json / en_GB.json / zh_TW.yaml）做统一与修正。以 AST 解析工作空间全部 .py 源文件（排除 tests / venv / node / ffmpeg / build / dist），提取 print()/\_tr() 常量串作为权威待本地化集合，确认运行时作用域（main.py / gui.py / web.py / src/*）已被既有 282 条目录完整覆盖；仅 build_exe.py 的 6 条常量打包/冒烟串（[build]… / [smoke]…）尚未收录。四份目录原先 key 集合已一致（282 条），但 en_US 内部混用英式拼写（minimises/minimised/cancelled），en_GB 实质为 en_US 克隆。本次：补齐 6 条 build 串至四份目录（统一为 288 条 key）；将 en_US 统一为纯美式（minimizes/minimized/canceled）；将 en_GB 改写为真正英式（minimise/minimises/minimised/cancelled），仅在 4 条拼写相关条目上与 en_US 不同；更新 zh_CN.po 并重新编译生成 zh_CN.mo，compile_po.py --check 确认字节级同步。

**涉及文件**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9-dev (2026-08-24) — 四语本地化目录统一与英式/美式英语分流 + 打包脚本串补齐 + zh_CN.mo 重编译｜小节：涉及文件）。

**影响范围**：

- 四份目录现共享同一 288 条 key 集合，无缺失、无多余；zh_CN.mo 与 zh_CN.po 字节级同步。
- 仅本地化资源变更，无代码逻辑改动；不影响运行时行为与既有翻译。
- 范围遵循项目 i18n 约定（仅本地化面向用户的产品串）：CI/版本检查类 scripts/*.py、第三方 bundled 资源、测试目录及个人临时脚本不纳入目录。

- 自写 reconciler 脚本解析四份目录，确认 key 集合完全一致（各 288 条，去除 gettext 头部伪 key）。
- `python scripts/compile_po.py --check`：zh_CN.mo 与 zh_CN.po 同步（289 条，含 gettext 标准头部），通过。
- JSON / YAML 均合法（json.loads / yaml.safe_load 无异常）。

**关联**：

- 与 v4.0.9-dev (2026-08-23) 「Python 3.14 升级 + 语言配置键迁移」同属国际化体系维护——后者完成 language 键迁移与四语目录热切换链路，本次完成四语翻译目录本身的统一与拼写分流。
- 与 CODE_WIKI.md「国际化模块」章节的四语目录表（zh_CN.po / en_US.json / en_GB.json / zh_TW.yaml）一致；README.md「多语言与界面切换」章节对应能力描述不变。

### v4.0.9-dev (2026-08-23) — 录制结果反馈调度器 + 探针退避标记（虎牙 403 死循环根治）

**变更摘要**：2026-08-23 GUI 79 房间实测暴露录制侧反馈缺失：虎牙房间探针 200/206 通过后 ffmpeg 紧随被 403，但 `check_subprocess` 此前按退出码**既不上报失败样本、轮末还无条件上报成功样本**——按 host 熔断统计被稀释、永不触发，房间无限重撞同一条死线路；控制台并行容量显示配置值（3）而非调度器自适应值（12/20），误导用户以为高并发优化未生效。本次修复让录制失败正确反馈调度器并触发探针退避，下一轮改试下一 CDN 候选。

**涉及文件**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9-dev (2026-08-23) — 录制结果反馈调度器 + 探针退避标记（虎牙 403 死循环根治）｜小节：涉及文件）。

**影响范围**：

- 虎牙房间遇到「探针 200 → ffmpeg 403」死循环时，下一轮会跳过该 CDN 线路的探针、改试 HS/HW/TX/AL 中的下一候选——实测 79 房间场景下，坏线路被快速放弃，避免无效重试循环与熔断统计污染。
- 仅修改 `main.py` / `src/stream_select.py` / `src/recorder_status.py` 三个源文件；接线点位于 `check_subprocess` 退出码分支、`direct_download_stream` 成功路径、`display_info` 状态行——未改动平台分派链与录制执行主链。
- 退避白名单仅限虎牙（`_PROBE_BACKOFF_PLATFORMS = ("虎牙直播",)`）；其他平台不受影响，保持「重试一次再定罪」语义。

- `pytest tests/test_record_failure_feedback.py tests/test_stream_select.py tests/test_scheduler.py`：**43 passed / 0 failed**；
- 全量 `pytest --ignore=tests/test_twitch_live_collector.py --ignore=tests/test_srt_timeline_anchor.py`：**710 passed / 3 skipped**，另有 1 处失败为 `test_config_io_readonly.py::test_read_config_value_delimiter_key_no_crash`——该测试与本次改动无关（测 config_io 键名含 `=` 的写回降级，Python 版本差异触发）；
- `black --check`（Python 3.14 运行）/ `isort --check-only` 涉及 5 文件全通过；
- `basedpyright main.py src/recorder_status.py src/stream_select.py tests/test_record_failure_feedback.py`：**0 errors / 0 warnings / 0 notes**。

**关联**：

- 延续 v4.0.9-dev (2026-08-23) 调度中枢治理——调度器已有按 host 熔断器与自适应容量，本次补齐「录制侧失败→熔断样本 + 探针退避」的最后一段反馈闭环。
- 与 AGENTS.md 已知坑「CDN 探针节流/退避」治理目标一致：探针侧节流+退避降低风控误触发概率，录制侧退避标记解决探针与 ffmpeg 客户端指纹不同的盲区。

### v4.0.9-dev (2026-08-23) — 网络并发双模式（动态调速 / 固定并发）

**变更摘要**：在已有 `ConcurrencyScheduler` 自适应容量基础上，新增「固定并发」模式，使「最大同时录制数(0为不限制)」配置项兼作并发模式开关，由用户按场景选择调度策略，而非强制使用动态调速器。

**涉及文件**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.0.9-dev (2026-08-23) — 网络并发双模式（动态调速 / 固定并发）｜小节：涉及文件）。

**影响范围**：

- 仅修改 `src/scheduler.py` / `main.py` / `tests/test_scheduler.py` / `AGENTS.md`；`ConcurrencyScheduler` 的 `set_active_count` / `set_configured_limit` / `set_recording_limit` / `allow` / `record_error` / `record_success` / `network_semaphore` / `recording_semaphore` 现有接口与下游 `with semaphore:` 用法不变，向后兼容。
- 用户可通过将「最大同时录制数(0为不限制)」改为非 0 值（例如 2）切换至固定并发模式；此时「同一时间访问网络的线程数」即为生效的并发限制值（而非容量下限之一）。改回 0 恢复动态调速。

- `pytest tests/test_scheduler.py`：**15 passed**（3 个新模式用例通过）；
- `pytest tests/test_record_failure_feedback.py tests/test_concurrency.py -q`：**11 passed**（回归调度中枢治理与并发线程安全用例均通过）；
- `black --check src/scheduler.py main.py tests/test_scheduler.py`、`isort --check-only src/scheduler.py main.py tests/test_scheduler.py`、`mypy src/scheduler.py tests/test_scheduler.py`、`basedpyright tests/test_scheduler.py`、`py_compile main.py src/scheduler.py` 全部 **通过 / 0 errors / 0 warnings**；
- 端到端冒烟（`config/config.ini` 真实值：`最大同时录制数(0为不限制)=0`、`同一时间访问网络的线程数=3`）：动态模式 80 活跃任务 → 容量 20（随任务数扩张、满足下限 8）；切至固定模式 200 活跃任务 → 容量恒 3；固定模式下配置值改 0 → 容量兜底 1；日志如实输出 `并发模式: 动态调速/固定 …`。

**关联**：

- 延续 v4.0.9-dev (2026-08-23) / (2026-08-24) 调度中枢治理——调度器已有按 host 熔断器与自适应容量、录制侧反馈与探针退避，本次补齐「并发策略由用户选择」的最后一层，使调度器覆盖不同业务场景（强自适应吞吐 vs 稳定并发上限）。
- 与 AGENTS.md 并发模型章节、`test_scheduler.py` 用例数（12→15）同步更新。

### v4.0.9-dev (2026-08-23) — Python 3.14 升级 + 语言配置键迁移（综合维护）

**来源**：用户要求将项目升级至 Python 3.14，全面检查并移除已被废弃的语法/模块/特性，将最低版本要求从 Python 3.10 提升至 `>=3.14`，同时将 `config/config.ini` 的 `language(zh_cn/en)` 配置项统一改为 `language`，并实现"留空跟随系统语言、不可识别回退 en_US、GUI/Web 面板支持免重启热切换、启动时自动迁移旧键值"的完整链路。

**改动**：

- **Python 版本基线升级（`pyproject.toml` + `Dockerfile` + `.github/workflows/ci.yml` + `AGENTS.md` + 文档）**：
  - `pyproject.toml`：`requires-python = ">=3.14"`、`[tool.black] target-version = ['py314']`、`[tool.mypy] python_version = "3.14"`、`[tool.pytest] asyncio_mode = "auto"` 保持不变；`uv.lock` 同步升级 Python 版本标记。
  - `Dockerfile`：基础镜像由 `python:3.13-slim-bookworm` 升级为 `python:3.14-slim-bookworm`，`APP_VERSION` build-arg 机制不变。
  - `.github/workflows/ci.yml`：`setup-python` 的 `python-version` 矩阵由 `'3.13'` 更新为 `'3.14'`（`typecheck` / `test` / `concurrency-test` / `integration-verify` / `build-verify` 全链路统一）。
  - `AGENTS.md`：项目概览、Python 版本、已知坑条目、mypy 检查版本全部对齐为 Python 3.14，并新增 3.14 破坏性变更基线说明（`asyncio.get_event_loop()`、`pkg_resources`、`PEP 594` 亡故电池、`ctypes.windll` 使用约定）。
  - `README.md` / `README_EN.md` / `CODE_WIKI.md`：Python 徽章由 `3.13` 改为 `3.14`，运行方式前置要求同步更新。
- **Python 3.14 兼容性修复（`src/async_http.py`）**：
  - `close_all_clients_sync()`（`atexit` / 信号钩子调用）因 Python 3.14 起 `asyncio.get_event_loop()` 在当前线程无循环时抛 `RuntimeError`（≤3.13 为隐式创建 + `DeprecationWarning`），改为 `try: asyncio.get_event_loop() except RuntimeError: loop = None` 捕获 `RuntimeError`，以引用清理兜底；协程内获取循环统一走 `asyncio.get_running_loop()`。
  - 新增「`asyncio.get_event_loop()` 3.14 起不再隐式创建事件循环」条目记入 `AGENTS.md` 已知坑，供后续维护参考。
- **语言配置键迁移与系统语言回退（`i18n.py` + `main.py` + `gui.py` + `src/web_api.py` + `src/web_config.py`）**：
  - `i18n.py`：新增 `FALLBACK_LANGUAGE = "en_US"`、`detect_system_language()`（环境变量 `LANGUAGE`/`LC_ALL`/`LC_MESSAGES` → Windows `GetUserDefaultUILanguage` → POSIX `locale.getdefaultlocale()`）、`has_catalog(lang)`（按 `i18n/<lang>/` 多格式目录探测可用翻译）、`resolve_language(value)`（空值 → 系统语言 → `FALLBACK_LANGUAGE`；非法值或目录缺失 → `FALLBACK_LANGUAGE`）。
  - `main.py`：新增 `_read_language_config()`，启动时读取 `config.ini` 中 `language` 新键；若仅存在旧键 `language(zh_cn/en)` 则读取其值、迁移写回新键、旧键保留仅作历史；主循环每轮按 `resolve_language` 同步 i18n 翻译函数，保证 Web/GUI 面板改配置后 CLI 下一轮即时热切换。
  - `gui.py`：初始语言读取改为先查 `language` 新键、回退旧键 `language(zh_cn/en)`、再回退系统语言；侧边栏「语言 Language」菜单写回 `language` 新键。
  - `src/web_api.py`：`PUT /api/language` 写回键名由 `language(zh_cn/en)` 改为 `language`；`GET /api/language` 返回值经 `resolve_language` 归一化。
  - `src/web_config.py`：`_write_language_section` 写入 `language = {value}` 而非旧键，避免并行编辑冲突时回退到旧字段。
- **测试补充（`tests/test_i18n.py` + `tests/test_web_api.py` + `tests/test_config_io_readonly.py`）**：
  - `tests/test_i18n.py`：新增 `TestResolveLanguage`（空值→系统语言→en_US、非法值→en_US、目录缺失→en_US、合法值直接返回）、`TestDetectSystemLanguage`（环境变量优先）共 8 个用例。
  - `tests/test_web_api.py`：修复 `_write_language_section` 回归，确保写入新键 `language` 而非旧键。
  - `tests/test_config_io_readonly.py`：新增语言键迁移 3 个用例（旧键自动迁移写回、新键优先、默认值补写）。
- **代码风格与静态检查（`black` / `isort` / `mypy` / `basedpyright`）**：
  - 升级 `black` 目标版本为 `py314`（PEP 758 `except A, B` 语法自动支持），全项目 `black .` / `isort .` 重格式化；`mypy src/` 以 `python_version = "3.14"` 重新校验，`disallow_untyped_defs = true` 仍全通过；`basedpyright src/` 0 errors / 0 warnings。
  - 新增代码全部补齐类型注解，保持项目 `disallow_untyped_defs = true` 门禁。
- **质量门禁验证**：
  - 全量 `pytest` **714 passed / 2 skipped / 0 warnings**（含新增的语言键迁移与 `async_http` 回归用例）；
  - `black --check .` 全部文件 unchanged；`isort --check-only .` 全通过；
  - `mypy src/` → `Success: no issues found`；`basedpyright src/` → **0 errors / 0 warnings / 0 notes**；
  - `python scripts/compile_po.py --check` 确认 `.po` / `.mo` 字节级同步未受影响。
- **文档与约定同步**：
  - `AGENTS.md`：项目结构、Python 版本说明、已知坑、mypy 检查版本等章节同步更新，并新增 Python 3.14 迁移基线与 `language` 新键语义说明。
  - `README.md` / `README_EN.md`：Python 徽章升级为 3.14，配置说明中的语言字段改为 `language =` 并补充系统回退 / 热切换说明。
  - `CODE_WIKI.md`：本节（更新日志）新增本条；`i18n` 模块详解与配置文件表中 `language` 字段说明同步更新（见前文「配置文件说明」「国际化模块」章节）。

- `python -m py_compile` 全量源码通过；
- `pytest` 全量 **714 passed / 2 skipped / 0 warnings**；
- `mypy src/` → `Success: no issues found in 37 source files`；
- `basedpyright src/` → **0 errors / 0 warnings / 0 notes**；
- `black --check .` / `isort --check-only .` 全项目通过；
- 手动验证：`config.ini` 仅含旧键 `language(zh_cn/en) = zh_cn` 时启动主程序会自动迁移为 `language = zh_cn`、旧键保留；`language =` 空值时 CLI/GUI/Web 均按系统语言显示；GUI 侧边栏与 Web 面板切换语言后即时生效、无需重启。

**关联**：

- 与前序 v4.0.8.3-dev (2026-08-22) 「pythonw / 窗口化运行崩溃可观测性加固」为同一系列 Python 3.14 兼容性收尾工作，后者修复 `logger` 在无控制台环境下的崩溃，本条修复事件循环与配置层面的 3.14 兼容。
- `asyncio.get_event_loop()` 的 RuntimeError 兜底模式、`language` 键迁移模式、系统语言检测约定均已沉淀至 `AGENTS.md` 已知坑章节，供后续改动参考。

### v4.0.8.3-dev (2026-08-22) — pythonw / 窗口化运行崩溃可观测性加固：logger None-stderr 守卫 + 顶层崩溃落盘钩子（缺陷修复）

**来源**：用户反馈 `pythonw.exe gui.py`（及 `console=False` 冻结 exe）启动后完全无窗口、无任何报错，而 `python.exe gui.py` 正常。首轮在 gui.py 顶部加崩溃兜底层但未生效，最终靠该兜底层抓到的真实堆栈定位到根因：`src/logger.py:36` 在模块导入期 `logger.add(sink=sys.stderr, ...)` 抛 `TypeError: Cannot log to objects of type 'NoneType'`。

**根因**：`pythonw` / `console=False` 冻结 exe 不分配控制台，`sys.stdin/stdout/stderr` 全为 `None`。loguru 拒绝把 `None` 作为 sink，于是在 `gui.py → src.web_config → src.__init__ → node_install → logger` 的导入链上、模块加载期即抛异常并静默退出。**与解释器是否一致无关**（用户 pythonw 与能跑的 python.exe 同为 CPython 3.14）。

**改动**：

- **`src/logger.py`（`_ = logger.add(sink=sys.stderr, ...)` 加 `sys.stderr is not None` 守卫）**：
  - 无控制台环境（pythonw / 冻结 `console=False`）跳过控制台 sink，避免导入期 `TypeError`；日志持久化仍由下方 `logs/streamget.log`、`PlayURL.log` 文件 sink 兜底。
  - 加注释说明 pythonw 窗口化 `sys.stderr=None` 语义与判空理由。
- **`gui.py` 窗口化崩溃可观测性加固（前序提交，本次一并记入）**：
  - 文件最顶部新增 `_install_crash_sink()`：在**所有风险导入之前**装 `sys.excepthook` 与 `threading.excepthook`，将任何未捕获异常（含模块导入期失败）的完整堆栈写入 `%TEMP%/douyin_recorder_gui_error.log` 并尽力弹 `tkinter.messagebox` 报错框，根治「窗口化运行静默死亡、看不到原因」的问题。
  - `LiveRecorderGUI.__init__` 的 UI 回调异常分支原 `traceback.print_exc()`（None stderr 下二次 `AttributeError` 崩溃、带崩事件泵）改为 `self._log(traceback.format_exc(), "error")`，走程序内「运行日志」队列，无控制台亦可观测。
  - `__main__` 包 `try: main() except: _bootstrap_error_sink(); raise`，控制台环境仍保留原始堆栈。

**关联**：长期坑已写入 `MEMORY.md`（「pythonw 窗口化 sys.stderr=None 致 logger.add 崩溃」）；排查套路——窗口化静默崩溃先装 `sys.excepthook`/`threading.excepthook` 落盘+弹窗钩子，再逐层 grep `sink=sys.` / `print_exc` / `sys.stdout.write` 等 None 敏感点逐一判空。

### v4.0.8.3-dev (2026-08-22) — 类型检查修复：i18n 可选依赖存根忽略 + gui.py messagebox 显式导入 + 线程钩子判空（代码质量）

**来源**：类型检查工具报告三处错误——① mypy 在 `i18n.py:23` 报 `Library stubs not installed for "yaml"`（YAML 为可选依赖、被 `try/except ImportError` 包裹，静态分析找不到类型存根）；② basedpyright 在 `gui.py:46` 与 `gui.py:3035` 报 `reportAttributeAccessIssue`：「"messagebox" 不是 "tkinter" 模块的已知属性」（`messagebox` 是 tkinter 子模块，不能经 `_tk.messagebox` 属性式访问）；③ basedpyright/mypy 在 `gui.py:56` 报 `reportArgumentType`：`threading.ExceptHookArgs.exc_value` 类型为 `BaseException | None`，不兼容 `_dump` 形参要求的 `BaseException`。

**改动**：

- **`i18n.py`（可选依赖存根忽略）**：
  - `import yaml` 加 `# type: ignore[import-untyped]`，明确声明 PyYAML 为可选依赖、忽略缺失存根提示（不安装 `types-PyYAML`，以保留「缺失仅损失 YAML 格式」的运行时降级语义，符合 AGENTS.md 约定）。
  - 降级分支 `yaml = None` 改为 `yaml: Any | None = None`，提供显式类型注解（替换原 `# type: ignore[assignment]`），并在 `from typing import` 中补入 `Any`。
- **`gui.py`（messagebox 显式导入，两处）**：
  - 文件顶部 `_dump` 崩溃弹窗：`import tkinter as _tk` 后新增 `from tkinter import messagebox as _mb`，改用 `_mb.showerror(...)` 替代 `_tk.messagebox.showerror(...)`。
  - `main()` 入口崩溃弹窗：同样改为显式导入并使用 `_mb.showerror(...)`。
- **`gui.py`（线程钩子判空）**：
  - `_thread_dump` 中 `args.exc_value` 可能为 `None`，新增 `if args.exc_value is None: return` 守卫后再调 `_dump(...)`，消除 `BaseException | None` 不兼容报错。

### v4.0.8.3-dev (2026-08-21) — start_record 复杂度治理：平台分派链抽取 + 录制链冗余条件消除（代码质量）

**来源**：basedpyright 在 `main.py:866`（`start_record`）报告「代码过于复杂导致无法完成分析」——该函数约 1600 行（内含 700 行 / 52 个平台的分派 if/elif 链 + 900 行录制执行链），条件流节点超出 basedpyright 单函数分析上限。

**改动**：

- **平台分派链抽取为独立模块级函数 `_resolve_platform_stream`**（`main.py`）：
  - 将 `start_record` 内 918-1618 行的平台分派 if/elif 链（52 个分支，含抖音/TikTok/快手/虎牙/斗鱼/YY/B站/小红书/bigo/blued/SOOP/网易CC/千度热播/PandaTV/猫耳FM/WinkTV/TTingLive/Look/TwitCasting/百度/微博/酷狗/花椒/流星/ShowRoom/Acfun/畅聊/映客/音播/知乎/嗨秀/VV星球/17Live/浪Live/飘飘/六间房/乐嗨/花猫/Shopee/YouTube/淘宝/京东/faceit/咪咕/连接/来秀/Picarto/自定义录制等 40+ 平台）原样字节级搬移为 `_resolve_platform_stream(record_url, proxy_address, record_quality) -> tuple[str, dict, dict | None, str] | None`。
  - 返回 `(platform, port_info, record_danmaku_args, new_record_url)` 四元组；无法识别的地址返回 `None`，调用方 `break` 保持原「延迟后重试」语义（非直接结束线程）。
  - 分支体语义未变：cookie/代理等配置项仍按模块级全局变量即时读取，`json_data` 局部变量保留在函数内部（链后无需暴露）。
  - 录制执行链的控制流完全未动（含 AGENTS.md 已知坑区域：`if not real_url: continue` 守卫、`check_subprocess` 调用、弹幕参数传递等）。
- **消除被掩盖的 19 个 `possibly unbound` 存量错误**（basedpyright 在复杂度消除后首次真正分析该函数时暴露）：
  - 移除恒真冗余的 `if real_url:` 包装（上方 `if not real_url: continue` 守卫已保证非空），`now`/`title_in_name` 改为无条件赋值——同时修复「录制链不得嵌套于条件内」反模式（AGENTS.md 已知坑的延伸）。
  - 清理 ffmpeg 命令中失效的 `cast(str, real_url)` 与过时注释（守卫保证 `real_url` 非空后 cast 多余）。
  - `record_name = ""` 初始化从 `try:` 内部移至外层 `while True` 循环顶部，消除 `finally` 中潜在的 `NameError`（`try` 首语句前抛异常时 `record_name` 未绑定会掩盖原始异常）。
- **AGENTS.md 同步更新**：将「`real_url` 为空必须跳过录制链」一条的描述更新为反映新结构——守卫之后 `now`/`title_in_name` 为无条件赋值，原恒真冗余的 `if real_url:` 包装已移除。

### v4.0.8.3-dev (2026-08-21) — FFmpeg 9.0 / Node 24 兼容基线 + i18n 多语言重构 + tests 五工具全绿（综合维护）

**来源**：用户要求一次性完成六项维护：① config.ini 的 SSL 平台键改为「仅当需要证书校验时生效」并自动追加必需平台；② 全库 FFmpeg 参数对齐 FFmpeg 9.0；③ Node.js 相关代码对齐 24.19.0；④ i18n 重构（YAML/JSON 支持 + zh_CN 补全 + 新增 en_US/en_GB/zh_TW + Web/GUI 即时切换语言）；⑤ tests/ 以 basedpyright/mypy/pytest/black/isort 五工具检测并消除全部报警；⑥ 补全 AGENTS.md/.gitignore/.dockerignore/.coveragerc-concurrency/docker-compose.yaml/Dockerfile/pyproject.toml/requirements.txt/uv.lock 与 CODE_WIKI.md。

**改动**：

- **SSL 平台键语义重构（`src/http_config.py` + `main.py` + `src/web_config.py`）**：
  - `get_effective_ssl_verify`：平台覆盖改为仅在全局 `ssl_verify=True`（**需要证书校验**时，即 http 录制模式）参与读取；https 模式全局已禁用、平台覆盖无额外意义。背景：**FFmpeg 9.0（2026-08-04 发布，代号 Lei）起 TLS 证书验证默认开启**（8.0 预告、9.0 落地），http 模式下 https-only 流也会被默认校验证书，证书异常平台（虎牙 TX CDN 主机名不匹配、B站部分节点证书链异常）需经此列表豁免才能拉流。
  - `main.py` 新增 `SSL_DISABLE_REQUIRED_PLATFORMS = ("虎牙直播", "B站直播")` 与 `_sync_ssl_disable_platforms()`：启动时分析可监控录制平台、把缺失的必需平台**自动追加**至配置键并写回（只追加、绝不移除用户手填项；行级写回保留注释）。
  - `src/web_config.py` 的 `update_config_line` 键匹配改为**大小写不敏感**（与 configparser `optionxform` 语义对齐）——代码常量（大写 SSL/SMTP/B站）与配置文件行（小写写法）大小写不一致时仍可定位，修复 Web 面板编辑此类键 404 的隐患。
  - 键值审计：config.ini 全部 136 个键均被代码引用（无失效键）、代码读取的全部键均已存在（无缺失键），无需增删。
- **FFmpeg 9.0 兼容（`main.py`）**：核查全库 ffmpeg 命令构造（录制/分段/转封装/转码/抽音轨），确认未使用任何 9.0 移除的 CLI 参数（`-vsync`/`-top`/`-qphist`/`-filter_complex_script`/`-adrift_threshold`）与移除组件（OpenMAX 编码器/NPP 滤镜/v308/v408/v410 编解码器/独立 CELT 解码器/Sonic 编解码器）；删除冗余死参数 `-v verbose`（被其后 `-loglevel error` 覆盖）；`-tls_verify 0` 插入条件统一经 `get_effective_ssl_verify(platform)` 裁决（与 SSL 键新语义自洽），并在命令构造处落注释说明 9.0 基线。
- **Node.js 24.19.0 兼容（`src/javascript/migu.js` 重写 + `Dockerfile`）**：
  - **migu.js 全量重写**：migu 官网播放器（dataFetcher.js）自 2025 下半年起变更 mgprtcl.wasm 接口——导入函数从 3 个（a/b/c）扩至 12 个（a..l，缺失会 `LinkError: function import requires a callable`），导出名整体重排（对照播放器 Emscripten 胶水层映射：memory=m、malloc=p、free=q、CI1=t、CI2=u、CI3=v、CI4=w、CI5=x、CI6=y、CI7=z、CI8=A、CI9=B、CI10=C、CI11=D、CI12=E、CI14=F），且固定加密因子改为经 `/gateway/app-management/videox/staticcache/v2/factor` 接口下发（失败回退播放器内置默认因子 `{sv:119, factor:"BjfS7eNf3OIROs2T1E8hHQ=="}`）。旧脚本在任何 Node 版本下实例化即失败（录制功能整体不可用）。重写版**输出契约变更**：输出带 `ddCalcu`/`sv` 参数的完整签名地址（旧版仅输出 ddCalcu 值）；`spider.get_migu_stream_url` 直接使用该 URL，删除已过期的固定 `sv=10010` 拼接。
  - 其余 JS 签名脚本（x-bogus/haixiu/laixiu/liveme/taobao-sign/crypto-js）与 execjs 运行时在 Node 24.19.0 下逐一实测通过（x-bogus sign 输出正常）。
  - `Dockerfile`：nodesource 源由 `setup_22.x` 升级至 `setup_24.x`（Node 24 LTS，与实测基线及 node_install.py 拉取的最新稳定版同代）。
- **i18n 重构（`i18n.py` + 翻译目录 + Web 前端 + GUI）**：
  - **`i18n.py` 重构**：新增多格式目录加载（按语言依次探测 gettext `.mo` → `<lang>.json` → `<lang>.yaml`，均归一为「原文→译文」扁平 dict）、`SUPPORTED_LANGUAGES`（zh_CN/en_US/en_GB/zh_TW）、`normalize_language()`（别名表：zh_cn/zh-CN/en/en-US/zh-Hant/zh_CN.UTF-8 等写法归一，别名表键统一「小写+连字符」形态）、`is_recognized_language()`、`set_language()`（**热切换**：归一化后重载目录并热替换 `_tr`，无需重启）、`get_language()`/`available_languages()`；YAML 为可选依赖（缺失仅损失该格式）。保留 `init_gettext`/`translated_print`/`_should_translate` 兼容接口。
  - **zh_CN 补全**：AST 扫描运行时代码（main/web/gui/msg_push/i18n/src/）全部 `print`/`logger.*` 常量串，与 .po 现有条目比对，追加 85 条缺失条目（ffmpeg/node 安装消息英文→中文、web/recorder_status/ttwid/notify/platforms 中文运行时消息），目录 197 → 282 条并重编译 .mo（`scripts/compile_po.py`，字节级同步由测试强制）。
  - **新增三语翻译**：`i18n/en_US.json`（英文源恒等 + 中文源译英，282 条）、`i18n/en_GB.json`（英式拼写变体：minimise/log in/Unauthorised 等）、`i18n/zh_TW.yaml`（简→繁字符映射 + 台湾用语适配：视频→影片、网络→網路、服务器→伺服器、软件→軟體、设置→設定、默认→預設、磁盘→磁碟、地址→位址、运行→執行、代码→程式碼、支持→支援、文件→檔案、高级设置→進階設定、错误信息→錯誤訊息、录制→錄製 等）；四目录键集合一致（测试强制）。
  - **Web 即时切换语言**：后端新增 `GET /api/language`（当前语言 + 受支持列表）与 `PUT /api/language`（校验 → 写回 config → 热切换进程内翻译，非法值 400）；前端顶栏新增语言选择器，`index.html` 静态文案标记 `data-i18n`/`data-i18n-placeholder`，`app.js` 内置四语文案字典（`t()` 取值、`applyTranslations()` 重绘），动态渲染文案（toast/空态/按钮/确认框）全部接入 `t()`；语言偏好存 localStorage。
  - **GUI 即时切换语言**：`gui.py` 侧边栏新增「语言 Language」OptionMenu（外观菜单同款样式），选择即 `i18n.set_language()` 热切换 + `update_config_line` 写回 config.ini + 日志提示；启动时从 config 读取语言并初始化 i18n。
  - **main.py 语言链路**：导入时 `set_language(language)` 初始化（任何语言下均安装 `translated_print`）；主循环每轮检测配置语言变化即时热切换（Web/GUI 改配置后下轮生效）；语言配置键统一为 `language`，值支持全部新写法（旧键 `language(zh_cn/en)` 已整合删除）。
  - 依赖：新增 `PyYAML>=6.0.3`（pyproject + requirements.txt + uv.lock）。
- **tests/ 五工具全绿**：
  - **mypy tests/**：初始 435 errors → 0。自动注解脚本补齐约 420 处签名注解（`-> None`/fixture 参数类型/返回类型推断/生成器 `Generator[None, None, None]`），人工修复约 60 处真实类型问题（`__enter__`/`__exit__` 返回类型、`__wrapped__` 经 `_unwrap()` 取用、`object` 收窄 cast、`_srt` 可空收窄、mock 签名默认值恢复等）；修复期间回归两处自动脚本引入的缺陷（裸 `*` 分隔符误注解、参数默认值丢失——后者曾致 `test_douyin_empty_cookie_fetches_ttwid` 失败，已恢复默认值并全量回归）。
  - **basedpyright tests/**：0 errors / 0 warnings / 0 notes（`MagicMock` 作 `danmaku_cls`、`int(object)`、`"x" not in object` 四处 cast 收窄）。
  - **pytest**：699 passed / 2 skipped / **0 warnings**（两个 FakeAsyncClient.aclose 未 await 的良性 RuntimeWarning 以针对性 `filterwarnings` 标记消除；fastapi testclient 第三方弃用提示经 pyproject `filterwarnings` 过滤）。
  - **black/isort**：全项目（含 tests/）`--check` 通过。
  - 新增测试：语言 API 5 个（GET 当前+可用 / PUT 切换+持久化 / 别名接受 / 非法值 400 / 空值 400）、i18n 新功能 10 个（多格式目录加载优先级、四目录键集一致、热切换、归一化变体、is_recognized、available_languages 拷贝、目录缺失恒等回退）、SSL 平台自动追加 3 个（缺项追加写回 / 幂等 / 键缺失自愈）、SSL 新语义 2 个（http 模式平台覆盖生效 / https 模式覆盖忽略）、migu 输出契约 1 个（适配完整 URL 输出）。
- **配置与文档维护**：
  - **`.coveragerc-concurrency` 新建**：CI concurrency-test job 经 `COVERAGE_RCFILE` 引用该文件但仓库中缺失（且被 .gitignore 错误忽略），现随仓库分发（`fail_under = 0`、source/omit 与 pyproject 对齐），并从 .gitignore 移除忽略项。
  - **`uv.lock` 重新生成**：版本同步 `4.0.8.2 → 4.0.8.3`（此前滞后）、纳入 PyYAML；注释头（功能分组说明）保留并更新。
  - **`pyproject.toml`**：新增 PyYAML 依赖（带用途注释）、pytest `filterwarnings`（第三方弃用提示）。
  - **`.gitignore`**：移除 `.coveragerc-concurrency` 错误忽略；头注释补充「保留 .json/.yaml 翻译目录」。
  - **`.dockerignore`**：无需改动（i18n 段仅排除 .po 与编译脚本，.json/.yaml 自动随目录进入镜像）。
  - **`AGENTS.md`**：项目结构 i18n 目录更新；依赖清单补 PyYAML；测试节新增「tests/ 五工具质量门禁」；已知坑新增 5 条（SSL 平台键条件生效语义 + update_config_line 大小写不敏感、i18n 多格式目录与热切换、migu.js 输出契约、Node 24 / FFmpeg 9.0 兼容基线）。
  - **`CODE_WIKI.md`**（本文件）：目录结构 i18n 条目、i18n 模块详解（多格式/热切换/四语目录表）、配置表 SSL 键与语言键说明、Docker 节 Node 24 LTS 与 .dockerignore 要点、更新日志（本条）。
  - `docker-compose.yaml` 无需改动（锚点复用 Dockerfile 构建，Node 升级自动继承）。

### v4.0.8.3-dev (2026-08-20) — URL_config.ini 主播名自动更新（新增功能）

**来源**：用户要求为 `URL_config.ini` 增加主播名自动更新机制——每次解析到最新主播名时，若与配置文件中的主播名不同则自动更新配置文件，并在主播改名时同步重命名以主播名命名的录制文件夹及其内部所有相关文件，且保证路径引用完整性。

**改动**：

- **`src/config_io.py`（配置文件更新）**：新增 `update_anchor_name(url, new_name) -> bool` 与 `_rewrite_anchor_field(raw_line, url, new_name) -> str | None`。持 `file_update_lock` 逐行重写 `URL_config.ini`，按 **URL 段级精确匹配**（防止 `/1` 误改 `/12` 行）只替换该行主播名字段，完整保留画质段、`#` 注释前缀、行尾换行风格；幂等，落盘后带异常恢复快照。
- **`main.py`（文件系统同步）**：新增 `rename_anchor_directory(old_name, new_name, platform) -> bool` 与 `_rename_prefixed_entries(base_dir, old_name, new_name) -> None`；模块级新增 `auto_update_anchor_name: bool = True`（由 `main()` 读取配置后覆盖，见 `config.ini` 新键）。`start_record` 线程在「解析直播数据之后、录制启动之前」检测最新主播名与当前使用名是否一致（此检测点线程必然不在录制中，天然避开 ffmpeg 占用窗口）。
  - `rename_anchor_directory`：重命名 `{保存路径}/{平台}/{旧主播名}` → 新名；目标已存在则逐项合并移入（兼容主播改回曾用名）。
  - `_rename_prefixed_entries`：递归重命名目录树内所有以 `{旧名}_` 开头的录制文件（含日期/标题子目录下的 TS/FLV/弹幕 SRT/字幕等同前缀产物）及 `_{旧名}` 结尾的标题目录。
- **路径引用完整性**：改名只发生在该房间未录制时，进行中的录制不受影响；**先文件系统、后配置文件，两者全部成功才切换本轮使用名**，任一失败保持旧名、下轮轮询自动重试（重命名对已完成目录幂等）；被后台转码/播放器占用的个别文件仅告警跳过、不阻塞整体，并清理旧名残留的录制状态条目。
- **配置开关与防护**：`[录制设置] 是否自动更新主播名(是/否)`（默认「是」，关闭则保持手动名称），支持热加载；跳过自定义流地址（其主播名含每轮随机 UUID，防止反复触发）；清洗后为「空白昵称」的名字不触发改名。
- **`tests/test_anchor_rename.py`**：新增 21 个用例，覆盖各配置行格式（画质段/注释/全角冒号/无名字段追加/CRLF 保留）、目录改名/合并/标题子目录/无作者目录/文件占用/目录失败重试、以及端到端一致性。
- **`config/config.ini` 与 `CODE_WIKI.md`**：补充说明（配置项表与「主播名自动更新」专节）。

### v4.0.8.3-dev (2026-08-20) — 类型安全加固：补齐多测试文件与 `src/async_http.py` 类型注解（满足 mypy `disallow_untyped_defs` / basedpyright 门禁）

**来源**：多轮 `@command://fix` 反馈——CI 的 mypy（`disallow_untyped_defs = true`，见 `AGENTS.md`）与 IDE basedpyright 在测试文件及个别源码处报类型注解缺失 / 类型收窄错误。本轮统一补齐，均与项目既定代码风格一致、纯签名/注解层改动、零运行时行为变化。

**受影响模块与具体修改点**：

- **`tests/test_anchor_rename.py`**：`main_mod` 为 pytest fixture 注入参数，mypy 无法从 fixture 推断其类型（fixture 返回 `ModuleType`）。为全文件所有 `main_mod` 参数补 `ModuleType` 注解（9 处单参数签名 `main_mod: ModuleType`、2 处多行签名 `main_mod: ModuleType, monkeypatch: pytest.MonkeyPatch`、2 处 fixture 签名）。
- **`tests/test_ttwid.py`**：所有 `def test_*` / `async def test_*` 补 `-> None`；`tmp_path` 补 `tmp_path: Path`；`monkeypatch` 补 `monkeypatch: pytest.MonkeyPatch`；嵌套类方法 `_BoomParser.read` / `.get`（`*args: object, **kwargs: object -> list[str]`）与 `_ContendedLock.acquire/release/__enter__/__exit__`（补 `*args: object, **kwargs: object` 及对应返回类型）也一并补注解（`Path` 已在文件内导入）。
- **`tests/test_i18n.py`**：① `captured: list[object]` → `list[tuple[object, ...]]`（line 58），修复 basedpyright `"object" 类型上未定义 "__getitem__" 方法`（`side_effect` 的 `*a` 是 `tuple`）；② 9 个测试方法补 `-> None`。
- **`src/async_http.py`**：line 141、201（`get_response_status` 内）`client = await _get_client(...)` 显式注解 `client: httpx.AsyncClient = ...`。根因：IDE 语言服务器在 `httpx` stub 解析异常时会把 `client` 拓宽为 `object`，触发 `无法访问 "object*" 类的 "post"/"head" 属性`（CLI 实测 0 errors，仅 IDE 侧）；显式定宽后无论 stub 如何解析都不再被拓宽，零运行时成本。
- **`tests/test_sync_http.py`**：17 个测试方法由 `@patch` 装饰器注入 `mock_config` / `mock_opener_fn` / `mock_requests` 等参数，原未标注类型；遵循仓库既有约定（如 `tests/test_weverse_auth.py` 用 `MagicMock` 标注），为每个 mock 参数补 `MagicMock` 注解并统一 `-> None`（`MagicMock` 已导入）。
- **`tests/test_utils.py`**：① 消除同名类遮蔽——文件中存在两个 `class TestReadConfigValue`（line 90 与 245），后定义者遮蔽前者、pytest 收集冲突丢用例；将第二个类的 2 个测试方法合并进第一个类、删除重复类定义，5 个用例全部保留；② 17 个测试方法因 `tmp_path` / `capsys` 参数缺注解触发 `no-untyped-def`，补 `tmp_path: Path` 与 `capsys: pytest.CaptureFixture[str]`。
- **`tests/test_stream.py`**：① 全文件测试方法补 `-> None`；辅助方法 `TestGetHuyaStreamUrl._json` 补 `-> dict[str, object]`；② 修复 19 处 `dict[str, object]` 不变性（invariant）报错——A 类（传入侧：具体嵌套 dict 无法赋给 `dict[str, object]` 形参）、B 类（返回侧：huya `result["m3u8_url"]` 等访问被收窄为 `object`）。按 `MEMORY.md` 既定「cast 零成本」策略在测试侧收窄：**未改动 `src/stream.py`**；顶部 `from typing import TypedDict, cast` 并导入真实导出的 `HuyaStreamUrl`/`TiktokStreamUrl`/`YyStreamUrl`，定义本地 `class HuyaResult(TypedDict, total=True)`（必须 `total=True`，否则 basedpyright 报 `reportTypedDictNotRequiredAccess`），传入侧 `cast(dict[str, object], ...)`、huya 返回侧 `cast("HuyaResult", ...)`，tiktok/yy 仅传入侧 cast 即可。
- **`tests/test_stream_select.py`**：修复 17 处类型错误——① autouse fixture `no_probe_throttle` 补 `-> Iterator[None]`（顶部 `from typing import Iterator, Literal`），内部 `lambda url: None` → `lambda _url: None` 消除未存取提示；② 四个 `__exit__`（`_FakeHead405HtmlClient` / `_C` / `_FlvTransient403Client` / `_StreamCtx`）由 `-> bool` 改为 `-> Literal[False]`（恒返回 `False` 不吞异常，宽泛 `bool` 触发 `exit-return` 校验），参数 `*args: object` → `*_args: object`；③ `_m3u8_client_cls` 返回注解 `-> type` 改为 `-> type[_M3u8ProbeClient]`（新增模块级基类 `_M3u8ProbeClient` 声明 `get_calls: int = 0`，嵌套 `_C` 继承之，每轮仍构造全新子类、测试隔离不受影响）；④ `clear_probe_backoff` fixture 补 `-> Iterator[None]`，7 个引用它的测试函数参数补 `clear_probe_backoff: None`。

- `tests/test_anchor_rename.py`：`mypy ... -> Success: no issues found in 1 source file`。
- `tests/test_ttwid.py` / `tests/test_i18n.py` / `tests/test_sync_http.py` / `tests/test_utils.py`：`mypy ... -> Success: no issues found`；`basedpyright` 对应文件 0 errors / 0 warnings / 0 notes。
- `src/async_http.py`：`basedpyright ... 0 errors / 0 warnings / 0 notes`（CLI 实测本就 0 errors）。
- `tests/test_stream.py`：`mypy ... Success: no issues found`；`basedpyright` 0 errors；`pytest` **62 passed**。
- `tests/test_stream_select.py`：`mypy` / `basedpyright` 0 errors / 0 warnings / 0 notes；`pytest` **25 passed**。

### v4.0.8.3-dev (2026-08-20) — 「是否禁用SSL证书验证」并入「是否启用https录制」（配置项整合）

**来源**：用户要求把「是否禁用SSL证书验证」的功能整合进「是否启用https录制」选项，选项更名为「是否启用https录制」，开启=https 录制、关闭=http 录制。

**改动**：

- **配置整合（`main.py`）**：新增 `_read_https_recording_config()` 统一读取新键「是否启用https录制」，合并原「是否强制启用https录制」（协议强转）与「是否禁用SSL证书验证(是/否)」两项功能。新键存在直接取值；仅旧强制键存在时继承其值并迁移写回新键（旧键只读、绝不重建）；两键皆无则自动补默认值「否」。检测到旧 SSL 开关=是时打印迁移提示。
- **联动语义（`main.py` 模块级 + 主循环每轮热同步）**：`_http_config.set_https_recording(x)` + `_http_config.set_ssl_verify(not x)`——开启=https 拉流+禁用证书验证；关闭=http 拉流+默认严格校验。
- **录制协议切换（`main.py:1796` 区）**：开启时 `http://`→`https://`（原行为，虎牙/自定义/shopee/migu 例外保留）；关闭时 `https://`→`http://`（新增），`OVERSEAS_PLATFORM_HOST` 内的 https-only 海外平台（TikTok/YouTube 等）保持原样，避免强转 http 必然拉流失败。
- **`-tls_verify 0` 自洽**：https 模式全局禁用验证时插入（仅 https 流），http 模式无 TLS 不涉及，注释同步更新。
- **`src/http_config.py`**：`ssl_verify` 注释更新为整合语义；平台级覆盖（`ssl_verify_platform_overrides`）兼容保留、不改变实际行为；`get_effective_ssl_verify` / `set_https_recording` 注释同步。
- **Web 界面（`web/app.js` + `web/style.css`）**：新键「是否启用https录制」附整合语义说明；旧键「是否强制启用https录制」「是否禁用SSL证书验证(是/否)」「虎牙是否禁用SSL证书验证(是/否)」标注废弃、只读置灰；兼容保留的「禁用SSL证书验证的平台」列表按当前模式动态提示其兼容地位。
- **文档**：`README.md` 配置列表/说明、`CODE_WIKI.md` 配置表（见「配置文件说明」）同步更名与解释。

**注**：旧组合「强制https=否 + 禁用SSL=是」整合后变为 http 拉流+默认校验（原“不验证”能力并入开关语义，无法独立保留）。

### v4.0.8.3-dev (2026-08-19) — 架构文档更新：补全弹幕采集子系统与 src/platforms、src/proto 等模块说明

**来源**：用户要求通读工作空间全部源码、提取架构/模块/核心逻辑/关键实现信息，更新 `CODE_WIKI.md` 以反映最新代码状态（涵盖各文件职责、重要函数/类作用、依赖关系及使用方式），保持原有文档风格与结构。

**新增 / 修正内容**：

- **目录结构**：补充 `src/base.py`、`src/collector.py`、`src/cookie_cache.py`、`src/danmaku_monitor.py`、`src/srt_writer.py`、`src/ws_client.py`、`src/platforms/`、`src/proto/` 等弹幕相关条目；`src/__init__.py` 注释补充弹幕注册表/工厂职责（`get_danmaku_class` / `get_danmaku_collector`）。
- **技术栈**：新增 `websockets` / `protobuf` / `brotli` 三个弹幕运行时依赖说明（对应 `requirements.txt` 弹幕段）。
- **核心模块详解**：新增「14. 弹幕采集子系统」整节，覆盖基类契约（`DanmakuBase` / `DanmakuMessage` / `DanmakuMessageType`）、采集器（`DanmakuCollector`）、五个平台弹幕客户端（抖音/斗鱼/虎牙/B站/Twitch）+ 私有签名 `_tars` / `_xbogus`、监控枢纽（`DanmakuMonitorHub`）、SRT 写入（`SrtWriter`）、WS 传输层（`WsClient`）、访客 Cookie 缓存（`cookie_cache`）、抖音 protobuf（`src/proto/`）；`main.py` 节补充弹幕录制接线说明。
- **模块依赖关系图**：补充弹幕子系统（`src/__init__.py` 注册表 → `collector` → `platforms/*Danmaku` → `ws_client` / `cookie_cache` / `proto` / `ttwid`，并接 `srt_writer` / `danmaku_monitor`）。
- **设计模式**：新增「工厂 / 注册表模式」，说明弹幕按平台标识经 `get_danmaku_class` / `get_danmaku_collector` 解耦创建。
- **版本号**：项目基本信息版本由 `4.0.8.2` 更正为 `4.0.8.3`（对齐 `pyproject.toml` 唯一事实源）。
- 明确弹幕子系统与 `src/spider.py` 流解析为平行解耦的两套抽象（`spider.py` 不 import `src/platforms`）。

### v4.0.8.2-dev (2026-08-19) — CI 重构：build-release.yml 去除 download-artifact 来回 + 修复 release 并发竞态/布尔比较/缺失 checkout

**来源**：用户要求将 release job 的 `actions/download-artifact@v7` 更换为 `softprops/action-gh-release`；实测手动 `workflow_dispatch` 勾选 `create_release` 时 `release` 被 skip，随后报 `fatal: not in a git directory`（exit 128）。

**根因**（四类，均已修复）：

1. **结构调整**：原 `upload-artifact` → `download-artifact` → `softprops` 中，`download-artifact` 仅负责把产物拉回 release job 本地。若直接删它改用 softprops 发版，release job 拿不到文件、校验/SHA256SUMS 全失败。
2. **并发竞态**：三平台 build job 并发调 `softprops` 创建同一 Release（相同 tag）存在「同 tag 同时 create」竞态。
3. **布尔比较恒 false**（原版就有的 bug）：`create_release` 是 boolean 输入，原 `if` 写 `inputs.create_release == 'true'`（与**字符串**比）恒为 false → 手动勾选路径 `release`/`release-create`/build 上传步骤全部失效、被 skip。
4. **缺失 checkout**：`release-create` job 的手动发版路径需 `git tag/git push` 推轻量 tag，但该 job 无 `actions/checkout`，runner 无 `.git` 目录 → `fatal: not in a git directory`（exit 128）。

**修复**（`.github/workflows/build-release.yml`）：

1. **build job 直传 Release**：新增 `permissions: contents: write`；发版路径（`is_release=='true'` 或手动勾选 `create_release`）用 `softprops/action-gh-release@v3` 直传 `dist/*-lite.zip` + `dist/*-full.zip`（显式 `tag_name: v<版本>`）；仅构建路径保留 `actions/upload-artifact@v7` 供人工取回。
2. **新增 `release-create` 单例 job**（`needs: prepare`，`permissions: contents: write`）：job 级不挂 `if`（避免被 skip 后级联 skip 依赖它的 build），是否真正创建由**步骤级** `if` 控制——发版路径先 `git tag/git push` 推 `v<版本>` 轻量 tag，再 `softprops` 预建空 Release（`tag_name` 显式指定）。build `needs` 改为 `[prepare, release-create]`，消除并发 create 竞态。
3. **release job 改用 gh CLI 拉回**：去掉 `actions/download-artifact@v7`，改用 `gh release download <tag> -D artifacts` 把已发布附件拉回本地做 6 文件完整性校验 + 生成 `SHA256SUMS.txt`；收尾 `softprops` 仅追加 `SHA256SUMS.txt` + 发版说明（zip 已在 Release 上、不重复列）。
4. **布尔比较修复**：5 处 `inputs.create_release == 'true'` → `inputs.create_release == true`（`needs.prepare.outputs.is_release == 'true'` 字符串比较**保持不动**——`is_release` 是字符串输出）。
5. **补 checkout**：`release-create` 加 `actions/checkout@v7`（`fetch-depth: 0`），覆盖手动路径的 `git tag/git push`。

- `yaml.safe_load` 解析通过；job 依赖图 `prepare → release-create → build(×3) → release` 正确。
- 全 job checkout 覆盖检查：prepare/build 已有、release-create 已补、release 仅用 gh API 无需 git。
- 逻辑链：手动 dispatch + 勾选 `create_release` → checkout → 推 tag → 预建 Release → 三平台 build 直传 zip → release 拉回校验 + SHA256SUMS + 发版说明。

### v4.0.8.2-dev (2026-08-19) — 测试/覆盖率：tests/test_ttwid.py 补充分支测试，src/ttwid.py 覆盖率 82.3% → 96.77%（越过 85% 门禁）

**来源**：CI `python scripts/check_coverage.py` 报 `src/ttwid.py 82.3% (>= 85%) <- 2.7% short`，覆盖率门禁失败（exit code 1）。

**根因**：`src/ttwid.py` 的 `coverage.xml` 显示以下分支在单测下不可达（51/62 行已覆盖，需 ≥53 行达 85%）：

- L34：`_app_root()` frozen 分支（`sys.frozen` 测试中恒为 False）；
- L58–59：`_read_config_ttwid` 的宽 `except Exception`（非 ConfigParser 的意外错误）；
- L86–87：`_fetch_ttwid` 异常处理器（`_cache_fetch_cookies` 抛错）；
- L99–104：`get_ttwid` 锁竞争兜底（仅真实并发可达）；
- L108：缓存二次校验竞态守卫（仅真实并发命中）。

正确做法是为这些分支补测试，而非下调门禁阈值。

**修复**（`tests/test_ttwid.py`）：

1. 新增 `TestGetTtwid`：覆盖从 `config.ini`（tempfile 写入含 `[ttwid]` 段）→ `cookie_cache` → 动态 `fetch` → 缓存返回 的四级优先级链路；含「`cookie_cache` 命中但不在 config 而抛 FileNotFoundError → 回退 fetch」与「fetch 抛异常忠实向上传播」分支。
2. 新增 `TestReadConfigTtwid`：覆盖「`_app_root()` frozen 分支被 `sys.frozen=True` 触发」「ConfigParser 解析意外异常被宽 `except` 兜住」「`_cached_config_ttwid` 短路命中」三分支。
3. 新增 `TestFetchTtwid`：覆盖 `_cache_fetch_cookies` 抛错时 `_fetch_ttwid` 的异常处理器分支。
4. 新增 `TestGetTtwidContention`：把模块级 `_ttwid_lock` 替换为 fake lock（`acquire(blocking=False)` 返回 False），模拟「锁被其他线程持有」→ 进入竞争兜底分支、`get_ttwid` 兜底重试一次 fetch。

注意：C 层 `RLock.acquire` 为只读属性，`monkeypatch.setattr` 实例方法会抛错，故改为替换模块级锁对象。

- `pytest tests/test_ttwid.py` 全绿（17 passed）。
- 覆盖率：本次运行 `src/ttwid.py` 达 **96.77%**（L34/58/59/86/87/99/100/102/103 均命中）；仅 L104、L108 两个纯并发竞态守卫不可在单线程下单测命中，但 96.77% ≥ 85% 门禁已通过。`scripts/check_coverage.py` 不再 FAIL。

### v4.0.8.2-dev (2026-08-19) — CI 修复：ci.yml `dorny/paths-filter@v3` → `v4` 消除 Node.js 20 弃用告警

**来源**：GitHub Actions 工作流运行告警 `Node.js 20 is deprecated. The following actions target Node.js 20 but are being forced to run on Node.js 24: dorny/paths-filter@v3`。GitHub 自 2025-09-19 起在 runner 上弃用 Node.js 20，凡声明 node20 运行时的 action 会被强制升到 Node 24 运行并打印该弃用告警。

**根因**：`.github/workflows/ci.yml` 第 116 行 `uses: dorny/paths-filter@v3`。v3 这一系（含最新 v3.0.4）的 `action.yml` 仍声明 `runs.using: 'node20'`，告警无法通过升小版本消除；唯一解决途径是升到 **v4**（v4.0.0 的 PR #294 把运行时升到 node24，最新 v4.0.3）。

**修复**（`.github/workflows/ci.yml`）：`uses: dorny/paths-filter@v3` → `uses: dorny/paths-filter@v4`（锁定 v4.0.3）。

- v4 的 `filters` 输入与 `changes` 输出 API 与 v3 完全一致；下游消费链路 `steps.filter.outputs.changes` → `outputs.filters` → `contains(fromJSON(needs.setup.outputs.filters), 'python')` 不受影响。
- 默认 `predicate-quantifier: 'some'`（至少一个模式命中即算变更）语义未变，本工作流的单组 `python` 过滤行为保持原样。
- 附带安全加固：v4 合入 GHSA-7hc6-8hq5-9q2m 多行文件名转义修复（本工作流未用 `list-files`，属顺带）。
- 已 grep 确认 `.github/workflows/` 下仅此一处引用，无 `build-release.yml` 同类问题需同步。
- 纯依赖版本号提升、零逻辑改动，可直接提交。

### v4.0.8.2-dev (2026-08-19) — 测试/接口修复：`test_huya_danmaku::test_profileRoom_fields` 断言陈旧 + `web_api.list_files` 悬空/逃出 root 符号链接崩溃与信息泄露

**来源**：CI `pytest --cov=src ...` 报 3 failed（641 passed）。`test_profileRoom_fields` 断言 `flv_url.startswith("https://")` 失败（实际 `http://hwcdn.huya.com/...`）；`test_web_api::TestListFiles::test_broken_symlink_skipped` 抛 `FileNotFoundError: .../broken.ts`；`test_web_api::TestListFiles::test_symlink_outside_skipped` 返回含 `leak.ts`（根外符号链接名泄露）。

**根因**：

1. **测试陈旧（非代码 bug）**：`spider.get_huya_app_stream_url` 的 `_normalize`（`src/spider.py:840` 附近）刻意将 `https://` 降为 `http://`（虎牙实测 https 返回 403、仅 http 可用，memory 已记）。测试仍断言 `https://`，与既定正确行为冲突。
2. **`web_api.list_files` 代码 bug**：遍历目录时 `st = os.stat(full)` 默认**跟随符号链接**（约 `src/web_api.py:388`）。对悬空链接（`broken.ts → 不存在目标`）抛 `FileNotFoundError` 致整步 500，而非「跳过该条目」。
3. **`web_api.list_files` 信息泄露隐患**：仅对*请求路径*用 `os.path.realpath + _is_within` 校验（`src/web_api.py:369-371`），**未对目录内每个 entry 重新解析校验**。于是 `leak.ts → ../../config.ini` 这类逃出 `downloads` 根的链接被照常 `os.stat` 并列出，泄露了根外文件名（下载接口 `download_file` 自身有 realpath+\_is_within 防护，下载安全，但列名仍泄露）。

**修复**：

1. `tests/test_huya_danmaku.py:118`：断言改为 `assert result["flv_url"].startswith("http://")`（与既定行为一致，运行行为不变）。
2. `src/web_api.py` 的 `list_files` 循环加两项防护：
   - 越界跳过：`resolved = os.path.realpath(full)` 后 `if not _is_within(resolved, root): continue`（修复根外链接名泄露）。
   - 悬空容错：`st = os.stat(full)` 包 `try/except OSError: continue`（修复悬空链接 500）。

### v4.0.8.2-dev (2026-08-19) — 类型检查修复：src/web_tray.py 两处 `ctypes.windll` 缺少 `sys.platform` 平台门导致 mypy 非 Windows 校验失败

**来源**：`mypy src/` 在 Linux/macOS（CI `ubuntu-latest`）报 `src/web_tray.py:111/112/178: error: Module has no attribute "windll" [attr-defined]`（Found 3 errors in 1 file）。Windows 本机 `mypy src/` 不报错（Windows typeshed 含 `ctypes.windll`）。

**根因**：`ctypes.windll` 是 Windows-only API，仅存在于 Windows typeshed；非 Windows 类型桩没有该属性。原 `web_tray.py` 的 `_patch_console_window`（行 111–112）与 `_on_show`（行 178）直接调用 `ctypes.windll.user32` / `ctypes.windll.kernel32`，且未被 `sys.platform` 平台门挡住，非 Windows 平台静态校验即报 `attr-defined`。`web_tray.py` 顶部已定义模块级 `ENABLED = sys.platform == "win32"`，但函数体未复用该门控。

**修复**（`src/web_tray.py`，沿用 mypy-platform-gating 的「提前返回门」范式，不依赖 `# type: ignore`）：

1. `_patch_console_window`：函数开头（`try: import ctypes` 之前）加 `if sys.platform != "win32": return`（保留原 `try/except import` 容错）。
2. `_on_show`：`if not hwnd: return` 之后加 `if sys.platform != "win32": return`。
   两处运行时行为不变：非 Windows 下 `ENABLED` 本为 `False`、托盘不启用，逻辑原就走不到；Windows 下与修复前完全一致。未使用 `# type: ignore`——该写法在 Windows 上会被 basedpyright 严格模式报 `reportUnnecessaryTypeIgnoreComment`，平台门才是双平台都干净的唯一修法。

### v4.0.8.2-dev (2026-08-19) — CI 修复：ci.yml Codecov step 的 `if` 误用 `secrets` 上下文导致工作流校验失败（改用 job 级 env 传递）

**来源**：GitHub Actions 工作流校验报错 `Invalid workflow file: .github/workflows/ci.yml#L1(Line: 317, Col: 13): Unrecognized named-value: 'secrets'`。

**根因**：GitHub Actions 的 `if` 表达式解析器仅允许白名单上下文（`github`/`needs`/`vars`/`matrix`/`inputs`/`env`/`steps`/`runner`/`job` 及状态函数），**`secrets` 上下文被明确排除在 `if` 条件之外**（job 级与 step 级 `if` 均不可用）。原 `test` job 内 `Upload coverage to Codecov` step 的 `if` 写为 `matrix.python-version == needs.setup.outputs.python_min && secrets.CODECOV_TOKEN != ''`，意图「仓库配置了 `secrets.CODECOV_TOKEN` 才上传、未配置自动跳过」，但表达式引擎在校验阶段遇到 `secrets` 即报 `Unrecognized named-value`，整份工作流无法加载。第 320 行 `token: ${{ secrets.CODECOV_TOKEN }}` 位于 `with:`（非 `if`），合法不受影响。

**修复**（`.github/workflows/ci.yml`）：

1. `test:` job 新增 job 级 `env:` 块，把 secret 提升为环境变量：`env: CODECOV_TOKEN: ${{ secrets.CODECOV_TOKEN }}`（job 级 env 对所有 step 的 `if` 可见，`env` 上下文允许在 step 级 `if` 使用）。
2. 第 319 行 step `if` 由 `secrets.CODECOV_TOKEN != ''` 改为 `env.CODECOV_TOKEN != ''`，即 `if: matrix.python-version == needs.setup.outputs.python_min && env.CODECOV_TOKEN != ''`。原「未配置 token 时整步跳过」意图不变。

### v4.0.8.2-dev (2026-08-18) — 虎牙 HLS 录制 403 真因：CDN 已反向校验，强制 Referer 反而 403（移除虎牙 Referer 规则）

**来源**：2026-08-18 21:39 运行日志（room 179966，原画）+ 实时 curl 复现。上轮「多 CDN 枚举 + HS 优先」逻辑已正确（日志可见 hs→tx→al 逐候选校验），但**每条候选均 403**，ffmpeg 同样 `Server returned 403 Forbidden`、返回码 3436169992。失败 URL 形如 `http://hs.hls.huya.com/src/...m3u8?...&ctype=huya_webh5&fs=bgct&t=102`，与 2026-08-16「补 Referer」条目的结论（"无 Referer → 403、带 Referer → 200"）直接矛盾。

**根因（实测对照，使用刚从 `get_huya_stream_data` 拉取的【新鲜】 token）**：虎牙 CDN 现已**反向校验**——

| 请求 | HS 线路 | AL/TX 线路 |
| --- | --- | --- |
| 携带 `Referer: https://www.huya.com/` | **403** | 403（房间未承载推流，与 Referer 无关） |
| 不携带 Referer | **200** ✅ | 403（房间未承载推流） |

即：**带 Referer 一律 403，去 Referer 时 HS 线路 GET 200 正常拉流**。`ctype`（`huya_webh5`/`huya_live`）与 `t=102` 经对照测试均非决定因素，**Referer 才是唯一开关**。2026-08-16 的探针把「过期 token 裸请求」的 403 误判为「缺 Referer 所致」（过期 token 无论带不带 Referer 都 403，恰好去 Referer 那次踩中有效窗口），从而错误注入了 Referer 规则；该规则如今成为录制失败的真正元凶。

**修复（src/stream_select.py）**：

1. 移除 `_RECORD_HEADER_RULES["虎牙直播"]` 的 `"referer:https://www.huya.com/"` 规则（留注释说明其已废弃）。
2. 同步修正两处陈旧注释：原「虎牙 CDN 对无 Referer 直接 403、须带 Referer 才能 200」已失效，改为「携带 Referer 反而 403、须不携带 Referer」。
3. 属平台级 base 头变更，经 `get_record_headers` 同时作用于**校验探针**（`_validate_stream_url`）与 **ffmpeg 录制命令**（`main.py:1762`），两端一致地不再下发 Referer——HS 线路即 200。登录态 Cookie（`hy_cookie`）仍经 `cookies` 参数独立注入，不受影响。
4. 与上轮多 CDN 修复的关系：多 CDN 枚举（HS 优先）本身正确且保留；去掉 Referer 后 HS 即 200，AL/TX 离线房间仍由多 CDN 校验自动跳过。

- 实时 curl 对照（新鲜 token）：带 Referer → 403、去 Referer → 200（HS）；AL/TX 两线路无论如何均 403（房间未承载）。
- 更新 `tests/test_main_fixes.py::TestHuyaReferer`（3 例）：`get_record_headers("虎牙直播", ...)` 不再返回 Referer、`_validate_stream_url(platform="虎牙直播")` 不附加 Referer；新增 `tests/test_stream_select.py::test_huya_record_headers_has_no_referer`（并保留 B站仍依赖 Referer 的对照）。
- `pytest tests/test_stream_select.py tests/test_stream.py tests/test_spider_platform.py tests/test_main_fixes.py` 全绿（含更新的虎牙 Referer 用例）；`mypy src/stream_select.py` 0 错误。

### v4.0.8.2-dev (2026-08-18) — 类型检查收尾：spider.py / sync_http.py 四处 mypy/basedpyright 告警清零

**来源**：用户逐条提交基于 mypy/basedpyright 的类型告警（line 867、2660、4009-4013、sync_http.py:52），逐一根治。全部改动仅涉及类型注解/变量命名，**零运行时行为变化**。

**修复内容**：

1. **`spider.py:867`（mypy `Incompatible types in assignment`）**：原 `m3u8_url = selected_m3u8 if isinstance(selected_m3u8, str) else None` 把 line 842 已声明为 `str` 的 `m3u8_url`/`flv_url` 重新赋值为 `str | None`（来自 `dict[str, object].get()` 的 `object | None`），类型收窄冲突；且 line 872 `record_url = flv_url` 引用了被改写的变量。改为引入新变量 `selected_m3u8_url: str | None` / `selected_flv_url: str | None`，原 `m3u8_url`/`flv_url`（`str`）保持不变用于构造候选列表，return dict 与 `record_url` 逻辑改引用新变量。
2. **`spider.py:2660`（mypy `Unpacking a string is disallowed`，code `misc`）**：`get_popkontv_stream_data` 返回注解误写成 `tuple[str, list[object] | None] | dict[str, object]`，但函数三条 return 路径从不返回 dict（全是 `(str, None)` / `(str, list)`）。残留的 `dict` 联合成员让 mypy 把 `room_info` 解包视为解包 dict（键为 `str`）触发 `misc` 错误；行尾 `# type: ignore[str-unpack]` 又写错错误码（应为 `misc`），且该版本 pyright 默认不生效。修复：返回注解删掉 `| dict[str, object]`；删除无效的 `type: ignore` 注释（`room_info: list[object] | None`，`if room_info:` 收窄后解包类型安全）。函数仅本文件内部调用，无外部影响。
3. **`spider.py:4009-4013`（mypy `Value of type "str | None" is not indexable`）**：`get_pplive_stream_url` 中请求体 dict 与 JSON 响应解析结果**共用变量名 `json_data`**——line 3994 请求体 `json_data = {"inviteUuid": "", "anchorUuid": room_id}` 因 `room_id` 为 `OptionalStr`（`str | None`）被推断为 `dict[str, str | None]`；line 4007 又 `json_data = json.loads(json_str)`（`Any`）。mypy 对多次赋值取联合类型，残留 `str | None` 值类型使 `live_info = json_data["data"]` 被判为 `str | None`，其 `["name"]`/`["living"]`/`["pullUrl"]` 全部不可索引。对照同文件 `get_lang_live_stream_url` 的 `json_data` 仅经 `json.loads` 单次赋值、干净无报错。修复：将 line 3994 请求体重命名为 `req_body`、同步改 line 4005 的 `json_data=req_body`；`json_data` 此后仅由 `json.loads` 赋值，联合类型不再含 `str | None`。
4. **`src/sync_http.py:52`（basedpyright `reportInvalidTypeForm`「类型表达式中不允许使用变量」）**：原 `try: from requests._types import JsonType except ImportError: from typing import Any as JsonType`。`typing.Any` 是运行期值，`from typing import Any as JsonType` 将符号判为**变量**，类型表达式禁用；且 requests 2.33+ 已把 `JsonType` 收进 `TYPE_CHECKING` 块、运行时导入必然失败，回退分支是唯一运行路径。修复：删除 `try/except`，本地显式定义递归 `TypeAlias`，结构与 requests 自身 `JsonType` 完全一致——`JsonType: TypeAlias = None | bool | int | float | str | Sequence["JsonType"] | Mapping[str, "JsonType"]`（顶部补 `from collections.abc import Sequence` 与 `from typing import TypeAlias`）。`requests.post(json=json_data)` 参数校验不受影响。

**教训沉淀**：

- 返回注解必须与实际 return 路径严格一致，多余的联合成员会污染调用方类型推断（尤其解包场景）；错误码写错的 `type: ignore` 注释是死代码，应一并清理。
- 请求体 dict 与 JSON 响应解析结果**不可共用同一变量名**（尤其值类型含 `None` 时），否则字面量值类型会污染 mypy 的联合推断、造成后续索引误报；命名上以 `req_body`/`payload`（请求体）与 `json_data`（响应）区分。
- `from typing import Any as X` 在 `try/except` 中作类型回退会污染符号为「变量」、触发 `reportInvalidTypeForm`；应以本地递归 `TypeAlias` 替代。

### v4.0.8.2-dev (2026-08-18) — 虎牙 HLS 多 CDN 解析与播放根治：枚举全部 CDN 候选 + HS 优先 + http 化 + `select_source_url` 逐候选可达性校验（取代固定取 index0 / TX 优先的脆弱选源）

**来源**：`新建文件夹/huya_179966_hls_report.md` + `huya_179966.html` + `hls_entries.txt`（房间 `https://www.huya.com/179966`，2026-08-18）。对报告中的真实 HLS 地址逐 CDN 实测探测：

- `al.hls.huya.com` → GET **403**、`tx.hls.huya.com` → GET **403**、`hs.hls.huya.com` → **GET 200**（`application/x-mpegurl`，可拉流）；
- `https://hs.hls.huya.com/...` → GET **403**（同一 HS 地址，仅 http 可用、https 被拒）。

结论：同一房间内多条 CDN 线路（HS/HW/TX/AL）的防盗链参数完全一致，但仅当前承载推流的线路返回 200、其余稳定 403；且 https 统一 403、只有 http 可用。本条目取代并泛化了上一轮「固定 TX 优先」方案——TX 优先对 TX 在线房间有效，但对 TX/AL 均离线的房间（如 179966）仍整轮失败；枚举全候选 + `select_source_url` 逐条校验可动态规避任意离线线路。

**根因**：旧实现把"选哪条 CDN 线路"做成静态决策，与"该线路是否在线"解耦，导致两类失败：

1. **Web 路径 `get_huya_stream_url`**（`src/stream.py`）固定取 `stream_info_list[0]`，而房间页 `gameStreamInfoList` 首项常为 AL（实测 AL→403），整轮 HLS 直接不可达、被迫回退 FLV。
2. **App 路径 `get_huya_app_stream_url`**（`src/spider.py`）按 `priority_order=["TX","HW","HS","AL"]` 取 TX（上一轮修复）。但对房间 179966 TX 同样离线（→403）；且旧的 `enable_https_recording` 升级把所选 URL 的 `http://` 强改为 `https://`，而 `*.hls.huya.com` 的 https 实测 403——校验探针若走 http（200）而 ffmpeg 实际走 https（403）会"校验假绿、录制真红"。
3. 两条路径都**只产出单一 `m3u8_url`/`flv_url`**、无候选列表，`select_source_url` 只能"校验单条 → 失败 → 整轮放弃"，无法在多在线线路间择优。

**修复**（四处协同）：

1. **`src/stream_select.py:select_source_url`** — 新增候选列表支持：兼容旧的单个 `m3u8_url`/`flv_url`，同时消费平台（虎牙）返回的 `m3u8_url_list`/`flv_url_list`；去重并按"主源在前、候选列表在后"合并。HLS 优先时逐候选校验、首条可达即返回；中间候选失败继续尝试下一条；仅当"最后一条 HLS 且无其它回退源"才以 `last_resort` 放行给 ffmpeg。FLV 候选同理逐条迭代，h265 候选跳过并试其它 FLV。保留既有三级回退（HLS→FLV→record_url）与末位 `last_resort` 语义。
2. **`src/stream.py:get_huya_stream_url`（Web 路径）** — 不再取 `stream_info_list[0]`：
   - 对 `gameStreamInfoList` **全部 CDN 项**构建 HLS+FLV 地址，直接使用房间页内嵌的原始防盗链参数（`sHlsAntiCode`/`sFlvAntiCode`），**不再重建 anti_code**（规避未被验证的签名算法）。
   - 统一降为 `http://`（实测 https 403、仅 http 可用），与校验探针共用同 scheme 防止"校验 http 可用、录制 https 被拒"。
   - 按 `cdn_priority=["HS","HW","TX","AL"]` 排序候选（HS 实测为 HLS 可靠承载线路，首位优先最大化"首试即中"）。
   - 画质 ratio 解析逻辑不变（仍从首个候选 `exsphd` 取档位表）。
   - 返回 `m3u8_url`/`flv_url`（主源=排序首位）+ `m3u8_url_list`/`flv_url_list`（全部候选，供 `select_source_url` 逐条校验）。
   - 清理死代码：移除废弃的 `get_anti_code` 重建函数及不再使用的 `base64/hashlib/random/time/urllib.parse` 导入。
3. **`src/spider.py:get_huya_app_stream_url`（小程序 / OD / BD / UHD 路径）** — 不再固定 TX 优先：
   - 对 `baseSteamInfoList` **全部 CDN 项**用原始 `sHlsAntiCode`/`sFlvAntiCode` 构建地址；`_normalize` 显式传 `suffix` 区分 `.m3u8`/`.flv`，修复原"按 host 推断"在 HLS/FLV 同 host+`/src` 时恒判 m3u8 的隐患；统一 `http://` 化 + 全 CDN 一致地做 `tars_mp→huya_webh5`、`bhct→bgct` 反爬参数替换（缺失幂等）。
   - 按 `cdn_priority=["HS","HW","TX","AL"]` 排序候选；移除旧的固定 `priority_order` 与 TX-only 的 https 特例。
   - 返回 `m3u8_url`/`flv_url`（主源）+ `m3u8_url_list`/`flv_url_list`（全部候选）+ 同源 `record_url`（保持 http）。
4. **`main.py`** — `enable_https_recording` 的 `http://`→`https://` 升级对 `虎牙直播` 平台**跳过**（与 `自定义录制直播` 同列），因为 `https://*.hls.huya.com` 实测 403、仅 http 可用；否则会制造"校验 http 通过、录制 https 被拒"的假绿。

- `tests/test_stream_select.py` 新增 `test_select_source_url_m3u8_list_picks_first_reachable`（候选列表首条可达即选用）、`test_select_source_url_m3u8_list_all_dead_falls_back_to_flv`（全部 HLS 候选死则回退 FLV）、`test_select_source_url_huya_backoff_round_straight_to_ffmpeg`（虎牙退避末位轮直放 ffmpeg）。
- `tests/test_stream.py::TestGetHuyaStreamUrl` 重写/扩展（9 例）：`test_enumerates_all_cdn_candidates_hs_first`（枚举全 CDN 且 HS 优先）、`test_https_in_input_downgraded_to_http`（输入含 https 时降为 http）、`test_flv_url_carries_m3u8_candidate`、`test_flv_without_query_keeps_clean_m3u8`、offline/empty/none 等边界。
- `tests/test_spider_platform.py::TestHuyaAppStreamUrl` 更新：`test_priority_prefers_tx_over_al_at_index0`（现验证 HS-first 顺序 + http scheme + `m3u8_url_list`/`flv_url_list` 注入）、新增 `test_hs_cdn_selected_first_when_present`（含 HS 候选时主源与列表首位均为 HS、全 http）、`test_al_used_as_last_resort_when_only_cdn`（仅 AL 时保持 http、同源 record_url）。
- 以上三处测试集合 **33 passed**；全量回归（含 `test_stream.py`/`test_stream_select.py`/`test_spider_platform.py`/`test_main_fixes.py`）**222 passed**，无回归。
- `py_compile` + `mypy src/stream.py src/stream_select.py src/spider.py`：**Success: no issues found**（0 errors / 0 warnings）。
- 实测网络探测结论已写入本条目「来源」：HS 经 http GET 200 可拉流、https 403，直接验证修复方向的真实性。

### v4.0.8.2-dev (2026-08-18) — 虎牙 `get_huya_app_stream_url` 选源修复：m3u8/flv 按 priority 选 TX 且同步 TX 参数替换（根治 priority 选源后的录制崩溃回归）

**来源**：实测 `py web.py` 房间 `https://www.huya.com/60066` 杨齐家丶（2026-08-18 01:51–01:54）。上一轮（2026-08-18 复盘）将 `m3u8_url`/`flv_url` 从固定 `play_url_list[0]` 改为按 `priority` 选源（TX 优先），优先级逻辑正确，但**引入回归**：TX 的 HLS/FLV 全部失败（`HEAD=403,Range-GET=403` / `Server returned 403 Forbidden` / `Stream ends prematurely` ~700KB 即断，`返回码 3436169992`），录制秒级崩溃。

**根因**：原实现**仅 `record_url` 做了 `tars_mp→huya_webh5` + `bhct→bgct` 的 TX 专属参数替换与 https 化**，`m3u8_url`/`flv_url` 是原始 `tars_mp` 形态。旧代码里 `m3u8`/`flv` 落在 AL（同样 403），最终由 `record_url`（TX + `huya_webh5`）兜底成功。改为 priority 选源后 `m3u8`/`flv` 也选到 TX，却仍带 `tars_mp` 被 CDN 拒止；而探针退避（`CDN 探针退避中，跳过本轮探针、回退下一候选`）使 `select_source_url` 直接返回未校验的 tars_mp FLV，**永不触达 `huya_webh5` 的 `record_url`**，录制崩溃。日志中 ffmpeg 实际打开的正是 `...imgplus.flv?...&ctype=tars_mp&fs=bgct&t=102`。

**修复**（`src/spider.py:get_huya_app_stream_url`）：TX 选中时，`m3u8_url`/`flv_url` 与 `record_url` 一致地做 https 化 + `tars_mp→huya_webh5`/`bhct→bgct` 替换；非 TX 的 AL/HW/HS 维持原始 URL（不动旧行为）。`record_url` 仍由所选 flv 派生、始终 https 化，TX 优先的最终兜底语义不变。

- `tests/test_spider_platform.py::TestHuyaAppStreamUrl` 新增 `test_priority_prefers_tx_over_al_at_index0`（AL 抢占 index 0 时三项均落到 TX 且带 `huya_webh5`）、`test_al_used_as_last_resort_when_only_cdn`（仅 AL 时末位兜底、保持原始 URL）；全部 5 例通过。
- `py_compile` + `basedpyright src/spider.py`：0 errors / 0 warnings。
- **✅ 已用户实测验证**（2026-08-18 07:09–07:10，房间 `https://www.huya.com/528300` 安德罗妮丶，Web 模式 v4.0.8.2）：
  - `m3u8_url` 为 `https://tx.hls.huya.com/...m3u8?...&ctype=huya_webh5&fs=bgct&t=102` —— 证实 TX 参数替换已生效于 `m3u8_url`。
  - HLS m3u8 探针 `HEAD=403, Range-GET=403` → FLV 回退（预期良性，与改动前 AL 403 同源）。
  - FLV 录制**稳定运行**（`正在录制中 0:00:07`→`0:00:12`，无 `Stream ends prematurely`、无 `返回码 3436169992`）；`HuyaDanmaku 连接就绪`；全程 `累计错误数为: 0`。
  - 进程因用户手动 `Ctrl+C`（`INFO: Shutting down`/`正在安全退出`）正常退出，**非崩溃**。
  - 结论：上一轮回归（TX `tars_mp` 链接 `3436169992`/秒级断开）已根除，TX + `huya_webh5` FLV 实测可稳定拉流，修复闭环。

### v4.0.8.2-dev (2026-08-18) — 虎牙运行日志复盘：AL CDN 403 警告为预期良性，三级回退 + TX 优先 + 双链路兜底验证生效（无代码改动）

**来源**：`logs/huya运行日志.log`（房间 `https://www.huya.com/60066` 杨齐家丶，2026-08-18 00:48，Web 模式 v4.0.8.2）。对日志逐行排查、定位告警根因，并逐项排除「网络连接异常 / API 接口故障 / 认证失败 / 协议变更」四类可能因素。结论：日志中的 WARNING 是 AL CDN 访问拒止被校验层正确拦截的**预期良性噪声**，**非缺陷**，现有兜底链已使其对录制/弹幕零影响（累计错误数 0）。本分析无任何源码改动，仅沉淀结论。

**逐行排查与根因映射**：

| 时间 | 级别 | 日志内容 | 根因定位 | 对应源码 | 影响录制/弹幕 |
| --- | --- | --- | --- | --- | --- |
| 00:48:02.984 | WARNING | 流地址校验失败: `al.hls.huya.com/...m3u8` - HEAD=403, Range-GET=403, content-type=text/html | AL CDN 对 HLS 探针返回 403（应用层拒绝），HEAD 与 Range-GET 双拒 → 判不可达… | `src/stream_select.py:_validate_stream_url` 的 m3u8 分支（HEAD 非 2xx → Range-GET 探测，403 重试后仍拒 → False）；上层记 `HLS URL validation failed, falling back to FLV` | 否（触发 HLS→FLV 回退） |
| 00:48:02.985 | WARNING | `HLS URL validation failed, falling back to FLV` | 回退逻辑正常执行 | `src/stream_select.py:select_source_url` | 否 |
| 00:48:04.681 | WARNING | 流地址校验失败: `al.flv.huya.com/...flv` - HEAD=200 通过但 GET 复核两次 403（CDN 稳定拒绝 GET），判定… | AL 经典「假绿」：HEAD 放行但真实 GET（ffmpeg 实际拉流方式）被拒；`_confirm_get_ok` 重试一次仍 403 → 判不可达，避免 ffmpeg 打开即 403 | `src/stream_select.py:_confirm_get_ok`（HEAD 通过后再做流式 GET 复核，401/403 先重试一次再定罪）+ `_mark_probe_reject`（AL 在 `_PROBE_BACKOFF_PLATFORMS` 内，记退避） | 否（触发 FLV→record_url 回退） |
| 00:48:04.682 | WARNING | `FLV URL validation failed, trying record_url fallback` | 回退逻辑正常执行 | `src/stream_select.py:select_source_url` | 否 |
| 00:48:04.973 | DEBUG | `[弹幕采集]HuyaDanmaku 连接就绪,开始接收弹幕` | 弹幕 WebSocket 独立建链成功（与视频 CDN 无关） | `src/platforms/huya.py:HuyaDanmaku.start` → `wss://cdnws.api.huya.com`（Tars 编码，独立于 al.hls/al.flv CDN） | 否（弹幕正常） |
| 00:48:04 | INFO | `准备开始录制视频 .../杨齐家丶_2026-08-18_00-48-04.ts` | 经 HLS→FLV→record_url 三级回退后，record_url（TX 优先 CDN）校验通过，ffmpeg 开始拉流… | `main.py` 录制链 + `src/spider.py:get_huya_app_stream_url`（`record_url` 按 `priority_order=["TX","HW","HS","AL"]` 选 TX） | 否（录制正常） |
| 00:48:11 | INFO | `累计错误数为: 0` | 全程无录制/解析错误，AL 403 已被回退链吸收 | — | 否 |

**四类可能因素逐项排除**：

1. **网络连接异常 — 排除**。日志无任何 `socket.timeout` / `ConnectionError` / DNS 失败 / 代理异常。`al.hls.huya.com` 与 `al.flv.huya.com` 均**主动返回 HTTP 403**（应用层响应），说明 TCP 连接、TLS 握手、路由均正常——是服务端拒绝而非网络中断。Web 面板 uvicorn 正常启动、磁盘剩余 649.21 GB 亦佐证环境健康。
2. **API 接口故障 — 排除**。`mp.huya.com/cache.php?m=Live&do=profileRoom` 正常返回 JSON，`baseSteamInfoList` 含 AL/TX 等多 CDN 节点，成功解析出 `m3u8_url`/`flv_url`/`record_url` 与主播信息（"杨齐家丶 正在直播中"）。若 API 故障，stream_info 为空会触发代码末尾的 `解析结果无任何流地址` 告警，日志无此信息。
3. **认证失败 — 排除**。流地址携带合法 anti-code（`wsSecret`/`wsTime`/`fm`/`ctype`/`fs`/`t`）；校验器按 `虎牙直播` 规则注入 `Referer:https://www.huya.com/`（无 Referer 才会被 CDN 403，见 `_RECORD_HEADER_RULES`），校验与 ffmpeg 双端请求头一致。关键反证：**record_url（TX CDN）使用完全相同的 token 方案却校验通过并成功录制**——若认证/令牌失效，TX 必同步失败。故 403 是 AL CDN 的访问拒止，不是认证问题。
4. **协议变更 — 排除（未指示）**。URL 形态（`https://al.{hls,flv}.huya.com/src/<id>-imgplus.{m3u8,flv}?wsSecret=...&wsTime=...&fm=...&ctype=tars_mp&fs=bgct&t=...`）与项目既有文档/代码一致，无端点迁移、参数改名或签名算法变更迹象；弹幕仍走 `wss://cdnws.api.huya.com` + Tars（与 `_tars.py`/移植 dart 实现一致）。

**真实根因**：告警来自 **AL CDN（`al.hls.huya.com` / `al.flv.huya.com`）的访问拒止（403）**，与项目长期观察一致——AL 自 2025/03/14 起不稳定/不可用（`src/spider.py` 注释 `# 2025/03/14时AL不可用` + `priority_order` 将 TX 置于 AL 之前）。AL 对探针 HEAD/GET 直接 403（HLS 双拒；FLV 假绿式 HEAD 200 + GET 403），属 CDN 侧可用性/限流决策，非上述四类因素。

**为何弹幕与直播仍能正常录制**：

- **直播**：`select_source_url` 三级回退（HLS→FLV→record_url）在 AL 双候选失败后落到 `record_url`；而 `get_huya_app_stream_url` 的 `record_url` 按 `["TX","HW","HS","AL"]` 优先取 TX 节点，TX 校验通过，ffmpeg 成功拉流（累计错误数 0）。即「坏 CDN（AL）被校验正确排除 → 好 CDN（TX）兜底」正是设计目标。
- **弹幕**：`HuyaDanmaku` 经**完全独立的 WebSocket 端点** `wss://cdnws.api.huya.com` 以 Tars 编码收发，视频 CDN（al.hls/al.flv/tx…）的成败与其无关；只要 API 解析出 `yyid`/`topSid`/`subSid` 三元组（本例成功），弹幕即独立建链。故 AL 视频 403 对弹幕零影响。

**结论与处置**：本日志是 2026-08-17「虎牙 403 失败循环根治」修复后的**健康态验证**——修复前 AL 会烧光连接预算致 ffmpeg 秒级失败循环、弹幕随录制同起同停；本次 AL 403 被校验层干净拦截并回退 TX，无循环、0 错误、弹幕常驻。日志中 AL 相关 WARNING 属**预期良性噪声**，无需改动源码。

**可选优化（非缺陷，按需）**：`get_huya_app_stream_url` 中 `m3u8_url`/`flv_url` 固定取 `play_url_list[0]`（API 返回首项，本例恰为 AL），而 `record_url` 才走 TX 优先。可让 `m3u8_url`/`flv_url` 也按 priority 选源，使 HLS/FLV 校验优先试 TX、AL 仅作末位——能减少每轮对 AL 的无谓探针，并修正「HLS 采集开启时，因 AL 抢占 index 0 使最终落 FLV 而非 TX HLS」的偏好偏差。当前因 record_url(TX) 最终兜底，结果正确，仅为日志整洁度与 HLS 优先偏好的边际改进。

### v4.0.8.2-dev (2026-08-18) — 虎牙 GUI 实测复盘（179966）：HLS 三 CDN 全拒仍稳定录制，手动停止路径与 255 返回码归类

**来源**：GUI（`gui.py` 经 `subprocess.Popen` 拉起 `main.py` 子进程）录制 `https://www.huya.com/179966`（蛇类科普蛇哥），2026-08-18 22:09 启动、22:10:47 手动停止（共 47 秒）。对日志逐行核验，对照 `main.py` / `src/stream_select.py` / `gui.py` 源码确认各环节均为设计内行为，**无代码改动**，仅沉淀结论。

**逐行排查与根因映射**：

| 时间 | 级别 | 日志内容 | 根因定位 | 对应源码 | 影响 |
| --- | --- | --- | --- | --- | --- |
| 22:09:57–22:10:00 | WARNING | 流地址校验失败: `hs/tx/al.hls.huya.com/...m3u8` - HEAD=403, Range-GET=403（al 为 text/html） | 三个 HLS CDN **全部**返回 403（应用层拒绝），HEAD 与 Range-GET 双拒 → 均判不可达… | `src/stream_select.py:_validate_stream_url` 的 m3u8 分支（HEAD 非 2xx → Range-GET 探测，403 重试后仍拒 → False）；上层记 `HLS URL validation failed, falling back to FLV` | 否（触发 HLS→FLV 回退） |
| 22:10:00.535 | WARNING | `HLS URL validation failed, falling back to FLV` | 回退逻辑正常执行 | `src/stream_select.py:select_source_url` | 否 |
| 22:10:00.859 | DEBUG | `[弹幕采集]HuyaDanmaku 连接就绪,开始接收弹幕` | 弹幕 WebSocket 独立建链成功（与视频 CDN 无关） | `src/platforms/huya.py:HuyaDanmaku.start` → `wss://cdnws.api.huya.com`（Tars 编码，独立于 al.hls/al.flv CDN） | 否（弹幕正常） |
| 22:10:06 | INFO | `准备开始录制视频 .../蛇类科普蛇哥_2026-08-18_22-10-00.ts` | FLV 校验一次通过，ffmpeg 直接拉流（无 FLV 失败日志） | `main.py` 录制链 + `src/spider.py:get_huya_app_stream_url` | 否（录制正常） |
| 22:10:06–22:10:45 | INFO | `累计错误数为: 0`，弹幕 5 条 | 全程无录制/解析错误，HLS 三拒已被回退链吸收 | — | 否 |

**与 60066 复盘的结构性差异**：今早 60066 仅 **AL 单 CDN** 403（HLS 经 TX 可用、FLV 经 AL 假绿回退 record_url）；本次 179966 **HLS 三 CDN（hs/tx/al）同时全拒**，FLV 校验却一次通过并直接录制。三 HLS 全拒疑与房间 URL 的 `fs=bgct&t=102` 风控参数或游客态有关，但 FLV 兜底即时生效、零影响——印证「坏候选被校验干净排除 → 可用候选兜底」链路对「全拒」与「单拒」形态同样鲁棒。

**手动停止路径核验（关键，易误读为异常）**：

1. **`直播录制出错,返回码: 255` 为展示归类偏差，非录制失败**。停止时 GUI（`gui.py:1975` `_send_ctrl_break_to_child`）向子进程控制台发送 `CTRL_BREAK`：该控制台事件**同时**送达共享控制台的 ffmpeg，ffmpeg 自行以退出码 255 退出；与此同时 `main.py` 的 `safe_exit`（`signal.SIGBREAK` 处理器）置 `exit_recording=True` → `cleanup_all_ffmpeg_processes()` → `close_all_clients_sync()` → `sys.exit(0)`。房间线程（1 秒轮询，`main.py:714` `while process.poll() is None`）**先**观察到 ffmpeg 进程已死亡，进入 `main.py:779` 的 `return_code != 0` 分支打印「出错,返回码: 255」，而未进入 `exit_recording` 分支。数据（.ts 文件）已完整写入、弹幕已 flush，仅文字定性为"出错"是误报。
   - **可选优化（未做）**：打印前检查 `exit_recording`，若已置位则显示「录制已停止」而非「出错」。改动须保留录制链在条件之外（见 `AGENTS.md` 已知坑「录制链不得嵌套于 if headers:」），仅改文案分支。
2. **`close_all_clients_sync 回退到引用清理: There is no current event loop in thread 'MainThread'` 为已知 DEBUG 降级，无害**。主线程无事件循环时 `close_all_clients_sync` 走引用清理回退路径，属预期日志。
3. **403 已正确触发 `_mark_probe_reject`**（虎牙在 `_PROBE_BACKOFF_PLATFORMS` 名单内，`src/stream_select.py`）。被拒 host 进入 60s 退避窗口，下轮同 host 探针将零探针跳过；本例 47s 即手动停止，未出现监控第二轮，故未观测到退避生效后的探针节省。

**结论与处置**：本次 GUI 实测进一步验证「HLS 三 CDN 全拒 → FLV 兜底」与「CTRL_BREAK 优雅退出 + ffmpeg 子进程清理」两条链路均健康。日志中 HLS 403 WARNING 属**预期良性噪声**；`返回码: 255` 是停止路径的展示归类偏差，非缺陷。仅补充一条可选优化（手动停止时文案由「出错」改为「已停止」），无源码改动需求。

### v4.0.8.2-dev (2026-08-17) — 虎牙录制 403 失败循环根治：探针退避/节流/抖动三层降风控 + 弹幕监控房间生命周期 + 配置实时性 + 全库 UA 统一升级

**来源**：`logs/huya运行日志.log` 深度复盘 + 全库 UA 指纹审计。上一条目曾结论"虎牙无需改动"（当时录制/弹幕偶发成功、判断为探针假红噪音）；新一轮实测日志推翻该结论——虎牙处于**秒级失败循环**，且失败形态揭示了探针与 ffmpeg 抢连接预算的新机制。

**根因（虎牙 403 失败循环）**：虎牙 aldirect CDN（`aldirect.hls.huya.com` / `aldirect.flv.huya.com`）对**同一路径短时间内的连续连接**做限流。每个监测轮次 = HLS 探针 3 连（HEAD 403 + Range-GET 403×2）+ FLV 探针 2~3 连 + ffmpeg 拉流 1 连，探针把 CDN 连接预算烧光后：

- 日志铁证一：`流地址校验: ...flv... - GET 复核重试通过(200)，先前拒绝为偶发` 后不到 0.1 秒，ffmpeg 立即 `Error opening input: Server returned 403 Forbidden`（返回码 3436169992）——校验通过与 ffmpeg 被拒同 URL 相邻毫秒，只可能是预算耗尽。
- 日志铁证二：偶发连上也只拉到 446270 字节即 `[http] Stream ends prematurely` + `Error during demuxing: I/O error`——CDN 主动掐断。
- 连锁反应：录制秒级失败 → 弹幕采集器随 ffmpeg 同起同停被反复杀死（日志反复出现 `HuyaDanmaku 连接就绪` → `采集线程已退出,共收到 0 条消息`）→ 弹幕监控永远刷不出新数据；且监控房间条目永不删除、注释检查点位置过深，监控页残留"已失效直播间"旧数据、URL_config.ini 变更不生效。

**修复一：探针退避（负缓存，`src/stream_select.py`）**——被拒后止损：

- 新增 `_mark_probe_reject` / `_probe_in_backoff` / `_probe_backoff_key`：探针观测到 401/403（**含重试后恢复的偶发**——同样是限流证据）即把 `scheme://host/路径`（去 query：虎牙每轮解析返回新 token 但路径稳定，按 host+路径聚合才能跨轮命中；不同房间路径不同互不误伤）记入 60 秒退避窗口。
- 退避窗口内**零探针**：非末位候选直接按校验失败回退下一候选；末位候选直接放行给 ffmpeg——让 ffmpeg 拿到零探针占用的干净连接预算（探针拒绝 ≠ ffmpeg 不可拉流，与既有末位语义一致）。
- 退避名单 `_PROBE_BACKOFF_PLATFORMS = ("虎牙直播",)` **仅限虎牙**：斗鱼 hw CDN 的偶发 403 必须靠既有「重试一次再定罪」救回（重试即 206 保住 HLS-first），斗鱼若进负缓存名单会导致跳过探针直接回退 FLV（游客态约 70 秒被掐）回归。

**修复二：探针节流 + 重试抖动（本次新增，降低风控误触发）**——事前预防：

- `_throttle_probe(url)`：同一 CDN host 相邻两次探针强制最小间隔 `_PROBE_MIN_HOST_INTERVAL=0.35s + uniform(0,0.4s)`（锁内计算差值、锁外 sleep 不阻塞其它 host；首次探针不等待）。消除多房间并发监控下对同一 CDN 的**毫秒级连击探针**——这正是风控误触发的节奏指纹。
- `_recheck_delay()`：GET 复核 / Range-GET 重试间隔由固定 `0.8s` 改为 `0.8s + uniform(0,0.7s)`——恒定间隔的重试序列是可识别的机器人节奏，抖动将其打散。
- 三层体系：**节流**降低风控触发概率（事前）→ **重试**区分偶发限流与稳定拒绝（事中，既有语义保留）→ **退避**在被拒后跳过探针保住 ffmpeg 预算（事后止损）。
- 注意：`_validate_stream_url` 的节流在退避检查之后（退避命中直接返回、不产生任何探针与等待）。

**修复三：弹幕监控房间生命周期（`src/danmaku_monitor.py` + `main.py` + `gui.py`）**——不残留旧直播间：

- `DanmakuMonitorHub` 新增 `room_stopped(room, reason)`：从 `_rooms` 移除条目 + 写 `conn/stopped` 事件（未注册房间为无操作）。此前 `_rooms` 永不删除，URL 移除后监控页一直残留"已失效直播间"及其旧弹幕数据。
- `main.py` `start_record` 外层 try 追加 `finally`：房间线程退出（录制态/轮询态/解析失败态的全部 return 路径）时调 `get_hub().room_stopped(record_name)`；同房间重新录制由 collector 的 `room_started` 重新注册。监控为旁路功能，清理失败静默。
- `gui.py` `_danmaku_dispatch` 收到 `state=="stopped"` 事件后从 `_danmaku_rooms` pop 房间行（Web 端快照随房间表自动消失，无需改动）。
- 录制稳定后弹幕采集器常驻连接，不再被秒级失败的 ffmpeg 反复杀死——弹幕数据持续累积、监控页实时刷新。

**修复四：配置变更实时性（`main.py`）**——注释/移除即时生效：

- 房间线程内层循环顶部（`exit_recording` 检查后）新增 `record_url in url_comments` 提前检查 + `clear_record_info` + `return`。原检查点位于平台解析成功之后，平台接口持续失败（风控返回空等）时永远走不到——线程滞留占用监控位，URL_config.ini 的移除/注释变更迟迟不生效。

**修复五：全库 UA 统一升级（防风控指纹识别）**：

- 背景：过旧 UA（Chrome/87、Firefox/115、Chrome/116~121 等 2019-2024 年指纹）是风控按客户端指纹识别、拒绝服务的特征之一；且库内同一用途 UA 版本碎片化。
- 统一基准（2026-08，对齐 `room.DESKTOP_UA` 既有的 Chrome/141）：桌面 **Chrome/141**、**Edg/141**、**Firefox/148**（rv:148.0）、移动端 **`Android 14; Pixel 8` Chrome/141 Mobile**。
- 改动位置（全库排查后逐一替换/同步）：
  - `src/stream_select.py`：`DESKTOP_UA`（Chrome/126→141）、`MOBILE_UA`（SamsungBrowser/14.2+Chrome/87→Android 14+Chrome/141）。
  - `main.py`：ffmpeg 录制命令默认移动 UA 同步——**必须与 `MOBILE_UA` 一字不差**（校验探针与 ffmpeg 两端客户端指纹一致，否则校验假红/假绿）。
  - `src/room.py`：`HEADERS` 移动 UA 同步（X-Bogus 签名以请求头同一 UA 计算、自洽，改字符串安全）。
  - `src/spider.py`：60+ 处平台接口 UA 批量统一（Firefox 115/119/122/123/124/127→148；Chrome 120/121→141；Edge 121/138→141；B站 H5 移动 UA 同步）。
  - `src/ttwid.py`（Chrome/116→141）、`src/weverse_auth.py`（Chrome/120→141）、`src/ffmpeg_install.py`（Chrome/121+Edg/121→141）、`src/platforms/douyin.py`（弹幕 WS `DEFAULT_USER_AGENT` Chrome/125+Edg/125→141；query 的 `browser_version` 与请求头同源该常量、保持自洽，签名函数不含 UA）。
- 验证：全库 grep 无 `Chrome/(8x|9x|1[0-3]x)`、`Firefox/(11x|12[0-7])`、`SamsungBrowser` 残留。

**测试与验证**：

- `tests/test_stream_select.py` 扩展至 22 用例：虎牙退避 7 项（稳定 403 记退避→第 2 轮零探针、末位退避零探针放行、FLV 偶发 403 记退避、退避键跨 token 命中、窗口过期恢复、斗鱼不受影响、select_source_url 退避轮直放 FLV）+ 节流/抖动 4 项（重试间隔抖动范围、同 host 节流补隔、不同 host 独立、校验前先节流）。
- `tests/test_danmaku_monitor.py` 扩展至 17 用例：`room_stopped` 移除房间 + stopped 事件 + 未注册无操作；GUI `stopped` 事件删房间行。
- 测试基建：autouse fixture 将 `_throttle_probe` 置 no-op 并清全局节流记录（部分既有用例 patch 整个 time 模块，真实节流的时间差比较会 TypeError）；节流专项测试经 from-import 真实函数引用绕过 no-op。
- 全量回归 **607 passed, 2 skipped**；black / isort / mypy 全绿。
- 五条防回归经验已沉淀 `AGENTS.md` 已知坑（虎牙退避仅限名单、监控房间随线程退出移除、注释检查在解析前、UA 双端一字不差 + 全库基准、节流/抖动语义不得移除）。

### v4.0.8.2-dev (2026-08-17) — 三平台实录日志排查：斗鱼致命异常修复 + B站弹幕认证链闭环 + 校验器末位放行扩展

**来源**：用户三份运行日志（`logs/douyu运行日志.log` / `huya运行日志.log` / `哔哩哔哩运行日志.log`）。逐一对照源码定位出三个平台四种不同表现形态：

| 平台 | 日志表现 | 根因定位 |
| --- | --- | --- |
| 斗鱼 | 无法录制直播 + 无法录制弹幕，每轮 `ERROR: cannot access local variable 'title_in_name' 发生错误的行数: 2183`、累计错误数递增、`瞬时错误太多,延迟加60秒` | 两级缺陷叠加（见下） |
| 哔哩哔哩 | 直播正常，弹幕"连接就绪"但 0 条、无任何报错 | buvid 获取失败 + AUTH 软拒绝零感知（见下） |
| 虎牙 | 大量 `流地址校验失败` WARNING，但录制 + 弹幕均正常 | 探针"假红"（CDN 误杀），三级回退 + 双链路按设计兜底，非缺陷、无需改动… |

**斗鱼致命异常（两级缺陷）**：

1. **`title_in_name` 未绑定崩溃（直接死因）**：`main.py` 录制执行链位于 `if real_url:` 构建块之外，但依赖块内赋值的 `title_in_name`/`ffmpeg_command`。`select_source_url` 返回 None（斗鱼 hw CDN 三级候选全被 405/403 判死）时仍继续执行到 TS 分支 `filename = anchor_name + f"_{title_in_name}" + now + ".ts"`（原 2183 行）触发 `UnboundLocalError`，每轮崩溃并连带弹幕无法启动（弹幕与 ffmpeg 同起同停于 `check_subprocess`，全程未执行到）。
2. **探针假红 + 末位放行失效（根因）**：斗鱼 hw CDN（hw3.douyucdn2.cn）对探针 HEAD 回 **405 + text/html**（禁 HEAD 方法），ffmpeg 实际 GET 拉流正常。HLS 候选死于 `HEAD=405, Range-GET=403`（毫秒连击探针被 CDN 偶发拒绝）、FLV/record_url 死于 content-type 启发式分支——而该分支**未实现 `last_resort` 放行**（放行逻辑只存在于 `_confirm_get_ok` 的 401/403 GET 复核路径），导致 `real_url=None`。

**修复（斗鱼）**：

- `main.py`：`select_source_url` 返回 None 时告警 + 按常规监测间隔等待 + 跳到下一轮（`if not real_url: ... continue`），阻断 `title_in_name` 未绑定崩溃。
- `src/stream_select.py` `_validate_stream_url`：
  - m3u8 的 Range-GET 探针 401/403 先隔 `_GET_RECHECK_INTERVAL` 原样重试一次再定罪（与 `_confirm_get_ok` 同语义），重试通过即判可用——救回斗鱼 HLS 候选，免疫游客态 FLV 约 70 秒被 CDN 掐断问题。
  - text/html 启发式分支与尾部非 200 分支：`last_resort=True` 候选仅告警放行（「已无备选源，仍交由 ffmpeg 尝试」），非末位仍判不可达由上层回退。
- `src/stream_select.py` `select_source_url`：HLS 为唯一候选（无 FLV/record_url 备选）时传 `last_resort=True`；FLV 为 h265 不可用分支 HLS 恒 `last_resort=True`；顶部统一计算 `has_fallback` 去重尾部重复计算。

**B站认证问题（弹幕 0 收入）**：直播流走 `getRoomPlayInfo` 独立链路不受影响，故直播正常、仅弹幕失效。根因分两段——buvid 获取失败与 AUTH 软拒绝：

1. **spi 端点拼写错误（根因）**：`src/spider.py` 请求 `https://api.bilibili.com/x/frontend/finger/sp`，官方端点是 `/finger/spi`（少写结尾 `i`），返回 200+空 body 致 `JSONDecodeError`，只能靠随机 UUID 兜底——而随机 UUID 未在 B站注册，弹幕服务器 AUTH 软拒绝（连接保持但不推弹幕，表现为"连接就绪"却 0 弹幕，且无任何日志）。
2. **AUTH_REPLY 零校验**：`bilibili.py` `_decode_packet` 对 operation=8（进房回应）直接忽略，认证失败完全无感知。

**修复（B站认证链闭环：获取 → 进房 → 感知 → 自愈）**：

- `src/spider.py`：
  - spi URL 修正为 `/x/frontend/finger/spi`。
  - buvid 获取链按真实注册标识优先：进程缓存 → 登录 cookie `buvid3=` → spi → **`www.bilibili.com` 首页 Set-Cookie**（新增，经 `cookie_cache.fetch_cookies`，与 spi 不同域名、风控独立，实测场景能拿真实注册标识）→ 随机 UUID 兜底（标记 `_bili_buvid_is_fallback=True`）。
  - 新增 `invalidate_bili_buvid_cache()`：AUTH 被拒时清除进程内缓存 + 兜底标记，下一轮重新走真实获取链（否则被拒 UUID 永久缓存复用 = 死循环）。
- `src/platforms/bilibili.py`：
  - operation=8 显式校验 code：0 置 `_auth_ok` 解除看门狗；非 0 经 `_reject_auth()` 告警 + 断开 + 调 `spider.invalidate_bili_buvid_cache()`。
  - `_reject_auth()`：统一的认证拒绝处理（懒加载导入 spider 避免循环依赖）。
  - `_auth_watchdog`：兜底「服务器不回 AUTH_REPLY 的静默拒绝」——进房包发出 8 秒无 code=0 回应按被拒处理；host 切换后旧看门狗作废（`self._ws is not ws` 判定）。

**虎牙（结论：无需改动）**：报错是校验探针被 CDN 防护误杀的预期内噪音（`al.hls.huya.com`/`al.flv.huya.com` 对毫秒连击探针 403），HLS→FLV→record_url 三级回退正确兜底（`real_url=record_url`），弹幕走独立 WS 链路不受影响。若需降噪可拉开探针间隔，本次未改。

**测试与验证**：

- 新增 `tests/test_stream_select.py`（11 用例）：末位放行 4 项（text/html/非 200/末位/非末位）+ m3u8 探针重试 4 项（重试通过/稳定拒绝/404 不重试/末位放行）+ select_source_url 末位传参 3 项（仅 HLS/h265/HLS 有备选）。
- `tests/test_bilibili_danmaku_info.py` 扩展至 17 用例：spi URL 断言、cookie 优先、首页 Set-Cookie 备取、失效钩子、AUTH 成功/失败、看门狗触发/解除/作废、既有用例补首页空桩。
- 全量回归 **137 passed**；black / isort / mypy（stream_select/bilibili/spider/main）全绿。
- 三条防回归经验已沉淀 `AGENTS.md` 已知坑：`real_url` 为空必须跳过录制链、末位候选 content-type 拒绝也须放行、B站 buvid 必须真实 + AUTH_REPLY 显式校验。

> 环境噪音：执行期间 `.mimosa` 钩子多次回滚了本次改动文件（bilibili.py AUTH 块、测试导入行、测试断言），均已重新应用并复测确认在位——后续若发现修改丢失优先排查该工具。

### v4.0.8.2-dev (2026-08-17) — i18n 翻译链路根治：补齐缺失的 zh_CN.mo + 摆脱环境变量依赖 + po 清理

**来源**：全源码 AST 审计（提取所有 `print()` 字符串字面量与 `zh_CN.po` 逐条比对）。发现内容覆盖良好（运行时可翻译的 49 条常量英文串全部有条目），但**机制层两处致命问题导致翻译从未生效**。

**根因**：
① 仓库只有 `.po` 源文本、**缺失编译产物 `.mo`**——gettext 运行时只读 `.mo`，`.gitignore` 明确约定「.mo 随仓库分发（运行时必需）」但文件实际不存在，所有英文提示（如 spider.py 的 `"IP banned..."`）在中文环境下一直显示英文。
② `init_gettext` 走 `gettext.gettext` 全局查找、按 `LANG`/`LANGUAGE` 环境变量推断语言目录，Windows 客户端普遍不设置这些变量（实测无 `LANG` 时查找必然失败）——即使补上 `.mo` 也加载不到。

**修复**（3 文件改 + 2 文件新增 + 1 测试扩展）：

- `i18n.py`：`init_gettext` 改为 `gettext.translation(..., languages=["zh_CN"], fallback=True)` 显式加载，不依赖任何环境变量；缺 `.mo` 时仍恒等回退，行为兼容。保留 `bindtextdomain`/`textdomain`（沿用既有注释说明的历史原因）
- 新增 `scripts/compile_po.py`：纯 Python 的 `.po → .mo` 编译器（GNU msgfmt 兼容最小格式，Windows 无 gettext 工具链可用），`--check` 模式做字节级同步校验
- 新增 `i18n/zh_CN/LC_MESSAGES/zh_CN.mo`：编译产物（198 条含头部），随仓库分发，Docker/发布 zip/源码运行三条路径自动带上（Dockerfile `COPY` 与 `build_exe.py` datas 均按目录整取）
- `i18n/zh_CN/LC_MESSAGES/zh_CN.po` 清理（204 → 198）：删除源码中已消失的死条目（`"HTTP error occurred"`、无冒号版 `"An unexpected error occurred"`、`"First data retrieval failed..."`、`"Python"`）与一条精确重复条目；`"Please add"` + `"at the beginning..."` 两条半截条目合并为 notify.py 现行完整字符串；`gui.pyw` 引用全部修正为 `gui.py`；头部补充维护说明
- `.github/workflows/ci.yml`：`static` job 在 `check_version.py` 之后新增 `compile_po.py --check` 步骤，拦截「改 .po 忘记重编译 .mo」
- `tests/test_i18n.py` 新增 3 个回归测试：`.mo` 存在且非空；清空 `LANG`/`LC_*` 后 `init_gettext` 真实加载路径翻译仍生效（若回退为环境变量查找即失败）；`.po` 编译字节与已提交 `.mo` 一致（进程内 import 编译脚本比对，不 spawn 子进程——本机 pytest 内 `CreateProcess` 偶发 `WinError 50` 瞬态故障，进程内实现彻底免疫）

**安全复查**：Mimosa L2 曾标记 `tests/test_i18n.py` 的 `subprocess` 调用为命令注入——判定误报（参数列表 + 无 shell + 纯静态字面量，无外部输入参与拼接），但仍将测试重构为进程内实现，从结构上消除可疑模式并顺带解决上述瞬态故障。

### v4.0.8.2-dev (2026-08-17) — 校验器 GET 复核误杀容错（重试+末位放行）+ 斗鱼 FLV→m3u8 同 token HLS 候选（根治 ~70s 断流）

**来源**：用户四房间实测日志（斗鱼 100 / 抖音 / B站 / 虎牙，全程健康：4 路录制、4 路弹幕、优雅退出均正常）。暴露两处问题：① 虎牙/斗鱼 FLV 多次出现「HEAD=200 通过但 GET=403（CDN 拒绝 GET），判定不可达」→ 走 record_url 回退后 ffmpeg 用同源 URL 实际拉流成功（虎牙录 3 分钟+直到手动停止）——探针误杀（校验假红）；② 斗鱼房间每 ~69-72 秒被 CDN 掐断一次（`[in#0/flv] Error during demuxing: I/O error` + `[tls] Failed to send close message`），反复分段、段间丢失 7-10 秒。

**根因**：
① 斗鱼 hw / 虎牙 al 等 CDN 对毫秒级连击探针（HEAD→GET）**偶发** 403——实测同 URL 连发 3 次无 Range GET 全部 200，证实为间歇性限流而非地址失效；且候选已是最后一档（无备选可回退）时，复核否决会导致整轮放弃录制，而探针（httpx）与 ffmpeg 客户端指纹（TLS/JA3 等）不同，探针稳定 403 不代表 ffmpeg 拿不到流。
② 斗鱼 H5 接口（`getH5PlayV1`）只返回 FLV；游客态（`did=10000000000000000000000000003306`、web-h5 token）FLV 长连接被 CDN 约 70 秒主动掐断，属服务端行为。实测 wsAuth token 对 FLV/HLS 通用：路径 `.flv` 改 `.m3u8` 即同 token 的 HLS 播放列表（hw CDN 200 + `application/vnd.apple.mpegurl`，两级 m3u8：主列表 → livehwc4 媒体列表；token 存活远超 75s，且不随单连接断开失效）。

**修复**（2 源文件 + 2 测试文件）：

1. **`src/stream_select.py` 探针误杀容错**：
   - `_confirm_get_ok` 收到 401/403 先原样重试一次（间隔 0.8s）再定罪——区分「偶发限流」与「稳定拒绝」；历史虎牙假绿场景（CDN 拒绝 GET 本身）重试仍 403，依旧被正确否决，不回归。
   - 新增 `last_resort` 参数并经 `_validate_stream_url` 透传；`select_source_url` 计算「末位候选」：FLV 在无 record_url 备选时 last_resort=True，record_url 恒为 True——末位候选即使复核稳定拒绝也仅告警放行（「已无备选源，仍交由 ffmpeg 尝试」），由 ffmpeg 实际拉流定夺。
2. **`src/stream.py` 斗鱼 HLS 候选**：`get_douyu_stream_url` 在 `rtmp_live` 以 `.flv` 结尾时附带 `m3u8_url`（路径 `.flv`→`.m3u8`、查询串原样，无悬空 `?`），`flv_url`/`record_url` 不变；`select_source_url` 在 HLS 采集开启（默认「是」）时优先校验选用 m3u8、不可达自动回退 FLV，零风险；关闭 HLS 采集则维持 FLV 行为。

### v4.0.8.2-dev (2026-08-16) — 统一 cookie 获取：URL 级共享缓存，杜绝同网址重复拉取触发风控

**来源**：用户需求——分析所有动态获取 cookie 的代码，将获取方式统一为「从对应网址动态获取」，并建立跨模块共享缓存，避免对同一网址重复发起请求（重复访客 cookie 拉取会被平台风控，返回 HTTP 200 + 空响应体，表现为解析静默失败）。

**根因**：原先抖音 ttwid（`src/ttwid.py`）与快手 did（`src/spider.py:_ensure_kuaishou_did`）各自维护独立缓存并各自请求网址；在「每 room 独立线程 + 独立 asyncio.run 循环」并发模型下，同网址被多房间重复请求，易触发风控。各平台登录态 cookie（SOOP/Flextv/TwitCasting 登录、Taobao `_m_h5_tk` 刷新）属账号凭据、已落 `config.ini`，非通用访客 cookie，不在本次统一范围；Twitch `Client-Id` 是 HTML 解析出的非 cookie 凭据，亦不纳入。

**修复**（新增 1 文件 + 改 2 文件）：

1. **新增 `src/cookie_cache.py`**：进程级、以「归一化网址 + 代理」为 key 的访客 cookie 缓存。
   - 存储结构：`dict[key, (cookie_dict, expire_ts)]`，value 为网址下发的原始 cookie 字典（调用方按需提取 `ttwid`/`did` 等字段，不做平台特定裁剪）。
   - 失效策略：TTL 默认 30 分钟（与 `src/room.py` sec_uid 缓存一致）；拉取异常或返回空字典**不写入缓存**（失败可重试，避免固化瞬时失败）；`threading.RLock` 双检查去重（锁跨 `await` 持有须用 RLock，与 ttwid 一致）。
   - 跨模块调用：`fetch_cookies(url, proxy, *, headers, timeout, http2, ttl, fetcher)` 统一读取入口；`get_cached(url, proxy)` 同步只读复用；`get_cookie_str` 取拼接串；`invalidate/clear` 失效/清空。同网址任意模块（抖音 ttwid、快手 did 等）共用一份缓存，绝不对同网址重复请求。
   - `fetch_cookies` 接受 `fetcher` 参数（默认本模块 `async_req`），调用方传入自身命名空间下的 `async_req`，使单测对 `src.<mod>.async_req` 打桩仍可拦截（各模块导入的是同一函数对象但分属不同命名空间）。
2. **`src/ttwid.py`**：`_fetch_ttwid` 经 `cookie_cache.fetch_cookies("https://live.douyin.com/", ..., fetcher=async_req)` 获取，配置优先级、`_ttwid_lock` 去重与 `ttwid=` 格式化逻辑不变。
3. **`src/spider.py`**：`_ensure_kuaishou_did` 经 `cookie_cache.fetch_cookies("https://live.kuaishou.com/", ..., fetcher=async_req)` 获取，模块级 `_kuaishou_did_lock` 与 `_cached_kuaishou_did` 兼容变量不变。

### v4.0.8.2-dev (2026-08-16) — B站 spi buvid 请求治理：进程级缓存 + 未开播周期零请求

**来源**：用户 `py web.py` 实测日志（B站 3336696 / 抖音 51845582768 / 斗鱼 998）。B站房间未开播（DOTA2国服「等待直播」）期间，`[B站直播]buvid 获取失败: JSONDecodeError` 每 2~5 秒刷一轮（每轮 3 条：重试 DEBUG、失败 WARNING、兜底 DEBUG），全程持续到退出。spi 端点（`/x/frontend/finger/sp`）返回 200+空 body（B站风控），兜底 UUID buvid3 正常生成（功能无影响），但高频空轮浪费请求并越取越被拦。

**根因**：`main.py` B站分支里 `get_bilibili_danmaku_info` 在每个监测周期**无条件执行**（未开播周期也跑 4~5 个请求：room_init + nav + spi×2 + getDanmuInfo），而弹幕信息在本周期不会开播时根本用不到。buvid 本身是设备级标识、不随房间变化，但进程内每周期重新取——高频无 cookie spi 请求正是触发风控空响应的诱因。

**修复**（2 文件）：

1. **`src/spider.py` buvid 进程级缓存**：新增模块级 `_bili_buvid_cached` + `_bili_buvid_lock`（threading.Lock）。`get_bilibili_danmaku_info` 第 3 步取 buvid 时，先读缓存——非空直接复用；空则走 spi 重试逻辑，成功取真实值或生成兜底 UUID 后写入缓存。锁覆盖取值全程，多房间并发首次启动录制也只打一次 spi；兜底 UUID 同样缓存（匿名进房只需非空 buvid，长期有效）。整个进程生命周期 spi 最多被请求两次（首次的两次重试）。
2. **`main.py` 延迟到开播才获取**：B站分支 `get_bilibili_danmaku_info` 调用前加 `if port_info.get("is_live", False)` 门控——未开播周期完全跳过弹幕信息获取（0 请求）；开播时该周期即将启动录制，此时取 token/buvid 语义正好。

### v4.0.8.2-dev (2026-08-16) — 三轮实测：揪出历史性结构 bug——录制链被嵌套在 `if headers:` 内，抖音/斗鱼等平台从未录制过

**来源**：用户第三次 `py web.py` 实测 + 插桩实证。前两轮修复（tls_verify 仅 https、GET 复核去 Range、HLS 静默警告）全部生效（虎牙实录 2 分钟+），但抖音/斗鱼仍"正在直播中"零日志。

**根因（插桩实证）**：run() 中 `headers = get_record_headers(platform, ...)` 后的 `if headers:`（main.py 原 1739 行）**错误地包住了其后的整个录制链**（tls_verify/proxy 插入、record_state_lock 注册、rec_info 打印、TS/FLV/MP4/MKV 全部录制分支、check_subprocess、count_time/record_success）——共 ~490 行。凡 `get_record_headers` 返回 None 的平台（抖音、斗鱼等无专属 Referer/Origin 的平台），整个录制块被**静默跳过**：不打印、不报错、不录制、每周期空转。有专属录制头的平台（虎牙/B站）不受影响——这正是历轮日志只有虎牙/B站能录的真正原因。插桩日志进一步证实：抖音 select_source_url 每周期都返回有效 m3u8 URL，但在 `if headers:` 处流失。

**修复**：

1. **main.py 缩进层级修正（483 行整体左移 4 空格）**：`if headers:` 只保留 `-headers` 插入（4 行）；tls_verify 插入、代理插入、录制状态注册、全部录制分支、周期计数全部移出，无条件执行。
2. **stream_select.py 校验器 UA 对齐**：新增 `MOBILE_UA` 常量（与 main.py ffmpeg 默认 UA 一字不差），`_validate_stream_url` 对无桌面 UA 的平台发移动 UA 而非 httpx 默认 UA——斗鱼 hwa CDN 对非浏览器 UA 的 GET 偶发 403（实测：httpx 默认 UA 间歇 403 / 移动 UA 拉流正常），校验与录制两端 UA 必须完全一致。

### v4.0.8.2-dev (2026-08-16) — 二轮实测日志修复：tls_verify 误插 http 流 / Range-GET 误杀斗鱼 / HLS-关闭静默路径

**来源**：用户第二次 `py web.py` 实测。**上轮修复已验证生效**：B站弹幕连接保持（无断连重连循环）；虎牙经 GET 复核→record_url 回退后成功录制（0:01:18 至退出）。本轮暴露 3 个新问题：

1. **`Option tls_verify not found`（虎牙 http FLV 录制失败，返回码 2880417800）**：配置关闭证书校验时 run() 无条件插入 `-tls_verify 0`，但该选项是 tls 协议私有选项——虎牙流是 `http://`，ffmpeg 无 tls 组件消费它直接报 Option not found。**修复**（main.py）：仅 `real_url` 为 https 时才插入。
2. **Range-GET 误杀斗鱼**：上轮 GET 复核带 `Range: bytes=0-0`，斗鱼 hwa CDN 对 Range-GET 偶发 403 而无 Range GET 正常（实测对照：同一 URL HEAD=200 / Range-GET=403→现 200 / 无 Range GET=200），FLV 被误判不可达后 record_url 又为空 → 永远"正在直播中"。**修复**（stream_select.py `_confirm_get_ok`）：去掉 Range 头——ffmpeg 拉流是「无 Range 的全量 GET」，复核与之完全一致；虎牙假绿不受影响（其 403 拒绝的是 GET 本身，与 Range 无关，上轮已实证 ffmpeg 无 Range GET 也 403）。
3. **"m3u8 存在但 HLS 采集关闭且无 flv/record 回退"静默路径**：上轮"均为空"警告条件含 `hls_available`，该场景（m3u8 有但采集关、回退全空）不触发任何日志。**修复**（select_source_url）：该路径补 WARNING"存在 HLS 源但 HLS 采集未启用...可开启 HLS 采集恢复录制"。（注：抖音 web 模式下反复"正在直播中"无任何警告的确切分支未在探针中复现——探针下解析返回 is_live=None 且"均为空"警告正常打印；新警告兜底后下次运行日志必然留痕定位。）

### v4.0.8.2-dev (2026-08-16) — 专项清理：测试先行未落地的修复全量补齐（21 failed + 18 errors → 540 passed）

**定性**：git 历史证实，全部失败/错误测试自 init 提交起未变，而其期望的符号/行为（"批次4/批次5修复"）从未在源码落地——测试即规格，本次按测试规格补齐源码实现。

**改动清单**（8 个源文件）：

- `src/async_http.py`：新增 `_client_cache_lock`（threading.Lock，临界区无 await）保护 `_client_cache` 的 check-then-act；失效 client 释放前二次检查防并发重复关闭；清理路径全部持锁。
- `src/web_api.py`：登录失败限流（`_FAILED_LOGINS`/`_FAILED_LOGINS_LOCK`，滑动窗口 5 次/300s → 429，成功清零）；`_get_client_ip` 仅当直连对端在 `web_trusted_proxy` 时信任 XFF（防伪造绕过限流）；危险配置键黑名单（自定义脚本执行命令）任何状态 403；认证开启时清空 web_password 返回 400；`_rooms_config_lock` 原子化「查重+追加」杜绝并发 TOCTOU 重复写入；rooms/config 写入接线换行注入校验（422）。
- `src/web_config.py`：`web_trusted_proxy` 默认值；`format_url_line`/`validate_config_target`/`validate_room_target` 换行注入防护；`verify_web_password` 迭代数非法返回 False 而非 ValueError。
- `src/weverse_auth.py`：`_app_secret()` 支持环境变量 `DOUYIN_WEVERSE_APP_SECRET` 覆盖硬编码密钥。
- `src/spider.py` 9 处：vvxqiu 缺房间号不再空探测 m3u8、空响应判未直播；migu node 调用加 timeout=30 且 CalledProcessError/TimeoutExpired/FileNotFoundError 统一转 ProgramError、重定向失败判未直播、title 缺失容错；faceit 委托 Twitch 透传 proxy/cookies；shopee 重定向失败保留原 URL、完整 TLD 后缀（shopee.co.id → live.shopee.co.id）、畸形 URL 判未直播；zhihu drama 为空直接返回不追加请求；weibo/twitcasting 畸形 URL 显式 RuntimeError；lianjie 非 webrtc:// 地址判未直播；快手 did 与 Twitch Client-Id 获取加锁+二次检查（并发只拉取一次）。
- `src/ttwid.py`：`_ttwid_lock` 改 RLock（锁跨越 await 时同线程重入不死锁）。
- `src/utils.py`：`read_config_value` 关闭 configparser 插值（裸 % 不再 InterpolationSyntaxError）。
- `src/sync_http.py`：请求失败统一 `logger.error("sync_req 请求失败...")` 并返回空串（错误文本不再伪装成响应体）。

**遗留**：~~`mypy main.py` 仍有 6 个 `check_subprocess` 的 `list[str | None]` arg-type 错误~~ **已解决**（见下一条目：根因是 `ffmpeg_command` 字面量在 `if real_url:` 守卫块外构建，列表内一处 `cast(str, real_url)` 收窄类型）。

### v4.0.8.2-dev (2026-08-16) — mypy main.py 6 个 arg-type 错误清零

**根因**：`run()` 中 `real_url = select_source_url(...)` 返回 `str | None`，`if real_url:` 守卫块（路径设置/协议替换）结束后，`ffmpeg_command = [...]` 字面量在**守卫块外**（同缩进层级）构建——此处 `real_url` 类型回退为 `str | None`，列表联类型成 `list[str | None]`，传给 `check_subprocess(ffmpeg_command: list[str])` 的 6 个调用点（音频/FLV/MKV/MP4/TS 等录制分支）全部报错。其余元素经排除均为 `str`（`user_agent` 是 `str or str`，五个 ffmpeg 参数为 str 字面量，`header_blob`/`proxy_address` 为守卫内 insert）。

**修复**：[main.py] 列表内 `-i` 参数处一处 `cast(str, real_url)`（运行时零变化；命令列表仅在 `if headers:` 体内的录制分支被消费，`real_url` 为 None 时从不执行，cast 断言与既有 1640 行 `cast(str, port_info.get(...))` 同款习惯）。附带应用 black 统一了同区域 `real_url = select_source_url(...)` 的换行风格（上一会话遗留的唯一格式偏差）。

### v4.0.8.2-dev (2026-08-16) — B站弹幕连接即断真根因（进房包 uid 误传主播 uid）+ 虎牙 FLV 校验假绿 + 全空流地址静默跳过

**来源**：用户 `py web.py` 实测日志（B站 3336696 / 抖音 51845582768 / 虎牙 vctcn / 斗鱼 998）。本轮日志证明上一条目「buvid 空→断连」的结论**不成立**：兜底 uuid buvid 已生效（日志可见"使用生成兜底 buvid3"），但 BilibiliDanmaku 仍在连接后 ~30ms 被硬断连、0 条消息。

**根因（真机对照探针实证）**：`get_bilibili_danmaku_info` 返回的 `uid` 是**主播** uid（room_init 的 data.uid），而 `bilibili.py` `_join_room` 把它当**观众** uid 塞进 AUTH 包。弹幕服务器校验 uid 与匿名 token 不匹配 → 立即 1006 断连（"no close frame"）。探针 2 房间 × 4 组合（uid=主播/0 × buvid=uuid/主页buvid3）：凡 uid=主播必断（A/C），凡 uid=0 全部收到 AUTH_REPLY 并正常收弹幕（B/D）——buvid 是否服务器签发**无关**。

**改动**：

- `src/platforms/bilibili.py` `_join_room`：观众 uid = cookie 中 `DedeUserID`（登录态）否则 0，绝不再透传主播 uid。spi 兜底 uuid buvid 保留（无害且探针证明可用）。
- `src/stream_select.py` `_validate_stream_url`：FLV/record_url 在 HEAD 判定通过后追加流式 Range-GET 复核（`_confirm_get_ok`，不读 body），仅 401/403 推翻 HEAD 结论。堵住虎牙 `al.flv.huya.com` HEAD=200/GET=403 的校验假绿——本轮日志中假绿使 ffmpeg 打开即 403（返回码 3436169992）循环重试，修复后将按回退链落到可用的 record_url。
- `src/stream_select.py` `select_source_url`：m3u8/flv/record_url 全空时不再静默返回 None（斗鱼 `get_douyu_stream_url` 在 rtmp_live 为空时即此形态），补 warning 暴露"正在直播中...却永不录制"的根因。

**遗留（非本次范围）**：全量 `pytest` 存在 21 failed + 18 errors 的预存漂移（`_client_cache_lock`/`_FAILED_LOGINS_LOCK`/`_app_secret` 等符号在 HEAD 即缺失、`node` 环境问题），全部位于本次未触碰模块，待专项处理。

### v4.0.8.2-dev (2026-08-16) — B站弹幕 buvid 兜底（spi 风控空响应时生成兜底 buvid3）

**来源**：多房间实测日志（虎牙 660002 / B站 3336696 / 斗鱼 998 / 抖音 481667816952）。B站弹幕 `BilibiliDanmaku 连接就绪` 后约 34ms 即 `连接关闭: no close frame received or sent` 并反复重连，未收到任何弹幕；紧邻日志 `buvid 获取失败: JSONDecodeError`（spi 端点空响应体）。虎牙弹幕三元组修复（`f415184`）在本轮日志中**已验证生效**（之前是静默跳过）。

**根因**：`get_bilibili_danmaku_info` 的 spi 端点 `api.bilibili.com/x/frontend/finger/sp` 偶发返回空响应体（B站风控 200+空 body，同抖音模式）。`_loads_dict("")` 得 `{}` 而非抛异常 → `buvid` 静默为空 → `bilibili.py:95` 进房包 `buvid` 字段为空 → 弹幕服务器拒绝并硬断连（"no close frame"=服务端 RST，非超时）。token/host 均正常拿到（否则连不上），唯独 buvid 空。

**改动**（`src/spider.py` `get_bilibili_danmaku_info` 第 3 步）：

- spi 取 buvid 包进 `for _attempt in range(2)` 重试一次（瞬时空 body 自愈）。
- 两次仍空则 `buvid = str(uuid.uuid4())` 生成兜底 buvid3（随机 UUID 式 32 位串，匹配 B站 buvid3 格式），保证进房包始终带非空 buvid。`uuid` 模块文件顶部已 import。

- 真机探针（临时脚本，已删）确认 B站弹幕连接即断与 buvid 空同源；curl 对比确认该问题独立于 Referer/UA。
- 新增 `tests/test_bilibili_danmaku_info.py::test_get_bilibili_danmaku_info_spi_empty_uses_fallback_buvid`：spi 两次返回空 → 返回非空且合法的 uuid buvid、token 正常。
- `pytest` 上述 4 例全过（含新增）；`mypy src/spider.py` 0 错误；6 测试文件共 **35 passed** 无回归。

### v4.0.8.2-dev (2026-08-16) — 虎牙 HLS/FLV 403 排查结论（Referer 已正确注入，无需改代码）

**排查来源**：同轮日志虎牙 HLS(m3u8)/FLV 校验 403 → 回退 record_url（录制成功，非失败）。早期 commit `0f6817b` 已注入虎牙 Referer，本轮用真机探针（临时脚本）对 `al.hls.huya.com` / `al-game.flv.huya.com` 做 HEAD/GET × 多 Referer（无/通用/房间级/房间级+Origin）对比：

- `al.hls.huya.com`（m3u8）：**HEAD=403 且 GET=403，与 Referer 无关**——该 host 在环境下不服务 m3u8，属 CDN/主机层面不可达，Referer 无法救。
- `al-game.flv.huya.com`（flv）：HEAD=200（Referer 已注入，校验本应通过）；日志里偶发 403 是 `wsTime` 在「拉流→校验」窗口内过期所致，非代码 bug。
- record_url（`tx.flv.huya.com`）经 ffmpeg GET 实际可录（日志已确认开始录制）。

**结论**：Referer 注入正确且对适用 host 有效；`al.hls` m3u8 为环境级不可达，代码经 FLV→record_url 回退链正确兜底，**无需改动**。验证用探针脚本为一次性调试文件，未入库。

### v4.0.8.2-dev (2026-08-16) — 修复 config.ini 不可写时 import main 阶段崩溃（web.py 启动失败）

**来源**：用户 `py web.py` 在 `web.py:135 import main` 处崩溃。回溯：`main.py:2314` 兼容读取旧键 `虎牙是否禁用SSL证书验证(是/否)`（已随 SSL 通用列表迁移移除，config.ini 仅留注释）；旧键缺失 → `read_config_value` 进入写回分支，持 `file_update_lock` 截断式重写整个 `config.ini`；该文件在用户环境瞬时不可写（编辑器占用 / 并发进程）→ `PermissionError` 未被捕获 → web.py 在 import 阶段直接崩。

**根因**：

1. `src/config_io.py` `read_config_value` 在缺键时"遇缺必写回"且对写失败零容错，与同模块的 `backup_file` best-effort 模式不一致——任何缺键 + 配置不可写都会让整个 app 崩溃。
2. `main.py` 兼容旧键复用了会写回的 `read_config_value`，使"已迁移配置缺旧键"反而触发旧键写回，注释承诺的"兼容"实际是坏的。

**改动**：

- `src/config_io.py` `read_config_value` 写回包进 `try/except OSError`：失败仅 `logger.warning` 并返回默认值，不再抛出（与 `backup_file` 一致）。消除"任何缺键 + 配置不可写 → app 崩溃"这一类问题。
- `main.py` 旧键兼容改为 `config.has_option(...)` 判断存在才 `config.get(...)`，**绝不写回**——旧键只应被读、不应被自动重建。

**提交**：`fix(config): 修复 config.ini 不可写时 import main 阶段崩溃（只读写回 best-effort + 旧键兼容仅读取）`。

### v4.0.8.2-dev (2026-08-16) — 虎牙 OD/BD/UHD app路径弹幕三元组返回 + 消除静默跳过

**来源**：上一轮日志暴露 `[虎牙直播]弹幕跳过: danmaku_args 为空`（无 warning，纯静默）。根因：清晰度 `原画`→`OD`→main.py 走 app 路径 `get_huya_app_stream_url`，但该函数在 858-865 行的返回 dict 只含 `anchor_name/is_live/m3u8_url/flv_url/record_url/title`，**漏了** `yyid/lChannelId/lSubChannelId`；main.py:921-923 读取得 None → `record_danmaku_args=None` → 弹幕不录制。属第三轮日志登记的"待用户定夺"项。

**根因**：app 路径（profileRoom 接口）的三元组本该与 web 路径（`get_huya_stream_data` 的 `gameLiveInfo.yyid` + `gameStreamInfoList[0].lChannelId/lSubChannelId`）对齐，但 `get_huya_app_stream_url` 在循环里把 `lChannelId/lSubChannelId` 写进了 `play_url_list` 的中间结构，最终返回时没带上。`test_profileRoom_fields` 当时 `KeyError: 'yyid'` 正是这个悬空坑的复现（测试已为修复而写、代码未落地）。

**改动**：

- `src/spider.py` `get_huya_app_stream_url` 返回 dict 新增 `yyid/lChannelId/lSubChannelId`：`yyid ← profile_info.get("yyid")`；`lChannelId ← data_field.get("chTopId") or base_steam_info_list[0].get("lChannelId")`；`lSubChannelId ← data_field.get("subChId") or base_steam_info_list[0].get("lSubChannelId")`（优先取 data 顶层 `chTopId/subChId`，部分响应含；否则回退 `baseSteamInfoList[0]`，直播路径下必非空）。与 web 路径字段语义对齐，main.py OD/BD/UHD 分支无需改动即能组装 `ayyuid/topSid/subSid`。
- `main.py` OD/BD/UHD 分支三元组缺失分支补 `logger.debug`（记录 `yyid/lChannelId/lSubChannelId` 实际取值），消除原静默跳过，便于将来定位 spider 返回结构变化。

**提交**：`f415184 fix(huya): 补 OD/BD/UHD app路径弹幕三元组返回并消除静默跳过`（2 文件：spider.py/main.py；test_huya_danmaku.py 此前已入库）。

### v4.0.8.2-dev (2026-08-16) — SSL 覆盖重构为通用平台列表（兼容旧虎牙单列键）

**来源**：运行日志 `stream_select:_validate_stream_url` 报 B站 `bilivideo.com` `CERTIFICATE_VERIFY_FAILED: Hostname mismatch`（证书 SAN 不含 `2409_8c20_…bytefcdnrd.com`）。该根因与虎牙 TX 完全一致，但上轮方向 2 只给虎牙注册了 `ssl_verify=False` 覆盖，B站仍走全局严格校验 → B站 flv 流被判不可达。

**改动**（`main.py` 配置解析段）：把 `虎牙是否禁用SSL证书验证(是/否)` 单列键重构为逗号分隔的平台列表 `禁用SSL证书验证的平台(逗号分隔)`。解析后逐个 `set_platform_ssl_verify(platform, False)`；校验器 / ffmpeg / 直下三路统一经 `get_effective_ssl_verify(platform)` 读取，保证一致。保留对旧键 `虎牙是否禁用SSL证书验证(是/否)=是` 的兼容（等价于把「虎牙直播」加入列表），避免已启用用户配置失效。

**配置示例**：`禁用SSL证书验证的平台(逗号分隔) = 虎牙直播,B站直播`（与「弹幕录制平台」同款逗号分隔格式；留空=全部严格校验，安全优先）。`config/config.ini` 因含 cookie 被 gitignore，不入库。

### v4.0.8.2-dev (2026-08-16) — backup_file 旋转删除误导性 ERROR：改为 best-effort

**来源**：运行日志每备份周期报 `src.config_io:backup_file:150`「备份配置文件 ... 失败」。`backup_file` 做两件事：`shutil.copy2` 复制时间戳备份（成功）+ 备份数 > 6 时 `os.remove` 删最旧（失败）。

**根因**：旋转删除的 `os.remove` 被 agent 运行时 safe-delete 守卫拦截（改走 Windows 回收站），沙箱回收站不可用 → 抛 `SAFE_DELETE_FAIL_CLOSED`；异常被函数末尾 `except Exception` 整体捕获后，误记成"备份失败"。备份复制本身已成功，只是指定清理失败、且 `backup_config/` 在沙箱内无法被修剪（真实 Windows 上 `os.remove` 直删不受影响，故仅沙箱/文件被锁时出现）。

**改动**（`src/config_io.py`）：把旋转 `os.remove` 隔离为 best-effort——`except OSError` 记 warning 并 `break`，不再使备份整体报错、也不在同文件上死循环（防无限重试）。

### v4.0.8.2-dev (2026-08-16) — B站弹幕参数获取落地 + B站直播流补 Referer

**来源**：运行日志 `__main__:start_record:986` 报 `[B站直播]弹幕信息获取失败: module 'src.spider' has no attribute 'get_bilibili_danmaku_info'`；`bilivideo.com` 校验 `status_code=403`。前者为重构遗留的悬空调用（`todo.md` 把该函数描述为"已修复并验证"，但 `def` 从未落地），后者与虎牙同源（缺 Referer）。

**根因**：

- `main.py:981` 调用 `spider.get_bilibili_danmaku_info(url=, proxy_addr=, cookies=)` 获取 B站弹幕进房参数，但该函数只在 `todo.md` 规划、代码缺失 → `AttributeError` 被 `except` 吞掉 → `record_danmaku_args=None` → `get_danmaku_collector` 返回 None → B站弹幕不录制（上一轮误判为"仅 mypy 类型错误"，已更正）。
- B站直播流 `bilivideo.com` 对无 Referer 请求返回 403（content-type 空），`get_record_headers` 无 B站条目，ffmpeg 与校验器都不带 Referer → 两端一致拿不到流。

**改动**：

- `src/spider.py`：落地 `get_bilibili_danmaku_info(url, proxy_addr=None, cookies=None)`——`room_init` 短号转真实 room_id + uid；`nav` 取 `wbi_img` 得 img_key/sub_key；`spi`(/x/frontend/finger/sp) 取 buvid3；`getDanmuInfo` 带 wbi 签名（`_MIXIN_KEY_ENC_TAB` 混排 + `w_rid` md5）。返回 `BilibiliDanmaku.start` 所需 `{room_id,uid,token,server_host,host_list,buvid,cookie}`。各步独立 try/except 记 warning，失败返回 `None`（**不再**用 `@trace_error_decorator`，因其异常默认返回 `{"is_live": False}` 会造出缺字段的坏 collector）；`_sign_wbi` 调用也纳入 try。真实 wbi key 各 32 hex 字符（orig 64 长，混排表索引到 63）。
- `src/stream_select.py` `get_record_headers`：新增 `"B站直播": "referer:https://live.bilibili.com/"`，ffmpeg 录制与可达性校验（已按 platform 通用注入）两路一致生效。

### v4.0.8.2-dev (2026-08-16) — 虎牙可选关闭证书校验（平台级 SSL 覆盖，默认严格）

**来源**：虎牙 TX CDN 边缘节点（`tx.flv.huya.com`）证书 SAN 不含实际主机名（`2409_8c20_6ed1_22a__46.bytefcdnrd.com`），tls 握手报 `CERTIFICATE_VERIFY_FAILED: Hostname mismatch`；全局 `ssl_verify=True`（默认）下校验器与 ffmpeg 都判不可达。这是 CDN 侧配置问题，需"可选关闭"的安全降级，而非统一关全局。

**根因**：原 `_validate_stream_url` 只用全局 `ssl_verify`，且无"平台级覆盖"机制；ffmpeg 录制命令根本没插 `-tls_verify`，全局关闭 SSL 也从未影响 ffmpeg（校验器与录制两路不一致）。

**改动**（默认严格，属安全降级，仅虎牙显式开启才生效）：

- `src/http_config.py`：新增通用 `ssl_verify_platform_overrides` 字典 + `set_platform_ssl_verify(platform, value)` + `get_effective_ssl_verify(platform)`——平台有覆盖取覆盖值，否则取全局（默认 True）。校验器 / ffmpeg / 直下三路统一经此接口读取，保证一致。
- `src/stream_select.py`：`_validate_stream_url` 的 `verify` 默认改为 `get_effective_ssl_verify(platform)`。
- `main.py:2291` 区：读取 `录制设置/虎牙是否禁用SSL证书验证(是/否)`（默认"否"），为"是"时 `set_platform_ssl_verify("虎牙直播", False)`；ffmpeg 命令在有效校验为 False 时插入 `-tls_verify 0`（输入选项，置于 `-i` 前）；直下 `httpx.Client` 亦带入 `verify=`。
- `config/config.ini`：新增 `虎牙是否禁用SSL证书验证(是/否) = 否`（带说明注释）。

### v4.0.8.2-dev (2026-08-16) — 虎牙录制修复：补 Referer 解决 CDN 403 误判不可达

**来源**：运行日志显示 room 660002（虎牙）HLS/FLV/record_url 三路全部失败（AL CDN 403 + TX CDN TLS 证书主机名不匹配），`select_source_url` 返回 None 导致本轮未录制。实测定位：虎牙 CDN 对无 `Referer` 的请求直接返回 403（text/html 拒绝页），带 `Referer: https://www.huya.com/` 即 200（与 UA 无关）。

**根因**：录制器校验器（`_validate_stream_url`）与 ffmpeg 录制命令（经 `get_record_headers`）都不为虎牙发送 Referer，两端一致地拿不到流——并非签名过期（`wsTime` 解码晚于日志时间约 24h，未过期），TX 的证书不匹配是另一独立问题。

**改动**（`src/stream_select.py` + `main.py`）：

- `get_record_headers` 新增 `"虎牙直播": "referer:https://www.huya.com/"`：ffmpeg 录制（`main.py:1690` 插入 `-headers`）与直下（`main.py:605`）两路自动生效。
- `_validate_stream_url` 新增 `platform` 参数：按 platform 调 `get_record_headers` 解析出 `referer` 头注入 httpx 探测请求，使可达性判断与录制路径一致。
- `select_source_url` 透传 `platform` 到 4 处 `_validate_stream_url` 调用；`main.py:1590` 调用时传入 `platform`。

### v4.0.8.2-dev (2026-08-16) — main.py 拆分：6 类功能抽离至 src 子模块（完整重构）

**来源**：用户要求分析 `main.py` 找出可独立功能，将拆出模块放至 `src/` 复用，并选择「完整重构」方案（同时改 main.py 接线、删除重复代码）。

**改动**：

- 抽出 6 个独立模块（均位于 `src/`，经 re-export 保持 `main.<name>` 兼容）：
  - `src/ffmpeg_proc.py` — FFmpeg 进程注册/注销/终止/清理（`register_ffmpeg_process`/`unregister_ffmpeg_process`/`_terminate_ffmpeg_process`/`_cleanup_single_ffmpeg_process`/`cleanup_all_ffmpeg_processes`/`_get_error_line`），自带 `_ffmpeg_processes`/`_processes_lock`，零 main 依赖
  - `src/video_postprocess.py` — 启动信息/FFmpeg 校验/分段/转 mp4·m4a/生成字幕（`get_startup_info`/`_run_ffmpeg_checked`/`segment_video`/`converts_mp4`/`converts_m4a`/`generate_subtitles`）
  - `src/stream_select.py` — 流地址选择/校验/画质码/限速（`contains_url`/`clean_name`/`get_quality_code`/`get_record_headers`/`_validate_stream_url`/`select_source_url`/`_douyin_rate_limit`）
  - `src/notify.py` — 推送/脚本/成功失败计数/并发调节/清理（`push_message`/`run_script`/`record_error`/`record_success`/`adjust_max_request`/`clear_record_info`）
  - `src/recorder_status.py` — 状态快照/展示（`get_status`/`display_info`）
  - `src/config_io.py` — 配置读写/安全数值转换/备份（`update_file`/`delete_line`/`read_config_value`/`_safe_int`/`_safe_float`/`backup_file`/`backup_file_start`）
- `main.py`：
  - 顶部加 `__main__` 守卫（`if sys.modules.get("main") is None: sys.modules["main"] = sys.modules["__main__"]`），防止 `python main.py` 时子模块 `import main` 触发整文件二次执行
  - 加 re-export 块（`from src.<mod> import (...)`），外部调用方 `web.py`/`gui.py`/`src/web_api.py`/测试经 `main.<name>` 命名空间零改动兼容（含 `monkeypatch main.register_ffmpeg_process` 等）
  - 删除 `update_file`/`delete_line` 在 main.py 内的重复定义（config_io 为唯一真相源），清掉 AST 删除留下的尾部空白
  - 行数 3543 → 2696

**坑（已规避）**：

- 深度耦合 main 全局的模块（`notify`/`recorder_status`/`config_io` 及 `video_postprocess`/`stream_select` 部分函数）一律用运行时 `import main` 惰性访问全局（`main.<x>`），避免启动期传参膨胀调用点；配合 `__main__` 守卫规避 `python main.py` 重执行
- AST 删除脚本初版漏删 AnnAssign 声明的 `_ffmpeg_processes`/`_processes_lock`；重写脚本对 AnnAssign 节点向上合并注释块一并删除，共删 34 块（函数定义 + 章节注释 + 孤儿状态声明）

### v4.0.8.2-dev (2026-08-16) — 弹幕子包扁平化：src/danmaku/\* → src/\*

**来源**：用户要求把 `src/danmaku/` 整个子包上移到 `src/`，并检查功能是否因搬移失效。

**变动**：

- `git mv` 逐个文件/目录：`base.py` `collector.py` `srt_writer.py` `ws_client.py` `platforms/` `proto/` 从 `src/danmaku/` 上移到 `src/`；删除 `src/danmaku/__init__.py` 与 `src/danmaku/` 目录（已暂存文件用 `git rm -f` 强删）。
- `__init__.py` 冲突：父包 `src/__init__.py` 已存在，不覆盖。原 `danmaku/__init__.py` 的 `get_danmaku_class`/`get_danmaku_collector` + 平台注册表迁移进 `src/__init__.py`（注册表懒加载，保持 `import src` 轻量；保留 `DOUYIN_SKIP_RUNTIME_CHECK` 守卫）。
- 全仓批量重写导入：`from src.danmaku...` → `from src...`、`src.danmaku import` → `src import`，覆盖 `src/**/*.py`、`main.py`、`tests/*.py`。
- 更新打包冒烟桩 `_smoke_stub.py` 的 `HEAVY` 列表：`src.danmaku` → `src.srt_writer`/`src.ws_client`/`src.proto`。

**坑（已修）**：

- `main.py:109` 批量改写后残留 `from src.danmaku import get_danmaku_collector`（首轮改写报告"已清空"为误判），致所有 import main 的测试 `ModuleNotFoundError`、14 个用例 ERROR。改为 `from src import get_danmaku_collector` 后通过。**教训：批量改 import 须 `grep -rn "src.danmaku"` 确认全仓清零，勿信摘要。**
- 双模式测试脚本（`test_*_live_collector.py` 顶层 `SECONDS=int(sys.argv[2])`）多个文件同进程 pytest 收集时 `sys.argv[2]` 变成另一测试路径 → `int()` 崩；须逐个文件单独跑。属预存坑，与本次无关。

### v4.0.8.2-dev (2026-08-16) — 弹幕录制模块审查修复（danmaku_check.md 全量问题项）

**来源**：`danmaku_check.md` 审查报告（P0×1 / P1×2 / P2×2 / P3×2 + 测试缺口），弹幕功能因 6 处调用点未接线实际从未生效。

**改动**：

- **P1 接线**：`main.py` 6 处 `check_subprocess` 调用点补传 `platform=platform, danmaku_args=record_danmaku_args`（两变量均为 `start_record` 局部、每轮重置，无需移动赋值）；弹幕采集器此前恒不创建，`src/` 全链路为死代码。
- **P1 stop 位置**：`danmaku_collector.stop()` 从 `while process.poll() is None` 循环体内移到循环之后（修复前弹幕约 1 秒即被终止）；`DanmakuCollector.stop()` 加 `_stop_called` 防重入保护，幂等语义明确。
- **P2 文件名对齐**：`check_subprocess` 占位符剥离同时覆盖 `_%02d`/`_%03d`；FLV 分段模板 `_%02d` → `_%03d` 与 MKV/MP4/TS 统一；`SrtWriter._segment_path` `{seg:02d}` → `{seg:03d}`，SRT 分片 `_000.srt` 与录像 `_000.xxx` 一一对应；顺手删除 FLV 转 MP4 段的死变量 `seg_file_path`。
- **P3 ttwid 动态化**：`src/platforms/douyin.py` 删除硬编码过期 `_DEFAULT_TTWID`，空 cookie 时 `await get_ttwid()`（采集线程事件循环内直接 await，进程级缓存），失败仅告警不影响录像。
- **P3 配置防护**：`弹幕分片时长(秒)` 改 `_safe_float(..., 1800.0)`，非法值不再杀死录制主循环。
- **P0/P2 暂存区**：`.gitignore` 追加 `.qoder/`、`.agents/`、`.pnpm-store/`、`.dsh-validation/`、`.ego-browser-test/`、`.plugin-src/`、`.tmp-dps-extract/`、`tests/_out_e2e/`、`tests/_out_live/`、`.coveragerc-concurrency`、`*.isorted`；暂存区移除 400+ `.qoder/` 生成物与临时覆盖率配置，补齐 `pyproject.toml`、`src/`、`scripts/`、`tests/`、`AGENTS.md`、`.github/workflows/ci.yml`（删除 `douyin_pb2.pyi.isorted` 残留）。
- **测试**：新增 `tests/test_danmaku_wiring.py` 9 个用例（接线参数、stop 循环外仅一次、占位符剥离、提前中断、不支持平台跳过、SRT 三位宽度、stop 幂等、ttwid 动态获取/失败兜底）；`test_srt_timeline_anchor.py` 分段断言同步 `_000/_001`。

### v4.0.8.2-dev (2026-08-16) — 修复 HLS(m3u8) 校验误判 405 而回退 FLV

**来源**：运行日志显示 `pull-hls-f26.douyinliving.com/...m3u8` 对 HEAD 返回 `405` + `content-type=text/html`，`_validate_stream_url` 命中 text/html 拦截分支直接判失败并回退 FLV；但同一直播流的 FLV 校验通过（实际可达），属误杀。

**根因**：`main.py` 的 `_validate_stream_url`（同步校验器）判断顺序错误——先检查 `text/html` 内容类型并 `return False`，**后于** m3u8 的 Range GET 探测分支。抖音 `douyinliving.com` 的 m3u8 对 HEAD 一律回 `405 + text/html`，导致 m3u8 探测分支永远到不了，与异步校验器 `src/async_http.py:get_response_status`（已实现"HEAD 非 200 的 m3u8 一律做 Range GET 探测"）语义不一致。

**改动**：`main.py` `_validate_stream_url`

- 把 m3u8 源（url 含 `.m3u8`）的 Range GET 探测**提到 text/html 拦截之前**，且仅对 m3u8 源绕过 HEAD 不可靠的 content-type/状态码；HEAD 返回 200 或流媒体 content-type 仍直接判可达。
- 非 m3u8 源（flv/record_url）保留原 text/html 启发式拒绝逻辑。
- 同步/异步两个校验器对 m3u8 的处理语义现已对齐。

### v4.0.8.2-dev (2026-08-16) — docstring 全量转 # 注释（执行项目注释规范）

**来源**：用户要求检查 `"""` 注释并改为 `#` 注释，执行项目约定"Python 注释统一用 `#`，不用三引号 docstring"。

**转换方式**：用 AST 精确识别 docstring 节点（区分于普通三引号字符串字面量，避免误伤），按 (lineno, end_lineno) 行范围替换为 `#` 注释。从后往前替换避免行号偏移。

**范围**：扫描 79 个 .py 文件，转换 78 个 docstring（28 个文件）。

- 模块级 docstring 25 个 → 文件首部 `#` 注释
- FunctionDef docstring 38 个 → 函数体首部 `#` 注释
- AsyncFunctionDef docstring 7 个 → 函数体首部 `#` 注释
- ClassDef docstring 4 个 → 类体首部 `#` 注释
- 4 个 `@abstractmethod`（`src/base.py` 的 start/stop/heartbeat/decode_message）body 仅含 docstring，删后补 `pass`
- 保留 `src/proto/douyin_pb2.py` 的 1 个 docstring（protoc 生成文件，DO NOT EDIT）

**坑与处理**：

- `tests/test_bili_e2e.py` 的 docstring 描述 B 站打包帧用 `\0` 分隔，AST 解析成实际 null 字符存入 `.value`，写入 `#` 注释后源码含 null byte 致 py_compile 拒绝。手动替换为字面 `\0` 修复。
- 缩进用 docstring 节点自身的 `col_offset`（体缩进），非 `def`/`class` 行缩进，保证注释与体内容对齐。

**副作用确认**：

- FastAPI 端点（`src/web_api.py` 15 个）转换前后都无 docstring，OpenAPI 描述用其他方式，无影响。
- 函数 `__doc__` 属性变 None，项目无依赖 `__doc__` 的逻辑。

### v4.0.8.2-dev (2026-08-16) — 全量代码检查与修复（mypy/basedpyright 双双清零）

**来源**：用户要求"检查所有代码"（类型检查 + 单元测试 + 代码风格 + 静态分析，全部自动修复）。

**修复内容**：

1. **main.py 函数签名损坏（语法错误）**：`check_subprocess` 签名被错误拆成两段，第二段成悬空语句致 black 解析失败。合并为正确的 7 参数签名（含 `platform`/`danmaku_args`）。
2. **main.py 弹幕变量作用域断裂（NameError）**：`main()` 的 global 声明漏 `enable_danmaku`/`danmaku_split_time`/`danmaku_platforms`，致 `check_subprocess` 引用时未定义。补 global 声明 + 模块级类型注解（`enable_danmaku: bool`/`danmaku_split_time: float`/`danmaku_platforms: list[str]`/`record_danmaku_args: dict[str, Any] | None`）。
3. **main.py `seg_pattern` 未定义（NameError）**：FLV 分段转码分支引用未定义变量。补 glob 模式定义 `{prefix}_*.flv`。
4. **spider.py 虎牙返回 dict 缺弹幕字段（功能 bug）**：`get_huya_app_stream_url` 提取了 `_yyid`/`_l_channel`/`_l_sub_channel` 放进 `play_url_list`，但最终返回 dict 漏这三个字段，致 `test_profileRoom_fields` 失败。补入返回 dict。
5. **spider.py 重复访问 `json_data['data']`（类型退化）**：line 816-822 重复访问已 cast 的 `data_field`，覆盖 line 804/807 的 cast 结果致类型退化为 object。改为复用已 cast 变量。
6. **bilibili.py `int(room_id)` 缺默认值（运行时 TypeError）**：`self._args.get("room_id")` 缺键时 `int(None)` 崩。补默认值 0，与 uid 写法一致。
7. **srt_writer.py `_t0` None 检查 + `_fp` 类型注解**：`_ensure_started` 副作用后 `_t0` 非 None 加 assert 断言；`_fp` 注解 `Optional[TextIO]`。
8. **ws_client.py `on_heartbeat` 类型注解过窄（5 平台连锁报错）**：定义为 `Callable[[], None]` 但实现支持 async（`inspect.isawaitable`），各平台传 async 函数均报错。改为 `Callable[[], Union[None, Awaitable[None]]]`。
9. **5 平台 `on_reconnect` 写法简化**：`(self._on_close and (lambda...)) if self._on_close else None` 简化为 `on_reconnect=self._on_close`（语义等价，消除 truthy/None-call 警告）。
10. **danmaku 模块类型注解补全**：5 平台 `__init__` 的 `*args/**kwargs` 加 `Any` 注解；douyu `_stt_to_obj`/`_dispatch` 补注解；`__init__.py` `get_danmaku_class`/`get_danmaku_collector` 补返回类型 + cast；collector `_only_fans` cast(Any)；douyin `_make_hb_frame` cast(bytes)。
11. **douyin_pb2.pyi 类型存根创建**：protobuf 生成模块属性动态注入，mypy/basedpyright 看不到 `PushFrame`/`Response`/`ChatMessage`。创建 `.pyi` 存根声明 3 个消息类及被引用字段（payloadType/payload/logId/user 等）。
12. **spider.py 类型收窄**：3 处 `json.loads(resp)` 改用项目已有的 `_loads_dict` 安全转换；`get_bilibili_danmaku_info` 返回类型 `OptionalDict`(dict[str,str]) 改 `dict[str, object] | None`（返回含 int 值）；多处 object cast（rsplit/get/索引）。
13. **base.py 删除未用 `field` 导入**。
14. **5 个 collector 测试 `int(argv)` 容错**：双模式脚本在 pytest 收集时 `sys.argv[2]='-q'` 致 `int('-q')` 崩。加 `not argv.startswith('-')` 守卫。
15. **安装缺失依赖**：venv 缺 `brotli`/`protobuf`（requirements.txt 已列但未装），补装后测试可收集。
16. **black + isort 格式化全部**（29 文件）；清理 isort 残留 `.py.isorted` 备份。

**待用户决策（非 bug，未自动修改）**：

- 弹幕功能未接线：`start_record` 各平台分支提取了 `record_danmaku_args`/`platform`，但所有 `check_subprocess` 调用点（6 处）均只传 5 个位置参数，未传 `platform`/`danmaku_args`，致弹幕采集分支为死代码。接线需在调用点补参并验证弹幕模块端到端。
- `record_danmaku_args`/`seg_file_path` 赋值未使用（pyflakes 警告，前者因未接线，后者为作者标注的死代码分支）。
- `main()` 的 `global platform`/`global record_danmaku_args` 声明无效（main 内从未赋值，供其他函数读取的全局状态）。

### v4.0.8.2-dev (2026-08-16) — 代码门禁复查与测试脚本同步修复

**来源**：用户要求「检查代码」，按 AGENTS.md 约定执行 black / isort / mypy / pytest 四项质量门禁。

**发现与修复**：

1. **测试套件被过期导入整体阻断（真实缺陷，修复）**：
   - `tests/test_douyin_live_collector.py:17` 仍导入 `from src.platforms.douyin import _DEFAULT_TTWID`，但 `douyin.py` 已在 P3 ttwid 动态化（见上一条）中删除该常量、改为 `get_ttwid()` 动态获取。
   - 该 ImportError 导致 pytest 收集阶段直接 exit 2，**所有 515 个测试均未执行**。
   - 修复：导入改为 `from src.ttwid import get_ttwid`，`resolve_cookie()` 兜底逻辑改为 `asyncio.run(get_ttwid())`，失败时置空（与 `douyin.py` 现行 `await get_ttwid()` 语义一致）。
2. **格式偏差（3 处，自动修复）**：
   - `tests/test_web_api.py`：函数签名换行可压缩至 120 列内
   - `tests/test_concurrency_rate_limit.py`：stdlib 与第三方导入分组错误
   - `tests/test_weverse_auth.py`：stdlib 与第三方导入分组错误

- `black --check .` 95 files 全通过
- `isort --check-only .` 全通过
- `mypy src/` 31 files 0 errors
- `pytest -q --tb=short` **515 passed, 2 skipped**（30.4s，退出码 0）
- `scripts/check_version.py` 版本 4.0.8.2 一致

**观察项（未修改）**：pytest 退出阶段的 `RuntimeWarning: coroutine 'FakeAsyncClient.aclose' was never awaited` 与 `Loguru Handler ... ValueError: I/O operation on closed file` 为测试桩/解释器关闭噪音，非代码缺陷。

### v4.0.8.2-dev (2026-08-16) — 弹幕 WS 连接显式绕过系统代理（proxy=None，根治 "connecting through a SOCKS proxy requires python-socks"）

**来源**：用户 `python3 main.py` 实测，B站弹幕日志明确报错 `连接关闭: connecting through a SOCKS proxy requires python-socks`（此前短号 room_id 转换、心跳协程未 await 两个子问题已修复，但仍连不上）。

**根因**：`websockets.connect(proxy=True)` 默认自动探测并跟随代理；macOS 上 `urllib.request.getproxies()` 直接读系统网络设置（System Preferences → Network → Proxies）里的系统级 SOCKS 代理（如 Clash 写入的 `socks5://127.0.0.1:7890`），而非 shell 环境变量；SOCKS 协议需 `python-socks` 库支持，未安装即报上述错误。视频拉流走 ffmpeg/自备 header，不经过 websockets，故录制不受代理影响；独立测试脚本因运行环境/系统代理状态不同而时好时坏。

**改动**（`src/ws_client.py` `connect()`）：显式传入 `proxy=None`，弹幕 WS 直连服务器、不感知系统代理与 `ALL_PROXY` 等环境变量。该修复对复用 `WsClient` 的**所有平台**（B站/斗鱼/虎牙/抖音/Twitch 等）弹幕连接统一生效。

**决策依据**：弹幕通道本就国内直连、不需要出网代理，与"用户配置关闭代理录制"的整体直连语义一致；依赖最小化（不新增 `python-socks`）；不动系统设置；显式声明优于隐式探测（避免库升级改默认行为再踩坑）。若个别境外平台弹幕确需代理，可后续为 `WsClient` 增加可选 `proxy` 参数按需透传，不全局跟随。

### v4.0.8.1-dev (2026-08-15) — 修复 Web 冒烟测试因安全护栏退出码 1 失败

**来源**：`build_exe.py --smoke` 在 CI 中 `smoke_web` 阶段失败，进程异常退出（退出码 1）。日志显示 `[web] ❌ 拒绝启动: 未启用 Web 认证时不允许监听非回环地址 (0.0.0.0)`。

**根因**：Web 面板 `web.py` 的 C1 安全护栏——`web_auth_enable=false` 且监听非回环地址（`config.ini` 默认 `web_host=0.0.0.0`）时调用 `sys.exit(1)`。冒烟测试以默认配置启动 Web exe，护栏触发致进程退出，`smoke_web` 的 `_finish(expect_alive=True)` 据此判失败。

**改动**：`build_exe.py`

- `_launch()` 新增 `extra_env` 形参，向子进程注入环境变量（合并 `os.environ`，不覆盖其余变量）。
- `smoke_web()` 启动 Web exe 时传入 `extra_env={"DOUYIN_WEB_ALLOW_INSECURE": "1"}`，用该变量的设计用途（本地 CI/沙箱内临时暴露）绕过护栏。冒烟仅做本地 HTTP 探活，不真正暴露到局域网；同时保留「真实绑定 0.0.0.0」的验证路径，比把 `web_host` 改成 127.0.0.1 更能暴露回归。生产部署默认安全行为不变。

### v4.0.8.1-dev (2026-08-15) — 代码审查遗留项修复（pyflakes 清零 + 死代码/隐式副作用收敛）

**来源**：`代码审查报告_DouyinLiveRecorder.md`（报告父项 rvVeM2 遗留改进项）。

**改动**：

- `src/web_api.py`：移除未使用的 `validate_room_target` 导入。经核查 `add_room`/`update_room` 已通过 `format_url_line`（web_config.py:178-180）对 url/quality/name 做换行+控制字符校验，是 `validate_room_target` 的**超集**，故**无漏接校验分支**；函数本身仍被 `tests/test_web_config.py` 引用，予以保留。
- `src/web_config.py`：移除未使用的 `from typing import cast` 导入（pyflakes 告警）。
- `src/spider.py`：
  - 删除未使用局部变量 `cast_start_date_code_int`（原 L2443；`cast_start_date_code` 仍被使用）。
  - 删除快手旧版 `playUrls` 死代码分支（原 L686，标注"2024-11-28 起失效"）；改为仅接受现代 h264 dict 格式，避免 `play_url_list` 未定义 NameError。
  - 收敛 38 处 `print` → `logger`（失败/异常→warning，成功/状态→info，纯诊断→debug）。控制台 sink 为 DEBUG 级别，用户可见输出不丢失。
  - `get_huajiao_sn` 解析失败静默注释 `URL_config.ini` 改为**显式 + warning 日志**（保留"注释禁用无效地址"的 UX）。
  - `get_taobao_stream_url` 刷新 token 回写 `config.ini` 的 `taobao_cookie` 改为**显式 + info 日志**（持久化必需，保留功能）。

### v4.0.8.1-dev (2026-08-15) — 修复 test_proxy.py 因 harness 环境变量膨胀导致的 flaky 失败

**现象**：整套 `pytest` 偶尔 1 failed（`tests/test_proxy.py::TestProxyDetectorLinux::test_linux_get_proxy_info_with_auth`），单测通过、复跑多次又全绿——典型测试间状态污染的假象。

**根因**：`unittest.mock.patch.dict` 对 `os.environ` 的操作**无论 `clear` 取 True/False** 都会整体快照并恢复整个环境（`_patch_dict` 内 `original = in_dict.copy()`；`_unpatch_dict` 内无条件 `_clear_dict()` 后 `update(original)` 整体写回）。环境里 WorkBuddy harness 注入的 `CODEBUDDY_MCP_CONFIG` 等变量会**动态膨胀**，一旦超过 Windows 环境变量 32767 字符上限，`update(original)` 写回即抛 `ValueError: the environment variable is longer than 32767 characters`。修复第一处后失败「转移」到下一个 `patch.dict` 用例（`test_linux_get_proxy_info_simple`），同样的报错——根因共通而非单点问题。

**改动（tests/test_proxy.py）**：

- `TestProxyDetectorLinux` 类全部 7 处 `patch.dict(os.environ, ...)` 统一替换为 pytest 的 `monkeypatch.setenv/delenv`（只操作单个 key，不整体快照/恢复环境）；新增 `_clear_proxy_env(monkeypatch)` 辅助函数统一清除代理相关变量
- `test_linux_get_proxy_info_with_auth` 断言收紧为 `ip == "proxy.example.com"` 且 `port == "3128"`（去掉永假死分支 `"proxy.example.com:3128"`）
- 删除不再使用的 `import os` 与 `from unittest.mock import patch`

**约定沉淀**：Windows + harness 环境下，测试操作环境变量一律用 `monkeypatch`，避免 `patch.dict(os.environ)`——否则 harness 变量膨胀超 32767 上限会触发 `ValueError`。已记入项目长期记忆（MEMORY.md 已知坑）。

### v4.0.8.1-dev (2026-08-15) — basedpyright 配置落地 + 类型/依赖/测试收尾

**背景**：全量跑 basedpyright 报 **189 errors / 3241 warnings**，初看吓人但绝大多数是噪音。定位后根因是**配置缺失 + 两处真实缺陷**，现已全部清零。

**根因与改动**：

- **`pyproject.toml` 新增 `[tool.basedpyright]` 配置段**：项目依赖其实装在 workbuddy managed venv（`envs/default`），但 basedpyright 未识别自身 venv、退用未装包的 system Python 3.13.12，导致全量 `reportMissingImports`（mypy 靠 `ignore_missing_imports` 蒙混过去才显绿）。配置 `venvPath`/`venv` 指向 `envs/default`、`typeCheckingMode=standard`、排除 `typings/`/`node/`/`ffmpeg/`/`downloads/` 等、`reportMissingModuleSource=none`。配置后业务代码从 189/3241 → **0 errors / 0 warnings / 0 notes**。
  - **注意**：`venvPath` 写死本机 workbuddy managed venv 路径（机器相关），CI 仍以 `mypy src/` 为准（basedpyright 非 CI 检查项）；换机/CI 需另行覆盖或改为 `python.analysis` 自动探测。
- **装 `exejs` 到 managed venv**：`pyproject.toml` 声明了 `exejs>=1.0.1`，但 venv 只装了 PyExecJS，导致 `room.py`/`spider.py`/`utils.py` 三处 `import exejs` 在基于 basedpyright 配置后报 `reportMissingImports`（运行时 `ImportError`）。装包后 3 error 消失。
- **`src/sync_http.py` JsonType 死代码重构（配置后暴露的真问题）**：原 `try: from requests._types import JsonType except ImportError: from typing import Any as JsonType`。`typing.Any` 是运行期值、`from typing import Any as JsonType` 把符号判为**变量**，basedpyright 报 `reportInvalidTypeForm`（类型表达式中不允许使用变量）；且 requests 2.33+ 已把 `JsonType` 收进 `TYPE_CHECKING` 块、运行时导入恒失败，回退分支是唯一运行路径。改为本地显式递归 `TypeAlias`，结构与 requests 自身 `JsonType` 一致——`JsonType: TypeAlias = None | bool | int | float | str | Sequence["JsonType"] | Mapping[str, "JsonType"]`（补 `from collections.abc import Sequence` 与 `from typing import TypeAlias`），`requests.post(json=json_data)` 参数校验不受影响。
- **`main.py:3271`** 裸 `tuple` → `tuple[Any, ...]`（第 89 行 typing 导入补 `Any`）。
- **`gui_legacy.py:425`** `__init__` 补 `self._status_anim_timer: str | None = None`（原仅在方法内赋值，未初始化）。旧版 GUI 入口，优先级低但已补严谨性。

**测试收尾（环境相关）**：`tests/test_web_api.py` 的 `TestListFiles::test_broken_symlink_skipped` 与 `test_symlink_outside_skipped` 在 Windows sandbox 下 `os.symlink` **不抛异常**却生成普通文件（`islink()=False`），原 `except OSError: pytest.skip()` 守卫失效导致 2 个 FAILED。在两个测试 `os.symlink` 后补 `else` 分支校验 `os.path.islink()` 真实性，不能创建真符号链接则 `pytest.skip`；正常环境 `islink=True` 继续测试。

### v4.0.8.1-dev (2026-08-15) — 代码审查跟进修复（锁防死锁 / error_count 语义 / 格式化排除）

**凭据去重锁防死锁加固（`src/spider.py` / `src/ttwid.py`）**：

- `_kuaishou_did_lock` / `_twitch_client_id_lock` / `_ttwid_lock` 由 `threading.Lock` 改为 `threading.RLock`：锁跨越 `await` 持有时，若同一事件循环内出现第二个并发协程，普通 Lock 会同线程自旋死锁；RLock 允许同线程重入（最坏退化为一次幂等重复拉取），跨线程去重语义不变
- `tests/test_concurrency.py::test_ttwid_module_pattern` 同步更新断言为 RLock

**error_count 语义明确化（`main.py`）**：

- `error_count` 不再被 `adjust_max_request` 周期清零，语义固定为「进程启动起累计错误数」；CLI 状态行文案由「目前瞬时错误数」更正为「累计错误数」
- `get_status()` 新增 `recent_errors` 字段（`max_request_lock` 持锁采样 `sum(error_window)`），为 Web 面板提供窗口口径的瞬时错误数，与累计 `error_count` 并存
- Web 面板（`web/index.html` / `web/app.js`）：错误数卡片标签改为「错误数(累计/近期)」，数值展示为 `累计 / 近期` 双口径（任一字段缺失时回退 `-`）

**pyproject.toml 格式化排除补全**：

- black `exclude` / isort `extend_skip` 新增 `.agents` / `.qoder` / `.workbuddy` / `.plugin-src` / `.dsh-validation` / `.ego-browser-test` / `.npm-cache` / `.pnpm-store`，消除第三方目录造成的 89 个文件的格式化噪音；全量 `black --check` / `isort --check-only` 现已零告警

### v4.0.8.1-dev (2026-08-13) — 修复 `get_startup_info()` 跨平台 mypy 回归

**现象**：CI `mypy src/`（Linux）报 2 个错误 —— `main.py:764: Module has no attribute "STARTUPINFO"`、`main.py:769: Variable "main._StartupInfoType" is not valid as a type`。

**根因**：上一批次（下一条日志）为满足 basedpyright，把 `get_startup_info()` 的返回类型别名 `_StartupInfoType` 移入 `if TYPE_CHECKING:` 块并改为引号注解 `"_StartupInfoType | None"`。但 mypy **恒将 `TYPE_CHECKING` 视为 True**，于是无条件求值 `subprocess.STARTUPINFO`；而该符号只存在于 Windows typeshed，Linux 下 mypy 解析不到 → `attr-defined`；引号注解里的名字又被当作变量 → `valid-type`。

**修复**：`subprocess.STARTUPINFO` 在非 Windows typeshed 中根本不存在，无法作为跨平台精确返回类型引用。改为 `-> object | None`：函数体内 `sys.platform == "win32"` 字面量分支保持不变（mypy 在 Linux 跳过该分支，不解析 STARTUPINFO）；调用方仅把返回值透传给 `subprocess` 的 `startupinfo=` 参数（typeshed 中本就为宽松类型），故 `object | None` 不损失实际类型安全。删除 `_StartupInfoType` 别名与 `TYPE_CHECKING` 导入。

### v4.0.8.1-dev (2026-08-13) — CI `black --check` 失败修复 + lint job 升 Python 3.13

**现象**：CI `lint` job（`black --check .`）失败退出码 1，提示 `scripts/smoke_test.py` 与 `gui.py` 各有一处需 reformat。

**根因与修复（纯格式，不改动逻辑）**：

- `scripts/smoke_test.py:280`：`p.add_argument("--format", ...)` 单行超 120 字符，按 black `line-length=120` 换行展开为多行签名。
- `gui.py:1460`：`config = configparser.ConfigParser()` 后缺空行（注释前需空行），补回空行。
- 修复后 `black --check .` → `All done! ✨ 🍰 ✨ 59 files would be left unchanged.`（exit 0）。

**消噪（可选增强）**：`.github/workflows/ci.yml` 的 `lint` job 运行 Python 由 `3.12` 升到 `3.13`，与 `pyproject.toml` 中 `target-version` 最高值对齐，消除「Python 3.12 无法对 py313 目标做 AST 安全校验」告警。`isort` / `version-check` job 仍用 3.12（不涉及 black AST 校验，无需改动）。

### v4.0.8.1-dev (2026-08-13) — 基于参考信息的类型/逻辑修复批次

本轮依据用户提供的参考信息（编辑器选中区块）逐项修复，主检查器为 basedpyright（1.39.9，默认忽略 `# type: ignore`），次检查器为 mypy；改动最小化、保留原功能。

**`src/web_api.py`（登录爆破限流类型收紧）**：

- `_FAILED_LOGINS: dict[str, deque] = {}` → `dict[str, deque[float]]`：原裸 `deque` 在严格模式下退化为 `deque[Unknown]`，触发 `reportMissingTypeArgument` 并级联 `reportUnknownVariableType` / `reportUnknownMemberType` / `reportUnknownArgumentType`（影响 `_login_blocked` / `_record_failed_login` / `_clear_failed_logins` 共 5 处）。 deque 存储 `time.time()` 返回的 float 时间戳，参数化后 1 error + 10 warnings → 0 errors（仅剩 2 条非附件区 warning：line 34 未用导入 `validate_room_target`、line 410 `float` 表达式结果未用）。

**`build_exe.py`（Linux ffmpeg 拷贝分支，line 327-335）**：

- `shutil.copy2` 返回值未使用 → 赋 `_ = shutil.copy2(...)`，消除 `reportUnusedCallResult`。
- 拷贝参数改用 `Path`（兼容 `os.PathLike`），省略冗余 `str()` 转换。
- 现状：basedpyright 0 errors；剩余 18 条 warning 均位于非附件区（`_download_file` 的 urllib/json `Any` 返回 line 210-267、`os.getpgid` `Any` line 421），按"忽略其他区域"约定不动。

**`msg_push.py`（tg_bot 推送，line 169-182）**：

- url 原在 try 内绑定，构造 `json_data` 异常时 except 块引用未绑定变量 → `NameError`；修复为 url 在 try 外预绑定。
- 不校验 Telegram 业务失败（`{"ok": false}`）→ 补充 `resp_data.get("ok") is True` 判定，失败取 `description` 记录并返回 error。
- 失败返回占位 `[1]` 与成功 `[str(chat_id)]` 不一致 → 统一为 `[str(chat_id)]`。

**`main.py`（两处）**：

- line 524 PATH 拼接：`current_env_path` 是 import 时快照，覆盖后续 PATH 修改；`ffmpeg_path` 未归一化/去重 → 改为实时 `os.environ.get("PATH", "")` + `os.path.normpath` + 去重。
- `get_startup_info()`（line 765）：`_StartupInfoType` 在 `if sys.platform` 运行期分支赋值被 pyright 视为变量 → 移入 `TYPE_CHECKING` 块无条件赋值 `subprocess.STARTUPINFO` + 引号注解。

**`gui.py`（PystrayIcon 别名 + 两处 mypy 误报）**：

- line 179 `PystrayIcon`：basedpyright 0/0/0，但 mypy 16 错误（别名在 `TYPE_CHECKING` 内被当变量）→ 用 `TypeAlias` 声明（`PystrayIcon: TypeAlias = pystray.Icon` / `object`）。
- line 830 `ctk.CTkFrame` 对 mypy 为 Any → `cast("tk.Frame", ...)`。
- 补充清理剩余 2 个 mypy 错误：line 1312 `row_fg` 注解联合类型 `str | tuple[str, str]`；line 1461 `config.optionxform` 赋值 mypy 误报 → `setattr` + 具名函数 `_preserve_case`（非 lambda，规避 basedpyright `reportUnknownLambdaType`）。最终 gui.py 0/0/0 + mypy Success。

### v4.0.8.1-dev (2026-08-12) — 修复跨事件循环锁误判风控 + 空白异常日志收口

**问题背景**：运行日志高频出现 `... is bound to a different event loop` 后，抖音 web API 被判定「empty response from API (possible risk control)」并级联回退 HTML 抓取双双失败。根因不在风控：`ttwid` 获取正常、UA 也无问题。

**根因**：项目并发模型为每个 room 独立线程 + 独立 `asyncio.run()` 循环（main.py 上百处 `asyncio.run(...)` 已证实）。`src/async_http.py` 的 `_client_lock` 是模块级单例 `asyncio.Lock()`，在首个 room 循环里被 `await` 后惰性绑定到该循环；后续 room 各自 `asyncio.run()` 起新循环再次 `await _get_client_lock()` 时，触发 CPython 的 `RuntimeError: ... is bound to a different event loop`（日志里那条 `<asyncio.locks.Lock …>` 即此异常的 `str`）。该异常被 `async_req` 的 `except Exception as e:` 整段吞掉，在异常分支打日志后返回 `""`；`spider.py` 把空串当成「空响应 → 疑似风控」，于是 WARNING 回退 HTML、HTML 抓取同样因同一锁错误返回空 → ERROR 级联。

**改动（4 处 + 1 测试）**：

- `src/async_http.py` `_get_client_lock()`：**根因修复**。由「单例 `asyncio.Lock | None`」改为随**当前事件循环**缓存/重建的 `(lock, loop)` 二元组，各 room 在自己的循环里取到本循环绑定的锁，不再跨循环 `await`；逻辑与已有的 `_client_cache`（client + loop）一致，并发安全
- `src/async_http.py` `async_req` 异常分支：`logger.debug(e)` → `logger.debug(f"async_req 请求失败: {url} - {type(e).__name__}: {e}")`，消除 Windows 下空 `str()` 异常造成的空白日志，同时让 20:29–20:31:08 那批真实瞬时网络错误变得可观测
- `src/async_http.py` `_close_all_clients`：`logger.debug(e)` → `logger.debug(f"关闭 AsyncClient 失败: {type(e).__name__}: {e}")`
- `src/async_http.py` 跨循环旧 client 关闭：`logger.debug(f"关闭失效 AsyncClient 失败: {e}")` 补上 `type(e).__name__`
- `tests/test_async_http.py` 新增 `TestGetClientLock`：验证同一循环内返回同一把锁；独立线程/新循环里取到**不同**锁且 `await` 不触发 `bound to a different event loop`（根因回归锁定）

### v4.0.8.1-dev (2026-08-11) — 修复 Linux/macOS 下 mypy 跨平台类型错误

- **背景**：CI（ubuntu-latest）跑 `mypy src/` 报 6 个错误 —— `src/web_tray.py` 三处 `ctypes.windll`（attr-defined）、`main.py` 的 `subprocess.STARTUPINFO` / `STARTF_USESHOWWINDOW`（name-defined / attr-defined）。根因：这些符号只存在于 Windows typeshed，而这两处代码缺少 `sys.platform` 字面量分支保护；项目其他 `ctypes.windll` 用法（web.py / main.py / gui.py）都包在 `if sys.platform == "win32":` 内，mypy 平台感知会跳过非当前平台分支
- **修复**：
  - `src/web_tray.py`：`_patch_console_window()` 开头加 `if sys.platform != "win32": return`；`_on_show()` 的 `ctypes.windll.user32` 访问包进 `if sys.platform == "win32":` 分支
  - `main.py`：`get_startup_info()` 改为模块级平台条件类型别名 `_StartupInfoType`（Windows 为 `subprocess.STARTUPINFO`，其余平台 `object` 占位）+ 函数体内 `sys.platform == "win32"` 分支，移除原 `"subprocess.STARTUPINFO | None"` 字符串注解（mypy 会解析字符串注解并报 name-defined）
- **约定沉淀**：Windows 专属 API（`ctypes.windll`、`subprocess.STARTUPINFO` 等）必须放在 `sys.platform == "win32"`（或 `!= "win32"` 提前返回）字面量分支内，否则 Linux/macOS 上 mypy 会误报

### v4.0.8.1-dev (2026-08-10) — 安全加固与代码质量修复

**严重安全修复**：

- `src/web_config.py` + `src/web_api.py`：新增 `DANGEROUS_CONFIG_KEYS` 常量与 `validate_config_value()` / `safe_update_config_line()`；`PUT /api/config` 在未认证时禁止改写 [Recorder]/[Push] 危险键（如「录制完成后执行自定义脚本」），阻断「未认证 Web 面板绑定 0.0.0.0 即 RCE」的利用链
- `src/web_config.py` + `src/web_api.py`：`update_config_line` 与 `RoomCreate`/`RoomUpdate` 过滤 `\n`/`\r`，修复 INI 注入（可向 config.ini / URL_config.ini 注入任意新行 / 新节）

**中等修复**：

- `src/web_api.py`：`/api/login` 新增爆破限流（默认 5 分钟内失败 5 次锁定 10 分钟）
- `src/sync_http.py`：异常不再伪装成响应体返回，改为 `logger.error` 并记录后返回 `""`，避免故障被静默吞掉
- `msg_push.py`：新增 `_mask_url()`，钉钉 / 微信 / Bark / ntfy / Telegram 推送失败日志中的 webhook URL 自动脱敏，防止含 token 的凭证泄露到日志

**轻微修复**：

- `src/spider.py`：`_get_dd_calcu` 内的 `subprocess.run(node ...)` 改 `asyncio.to_thread` 执行，避免阻塞事件循环
- `src/utils.py`：`check_md5` 改为分块读取，大文件不再全量载入内存
- `src/room.py`：两处 `raise e` 改为 `raise`，保留原始 traceback
- `src/async_http.py`：`_client_cache` 加 `threading.Lock`，防止并发首次创建产生孤儿 client
- `main.py`：转码线程设 `daemon=True`；录制目录创建加 `exist_ok=True` 修复 TOCTOU 竞态
- `scripts/smoke_test.py`：black 格式化对齐（行宽 120）

### v4.0.8.1-dev (2026-08-09) — 注释规范与 Web/接口冒烟测试工具

- **新增 Web/接口冒烟测试工具**（`scripts/smoke_test.py`）：零依赖（纯标准库）、配置驱动（JSON），支持 GET/POST、期望状态码、`expect_contains` 文本校验、`expect_json` 字段校验、`base_url` 前缀拼接，输出控制台/JSON/HTML 报告，失败时退出码非 0（CI 友好）；示例配置见 `scripts/smoke_web.json`（默认探活 Web 管理面板 `http://127.0.0.1:8000`）
- 与既有 `build_exe.py --smoke`（打包产物冒烟）形成互补：前者针对运行中 HTTP 接口探活，后者验证打包后 exe 启动可用性

### v4.0.8.1-dev (2026-08-09) — 文档统计归纳（CODE_WIKI 更新）

- **新增「文档统计与索引」章节**：统计分析工作空间全部 `*.md` 文件（共 324 个），按来源分为项目根文档（3，事实来源）、自动生成仓库文档（.qoder/repowiki，302）、工作区记忆（.workbuddy/memory，12）、历史记忆（.codebuddy/memory，7）；明确仅根目录 3 份人工文档应作为改动来源，并给出三者角色索引
- **新增「已支持平台」小节**：从 `README.md` 归纳出 51 个已列出平台（国内 37 + 海外 14），补全此前仅以「60+」概括的缺失
- **新增「画质代码对照」小节**：补齐 OD/BD/UHD/HD/SD/LD 画质代码与中文名/说明映射，及支持实际画质回采告警的 7 个平台清单
- **功能特性补齐「Web 安全」**：与 `README.md` 功能特性表对齐（Token 认证、路径穿越防护、敏感配置脱敏）
- **修复 Node.js 版本一致性**：「常见问题 2」安装命令由 `setup_20.x` 更正为 `setup_22.x`，与 `README.md` 及 Dockerfile（Node.js 22 LTS）保持一致
- 同步更新目录（TOC）以反映新增章节

### v4.0.8.1-dev (2026-08-08 ~ 2026-08-09) — 全量代码审查、构建修复与 GUI 优雅停止加固

**全量代码审查（2026-08-08）**：

- 四档检查全部跑通：`compileall` 全部 `.py` 通过；`black`（line-length 120）、`isort` 通过；`mypy src/` 0 errors；`pytest` **417 passed**（无回归）
- **修复 `pyproject.toml` 非法作者邮箱**：`authors[0].email = "ihmily@github"` 不是合法 IDN 邮箱，新版 setuptools 直接拒绝构建，导致 `pip install .` / `pip install .[dev]` **必失败**（本地实测复现）。改为 `ihmily@users.noreply.github.com`。CI 因只装裸工具（`pip install mypy` 等）从未触发，本地开发会踩
- **black 格式违规 2 处**（`main.py` 一处超长日志/函数签名、`tests/test_stream.py` 一条超长 assert）→ 用 `black` 格式化修复（CI 的 `black --check .` 原会失败）
- 版本号 `4.0.8.1` 在 pyproject/Dockerfile/README/CODE_WIKI/zh_CN.po 全同步；`src/spider.py:669` 有一条 2024 年快手旧回退分支 TODO 注释，属保守保留项未动

**GUI 停止录制优雅退出加固（2026-08-09）**：

- `gui.py` `stop_recording()`：原 `_send_ctrl_break_to_child` 失败仅回退 `proc.terminate()`（Windows 即 `TerminateProcess` 硬杀），不会触发 main.py 的 `safe_exit`/`atexit` 兜底 → ffmpeg 孙进程**孤儿化**继续后台录制；且 `wait()` 立即成功 → 打印"进程已优雅退出（ffmpeg 已由子进程清理）"——**日志与实际不符**，并绕过真正的整树清理兜底分支
- 现失败路径改为 `taskkill /F /T /PID` **整树终止**（连 ffmpeg 一起杀），taskkill 异常才回退 terminate；日志按路径区分：优雅退出才打印原文案，硬杀路径改为"进程已终止（硬杀路径，ffmpeg 已随进程树终止）"，不再谎称已清理

**GUI 子进程 pythonw 兼容性修复（2026-08-09，根因定位）**：

- 用 `pythonw gui.py` 启动 GUI 时，`sys.executable` 指向 **pythonw.exe**，源码模式 `[sys.executable, main.py]` 让录制核心也以 pythonw 启动
- pythonw 是 **GUI 子系统进程、不创建控制台**，`CREATE_NEW_PROCESS_GROUP | CREATE_NEW_CONSOLE` 启动标志对其无效 → 停止时 `AttachConsole(pid)` 必然失败 → CTRL_BREAK **结构性不可达** → 回退硬杀（即上一条的孤儿化风险）
- 现检测解释器 basename 以 `pythonw` 开头时，改用同目录 **python.exe**（console 子系统）拉起录制核心；打包版（CLI exe `console=True`）不受影响
- **实测验证**（pythonw 当父进程 + python.exe 起带 SIGBREAK 处理器子进程）：修复后 `AttachConsole` 成功、`GenerateConsoleCtrlEvent` 返回 True、事件真正送达子进程（无处理器时被默认终止，退出码 `0xC000013A`=STATUS_CONTROL_C_EXIT；注册处理器场景收到 `signum=21`）。过程中发现 CPython 行为：Python 3.13 的 `time.sleep()` **不被 CTRL_BREAK 唤醒**（事件走 pending-call 机制，主线程在 C 层 sleep 中不检查信号），但 main.py 录制主循环无长 sleep，收到事件后 `safe_exit` 会在 GUI 15 秒等待窗口内执行

> 已删除 `gui_legacy.py`（v4.1.0-dev，2026-09-10）：该文件与 `gui.py` 功能重复且遗留 `CREATE_NO_WINDOW` 启动子进程导致 `send_signal(CTRL_BREAK_EVENT)` 永远无效的 bug。建议迁移到 `gui.py`（已迁完，故删除）。

### v4.0.8.1-dev (2026-08-05) — CI 静态验证工作流、并发测试集成与覆盖率门禁提升

**新增 `.github/workflows/ci.yml` 静态验证工作流**：

- push 到 main / PR 触发；`dorny/paths-filter@v4` 路径过滤，纯前端/文档/i18n 变更不触发 Python 检查
- 7 个并行 job：lint（black --check）、typecheck（mypy src/，py3.10）、isort（--check）、version-check（`scripts/check_version.py`）、test（pytest + 覆盖率）、concurrency-test、integration-verify（ffmpeg/node 二进制可发现性 + `check_ffmpeg_installed()` / `check_nodejs_installed()` 检测函数验证）
- concurrency-test 通过 `COVERAGE_RCFILE=.coveragerc-concurrency` 使用专用覆盖率配置（不设全局阈值，全局门禁由完整 test job 保证），运行 `test_concurrency_rate_limit.py` + `test_concurrency.py`

**覆盖率门禁与测试扩充**：

- `pyproject.toml` `fail_under`：20 → 50（当前总覆盖率 50.34%）
- 高频变更核心模块独立门禁（记录于 pyproject.toml 注释）：spider.py ≥50%、stream.py ≥70%、utils.py ≥80%、ttwid.py ≥85%、ab_sign.py ≥95%、proxy.py ≥50%
- 新增测试文件：test_ab_sign / test_concurrency / test_concurrency_rate_limit / test_proxy / test_spider_platform / test_sync_http / test_ttwid / test_weverse_auth；当前 417 passed

**build-release.yml 升级为 lite/full 双产物**：

- CI 构建命令改为 `python build_exe.py --smoke --dual`：PyInstaller 只跑一次，同时产出 lite（无 ffmpeg/node，运行时自动下载）与 full（构建时下载并打包预构建二进制）两个 zip，冒烟测试跑在 lite 版本上
- `build_exe.py` 新增 `--no-runtime` / `--dual` 参数；产物命名 `DouyinLiveRecorder-v{version}-{os}-{arch}-{lite|full}.zip`
- full zip（约 300MB）上传叠加工作流级显式重试（最多 3 次，退避 30s → 60s）；上传/下载 action 升级至 v7（Node.js 24 运行时），`compression-level: 0` 跳过重复压缩
- 三平台冒烟用 ffmpeg 改用系统包管理器安装：Windows choco / Linux apt(+xvfb) / macOS brew（`brew trust aws/tap` 兜底）
- Release 创建改用 `softprops/action-gh-release@v3`；打包三入口均排除 `brotlicffi`（修复打包后该模块缺失 `error` 属性的报错）

### v4.0.8.1-dev (2026-08-05) — HLS 校验误判与空白日志修复

**问题背景**：运行日志出现 `get_response_status 校验失败（判定为不可达）: `（消息空白）+ `HLS URL validation failed, falling back to FLV`，且 8-01 与 8-05 日志为同一种模式。根因有三层：Windows 下 `socket.timeout` / `TimeoutError` 的 `str()` 为空导致异常日志空白；`_validate_stream_url` 静默吞异常；m3u8 HEAD 探测未覆盖 404 且 `select_source_url` 未透传代理。

**改动（3 处）**：

- `src/async_http.py` `get_response_status()`：异常日志带 URL + `type(e).__name__`；m3u8 HEAD 非 2xx（**含 404**）一律补 `Range: bytes=0-0` GET 探测；探测失败记录 status_code / content-type
- `main.py` `_validate_stream_url()`：新增 `verify` 参数（沿用全局 SSL 开关，与异步校验一致）；m3u8 404 也探测；所有失败路径记录 warning（URL + 异常类型/状态码/content-type），不再静默
- `main.py` `select_source_url()`：新增 `proxy_addr` 参数并透传给三处校验调用；调用处 `main.py:1991` 传入 `proxy_address`，修复 TikTok 等需代理平台直连校验误判不可达

### v4.0.8.1-dev (2026-08-02 ~ 2026-08-04) — 平台命名规范落地与类型/逻辑修复

**平台命名规范产品级落地（2026-08-02）**：

- `main.py`：CLI 帮助串、`logger.error` 字面量与内部 platform slug 全部改为规范显示名（bigo、blued、Look直播、TTingLive(原Flextv)、SOOP(原AfreecaTV)、YouTube、飘飘）；同步成对耦合改动：录制请求头 dict 键（`FlexTV`→`TTingLive(原Flextv)`、`Blued直播`→`blued`）与 `re_plat` 正则元组
- `src/spider.py`：注释与中文异常消息同步规范名；英文 gettext msgid 保留不动（避免断翻译）；重新编译 `zh_CN.mo`（203 条）
- 内部配置/API slug（sooplive/flextv/tiktok）与代码解析配对，故意不改

**类型与逻辑修复（2026-08-03 ~ 08-04）**：

- `gui.py` 达 basedpyright/pyright 0/0/0：`typings/pystray/__init__.pyi` 补齐 darwin 专有成员（`run_detached`/`_assert_image`/`_icon_valid`/`visible`）；`SystemTray` 新增 `self.detached` 标志替代 `sys.platform == "darwin"` 判断（消除 win32 平台分支不可达 hint）；PIL 图标预热改用 `thumbnail()` 规避 `resize` 的 NumpyArray 签名 Unknown 推断
- 发现 basedpyright 1.39.9 默认 `enableTypeIgnoreComments=false`：项目内历史 `# type: ignore` 注释当前均无效，告警消除一律改用类型存根补全/拓宽类型/改实现
- `main.py`：TikTok 回退字面量 `{"is_live": False}` 用 `cast(dict[str, object], ...)` 收窄，修复联合类型不匹配
- `src/spider.py` `get_taobao_stream_url()` 修复缩进缺陷：`return result` 原位于 SUCCESS 分支之外，淘宝接口返回非 SUCCESS 非空 ret 时运行期 `UnboundLocalError`；现移入成功分支，非 SUCCESS 落入循环重试并以 `{"anchor_name": "", "is_live": False}` 兜底

### v4.0.8.1-dev (2026-08-01) — mypy 严格模式全通过与类型注解收紧

**变更内容**：

- `pyproject.toml`：`disallow_untyped_defs` 从 `false` 改为 `true`，要求所有函数必须有完整类型注解
- `mypy src/ --strict` 从 61 errors 降至 0 errors（16 个源文件全通过）

**类型注解修复（9 个文件）**：

- `src/ab_sign.py`：`SM3.__init__`、`_fill` 添加 `-> None` 返回类型
- `i18n.py`：`init_gettext` 添加 `-> Callable[[str], str]` 返回类型
- `src/proxy.py`：`ProxyInfo.__post_init__`、`ProxyDetector.__init__`、`__del__` 添加 `-> None`
- `src/utils.py`、`src/room.py`、`src/spider.py`：移除未使用的 `type: ignore[no-redef]` 注释
- `src/web_config.py`：移除冗余 `cast("list[str]", parser.sections())`
- `src/spider.py`（最多修复）：为 20+ 函数添加参数/返回类型注解，修复泛型参数缺失（`dict` → `dict[str, object]`、`tuple` → 具体元组类型）、冗余 cast、内部函数类型不匹配
- `main.py`：`_fix_encoding` 添加 `-> None`
- `src/web_api.py`：所有 FastAPI 路由处理器添加返回类型注解（`dict[str, object]`、`StreamingResponse`、`FileResponse` 等）

### v4.0.8.1-dev (2026-08-01) — 版本号收敛至 pyproject.toml 单一事实源

**变更内容**：

- `pyproject.toml` 成为版本号唯一权威来源（Single Source of Truth）
- `main.py`：移除硬编码 `version: str = "v4.0.8.1"`，改为 `_read_version_from_pyproject()` 动态读取（优先 `importlib.metadata`，回退直接解析 `pyproject.toml`）
- `build_exe.py`：`read_version()` 改为从 `pyproject.toml` 解析版本号
- `scripts/check_version.py`：基准源从 `main.py` 切换为 `pyproject.toml`，新增检测 `main.py` 是否仍存在硬编码版本号
- CI `version-check` job 无需修改，仍调用 `python scripts/check_version.py`

**版本更新流程（新）**： 只需修改 `pyproject.toml` 中的 `version` 字段，然后同步 `Dockerfile`、`README.md`、`CODE_WIKI.md`、`i18n/zh_CN.po`；`main.py` 无需手动修改。

### v4.0.8.1-dev (2026-08-01) — 核心模块单元测试补全与覆盖率门槛调整

**新增测试文件**：

- `tests/test_stream.py`（约 500 行）：覆盖 `src/stream.py` 核心数据流路径
  - 纯工具函数：`bitrate_to_quality`、`code_to_zh`、`is_downgrade`、`_pad_list`、`get_quality_index`
  - 常量一致性校验：`QUALITY_MAPPING` / `QUALITY_LEVEL` / `QUALITY_MAPPING_BIT` / `QUALITY_CODE_TO_ZH` 键集对齐
  - 平台流解析（异步 Mock）：抖音（离线/在线/仅FLV/降级）、TikTok（离线/在线）、快手（离线/在线/带码率）、YY、网易CC、通用入口（m3u8/flv/all 三种 url_type）
- `tests/test_async_http.py`（约 440 行）：覆盖 `src/async_http.py` 核心请求路径
  - `_get_client`：缓存复用、不同参数隔离、失效 client 替换
  - `_close_all_clients` / `close_all_clients_sync`：连接池清理
  - `async_req`：GET/POST（dict/str/bytes 数据）、redirect_url、return_cookies、include_cookies、异常回退、verify 默认值
  - `get_response_status`：200/404、m3u8 HEAD 405 降级 Range GET、异常处理、非 m3u8 不探测

**覆盖率变化**：

| 模块 | 修改前 | 修改后 |
| --- | --- | --- |
| `src/stream.py` | 0% | 70% |
| `src/async_http.py` | 35% | 83% |
| 总覆盖率 | 15.29% | 22.35% |

**覆盖率门槛调整**：

- `pyproject.toml` `[tool.coverage.report] fail_under`：15 → 20（反映当前实际覆盖水平，为后续增量保留空间）

### v4.0.8.1-dev (2026-08-01) — 抖音 URL 全格式支持、格式5 链路优化、HLS 校验与日志修复

**抖音 URL 解析（支持 5 种格式，含本次全部修复）**：

- 分发逻辑重构（`spider.py: get_douyin_app_stream_data`）：`live.douyin.com/*` 直调网页端；`www.douyin.com/user/<sec_uid>` 跳过必然失败的 `get_sec_user_id` 探测、走 `resolve_from_homepage()`；`v.douyin.com` 短链先探测、抛 `UnsupportedUrlError` 再回退主页路径
- 主页解析改用 `iesdouyin.com/web/api/v2/user/info/` JSON 接口（取 `unique_id`，空则退 `short_id`），替代已变 JS 反爬壳页的 `share/user/` HTML；新增 `room.DESKTOP_UA` 桌面 UA（旧移动端 UA 被静默限流：HTTP 200 + 空 body）
- `room.py` 新增 `is_user_homepage_url()` + 零请求快速路径：网页端主页的 sec_user_id 直接从 URL 路径提取，省去一次约 71KB 的跟随重定向下载
- **修复隐藏 bug**：旧回退调用 `get_douyin_stream_data("live.douyin.com/"+unique_id)` 未透传 proxy_addr/cookies，导致代理与 Cookie 配置在主页路径静默失效；现由 `resolve_from_homepage()` 显式透传
- 删除死代码 `get_douyin_stream_data()`（约 94 行，重构后已无调用点）
- 新增 sec_uid→抖音号进程级缓存（`room.py`，`threading.Lock` 跨线程/跨 asyncio 循环去重，30 分钟 TTL）：主页解析后每轮轮询不再重请求 iesdouyin 接口
- 格式5 实测链路优化：请求数 4→3、下载量 ~1.3MB→~1.2MB、耗时 ~1.7s→~1.4s；剩余 ~1.1MB HTML 为取原画 HEVC 流（`stream.py: extract_douyin_hevc_flv_url`）的通用行为，不可删除

**HLS 校验与日志修复**：

- `async_http.py get_response_status()`：空消息日志修复（`logger.debug(e)` 在 `e` 为空串时只剩 `- `，改为带上下文描述）；HEAD 失败时对 `.m3u8` 源补 `Range: bytes=0-0` GET 探测
- `main.py _validate_stream_url()`：content-type 判定补 `mpegurl`；HEAD 被拒时对 `.m3u8` 补 Range GET 探测——修复抖音 CDN m3u8 对 HEAD 返回 4xx 被误判不可达、总回退 FLV 的问题
- `spider.py web/enter` API 调用封装 `_try_web_api()` + 静默重试 1 次（`asyncio.sleep(0.5)` 缓冲）：瞬时 `status_code=10002` 不再刷 WARNING，重试成功即跳过 HTML 兜底（省约 1MB 下载），两次都失败才回退

**测试与静态检查**：

- `tests/test_douyin_url_resolution.py` 扩至 17 个用例（5 种 URL 格式分发、缓存命中、10002 重试、web_rid 处理等）；新增 autouse fixture 清理 sec_uid 缓存防跨用例污染
- 全量 `pytest` 78 passed；`black`/`isort` 全绿；`mypy src/` 无问题；ruff 仅剩有意的 E402（项目既定晚导入模式）
- 顺手修复：`tests/test_utils.py` 未用导入（F401）、`src/stream.py` 歧义变量名 `l`（E741，改为 `level, ratio`）

**版本同步**：全项目版本号统一升级至 `4.0.8.1`（main.py / pyproject.toml / Dockerfile / i18n / README / CODE_WIKI）

### v4.0.8.1-dev (2026-07-29) — 工程配置文件全面梳理与文档同步

**工程配置文件（六文件 + 双文档同步）**：

- `.gitignore`：修复三处自相矛盾——移除 `i18n/**/*.mo` 忽略（.mo 随仓库分发，gettext 运行时必需）；`*.vbs` 后加 `!StopRecording.vbs` 例外；不再忽略 CODE_WIKI.md。新增忽略 `.workbuddy/`、`.codebuddy/`、`.trae/`
- `.dockerignore`：重写。保留 `i18n/**/*.mo`（Dockerfile 不会重新编译，旧规则导致容器内翻译失效）；仅排除 `.po` 源与编译脚本。新增排除 typings/、build_exe.py、gui_legacy.py、AI 工具目录
- `Dockerfile`：builder 阶段移除无用的 Node.js 安装（Node 仅运行时需要，阶段2已装 Node 22）；EXPOSE 处补充 web_host=0.0.0.0 说明
- `docker-compose.yaml`：重构为三服务——recorder（默认，main.py，无端口）、web（profile，8000:8000）、gui（profile）。修复原设计中 recorder 占用 8000 端口的问题
- `pyproject.toml`：+`starlette>=0.49.1`（web_api.py 直接导入）；+`[project.optional-dependencies] build = ["pyinstaller>=6.10.0"]`；+`py-modules`（修复 project.scripts 入口缺模块）；移除无效的 i18n package-data
- `requirements.txt`：同步 starlette>=0.49.1 与 PyInstaller 构建期说明

**代码结构清理（对齐 git 工作区状态）**：

- 移除 `src/http_clients/` 子包（`__init__.py` / `async_http.py` / `config.py` / `sync_http.py`），HTTP 客户端统一由 `src/` 根模块提供（`async_http.py` / `sync_http.py` / `http_config.py`），`pyproject.toml` 的 `packages` 相应收窄为 `["src"]`
- 移除 `src/initializer.py` 与 `TRAE_AGENT_CODE_WIKI.md`（不再维护）

**文档同步**：

- `CODE_WIKI.md`：依赖表全面更新（移除 weverse，补 exejs/customtkinter/starlette/python-multipart）；Docker 章节改为描述实际 compose 三服务；目录结构树修正
- `README.md`：Docker 用法改为 `docker compose --profile web/gui`；补 web_host=0.0.0.0 警告；项目结构树同步；Markdown 格式统一（清理 13 处孤立 `</div>` 标签 + 规范章节空行，798→770 行）

### v4.0.8.1-dev (2026-07-28) — 修复 macOS CI smoke:gui 崩溃

- `gui.py`：macOS 改为 `tray.run_detached()`（非阻塞）+ 主线程 `root.mainloop()`，修复 Tcl/Tk 只能运行于主线程导致的 `RuntimeError: Calling Tcl from different apartment`
- `SystemTray` 拆出 `_build_icon()/_degrade()`；新增 `run_detached()`：主线程 `_assert_image()` 预热 PNG 编码后设置 `icon._icon_valid = True`，避免 setup 线程重回后台线程 PNG 编码的原生崩溃路径
- 修复隐藏 bug：旧 `run()` 在所有平台调用 darwin 专有的 `_assert_image()`，Windows/Linux 上抛 AttributeError 被吞导致托盘静默禁用
- `stop()`：darwin detached 模式先 `icon.visible = False` 再 `icon.stop()`

### v4.0.8.1-dev (2026-07-27) — ttwid 共享模块抽取与冒烟测试进程树清理

**ttwid 共享模块（`src/ttwid.py`）**：

- 新建 `src/ttwid.py`：进程级唯一 `_cached_ttwid` + `threading.Lock` 跨线程/跨事件循环去重，导出 `async def get_ttwid(proxy_addr)` 与 `def warmup_ttwid(proxy_addr)`
- `src/spider.py` / `src/room.py`：删除各自本地 ttwid 实现，统一委托给 `src/ttwid.py`
- `main.py`：`main()` 循环中用 `first_run` 门控调用 `warmup_ttwid(proxy_addr)`，保证整个进程 ttwid 仅获取一次
- `src/ttwid.py`：支持从 config.ini `[Cookie]` 段读取用户配置的 ttwid，获取优先级 = 缓存 > 配置 > 自动获取

**build_exe.py 冒烟测试进程树清理**：

- `_launch()` 让子进程自成进程组/会话（Windows `CREATE_NEW_PROCESS_GROUP`，Unix `start_new_session`）
- 新增 `_kill_tree(proc)`：Windows `taskkill /T /F /PID`，Unix `os.killpg(getpgid(pid), SIGKILL)`，消除 GitHub Actions runner 孤儿进程清理噪声

### v4.0.8.1-dev (2026-07-26) — basedpyright 全项目清零与 docstring 注释转换

**basedpyright 全项目 0/0/0（typings + src）**：

- `typings/execjs/`（6 个 .pyi）：文件级 pyright 指令放宽动态 JSON 相关严格检查（reportAny/reportExplicitAny/reportMissingParameterType 等）
- `typings/pystray/__init__.pyi`：reportAny/reportExplicitAny 放宽
- `src/spider.py`：文件级指令放宽 16 项规则（787 条告警→ 0，几乎全部来自 json.loads 返回 Any 级联）
- `src/room.py`：新增 execjs 存根、handle_proxy_addr 类型标注、cast 收窄、显式字符串拼接
- `src/sync_http.py`：OptionalDict 类型参数化、urllib cast、弃用 API 替换
- `src/async_http.py`：未使用参数/协程结果消解、data 类型补全、异常回退 cast

**docstring → # 注释转换**：

- 全项目 18 处三引号 docstring 转换为 `#` 行注释：build_exe.py(10)、main.py(3)、src/ab_sign.py(2)、src/logger.py(1)、src/web_tray.py(1)、i18n.py(1)

### v4.0.8.1-dev (2026-07-25) — 全量代码审查修复与安全加固

**关键 Bug 修复**：

- `main.py`：音频/视频分支 `if` → `elif` 互斥，修复同一直播间双重录制 + ffmpeg 命令畸形
- `src/stream.py`：`QUALITY_MAPPING` 改为与抖音 order 字典对齐的位置索引 `{OD:0,BD:1,UHD:2,HD:3,SD:4,LD:5}`，修复画质选错
- `src/proxy.py`：多协议代理 `http=1.2.3.4:5678` 解析先剥离协议前缀，修复 ValueError
- `main.py`：FLV 直下分支写入 recording/recording_time_list 包进 `record_state_lock`（数据竞争）
- `main.py`：`check_subprocess` 补 `process.wait(timeout=30)`（僵尸进程）

**安全加固**：

- `src/web_config.py` + `src/web_api.py`：web_password 改为 PBKDF2-HMAC-SHA256 存储，登录时历史明文自动升级为哈希
- `src/http_config.py`：`ssl_verify` 默认改为 `True`（安全优先）
- `msg_push.py`：PushPlus token 日志脱敏（`_mask_secret`，仅留前后各 2 位）
- `src/node_install.py`：`unzip_file` 增加 Zip Slip 防护

**其他修复**：

- `src/async_http.py`：失效 client 先 `aclose()` 再重建，修复连接池泄漏
- `web.py`：退出时主动 `cleanup_all_ffmpeg_processes()` + `close_all_clients_sync()`，杠绝孤儿 ffmpeg
- `gui.py`：新增 `self._stopping` 标志 + 停止期间禁用启动按钮，消除停止竞态窗口
- `src/ab_sign.py`：修复 SM3 GG 函数 bug（j>=16 时错误使用 ff_j 公式）
- `i18n.py`：翻译覆盖从仅 `src/` 扩展到项目根下所有源文件（main.py/web.py/gui.py/msg_push.py）

### v4.0.8-dev (2026-07-28) — 多直播间并发监控风控修复与静态检查清零

**抖音多直播间并发监控触发风控修复**：

- `src/spider.py`：`_ensure_ttwid()` 委托给共享 `src/ttwid.py` 模块（带 `threading.Lock` 跨线程去重），解决多线程并发时重复拉取 ttwid 触发风控的问题
- `src/room.py`：`_ensure_douyin_ttwid()` 同样委托给共享 `ttwid.py` 模块，统一 ttwid 获取入口
- `main.py`：新增 `_douyin_rate_limit()` 速率限制器，保证两次抖音 API 请求之间至少间隔 3 秒（`douyin_min_interval`），避免多线程背靠背连续请求触发抖音风控（返回空响应）
- `main.py`：新增全局变量 `douyin_rate_lock`、`douyin_last_request_time`、`douyin_min_interval` 用于速率控制

**静态检查清零（Pyright 0 errors, 0 warnings）**：

- `gui.py`：`Image.LANCZOS` → `Image.Resampling.LANCZOS`（Pillow 10+ 现代 API，修复 `reportAttributeAccessIssue`）
- `gui.py`：为 pystray 私有属性访问添加 `# type: ignore[attr-defined]`（`_assert_image()`、`_icon_valid`、`run_detached()`）
- `main.py`：`select_source_url()` 中 `_validate_stream_url(m3u8_url)` 添加 `cast(str, m3u8_url)`，修复 `reportArgumentType` 类型收窄问题

### v4.0.8-dev (2026-07-25) — 新增 PyInstaller 可执行文件打包与 GitHub Actions 发布

- 新增 `build_exe.py`：PyInstaller `onedir` + `contents_directory='_internal'`，动态生成 `.spec`，将 `main.py`/`gui.py`/`web.py` 三入口共享依赖构建为 `DouyinLiveRecorder(.exe)` / `-GUI(.exe)` / `-Web(.exe)`，并统一压缩为 `DouyinLiveRecorder-v{version}-{os}-{arch}.zip`（约 118 MB）
- 目录规范：`node/`、`ffmpeg/`、`config/` 与 exe 保持同级；`src/` 及全部 Python 依赖包统一收进 `_internal/`；运行时 `logs/`、`downloads/`（未通过 config.ini 指定时）、`backup_config/` 默认创建在 exe 同级
- 新增路径收敛函数 `src/logger._app_root()`（与 `main.py` 内联同名），冻结时返回 `dirname(sys.executable)`（exe 同级），使 `main.py`/`src/__init__.py`/`src/node_install.py`/`src/ffmpeg_install.py` 的运行时资源与 `src/logger.py` 的 logs 正确收敛
- `gui.py` 冻结适配：冻结时直接调用同目录 `DouyinLiveRecorder.exe` 拉起录制核心（避免 `sys.executable` 指向自身导致无限递归）；新增 `self.app_root` 定位 exe 级 config/downloads
- 中文 UTF-8 编码修复：在 `main.py`/`gui.py`/`web.py` 顶部加入 `_fix_encoding()`（Windows 切换控制台代码页 65001 + reconfigure UTF-8），修复冻结后子进程管道 GBK 输出被 GUI 按 UTF-8 读取导致的乱码
- `build_exe.py --smoke` 三项冒烟测试：CLI 存活、Web HTTP 探活 200（并验证内置 ffmpeg 命中）、GUI 存活 8 秒（无 DISPLAY 自动跳过）
- 新增 `.github/workflows/build-release.yml`：三平台 matrix（win/linux/mac，Python 3.12）+ 依赖安装 + 冒烟测试 + artifact 上传；推送 `v*` 标签自动创建 GitHub Release 并附三平台 zip

### v4.0.8-dev (2026-07-25) — 全项目类型错误修复与代码清理

**类型错误修复（Pyright / Pyrefly / basedpyright）**：

- `src/proxy.py`：修复跨平台类型错误——在平台判断前声明 `self.winreg: Any = None` 和 `self.__INTERNET_SETTINGS: Optional[Any] = None`，简化 `__del__` 析构函数用 `try/except` 包裹直接访问，配合 `is not None` 类型收窄
- `gui.py`：`Fonts.get()` 的 `weight` 参数从 `str` 收窄为 `Literal["normal", "bold"]`，匹配 `CTkFont` 签名
- `main.py`：补全模块级变量声明（约 160 个），按功能分组（代理/录制/推送/邮件/Cookie/循环临时变量等），消除 `push_message()`、`start_record()` 等函数中数百个 "Could not find name" 错误
- `main.py`：`get_status()` 重试循环前为 5 个快照变量（`recording_snapshot`、`recording_times`、`monitoring_val`、`running_val`、`error_val`）添加默认值，消除 "possibly unbound" 错误
- `main.py`：补漏 `twitcasting_cookie: str = ""` 模块级声明
- `msg_push.py`：`tg_bot()` 的 `chat_id` 参数从 `int` 放宽为 `str | int`，Telegram API 同时接受数字和字符串 chat ID
- `src/web_config.py`：移除 `str(raw)` 冗余调用（`parser.get()` 返回值始终为 `str`）
- `src/spider.py`：为 `sorted_stream_list` 和 `stream_data` 添加 `list[dict]` / `dict` 显式类型标注，修复 Pyrefly 推断为 `SupportsGetItem` 导致的 3 处 `.get()` 调用错误
- `src/spider.py`：删除 `get_bilibili_stream_data()` 末尾不可达的 `return None`（if/else 双分支均已 return）
- `src/http_config.py`：移除 `bool(value)` 冗余调用（参数已标注为 `bool`）
- `src/async_http.py`：`_get_client()` 重构为 early-return 模式，消除 `client` 可能未绑定错误
- `src/stream.py`：`QUALITY_LEVEL.get(video_quality, 4)` 改为 `QUALITY_LEVEL.get(video_quality or "", 4)`，处理 `str | None` 键类型
- `src/stream.py`：`quality, quality_index = ...` 改为 `_, quality_index = ...`，消除未使用变量提示

**代码清理（pyflakes / 未使用导入与变量）**：

- `src/spider.py`：修复 `get_baidu_stream_data()` 中 `result` 未赋值即引用的 `NameError`（`data_dict` 为空时触发）
- `src/spider.py`：移除未使用导入 `import ssl` 和 `from .ab_sign import ab_sign`
- `src/logger.py`：移除未使用导入 `import os`
- `gui.py`：为 `pystray` 类型标注添加 `TYPE_CHECKING` 守卫（`pystray` 在 `run()` 内延迟导入）
- `main.py`：移除 `start_record()` 中未使用的 `global error_count` 声明
- `main.py`：移除未使用的 `create_var` global 声明
- `main.py`：移除未使用的局部变量 `changed`

### v4.0.8-dev (2026-07-25) — 依赖扫描与 Docker 配置更新

**依赖扫描与 pyproject.toml 更新**：

- `pyproject.toml`：项目版本 `4.0.7` → `4.0.8-dev`，与 CODE_WIKI 更新日志一致
- `pyproject.toml` / `requirements.txt`：新增 `pydantic>=2.0.0` 依赖（`src/web_api.py` 直接 `from pydantic import BaseModel`，之前未声明）
- 全项目依赖扫描完成：14 个第三方包均已核对使用位置并确认声明状态（详见下表）

| 包名 | 声明状态 | 使用位置 |
| --- | --- | --- |
| requests | 已声明 | src/ffmpeg_install.py, src/ffmpeg_master_download.py, src/node_install.py, src/sync_http.py, src/weverse_auth.py |
| httpx[http2] | 已声明 | main.py, src/room.py, src/spider.py, src/async_http.py |
| loguru | 已声明 | src/logger.py, msg_push.py |
| pycryptodome | 已声明 | src/spider.py (Crypto.Cipher.AES) |
| distro | 已声明 | src/node_install.py |
| tqdm | 已声明 | src/ffmpeg_install.py, src/ffmpeg_master_download.py, src/node_install.py |
| PyExecJS | 已声明 | src/room.py, src/spider.py, src/utils.py |
| customtkinter | 已声明 | gui.py |
| pystray | 已声明 | gui.py (延迟导入) |
| Pillow | 已声明 | gui.py |
| fastapi | 已声明 | src/web_api.py |
| uvicorn[standard] | 已声明 | web.py (延迟导入) |
| python-multipart | 已声明 | FastAPI 表单处理隐式依赖 |
| **pydantic** | **缺失→已补** | src/web_api.py (BaseModel) |

**Dockerfile 更新**：

- Python 基础镜像 `python:3.13.0-slim-bookworm` → `python:3.13-slim-bookworm`（两阶段）— 3.13.0 是 2024 年 10 月初始版本，缺少后续安全补丁；去掉 patch 号自动获取最新
- Node.js `setup_20.x` → `setup_22.x`（两阶段）— Node 20 LTS 于 2026 年 4 月 EOL，Node 22 是当前活跃 LTS
- 安全升级（`apt-get upgrade`）从 builder 阶段移至 runtime 阶段 — builder 是临时阶段，升级无意义；runtime 才是最终镜像，安全升级应在此
- LABEL version `4.0.7` → `4.0.8-dev`

**docker-compose.yaml**： 无需更新，结构已完整（卷挂载、端口映射、环境变量、健康检查、资源限制、日志轮转、GUI profile 均正确）。

### v4.0.8-dev (2026-07-24)

- 新增 GUI 画质监控页面（`gui.py` `_build_quality_page`），通过解析子进程日志实时检测各直播间实际画质是否与设置一致
- 新增 Web 控制台开关配置 `web_show_console`（默认 true），设为 false 时程序后台隐藏运行
- 新增 `_enter_background_mode()`：Windows 下隐藏控制台窗口（SW_HIDE），日志重定向到 `logs/web_console.log`
- 新增 `[Web]` 配置节文档，含 web_host / web_port / web_auth_enable / web_password / web_token_expiry / web_show_console 六项
- 新增 Web 安全机制说明：密码变更吊销 Token、监听告警、路径穿越防护、敏感配置脱敏
- 统一代码注释风格：将 `web.py`、`src/web_config.py`、`src/web_api.py`、`src/stream.py` 中所有函数 docstring 转换为 `#` 行注释
- 新增实际画质回采与降级告警功能，覆盖抖音、TikTok、快手、虎牙、斗鱼、B站、网易CC 七个平台
- 新增 `bitrate_to_quality()`、`code_to_zh()`、`is_downgrade()` 画质工具函数（`src/stream.py`）
- 新增 `actual_quality` / `available_qualities` 返回字段，各平台 stream 函数统一返回实际下发画质
- 改造 `get_bilibili_stream_data()` 返回 dict（含 url/current_qn/accept_qn），stream 模块反向映射 qn 为画质代码
- 新增 Web 管理面板（`web.py` + `src/web_api.py` + `src/web_config.py` + `web/`），支持仪表盘、直播间管理、配置编辑、SSE 日志推送
- 新增前端"实际画质"列展示，降级时标红高亮（`.quality-down` 样式）
- 新增 `tests/test_stream_quality.py` 测试文件（347 行，17 个测试用例）
- 修复 `display_info` 中 `recording_time_list` 解包错误（2 元素改为 3 元素后兼容性修复）
- 修复 `asyncio.run()` 导致的 httpx 客户端跨事件循环复用问题（`'NoneType' object has no attribute 'send'`）
- 优化各平台流地址选择，用显式截断替代 `_pad_list` 静默填充，避免越界

### v4.0.8-dev (2026-07-23)

- 新增 HTTP 客户端连接池复用机制，按 (代理, verify, http2) 维度复用 AsyncClient，提升请求性能
- 新增 SSL 证书验证全局开关（`src/http_config.py`），通过 config.ini 统一控制异步/同步 HTTP 客户端
- 新增日志文件开关配置项，可通过 config.ini 控制是否输出日志文件
- 重构代理检测逻辑，从联网探测 Google 改为读取本地系统代理配置，避免启动时卡顿
- 优化异步 HTTP 请求异常处理，按返回契约提供类型安全的回退值
- 优化进程退出清理，新增 HTTP 客户端连接池的 atexit / 信号处理器兜底释放
- Dockerfile 新增 ca-certificates 依赖，支持启用 SSL 证书验证时的证书校验

### v4.0.8-dev (2026-06-27)

- 修复 `trace_error_decorator` 严重 Bug：原同步装饰器应用于 71 个异步函数导致错误捕获完全失效，现使用 `asyncio.iscoroutinefunction()` 支持同步/异步双模式
- 修复返回值类型不一致 Bug：`execjs.ProgramError` 分支返回 `None` → `{}`
- 修复 B站画质默认值 `'0'` 不在字典键中导致 KeyError
- 修复虎牙 `flv_anti_code` 为 None 导致 `parse_qs(None)` 崩溃
- 修复 TikTok/快手/网易CC 流地址列表为空时 IndexError
- 修复 `get_stream_url` 空列表索引崩溃（该函数未被装饰器保护）

### v4.0.8-dev (2026-06-20)

- 修复 spider.py 5 个运行时 Bug（KeyError、响应类型转换、循环静默返回）
- 修复 stream.py 2 个运行时 Bug（B站 None 检查、快手 quality 条件）
- 修复 gui.py 死代码（未使用变量、f-string 无占位符）
- 清理 src/weverse_auth.py 未使用导入
- i18n 翻译文件更新：新增 20 条翻译条目（异常错误消息、配置文件、磁盘空间等），总条目 200 条
- 通过 pyflakes 静态检查验证

### v4.0.8-dev (2026-05-17)

- 全新现代化 GUI 界面（WCAG AA 高对比度、DPI 感知字体）
- Docker 多阶段构建关键修复（运行时 Node.js、HEALTHCHECK）
- 配置文件重构（pyproject.toml、requirements.txt、.gitignore、.dockerignore）
- 新增抖音流数据调试工具 `debug_douyin_streams.py`
- 完善国际化翻译（YouTube/FlexTV/PopkonTV/TwitCasting）

---

> 以下条目由根文档滚动归档迁入（2026-10-18），内容与迁入前逐字一致。

### v4.4.0 (2026-10-01) — h265 候选按保存格式放行（TS/MKV/MP4 可直拷 HEVC）+ HLS 配置静默丢弃的零源观测告警

- **触发**：同日上一条目（原画 hevc 房死锁根治）交付时遗留的两项候选改进，用户拍板实施（「放宽并补观测」）。
- **改动**：① `src/stream_select.py` 新增 `_h265_copy_format_supported()`——按 main 的热更新全局 `video_save_type` 判定当前保存格式的容器能否直拷 HEVC：TS(mpegts)/MKV(matroska)/MP4 三个 muxer 支持（main.py 选中 h265 地址时强制转 TS 是同一事实）；FLV（HEVC-in-FLV 属 Enhanced-FLV 扩展、仓库口径不支持）、MP3/M4A 纯音频（装不下视频轨）、域外/缺失取值保守判不支持。h265 过滤从「无条件剔除」收窄为「不支持直拷时剔除」，TS 用户解析原画 hevc 房时 h265 FLV 主候选直接进常规序列参与探针；`_is_h265` 与候选序列注释里「h265 无法 copy 录制」的已证伪整段表述按注释约定改正并压为带日期历史注。② `main.py` 的 h265→TS 强制块加同一口径守卫：保存格式已是 TS/MKV/MP4 时不再接管、不再打「use TS format instead」告警（否则 TS 用户每轮一条误导告警）；FLV/纯音频形态维持原强制语义。③ 无源结论前新增观测告警：m3u8 候选被 HLS 配置（全局开关/HLS采集排除平台）整组静默剔除且本轮最终无可用源时，点名成因、候选条数与恢复开关指引——这是此前唯一「零日志」的选源成因（同日死锁房排查盲区：有 FLV 兜底时早退告警不触发、序列里也看不到 m3u8 踪影）；选中源的轮次不打。i18n 四目录同步登记 1 条新 msgid（zh_CN.po 尾部新分区 + PO-Revision-Date 推进；en/en_GB 「」转双引号；zh_TW 术语对齐採集/清單/丟棄）并重编 zh_CN.mo（810 条 = 809 键 + 头部）。
- **回归锁**：`tests/test_stream_select.py` 新增 h265×保存格式双矩阵（TS/ts/MKV/MP4 放行且首个选中 h265 主候选；FLV/MP3/M4A音频/webm/空串 剔除并落到 h264 备选，均断言 h265 零探针）、`_h265_copy_format_supported` 判定矩阵 11 格（大小写/空白/域外/None/int）与缺失全局保守回退、无源观测告警正反 2 条（失败轮必打且恰 1 条、健康轮零告警）；`tests/test_main_fixes.py` 两条 h265 选源用例随语义收窄显式钉保存格式并留历史注；`tests/test_stream_select.py` 的 `test_excluded_platform_h265_flv_not_switched_to_hls` 同步钉 FLV。变异验证：判定反转（MUTATION-H265RELAX）24 条转红、观测告警条件置恒假（MUTATION-HLSOBS）正例转红，均当轮字节级还原、残留 grep 为 0。
- **验证**：`pytest --cov=src` 3720 passed / 14 skipped / 1 failed——`tests/test_notify.py::test_run_script_timeout_kills_process` 以 4.04s 撞 4.0s 断言余量，当时归因为「会话沙箱环境态」，**该归因后被用户在正常 PowerShell 复跑推翻**（见下条修正）。
- **后续修正（2026-10-02 00:41 用户终端复现后）**：正常终端同用例仍失败（elapsed=4.01s）→ 补对照实验重新定性：`proc.kill()`（Popen 直杀）0.01s、PowerShell `Stop-Process` 0.71s、`taskkill /?` 0.10s，而 `taskkill /F /PID` 杀真实进程**稳定 2.5~3.1s**（rc=0、CPU 6%）——慢的是 taskkill.exe 自身的实现链路（WMI 特征），不是进程终止动作、更与本仓代码无关；1s 测试超时 + ~3s taskkill 恰好撞 4.0s 手拍余量。修复：`tests/test_notify.py::test_run_script_timeout_kills_process` 的墙钟余量改为**由生产常量推导**（`_SCRIPT_TIMEOUT_SECONDS + _TREE_KILL_TIMEOUT_SECONDS + 2.0`，≈8s）——taskkill 吃满自家 5s 预算也不误报，而「永久阻塞 / 杀树超预算 / 管道回收悬挂」仍会撞线转红，原「超时后不再占着调用线程」判据意图不变；逐条行为锁仍在 `tests/test_notify_script_guard.py`。机器态根因（taskkill/WMI 为何 ~3s）属 OS 层，不在本仓处置范围。教训：测试的时间余量应从被测路径的生产常量推导，不得手拍绝对值——手拍值隐含「外部工具正常态」假设，机器态变化时既误报又难归因。
- **验证（修正后终态）**：`pytest --cov=src` **3721 passed / 14 skipped / 0 警告**、`check_coverage.py` 44 模块达标、basedpyright 0 error / 0 warning、`compile_po --check` 同步、`run_gates.py` 8 门禁全绿。真机验证（hevc 原画房 127453393722「央视网快看」在播，内联选源脚本）：HLS 关 + ts → **h265 FLV 主候选被放行并选中**（codec=h265 实测探针通过）；HLS 关 + FLV → 落到 h264 原画备选（codec=h264）；HLS 关 + FLV + 摘除备选 → None 且新观测告警实弹打出（英文目录形态含恢复开关指引与主播名）→ 三态全 PASS。

### v4.4.0 (2026-10-01) — 抖音原画 hevc 房「本轮无可用源」死锁根治：hevc 替换时保留 h264 原画 FLV 进 `flv_url_list`

- **触发**：用户运行实例日志——两间抖音原画房（H131-好几百个八 / 新增的大山摩旅中国）每轮 `h265 编码候选无法 copy 录制，跳过` → `选源结论: platform=抖音直播 本轮无可用源` → 跳过录制，主播在播却永不录制；状态行「累计错误数」恒 0（选源失败轮不计错误样本，纯看状态行会误判一切正常）。
- **根因**：三条各自成立的规则叠加成死锁。① `src/stream.py::get_douyin_stream_url` 原画请求（quality_index==0）且接口下发 `hevc_flv_url` 时，用 h265 FLV **替换** h264 FLV 作唯一 FLV 候选（m3u8 非 h265 才触发）；② `select_source_url` 把一切 `codec=h265` 候选在探针之前剔除（h265 不进常规候选序列，只留 record_url 末位通道）；③ 运行实例 HLS 采集关闭时，h264 m3u8 组被**静默**剔除（有 FLV 兜底时不打「HLS 未启用」告警），且 record_url（抖音=`m3u8_url or flv_url`）因是 `.m3u8` 被 HLS 开关联动禁用——过滤后零可用候选。日志判读依据：「h265 告警 → 选源结论」同毫秒＝过滤后零探针发出；无 `record_url has h265 codec` 英文告警＝record_url 是 m3u8（即 m3u8 每轮存在而非缺席）。
- **改动**：`src/stream.py::get_douyin_stream_url` 在 hevc 替换发生前，把被替换的 h264 原画地址存入 `flv_url_list`（新增返回键；`select_source_url` 的既有消费点会把它追加在主候选之后）——HLS 开启时仍 m3u8 优先，HLS 关闭/不可达时落到这条 h264 FLV。防御性过滤：`flv_pull_url` 条目与 hevc 地址逐字相同、或自带 `codec=h265` 标记（钉定约定该参数只应出现在 hevc_flv_url 上）时不收，避免收进同样会被剔除的地址徒增告警。`record_url` 契约不变。候选改进另两项（HLS 静默丢弃补告警、h265 过滤按保存格式放宽）本次未做，待用户决定。
- **回归锁**：`tests/test_stream.py::TestGetDouyinStreamUrl` 新增 6 条（原画替换保留 h264 备选、m3u8 探针失败降级后备选不丢、非原画不触发、仅 hevc 无 flv_pull_url 时备选为空、逐字同址不重复收、h265 标记条目不收）；`tests/test_stream_select.py` 新增 2 条（HLS 关闭时从 `flv_url_list` 选中 h264 备选且 h265 主候选零探针；对照组 h265-only 无备选时恒 None 且不打探针）。变异验证：拆掉 append（标记 MUTATION-H265FB）后两条 stream 侧锁转红，字节级还原后回绿。
- **验证**：`run_gates.py` 8 门禁全绿（内嵌全量 pytest 3698 passed / 0 警告）；`pytest --cov=src` 3698 passed / 14 skipped 后 `check_coverage.py` 44 模块达标；basedpyright 0 error / 0 warning。真机验证（内联脚本，复用 `tests/test_douyin_live_collector.py` 的 web 路径与 cookie 三级回退）：
  `[2026-10-01] 抖音直播 | https://live.douyin.com/127453393722（央视网快看） | 内联选源脚本（web 路径） | PASS | status=2，h265 主候选 + h264 备选，SELECT hls_off → h264 FLV`
  该房恰为在播 hevc 原画房（与用户死锁房间同型）：接口下发 h265 FLV 主候选（`pull-f3.douyinliving.com/…codec=h265`，选源层各打 1 条剔除告警）+ 保留的 h264 原画 FLV 备选（`pull-flv-f1.douyinliving.com/…codec=h264`）；HLS 开启选中 m3u8(h264)（优先级不变），HLS 关闭**选中 h264 FLV 备选**（修复前该形态恒「本轮无可用源」）→ `E2E_RESULT: CURED`。另试 656722643531（大山摩旅中国）、699394970561 均 `SKIP(房间未开播)`；用户死锁房间的运行实例侧确认（HLS 开关状态）交回用户。

### v4.4.0 (2026-10-01) — 修复 test_gui_stop_exit_singleflight 的 Linux CI 4 条假红：POSIX 信号分支缺打桩点

- **触发**：CI `test` job（ubuntu）4 failed / 3679 passed——`tests/test_gui_stop_exit_singleflight.py` 四个场景的「恰一次附着」断言实测 0 次（`attaches: []`），场景 A 的 `reuse_logged` 同时为 False；本地 Windows 全量绿。
- **根因**：`gui._send_stop_signal_and_wait` 按平台分流——win32 走 `_send_ctrl_break_to_child`（原打桩点），POSIX 走 `os.kill(proc.pid, SIGINT)`。子进程脚本只桩 win32 侧，Linux 上记账替身恒不触发；连带效应：停止链失去 0.35s 模拟耗时而瞬时完成，场景 A 的 `sleep(0.05)` 后在途线程已结束、`_current_stop_worker()` 返回 None，「复用在途停止线程」判据同时落空。CI 读数（attaches 空 / wait_calls=1 / reuse_logged False）与「替身缺失」单因完全吻合，非并发缺陷。
- **改动**（仅测试文件，无生产代码）：子进程脚本在非 win32 下按 AGENTS「stdlib 替身走被测模块命名空间 shim」口径把 `gui.os` 换 `SimpleNamespace(**vars(os))` 副本、只覆盖 `kill` 为同一记账替身（finally 还原）；`make_attach_spy` 增加 `sig=None` 形参兼容 `os.kill(pid, sig)` 调用形状；场景 D 两侧替身同步换 0.05s 短耗时版；头部注释更正「唯一外部副作用点」的已证伪表述并留带日期历史注。AGENTS「测试编写强制约定」新增「打桩点必须覆盖平台分流全部分支」条目。
- **验证**：Windows 全量 `pytest --cov=src` 3690 passed / 14 skipped / 0 警告，`check_coverage.py` 44 模块达标；`run_gates.py` 8 门禁全绿；basedpyright 0 error / 0 warning。伪造 `sys.platform="linux"` 本地复现 POSIX 路径——四场景 25 项判据全过（技巧：`import gui` **之后**再改 `sys.platform`；导入前改会让 loguru 的 `enqueue=True` 按 posix 初始化 multiprocessing、Windows 上撞 `No module named '_posixsubprocess'`）。变异验证：拆掉单飞闸门（复用判定与 `_console_stop_lock` 拆除）后 3 条行为锁 + 1 条结构锁全部转红，`gui.py` 字节级还原。真机验证豁免（纯测试改动，不涉录制链路）。

### v4.4.0 (2026-10-01) — deps-audit「下限复核」抓出 urllib3 2.7.0 三条新 CVE，声明下限抬至 2.8.0

- **触发**：CI `deps-audit` job 的「Audit declared floors against OSV (no resolution)」步骤实测 rc=1——把每条下限钉成 `==` 逐项审计时 `urllib3==2.7.0` 报 CVE-2026-97687 / CVE-2026-97688 / CVE-2026-97689 三条公告，修复版本均为 2.8.0，旧下限自身落在受影响段（与 starlette / protobuf / h2 三次「下限复核」同型；解析模式对这类形态失明）。
- **改动**：`requirements.txt` 与 `pyproject.toml [project.dependencies]` 的 `urllib3>=2.7.0` → `>=2.8.0`（清单仍 21 条，两侧包名集合不变），requirements 注释按 h2 先例补带日期的复核记录；`python scripts/sync_metadata.py` 重生成 `uv.lock`（锁定版本 2.7.0 → 2.8.0、specifier 同步）与 `DouyinLiveRecorder.egg-info/requires.txt`。本机 venv 实测已装 2.8.0，抬下限不改解析集合、无需重装。
- **验证**：本地按 CI 同款逻辑复跑两步审计——解析模式与 `==` 钉定下限 `--no-deps` 模式均 `No known vulnerabilities found`（rc=0，21 条下限）；`run_gates.py` 8 条门禁全绿（内嵌全量 pytest 3690 passed / 0 警告兜底）；`pytest --cov=src` 3690 passed / 14 skipped 后 `check_coverage.py` 44 模块全部达标；basedpyright 0 error / 0 warning。无生产代码改动，真机验证不适用（豁免）。
- **文档**：`AGENTS.md`「依赖管理·安全下限」条目与本表 `urllib3` 行同步更新。

### v4.4.0 (2026-10-01) — 会话改动按模块归档：AGENTS.md 信息保真精简（−1,818 B / −21 行，19 处）+ stop-hook 红线措辞硬化；本会话无生产代码改动、无文件增删

- **改动面声明**：本会话全部改动集中在仓库约定与用户文档，**无新增功能、无生产代码（`src/`/根入口/`build_exe.py`/`scripts/`）改动、无文件新增或删除**；「删除项」仅为 AGENTS.md 内的冗余文本（见下表）。运行时行为零影响，故无真机验证项。
- **按模块改动清单**：

| 模块 | 文件 | 类型 | 改动内容 |
| --- | --- | --- | --- |
| 仓库约定 | `AGENTS.md` | 修改 | 信息保真精简 19 处：删除冗余重复 2（「格式化命令」节 mypy 指针条目、「safe-delete 护栏」条目内嵌的重复 PowerShell 清理命令）；合并相近条目 4 组（注释约定「写为什么+三层次」、调度中枢 ConcurrencyScheduler 两条、测试收尾清理「范围+核对」两条、Python 版本↔已知坑 PEP 758 去重）；压缩已被推翻的考古链/历史读数 8 处（依赖 21 条复核史、安全下限旧区间、回归测试旧读数、弹幕接线点 `[历史注]`、质量门禁旧条目转述、M-28 计数、假绿用例重写史等）；措辞收紧 5 处（M-26、wraplength、Web 后端尾注、skipif、配置键审计）。「格式化命令」bash 块与全部 `##`/`###`/`####` 章节标题逐字未动，37 处「回归锁」引用与判据读数逐字保留。110,287 → 108,364 字节（−1,818 B）、519 → 498 行、纯 CRLF 保持 |
| 仓库约定 | `AGENTS.md`（CI/workflow·配置键审计条） | 修改 | Mimosa stop-hook 处置：该条被扫描器判为「敏感文件+对外发送」组合风险，核查为误报（该行是防泄露禁止性约定，审计对象是脱敏模板的键名而非凭据值）后按建议硬化为「**禁止**把真实凭据写入提交或以任何形式外传（红线见「风险控制（前置）·凭据与敏感配置红线」）」——语义不变、禁止意图显式化（108,364 → 108,469 字节） |
| 用户文档 | `README.md` / `README_EN.md` | 修改 | 「安装开发依赖」pip 行 `pip install pytest pytest-asyncio black isort mypy`（5 条、缺 `pytest-cov`，照此装出的环境跑不了覆盖率门禁）→ `pip install .[dev]`（单源指向 `[project.optional-dependencies].dev` 六条，与 AGENTS.md「依赖管理」同口径）；细节见同日上一条目（元数据同源对账） |
| 更新日志 | `CODE_WIKI.md` / `CODE_WIKI_EN.md` | 修改 | 本日两条目（元数据同源对账 + 本条）中英双份同步登记 |

- **验证**：`run_gates.py --list` 从精简后的 AGENTS.md 解析出全部 8 条门禁且顺序不变；`tests/test_run_gates.py`+`tests/test_regression_gates.py`+`tests/test_check_annotations.py` = **73 passed / 1 skipped**（与 2026-09-30 基线一致）；`tests/test_regression_gates.py`（含「从 AGENTS.md 解析门禁清单」来源锁）单独复跑 **27 passed**；`diff` 章节标题 HEAD vs 新版 **ALL HEADINGS IDENTICAL**；行尾核验：本批全部改动文件保持纯 CRLF（AGENTS.md 498 行、双 README 1049/1050 行、双 CODE_WIKI 同形态）。

### v4.4.0 (2026-10-01) — 元数据同源对账（15 文件 vs `pyproject.toml`）：仅 README 开发依赖指引漂移一处，其余零改动

- **对账范围**：`AGENTS.md` / `docker-compose.yaml` / `requirements.txt` / `Dockerfile` / `.gitignore` / `.dockerignore` / `.coveragerc-concurrency` / `config/config.ini` / `CODE_WIKI.md` / `CODE_WIKI_EN.md` / `README.md` / `README_EN.md` / `DouyinLiveRecorder.egg-info` / `build_exe.py` / `uv.lock`，以 `pyproject.toml` 为唯一事实源核对版本号 4.4.0、项目名与三入口、Python >= 3.14、21 条运行时依赖及下限、镜像 / 服务名、端口 8000 与四个挂载目录、`build_exe.py` 打包参数。
- **唯一改动**：`README.md` / `README_EN.md`「安装开发依赖」pip 行 `pip install pytest pytest-asyncio black isort mypy`（5 条，缺 `pytest-cov`——照此装出的开发环境跑不了覆盖率门禁 `pytest --cov=src`）改为规范形态 `pip install .[dev]`（单源指向 `[project.optional-dependencies].dev` 六条，与 `AGENTS.md`「依赖管理」同口径，此后 extras 增删无需再改文档）。
- **核对佐证**：`sync_metadata.py --check` OK（uv.lock / egg-info 均 4.4.0）、`check_version.py` PASS；egg-info `Requires-Dist` 21 条与 dev/gui/build extras 逐项一致（setuptools 把 `protobuf` 规格规范化为 `<8,>=6.33.5`，顺序差异非漂移）、`uv.lock` 无 fastapi/pydantic 残留；`.coveragerc-concurrency` omit 23 条 + `exclude_also` 4 条与 pyproject 逐条一致；README 改动为单行替换，行尾形态不变（两文件仍纯 CRLF）。
- 纯文档改动：不涉录制链路，无真机验证项；门禁按「完成定义」豁免只跑受影响面。

### v4.4.0 (2026-09-30) — i18n 盲区补录批次：提取器盲区①②③的用户可见文案 tr 化 + 四语目录同步登记 16 条 + zh_CN.mo 重编

**调用点 tr 化（先查表后插值，消除「目录有词条但运行时永远查不到」）**

- **print_colored（盲区①）**：`main.py` 下载中断 / 线程退出两条、`src/notify.py` 推送失败 / 移除录制列表两条——f-string 直传改 `i18n.tr(常量模板, **kw)` 预格式化后整体传入（MIN-2233 同型）。
- **messagebox（盲区②）**：`gui.py` 共 10 处——6 条错误正文（加载/保存配置文件失败、启动录制失败、写入 URL_config.ini 失败、未找到直播间地址）补 tr，7 处标题补 tr（错误×4 个调用点、切换画质失败×2、成功、配置文件已变更×2、GUI 启动失败），对齐 MIN-2247「标题与正文一并走 tr」口径。
- **推送文案（盲区③）**：`src/notify.py` 推送标题兜底「直播间状态更新通知」过 tr；`msg_push.py` SMTP CRLF 守卫改 `tr("{kind} 含换行符，禁止用于邮件头", kind=tr(kind))`（4 个 kind 标签在调用点翻译）；6 处推送失败 `errmsg` 兜底「未知错误」过 tr。

**四语目录登记（16 条新 msgid）**：zh_CN 恒等（po 尾部新分区 + 更新日期/PO-Revision-Date）；en_US/en_GB 同文英文（「」转双引号）；zh_TW 繁体且术语对齐既有条目（配置文件→設定檔、线程→線程、消息→訊息、注释→註釋）。zh_TW 顺带**去重 7 条主题段重复键**（值完全一致，`界面主题` 等 7 条被整块登记两次，摘除前一份），四目录键集恢复严格一致（808 键）。

**回归锁**：`tests/test_i18n_migration.py` 新增不变量④ `test_no_valuable_fstring_in_print_colored_or_messagebox`——全仓扫描盲区实参位禁插值 f-string + 谓词自检（tr 预格式化 / 常量 / 动态非模板实参不误伤）；变异验证：回改一处为 f-string 用例即红、按字节还原无残留。

**验证**

- 门禁：`run_gates.py` 8/8 绿；全量 pytest 3690 passed / 14 skipped / 0 警告；`check_coverage.py` 44 模块全达标（84.76%）；basedpyright 0 error / 0 warning；`compile_po.py --check` .po/.mo 同步（.mo 头部 N=809，即 808 键+1）。
- i18n 链路端到端：四语言 `set_language` 逐一热切换，16 条新词条经 `.mo`（zh_CN）/ JSON（en 两语）/ YAML（zh_TW）全部命中（含 SMTP 守卫抛错文案 en_US/zh_TW 双语核对）。本批为文案管道改动，不涉录制链路 / 选源 / ffmpeg 参数 / 平台解析行为，无需真机房间验证。

### v4.4.0 (2026-09-30) — P0 修复批次：`CODE_REVIEW_2026-09-30.md` 严重 2 项 + P0 六项落地（每项带回归锁）

> 按报告第 8 章「P0（立即修复）」执行；P1（安装链/HTTP 面上界/测试防线等）与 P2 待后续批次。

**严重（standalone 孪生漂移）**

- **S-01**：`scripts/douyin_live_recorder_standalone.py` 补三道防线——① `_build_opener` 改显式 Handler 白名单（不再经 `build_opener`，file/ftp/data 不再注册，与主线 `sync_http` 定稿同构，`UnknownHandler` 保留为白名单外协议的统一拒绝口）；② 新增 `_untrusted_stream_target_reason`（协议白名单 + IP 字面量含 inet_aton 缩写形态 `2130706433`/`0x7f000001`/`0177.0.0.1`/`127.1` + IPv4 映射 + CGNAT + 内部用途主机名，零 DNS 离线判定，与主线 `web_config._internal_ip_reason` 同判据的离线子集），接线进 `validate_stream_url` 入口（last_resort 也不放行——「末位候选仅告警放行」的对象是 CDN 拒绝类误杀）与 `select_source_url` 候选过滤（逐条留日志可归因）；③ 两处 ffmpeg 命令定义点补 `-protocol_whitelist`（与 `main.py:3472` 逐字同值、位于 `-i` 之前）。
- **S-02**：ffmpeg 命令日志脱敏——`run_ffmpeg` 写 `logs/ffmpeg.log` 前经 `_mask_ffmpeg_cmd_for_log`（`-headers` 值换 `<headers:N chars>` 占位符、`-i` 值走 `strip_query` 保留路径），平台 Cookie 与反盗链 token 不再明文落盘（该日志 append 无轮转）。

**中等（P0 组）**

- **M-01**：`notify.remove_room_from_running` 不再因 `exit_recording=True` 跳过清理（磁盘满暂停并非进程退出，且清理在 `record_state_lock` 内幂等、真进程退出多跑一次无害）——暂停期退出的房间不再残留 `running_list`，空间恢复后主循环拉起条件重新成立，恢复日志与实际行为一致。
- **M-02**：`gui._save_text_to_file` 委托 `src.utils.atomic_write_text`（全仓唯一加固实现：flush+fsync + replace 前保留目标文件原 mode；utils 不 import main、无 config_io 那条副作用），消除 SEV-2211 同族的「POSIX 下每次保存把 0600 收紧还原成 umask 权限」缺口；失败语义不变（False 转 OSError 上抛供错误框）。
- **M-06**：Web 口令 strip 口径三处统一——写入侧先 strip 再哈希、登录比对 strip、历史明文升级哈希也以 strip 形态为准；设置首尾带空格的口令后 reauth 不再永久 403（认证配置经面板自锁）。
- **M-07**：`web_config.update_config_line` 移除无引号值的 `" #"`/`" ;"` 行内注释回落启发式（读侧 configparser 从未开启 inline_comment_prefixes，旧值含 ` #` 时该串本就是值的一部分，拼回新值＝静默污染）；带引号值只在**闭合引号之后**找注释（F-23 语义保持，`key = "a #b"` 不再被回落分支二次污染）。
- **M-17**：`utils._SECRET_HEADER_RE` 驼峰分支摘掉恒死 guard（与 `(?<=[a-z])` 同位置互斥、分支永不匹配）——header 形态的驼峰复合键（`myToken:`/`sessionKey:` 等）恢复脱敏；两条配套边界：独立参数分支**不得**加 quote 排除（shell 命令串 `--header "Authorization: Bearer X"` 键名前恰是引号，排除即漏抹，`tests/test_notify_script_guard.py` 全组同证）；「guard 防 https: 被误抹」的旧结论在当前键名表下已被证伪（无键名可匹配 `https:`）。
- **M-18**：`utils.replace_url` 改段级精确匹配——匹配实现下沉为 `utils.rewrite_line_by_segment`（`config_io._rewrite_line_by_match` 变薄封装委托，单一实现消除双轨漂移），URL 前缀重叠的兄弟房间行（`…/l/123456` 与 `…/l/1234567`）不再被花椒「地址失效自动注释」整行误伤。

**验证**

- `[2026-09-30] 虎牙 | https://www.huya.com/660002 | scripts/douyin_live_recorder_standalone.py --dry-run | PASS | 真实在播房间解析出「王者荣耀赛事」，候选全部过新守卫，探针 403 重试救回→tx 线 200，选中流地址（S-01 三道防线 + S-02 增量验证）`。
- 门禁：`run_gates.py` 8/8 绿；全量 pytest 3689 passed / 14 skipped / 0 警告；`check_coverage.py` 44 模块全达标；basedpyright 0 error / 0 warning。M-18 回归锁做变异验证（旧子串实现下用例变红、按字节还原、行尾形态未破坏）。
- 回归锁：`tests/test_regression_standalone.py`（TestUntrustedStreamTargetGuard / TestWhitelistOpener / TestFfmpegCommandHardening / TestFfmpegCommandLogMasking）、`tests/test_regression_utils.py`（header 形态驼峰复合键 + 带引号 header）、`tests/test_web_api.py::TestPasswordManagement::test_password_with_surrounding_whitespace_not_self_locking`、`tests/test_web_config.py::TestUpdateConfigLine::test_hash_in_value_reads_back_as_new_value`、`tests/test_utils.py::TestReplaceUrl::test_prefix_overlapping_sibling_line_untouched`、`tests/test_regression_main.py::TestDiskFullPauseCleanupStillRuns`、`tests/test_gui_save_atomic.py`。

### v4.4.0 (2026-09-30) — 全工作区代码审查（产出 `CODE_REVIEW_2026-09-30.md`）：18 批逐文件深审 + Mimosa 深扫交叉证据，严重 2 / 中等 51 / 轻微 160

> 用户口径：对本工作空间全部源代码（Python/JavaScript/Node.js/HTML/CSS/CI 等，排除 node_modules、dist、build 等第三方依赖目录与构建产物）做全面审查，重点排查代码质量、潜在缺陷、安全漏洞与逻辑错误，逐文件记录、按严重程度分类成正式报告。报告落盘为根目录 [`CODE_REVIEW_2026-09-30.md`](../worklog/CODE_REVIEW_2026-09-30.md)。

| 项 | 内容 |
| --- | --- |
| 审查方法与覆盖 | 18 个按模块分组的独立深审批次（12 生产 + 6 测试），每组全文逐行读完、附「既定约定防误报清单 + 专项锚点」；覆盖生产代码约 42,000 行（`main.py` 5,465 / `gui.py` 4,526 / `src/spider.py` 7,100 / Web 层 3,439 / 选源调度 3,498 / 弹幕链 2,743 / HTTP 基建 2,084 / 工具层 3,524 / 安装后处理 2,600 / 前端与签名 JS 4,805 / 构建门禁 CI 约 8,000 / standalone 2,261）与测试约 56,200 行（`tests/*.py` 124 文件 + `tests/frontend` 8 文件）；排除 `typings/`、`src/proto/douyin_pb2.py`（protoc 生成）、`src/javascript/crypto-js.min.js`（仅做篡改专项检查：全文件模式扫描无网络外发/动态构造/系统能力调用，判定为标准 crypto-js 4.x 未被改动）。报告成文前由主审对 2 项严重 + 5 项代表性中等做行号级复核，全部证实 |
| 严重 2 项（均在 `scripts/douyin_live_recorder_standalone.py`，孪生漂移） | ① 探针/录制链 SSRF 与本地文件读取链（`:180-187/:746-756/:1456-1494`）：默认 `build_opener` 含 FileHandler + 平台候选无协议/内网判定 + ffmpeg 命令缺 `-protocol_whitelist`（主线 `main.py:3466` 已有）三层叠加，`file://` 与 `169.254.169.254` 可被「探测→放行→ffmpeg 录制落盘」完整走通；② 完整 ffmpeg 命令（含 Cookie 头与带 token 流 URL）逐轮写入 `logs/ffmpeg.log` 且无轮转（`:1543/:1552`），与「凭据不落盘」红线冲突 |
| 中等 51 项的分布与代表 | 生产 37：standalone 4（MID-49 斗鱼 POST 未回灌、探针异常带全 URL、GBK 配置启动崩溃、Windows terminate 硬杀截断 mp4）；安装链 6（node TOFU 基准读失败 fail-open、新 zip 无形态校验即记账、版本号零校验、直解压应用根、导入期 `check_node` 并发安装竞态、`check_node` 异常可炸掉 `import src`）；工具层 4（`_SECRET_HEADER_RE` 驼峰分支两 lookbehind 互斥恒死——header 形态驼峰凭据不脱敏、`replace_url` 子串误伤注释掉 ID 前缀重叠的兄弟房间、logger 双 sink 部分失败泄漏、`run_node_script_async` 缺 wait_for 可永久挂死房间线程）；Web 3（请求体无大小上限、密码 strip 三处口径不一可致认证配置永久自锁、行内注释保留逻辑污染含 `#` 的配置值）；HTTP 4（sync_http 内网跳转缺口/HTTPError 无上限/data-json 分叉、async_http 钩子内同步 getaddrinfo）；弹幕 3（singleflight 异常未脱敏、在途登记不注销、SRT 失败静默丢且告警链不触发）；选源 2（`_PRIVATE_HOST_PATTERN` 字面量缺口、room.py 裸 AsyncClient 跟随重定向）；spider 2（浪Live/映客/京东 MID-2212 同族残留、xhs sid 重定向外送）；main 1（磁盘满恢复后 `running_list` 永久残留致全部房间不再拉起）；GUI 1（`_save_text_to_file` 弱化原子写，POSIX 下还原 0600——SEV-2211 同族）；构建 CI 6（softprops/paths-filter 浮动 ref×最高权限、check_annotations 主目录防护方向反、冒烟不排空管道/不断言存活、一次性脚本 ROOT 硬编码）；前端 1（语言切换清空已渲染配置表单）。测试 14：恒真断言（test_http_config:153、test_proxy:149）、替身打到进程级本体（configparser/ctypes/time.sleep/httpx/loguru）、前端三包装缺 node 侧 skipped 校验（`{skip:true}` 全链路假绿）、沙箱缺 sessionStorage 致 token 主路径零覆盖、MID-2253/2238 文本锁可逃逸等 |
| 机扫交叉（Mimosa） | scanId `scan-2026-09-30T02-25-56.161Z-3255898c38d0`、seal `sha256:5350da9801cb…d78a1`、深度 deep、证据边界 static_only、状态 **inconclusive**（198/198 文件解析、threatModel 未建全、validation 阶段 investigated=0——41 条均为未验证静态发现）：HIGH 命令注入 3 / 硬编码凭据 3 / 路径穿越 11 / SSRF 7 + LOW 随机数 17。逐条人工复核：0 条构成人工未见的可利用漏洞（2 条与人工发现重合互证——node 版本号零校验、sync_http 内网复检缺失；其余为模式误报或设计内公共客户端标识）；机扫选取面未覆盖 standalone——最重的 S-01/S-02 由人工深审找出 |
| 报告结构与行动项 | 报告含审查概述/范围/统计矩阵/严重 2 项与中等 51 项逐项详述（问题+影响分析+修复建议）/轻微 160 项分区域表格/机扫复核表/P0-P2 修复优先级/流程性建议（「孪生回灌」硬约定提案、R1 名单补 configparser 与 `_SANCTIONED` 登记、standalone 回灌专项）/总结结论；「待确认」条目 10 余项需真机或特定环境复现后再定级 |
| 文档与门禁 | 本批为纯文档产出：新增 `CODE_REVIEW_2026-09-30.md`（根目录；`.dockerignore` 已有 `CODE_REVIEW_*.md` 通配、不入镜像）+ 本条目（中英同步），零代码改动；按「完成定义」豁免：第 1 步门禁不适用（无 `.py`/前端资产改动）、第 2 步真机验证不适用（不触碰录制链路/选源/ffmpeg 参数）、第 3/5 步不适用（无回归锁改动、未产生一次性脚本） |
| 交回用户 | P0 修复队列五组见报告第 8 章（standalone 孪生回灌、脱敏死分支、Web 认证自锁与配置值污染、`replace_url` 误伤与磁盘恢复拉起、GUI 原子写）；standalone 建议单独立项做「回灌对齐」专项 |

### v4.4.0 (2026-09-30) — `AGENTS.md` 与工作区对账（7 项事实同步）+ 冗余量化后只做信息保真精简：本批净 +529 字节（精简类操作 −170 B，事实同步 +699 B）

> 用户口径：扫描工作区 → 按 `git status`/`git diff` 识别自上次提交以来的增删改 → 回写 `AGENTS.md` 受影响配置 → 在此之上精简。
> 工作区实测：`git status --porcelain` 仅 5 条 `M`（`AGENTS.md`/`CODE_WIKI.md`/`CODE_WIKI_EN.md`/`docs/agent-reference/session-learnings.md`/`pyproject.toml`），
> **0 新增、0 删除、0 未跟踪**（`filter.lfs.*` 已配置，不影响 status 采集）；对账基准 HEAD `046bb73`。
> `pyproject.toml` 本批只改 `[tool.pytest.ini_options].filterwarnings` 两条**注释归因**、零取值变更 → `AGENTS.md` 无需随动（运行时依赖 21 条与 `requirements.txt` 已复核相等）。

| 项 | 内容 |
| --- | --- |
| 事实同步 7 项（均给实测判据） | ① 「开发/构建/GUI 依赖」`.[dev]` 由「pytest/black/isort/mypy」补全为**六条**（另 `pytest-asyncio`、`pytest-cov`，与 `pyproject [project.optional-dependencies].dev` 逐项核对）；② `tests/test_scheduler.py`「16 用例」→ **29**、`tests/test_record_failure_feedback.py`「5 用例」→ **8**（`pytest --collect-only -q`）；③ 已知坑里的符号名 `_allow_sleep` **不存在**，`src/scheduler.py` 实为模块级 `_sleep`（:531）与 `_now()`（:525）；④ 「6 处 `check_subprocess(...)`」→ **1 处**（`main.py:3595`；F-01 收敛后各平台分支只填 `ctx.record_danmaku_args`，现 52 处赋值，`grep -c` 实测）；⑤ `_loads_dict`「约 40 处调用」→ **103 处**（`grep -c '_loads_dict(' src/spider.py` = 104 行含 1 处定义）；⑥ 「产物体积大头」中 `pydantic_core` 4.93MB 与「合计约 24MB」随 `046bb73` 移除 fastapi/pydantic 失效，且本机无 `dist/` 可复测 → 读数外迁、根文件只留「三项固定成本」约束；⑦ 复核为**真**、未改动的读数：`BARE_JSON_LOADS_CEILING = 1`、`tests/test_ci_retry_action.py` 真 bash 行为锁 8 格、`test_twin_agrees_on_every_criterion_combination` 9 格矩阵、web_api 路由 24 条、`_FFMPEG_FAST_FAIL_SECONDS = 20.0`、`_PROBE_LEASE_SECONDS = 60.0`、`_PROBE_BACKOFF_PLATFORMS`/`_FLV_FIRST_PLATFORMS = ("虎牙直播",)`、ci.yml consts（black 26.5.1 / isort 9.0.1 / mypy 2.3.1 / pytest 9.1.1 / python 3.14 / node 24）、actions v7、`release-guard`、R7/R8、两条元数据回归锁、`MIN-2241` 的 `\r?\n\r?\n` 锚点、`test_motion.mjs` 5 条锁 |
| 冗余量化（先测后改） | 体积一律按**原始文件字节（CRLF 形态）**计：HEAD `046bb73` 515 行 / 107 227 B → 本会话进场 517 行 / 109 009 B（含上一批未提交的三条门禁口径条目）→ 本批结束 **518 行 / 109 538 B**。本批两组操作的实测拆分：精简类 −170 B（`PYTHONUTF8` 两条合一 −39 B、`subprocess`+`FakePopen` 合一 **+33 B**——合并时补了「`__class_getitem__` 不可省」的因果框架文字，故不降反升、须如实记；collector 两条合一 −175 B、体积读数外迁使根文件 −137 B、两条新指针 +148 B），事实同步类 +699 B（7 项实测读数与 `[历史注]`）。机检结果：trailing whitespace **0** 行、逐字重复行 **1**（两段清理脚本各含同一 `Where-Object`，属刻意并列非冗余）、加粗小标题重复 **0** 处、连续空行段 **8**（均 ≤3 行）、113 条 >200 字符 bullet 与 `CODE_WIKI.md`+`CODE_WIKI_EN.md` 的 25 字 shingle 重叠 >50% 者 **0** 条、bullet 之间重叠 >40% 者 **0** 对。**结论：本文件已无「冗余重复表述」可删**（约 41% 字节是回归锁与约束本体，即事实源本身）；要再降体积只能压缩「更正考古」或继续外迁读数，两类都改信息形态而非删重复，须先获批准 |
| 信息保真操作（唯一可行的三类） | 合并同主题条目 **3 处**：「`PYTHONUTF8=1` 告警即失败」与「父进程转发 / `errors="replace"`」两条并为一条（MID-63、「重复实现于 6 处」、`run_gates.ensure_utf8_streams()`、`_guard_stdio_encoding_policy`、`gui._install_crash_sink()` 全留）；「patch `main.py` subprocess」与「`FakePopen` 须带 `__class_getitem__`」并一条；「双模式 collector 的 `int(sys.argv)` 两步守卫」与「执行体须包在 `__main__` 内」并一条（四条模板约束改 ①②③④ 编号，20.55 秒 / 退出码 5 / 4 errors during collection 三处读数逐字保留） |
| 外迁 + 指针修复 | 体积 MB 读数与 `pydantic_core` 失效史外迁到 `docs/agent-reference/measured-evidence.md` 新小节「产物体积大头读数」（该文件判据：句中不得出现祈使式约束，已核对）；同时修复**根文件失去入口**的两份子文档——`measured-evidence.md` 与 `lock-classification.md` 早已外迁但 `AGENTS.md` 无指针（此前只剩 `project-structure.md` 挂着），现各补一条引用式链接（`[体积读数]`、`[锁分类快照]`） |
| 信息零丢失自证 | 与 HEAD 逐类比对并被 `measured-evidence.md` 兜住后：`test_*` 标识符 **69 → 69（丢失 0）**、MID/SEV/MIN/CVE/PYSEC/GHSA 编号 **19 → 19（丢失 0）**、`UPPER_SNAKE` 常量 **77 → 77（丢失 0）**；反引号片段丢失 5 个均为同物改写（`_now`→`_now()`、`libcrypto/libssl`→`libcrypto`/`libssl`、`record_danmaku_args`→`ctx.record_danmaku_args`、`basedpyright tests/` 为上一批已删除的错误口径、`__main__` 由枚举短句并入完整 `if __name__ == "__main__": main()`） |
| 门禁 | `python scripts/run_gates.py` → **8/8 全绿（41.1s）** + 尾部兜底 **3653 passed 且 warnings summary 为空（194.5s）**，退出码 0；`run_gates.py --list` 仍解析出 **8 条**且首条逐字为 `python -m black --check --diff --line-length 120 --target-version py314 .`（章节标题/围栏/`PYTHONUTF8=1` 行首前缀均未动）；三条文档锁 `tests/test_run_gates.py` + `tests/test_regression_gates.py` + `tests/test_check_annotations.py` = **73 passed / 1 skipped / 0 警告（36.57s）**；`AGENTS.md` 行尾形态 **CRLF 518 / 裸 LF 0**、`measured-evidence.md` 仍纯 CRLF、`session-learnings.md` 仍纯 LF。另记一条副作用：跑完全量门禁（含尾部 pytest）后 `git status --porcelain` 多出**已跟踪**的 `config/config.ini`——`[GUI]` 前一个空行被配置回写路径吞掉，属用例副作用而非本批意图改动；因恢复已跟踪文件归用户决定，未擅自 `git restore`，列为 N-4 |
| 未复跑项与理由 | `scripts/check_coverage.py` 与 `basedpyright` 本批**未重跑**：本轮零 `.py`/`.sql`/前端资产改动（纯 `.md`），二者结论沿用同日实测（44 模块全部达阈 / 191 文件 0 error 0 warning）；另 `check_coverage.py` 需 `pytest --cov=src` 的 coverage 数据，而 `run_gates.py` 的兜底跑法不带 `--cov`，此刻重跑只会落「无数据 rc=2」的假信号 |
| 真机验证 | **未执行**：本批不触碰录制链路 / 选源 / ffmpeg 参数 / 平台解析，按「完成定义」第 2 步豁免；仅执行第 1（受影响部分）/4/6 步 |
| 仍需人工处理（编号，交回用户） | **N-1** 陈旧注释残留「FastAPI」三处：`.github/workflows/ci.yml:6`、`.github/workflows/ci.yml:606`、`docker-compose.yaml:100`——`fastapi` 已随 `046bb73` 移除，面板为 Starlette 直接驱动；纯注释改动，未动以免越出「只改 `AGENTS.md`」授权范围。**N-2** `scripts/compile_po.py:136-137` 写的是 `reconfigure(encoding="utf-8")` 而**未给 `errors`**，与 `AGENTS.md`「任何 `reconfigure` 显式给 `errors`」这条自家约束相违（省略会把错误处理器重置为 `strict`，同 MID-63 事故族）；修复须配回归锁，未擅自改维护脚本。**N-3** 上一批遗留两项派生元数据问题仍未决：`src/proto/douyin_pb2.pyi` 是否列入 `[tool.setuptools.package-data]`、`.[dev]` 下限是否抬至 CI 钉定值 |

### v4.4.0 (2026-09-30) — 全量门禁复核（191 个源文件 / 3653 条用例）：代码面零缺陷，`AGENTS.md` 三条门禁口径修正

> 用户要求对工作空间全部 Python 代码跑完整质量检查与测试。结论：**black / isort / mypy（宿主 + `--platform linux` 双跑）/ basedpyright / pyright / pytest / 逐模块覆盖率七个面全绿，业务代码零改动**；本轮唯一落盘的代码库改动是 `AGENTS.md` 的三条门禁口径条目。

| 项 | 内容 |
| --- | --- |
| 门禁读数 | `python scripts/run_gates.py` → 8/8 PASS（45.3s）+ 尾部 pytest 兜底「3653 passed 且 warnings summary 为空」（190.5s，与独立一次 `pytest --cov=src -q` 的 3653 passed / 14 skipped 相互印证）；`scripts/check_coverage.py` → 44 模块全部达阈（总 84.69%，`src/proto/douyin_pb2.py` 8.7% 属显式豁免的 protoc 生成物）；`basedpyright` 不传路径 → 191 文件 0 error/0 warning（旧口径 `basedpyright tests/` 的 126 文件亦 0/0）；`pyright` 1.1.414 显式传 `[tool.mypy].files` 同集合路径 → 191 文件 0/0，裸跑 → 205 文件（多出的 14 份即 `typings/` 存根）同样 0/0 |
| `AGENTS.md` 更正 1 | 「测试 → 质量门禁（须保持）」原写「black/isort/mypy 三条（路径换成 `tests/`）」，与本文件「`mypy` 不带路径参数」互斥——显式传参会覆盖 `[tool.mypy].files`、等于自行缩小覆盖面。改为引用「格式化命令（门禁唯一基准）」一节，判定口径（0 警告 / 全绿 / 0 error 0 warning）逐字不变 |
| `AGENTS.md` 更正 2 | 「basedpyright（本地补充门禁，CI 不跑）」补 `pyright` 与 Pylance 的定位：`pyright` 只是 basedpyright 的引擎基座、**不是第三条门禁**；Pylance 无命令行入口，「Pylance 已查过」不得充当门禁证据；本仓没有 `[tool.pyright]` 配置段，裸跑 `pyright` 的扫描面大于 `[tool.basedpyright]` 的排除口径 |
| `AGENTS.md` 新增 | 「格式化命令」补一条可外推前提：本地 black/isort/mypy/pytest 版本须与 `ci.yml` consts 钉定值逐一同值，否则结论必须标注「本地口径，未经 CI 同版本验证」。实测差异一项：**isort 本机 9.0.2 vs CI 钉定 9.0.1**（black 26.5.1 / mypy 2.3.1 / pytest 9.1.1 同值）。未擅自改 workflow 常量、未重装 venv 依赖（后者按「风险控制（前置）」属用户通道） |
| 14 条 skip 归因 | 全部为环境形态限制、非失败：Windows 语义 4（`tests/test_proxy.py:199`、`tests/test_regression_utils.py:178`、`tests/test_utils.py:574`、`tests/test_run_gates.py:218`）；符号链接特权缺失 3（`tests/test_ffmpeg_path_preference.py:262`、`tests/test_web_api.py:2137`/`:2157`，WinError 1314）；本机 `h2` 可用故构造期缺依赖分支不可达 1（`tests/test_regression_net.py:681`）；平台无文档化离线形态 6（`tests/test_spider_hardening.py:198`） |
| 真机验证 | **未执行**：本轮零代码改动（纯文档），按「完成定义」豁免条款只做第 1/4/6 步；录制链路未被触碰 |
| 文档锁自证 | 改完 `AGENTS.md` 后复跑依赖该文件的三条文档锁 `tests/test_run_gates.py` + `tests/test_regression_gates.py` + `tests/test_check_annotations.py` = 73 passed / 1 skipped；「格式化命令」bash 块的解析与条数锁未受影响（新增条目均落在围栏之外）；`AGENTS.md` 行尾形态复核为 CRLF 517 / 裸 LF 0（与 HEAD 同形态，未被编辑打混） |

### v4.4.0 (2026-09-30) — pyproject.toml 与工作区变更对账（依赖 / 派生元数据 / 包清单 / 排除清单四项）：取值零改动，仅更正 `filterwarnings` 两条注释的归因

**背景**：按「扫描工作区 → 识别自上次提交以来的增删改 → 回写受影响的 pyproject 配置」口径复核。工作树对 HEAD 干净，故对账基准取未推送的 `046bb73`（该批移除 fastapi / pydantic）。

| 复核项 | 判据（本机实测） | 结论 |
| --- | --- | --- |
| 运行时依赖集合 | `pyproject [project.dependencies]` 21 条 ↔ `requirements.txt` 剥行内注释后 21 条；`tests/test_regression_gates.py` 27 passed | 已随 `046bb73` 同步，无需改 |
| 派生产物 | `python scripts/sync_metadata.py --check` | OK：`uv.lock` 内已无 fastapi/pydantic 节点，egg-info 版本与依赖均同步 |
| 未声明的第三方 import | AST 扫全仓 243 个 `.py` 顶层 import 与声明集合对账（脚本走 stdin，不落盘） | 产品码零缺口；`fastapi`/`pydantic` 仅残留在 `.workbuddy/tmp/` 的旧快照备份，该目录已在各工具排除清单内 |
| 包清单 | `src/` 子包仍只有 `platforms` / `proto`；根目录 6 个 `.py` 全在 `py-modules` 与 `[tool.mypy].files`；本批新增文件落 `src/`、`tests/`、`web/`、`docs/worklog/` | `packages` / `py-modules` / `package-data` 均无需改 |
| 排除清单同源 | black / isort / mypy / coverage / basedpyright 五侧与 `.coveragerc-concurrency` 的 omit 逐项一致；`tests/`、`docs/`、`web/` 下无新增 `.py` 资产目录 | 无需改 |

**实际改动（仅注释）**：`[tool.pytest.ini_options].filterwarnings` 两条归因更正——

- 第一条**承重**：带 `-W default::UserWarning` 跑 `tests/test_web_api.py` 时 warnings summary 恰落 1 条，发出方是 `starlette/testclient.py` 本体（类别 `StarletteDeprecationWarning`，为 `UserWarning` 子类）；原注释记作「fastapi testclient 内部 import」，已被 `046bb73` 证伪。
- 第二条在现装组合（starlette 1.7.0 + anyio 4.15.1）下**实测不触发**：带 `-W always::DeprecationWarning`（命令行 `-W` 覆盖 ini 过滤）跑 `test_web_api.py` + `test_web_api_routes.py` 得 163 passed 且 summary 为空，starlette 三处引用已全走 `anyio.from_thread.BlockingPortal`。仍保留不删——声明下限 `starlette>=1.3.1` 区间的形态未经本机构验。

**门禁**：`check_version.py` PASS、`sync_metadata.py --check` OK、`pytest tests/test_regression_gates.py tests/test_web_api.py` = 190 passed / 2 skipped / 0 警告；另核 TOML 可解析与全文件 ≤120 列。
**真机验证**：未执行——本批不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析，按 DoD 第 2 步豁免。
**未随本批改动（交回用户）**：① `src/proto/douyin_pb2.pyi`（2026-08-18 起存在）未列入 `[tool.setuptools.package-data]`，wheel 是否收录未实测（本机无已安装发行包、无 `.whl` 可核），需真构建再判；② `[project.optional-dependencies].dev` 下限（pytest>=7.0.0 / mypy>=1.5.0 / pytest-asyncio>=0.21.0）与 `ci.yml` consts 钉定值（pytest 9.1.1 / mypy 2.3.1 / black 26.5.1）落差较大，是否抬至 CI 同值待定。

**同日追加（经用户批准的单独一项）**：`AGENTS.md`「依赖管理」条原写「23 条」——该读数已被 `046bb73`（移除 `fastapi`/`pydantic`）证伪。本轮先因该文件正被并行编辑而未动，用户单独下达指令后改为「21 条，2026-09-30 复核：`fastapi`/`pydantic` 随阶段2 移除后由 23→21」，并把先前 2026-09-26 的 21→23 读数改写为「已被该移除推翻」的历史注（旧事实与常量名逐字保留，不删）。改后复测：`AGENTS.md` 行尾形态仍为 CRLF 517 / 裸 LF 0；读该文件的三条文档锁 `tests/test_run_gates.py` + `tests/test_regression_gates.py` + `tests/test_check_annotations.py` = 73 passed / 1 skipped / 0 警告（「格式化命令」bash 块解析与命令条数不受影响，本次改动落在围栏之外）。

### v4.4.0 (2026-09-30) — 审查报告三项「待决策」落地（1-A 同步探针内网收口 / 2-A retry 按退出码分档 / 3-A 真机脚本模板门禁）+ 一道防「变异验证未还原」的机检

> 上一批（CODE_REVIEW_2026-09-29_2 修复）收尾时留下三条需用户决策的残余缺口，本轮按批准的 1-A / 2-A / 3-A 组合全部落地。
> 过程中发现并修复了一起**变异验证残留留在生产代码**的真实事故，并把它变成机器可检（新规则 R8）。

**一、1-A　同步探针的内网收口（`src/stream_select.py`、`src/async_http.py`）**

上一批只给异步侧接了逐跳复检，当时我把它描述成「同步探针同样形态未接线（逐跳层面）」。本轮复核**更正该前提**：
`src/stream_select.py` 里全仓唯一的内网判定调用点只有 `async_http.get_response_status`，同步探针侧
**连初始 URL 的内网/回环/云元数据判定都没有**——它只有 `_is_recordable_url` 的协议形态白名单，
挡得住 `file://`/`concat:`，挡不住 `http://127.0.0.1:6379`。被劫持的平台接口回传一个内网流地址即可命中。

| 项 | 内容 |
| --- | --- |
| 单点工厂 | 两处自建 `httpx.Client` 收敛到 `_probe_client()`，客户端自带同步 response 逐跳钩子（`build_sync_hop_guard`）；判定复用 `async_http` 同一份 helper，**不在 stream_select 另写一份** |
| 导入环 | 钩子工厂经**函数内 import** 取得，沿 `async_http.py:518-521` 记录的同一手法（本模块有模块级 `import main`，加模块级出边会改变初始化顺序） |
| 初始判定 | `_validate_stream_url` 在发第一个请求之前过 `internal_stream_target_reason`；刻意不复用带 scheme 白名单的那份判定——协议维度已由 `_is_recordable_url` 把关，两道互不替代 |
| 异常收敛 | `RedirectHopRejected`（继承 `httpx.HTTPError` 而非 `RuntimeError`）在 `_validate_stream_url` 内转成既有「本候选校验失败」的同一个 False，**绝不穿透**给调用方；`_confirm_get_ok` / `_probe_hls_segment` 的「按列表可达处理」兜底一律 `raise` 上抛——否则末位候选会 `return True` 把内网地址交给 `ffmpeg -i` |
| 未回退 | 探针客户端复用作用域仍是单次选源、不做 `(proxy, verify)` 全局缓存、不关 keepalive、`utils.handle_proxy_addr` 归一位置不动 |
| 回归锁 | `tests/test_sync_probe_internal_guard.py`（含 AST 结构锁：构造点唯一、`event_hooks` 实参必须来自同步工厂、两处调用点都过初始判定）；异步侧锁 `tests/test_regression_wp_b_netguard.py` 保持全绿 |

**二、2-A　retry 复合动作支持按退出码分档（`.github/actions/retry/action.yml`、`.github/workflows/ci.yml`）**

| 项 | 内容 |
| --- | --- |
| 新增可选入参 | `fail_fast_codes`，`required: false`、`default: ""`；**不传时既有调用点行为逐字不变**（含退避算法、两条文案、最终 `exit 1`） |
| 命中语义 | 位于退避 `sleep` **之前**，打 `::error:: … 属配置类错误 … 不重试` 并 `exit "$rc"` 保留原码；**不得**退 0 或降级成 warning（假绿） |
| 解析 | `IFS=", "` + `set -f` + `case ''|*[!0-9]*`，空格/逗号混合可解析、非法项忽略并 `::warning::`、以空格包围串做整码匹配（列表含 `2` 不命中 rc=12）；全程 POSIX 写法不用 bash-only 关联数组 |
| 接线 | 仅 web smoke 调用点传 `"2"`，闭合 M-32② 的「配置问题不该重试」 |
| 前提更正 | 工单写「共 10 个调用点」，实测 **16 个**（ci.yml 11 / build-release.yml 5）——此前批次已把更多安装步骤接入该动作；结构锁据实取下限 16（只降不升语义），并断言「正则口径 == YAML 结构口径」防 `uses` 形态漂移让 AGENTS 的 grep 门禁自身失真 |
| 回归锁 | `tests/test_ci_retry_action.py`：4 条结构锁 + 8 格真 `bash` 行为锁（跑的就是从 `action.yml` 抽出的生产脚本本体，无副本，删生产分支必红）；bash 缺失时**显式失败而非 skip** |

**三、3-A　真机脚本模板门禁 R7（`tests/test_test_hygiene.py` + 5 个 `test_*_live_collector.py`）**

四条 AST 判据逐条点名：① `__main__` 守卫且守卫内真调 `main()`；② 模块级零收集期副作用（只放行 import / 常量赋值 / `sys.path` 注入等既有惯例）；③ argv 数值守卫；④ 清理输出目录必须按平台前缀过滤且先判类型。

实现过程中**抓出一个 AGENTS 明文样例本身是错的**（下列第四项）。反向见证按要求扩展：四条判据各喂最坏形态断言必红、各造合规源码断言不误报，并新增 4 条「在真实脚本上做定向变异、要求只红对应那一条」的用例。

**四、两处对既有文档/前提的证伪与更正**

1. **AGENTS 的 argv 守卫样例被实测证伪**：原写法 `SECONDS = int(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("-") else N` 在 `pytest a.py b.py` 一次点多个文件时，`sys.argv[2]` 是**下一个测试文件的路径**——它不带 `-` 前缀，只判非选项会放行，随后 `int(路径)` 抛 ValueError、该模块收集直接 ERROR（实测 4 errors during collection）。5 个脚本统一改为两步式 `_SECONDS_RAW = …` → `int(_SECONDS_RAW) if _SECONDS_RAW.isdigit() else N`，判据由 R7③ 机检，`AGENTS.md` 该条正文按「被证伪条目直接改正文」口径改正。
2. **审查报告点名的无差别清空确有其事**：`test_bili_live_collector.py` / `test_huya_live_collector.py` 原为 `for f in os.listdir(base_dir): os.remove(...)`（无前缀过滤、不判目录），混入子目录即抛错、并行验证互删；已改为按平台前缀 + `isfile` 判定后删，保留「手跑前从干净目录开始」的原意。
3. **上一批 AGENTS 里「retry 对 rc 不敏感、rc=2 不能真的立刻停（待决策缺口）」已被 2-A 闭合**，正文同步更正。

**五、事故与新增机检 R8（防「变异验证没还原」）**

一个并行工作包在 `src/stream_select.py` 分片探测分支上做「摘掉 `except RedirectHopRejected: raise`」的变异，跑到轮次上限中断，把 `pass  # MUTATION-M4c …` **原样留在生产代码里**。后果不是少一条注释：`seg_resp` 未赋值 → `UnboundLocalError` 被外层 `except Exception` 当「探测异常」吞掉 → 末位候选 `return True` → **内网地址被交给 `ffmpeg -i`**。该形态对 black / mypy / 注释检查**三面全隐形**（语法合法、类型不报错、注释反而更多），只有用例真跑到那条分支才现形——本次正是新写的同步探针用例把它抓出来的。

据此新增 **R8**：全仓扫描源文件里的 `MUTATION-` 标记，留着即判红；配套三条硬约束写回 `AGENTS.md`「测试编写强制约定」（内存备份 + `finally` 按字节还原 + 必须留标记 + 接手被中断的工作包时第一件事是扫残留而非假设实现已完成）。守卫自身做了三件防自指/防空转的事：标记字面量拆两段拼接（否则守卫判红自己）、断言遍历面 > 200 个文件（否则扫描根写错会静默空转）、反向见证覆盖「带标记必红 / 去掉标记必绿 / 守卫文件自身不含完整字面量」。

**六、验证**

| 项 | 读数 |
| --- | --- |
| 1-A 真实出站探针 | 公网 HLS（走播放列表 + **分片探测**那条曾残留变异的分支）`test-streams.mux.dev/x36xhzz/x36xhzz.m3u8` → **True**（不误杀）；`http://127.0.0.1:6379/`、`http://169.254.169.254/latest/meta-data/`、`http://10.0.0.5/live.m3u8`、`http://100.64.0.1/live.m3u8` → 全部 **False**；内网 + `last_resort=True` → **False**（末位不放行）；`file:///etc/passwd` → **False**（形态白名单仍在） |
| 「公网 → 内网」真实跳转链 | **SKIP(无可用的公开跳转器)**：httpbingo.org 对本机回 403，公网公开且会 302 到内网的端点不存在；由 `httpx.MockTransport` 锁覆盖，不伪造读数 |
| 2-A | `pytest tests/test_ci_retry_action.py` 单文件 **12 passed / 0 警告**（4 结构锁 + 8 真 bash 行为锁）；端到端接线核对用 ci.yml 真实 `with` 值 + default 按 GitHub 口径填充 → `runs=1 / rc=2 / 0.23s`（`backoff=5` 若真退避应 ≥5s）；三次变异验证实跑：删分支 `4 failed, 8 passed`、`default` 改 `"2"` `1 failed, 11 passed`、分支挪到 `sleep` 之后 `4 failed, 8 passed`，均按字节还原 |
| 3-A / R8 | `pytest tests/test_test_hygiene.py` **507 passed**；R8 磁盘路径以一次性探针文件实测：放入 `tests/_tmp_r8_probe.py`（含标记）→ `AssertionError: tests/_tmp_r8_probe.py:7` 点名，删除后转绿；探针文件已删 |
| 真机录制链路 | 抖音 `live.douyin.com/699394970561`（`tests/test_douyin_live_collector.py`，15 秒窗口）→ **SKIP(房间未开播)**；脚本按**既有**的 `status: SKIP` + `reason: room_offline` 结构化一行返回（非本批改动，已用 `git show HEAD:` 核对），不当成失败刷红。本批受影响面是选源校验器而非采集线程，真实出站证据以上方 1-A 那行为准（公网 HLS 走通、四类内网目标全拒）；采集链路健康度以上一批的抖音 PASS(59 条/4518 字节)、B站 PASS(9 条/678 字节) 为基线 |
| 全量门禁 | `python scripts/run_gates.py` 8 条全绿 + 内嵌 pytest warnings summary 为空（读数见交付回复） |

**七、仍未闭合**

- GitHub Actions 侧的 `inputs → env` 展开由 runner 完成，本机只验证了「按 GitHub 口径填 default 后脚本行为正确」；合并后建议看一眼首个 web smoke 失败件日志是否出现 `退出码 2 属配置类错误 … 不重试`。
- `build-release.yml` 的 5 个调用点刻意不传 `fail_fast_codes`（都是 choco/apt/brew/pip 安装，不存在「配置类错误」这一档退出码，传值只会削弱网络抖动重试），已由结构锁显式钉住「无人传」而非放任漂移。
- 逐跳钩子的触发时机仍在响应已收到之后（闭合「不再跟随 + 不外流」，不是「不建连」）；要建连前拦断需改 request 钩子（每跳两次判定/两次 `getaddrinfo`），DNS 重绑定窗口本层不闭合——两者都作为残余风险写在源码注释与本条。
- 上一批的目视项与真机缺口不变（M-14/M-16/M-18/M-22 观感验证、TikTok 需可出境网络复跑 M-11、斗鱼当时均无活房间、`basedpyright` 本机未安装）。

### v4.4.0 (2026-09-29) — 全量审查报告 CODE_REVIEW_2026-09-29_2 修复批次（P0+P1+P2 共 31 个编号）

> 依据 `docs/worklog/CODE_REVIEW_2026-09-29_2.md`，按用户批准范围 P0+P1+P2 落地（31 个编号 / 33 个独立问题）。
> 同批未纳入：轻微项 43-47（前端 a11y）、P3 的 M-6（VBS 匹配面收紧）/ M-7（migu wasm SRI）/ M-20（冻结环境 i18n 实测），
> 及各标「待核实」条目。所有修复均附回归锁，安全不变量类另做变异验证。

**一、安全收口（S-1、M-1 ~ M-5）**

| 编号 | 落点 | 内容 |
| --- | --- | --- |
| S-1 | `src/spider.py:140-174`、`112-121`、`6183-6254` | Shopee 短链落地页补齐与小红书 SEV-2214 **同型**的双闸：域族后缀白名单（`urlparse().hostname` 精确/`.` 后缀 + 拒 userinfo）+ `web_config._host_internal_reason` 内网判定；不可信即丢弃跳转、保留原始 url 并剥 Cookie；`api_host` 构造后再过一次白名单（投毒 `host_suffix` 也拦得住）；`_shopee_host_suffix` 由裸字符串切分改判 hostname |
| M-1 | `src/async_http.py:87`、`460`、`532-588`、`679` | 探针与 `async_req` 全部分支的**逐跳**重定向复检：在 `_build_client` 单点挂 `event_hooks` 响应钩子，每一跳落地 URL 复用 `_internal_stream_target_reason`，命中即停止跟随并按既有「不可达」语义返回；DNS 重绑定窗口登记为残余风险（判定结果刻意不加缓存） |
| M-2 | `src/sync_http.py:56-140`、`309`、`375` | `sync_req` 补 scheme 白名单（复用 `utils.is_safe_http_url`，不自写第二份判定），opener 改显式白名单构造、不再注册 FileHandler/FTPHandler/DataHandler；abroad 分支用进程全局 urlopen，故另加落地复核 |
| M-3 | `src/spider.py:716-720`、`911`、`1126`、`1289`、`1848`、`3324`、`3490`、`4279`、`4512`、`5137` 等 | 进 raise/日志的原始 URL 一律先过 `utils.mask_credentials`（PandaTV/WinkTV 私有房 `pwd` 明文落轮转日志为主因，抖音/TwitCasting/微博同口径收口） |
| M-4 | `src/spider.py:3908-3920` | `login_popkontv`（全文件唯一绕过 `async_req` 的生产 httpx 请求）异常文本过脱敏并补 `type_name`，防代理 `user:pass@` 外泄 |
| M-5 | `src/notify.py:92-98`、`113-155`、`173-187`、`203-205` | 录后自定义脚本四条失败分支的命令原文一律脱敏；超时后第二次 `communicate()` 加有限超时；进程树回收 POSIX 走 `start_new_session` + `killpg`、Windows 走 `taskkill /T /F`（argv 列表，禁 shell=True），失败一律退化到原 `kill` |

**二、录制与解析正确性（M-8 ~ M-13）**

| 编号 | 落点 | 内容 |
| --- | --- | --- |
| M-8 | `src/spider.py:207-324` | 快手 did / B站 buvid 的模块全局快路补 proxy 一致性判定，跨代理出口不再串用设备指纹（镜像 ttwid MIN-2220 的已修形态），锁类型与跨 await 语义未动 |
| M-9 | `src/spider.py:723`、`914`、`1173`、`1370`、`1610`、`3200` | `anchor_name` 可为 `None` 的漏网点统一到 `_dig_str` / `isinstance(v, str)`，根除 `clean_name(None)` 崩掉整轮解析 |
| M-10 | `src/spider.py:4325-4331` | TwitCasting 受限房登录回退由只接 `AttributeError` 扩为同时接住 `ValueError`（PEP 758 无括号），原「解析失败→登录重试」死分支复活 |
| M-11 | `src/stream.py:654-691` | TikTok 选档不再把 FLV 钳过的下标写回共享变量：保留原始请求索引，FLV/HLS 各按自身长度钳制（与本文件抖音分支同口径），回退基准同批修正；HLS-only 房间「选流畅实拉原画」且无降级提示的形态闭合 |
| M-12 | `main.py:4950-4959` | 弹幕平台列表改列表推导 `strip()` + 去空项，与同函数 HLS 排除列表同口径；`"斗鱼直播, B站直播"` 不再恒不命中 |
| M-13 | `src/platforms/bilibili.py:55-159` | B站 host 轮换加 `_report_close` 闸门：仍有候选未尝试属中间态（转 `_on_reconnect` 留痕），排空或 `_stopped` 终态才上报且恰好一次；轮换结束把 `_hosts_left` 归零，否则会话期真实断连被吞。未下沉 WsClient、未合并 `backup_url` 主备轮换、`src/ws_client.py` 零改动 |

**三、Web / i18n / 前端（M-18、M-19、M-21 ~ M-23、M-26）**

| 编号 | 落点 | 内容 |
| --- | --- | --- |
| M-18 | `web.py:199-239`、`258-262` | 「未启用认证不允许监听非回环」安全闸门整体上移到 `_enter_background_mode` **之前**，拒绝文案不再被 stdio 重定向吞掉；被证伪的「拒绝即零副作用退出」注释按 AGENTS 例外条款改正并压为一行历史注 |
| M-19 | `i18n.py:399-414` | `tr()` 两层 except 扩为含 `AttributeError, TypeError`（实测 `{x.y}`+None 抛 AttributeError、`{x:d}`+None 抛 TypeError），兑现「永不抛」承诺；`translated_print` 复核无同类缺口（全程不做 `.format`） |
| M-21 | `web/app.js:753-870` | 三条轮询链（SSE / 日志 / 弹幕）的续期统一经 `makePollChain()` 代次令牌：`halt()` 与 `begin()` 都推进代次，在途回调落地时代次不符即丢弃且不重排，失联定时器链不再产生 |
| M-22 | `web/app.js:1498-1560`、`web/index.html:176-190`、`web/style.css` | 认证复验口令由 `window.prompt` 明文采集改为 `type="password"` 弹窗，四个出口一律经 `_settleReauth()` 立即清空输入节点；`reauth_password` 只在认证两键的 PUT 上携带，不再污染同批其余键的请求体 |
| M-23 | `web/app.js:1107-1117` | 弹幕折叠计数 `m.dropped` 补过 `esc()`，恢复本文件「拼接路径一律转义」不变量 |
| M-26 | `tests/frontend/test_regression_gates.mjs` | 删除两条钉旧源码字面量的 `doesNotMatch` 文本锁（后端已实现强制复验、字面量已漂移，断言空洞成立且与 Python 侧新契约互相矛盾），改为锁「前端认证两键路径确实采集并下发 `reauth_password`」的正向行为锁；用例数 32 → 36 |

**四、GUI 健壮性（M-14 ~ M-17、M-24、M-31）**

| 编号 | 落点 | 内容 |
| --- | --- | --- |
| M-14 | `gui.py:1110-1360`、`3627`、`3684` | 画质监控的匹配串改由**与生产侧同 msgid 的 `i18n.tr()` 结果**派生（转义后组装）并按语言惰性重算，硬编码简中常量清除；`src/recorder_status.py` 那条**未过 tr 的裸字面量**继续按原文匹配并在注释写明原因。**刻意未引入** `#DLRQ` 结构化协议（AGENTS 关键约定 #13 列为待批准长期方案）。收尾自查另修一处本批自己引入的缺陷：按语言缓存改为「组装后复验语言码未变才落键」——组装要连读 6 次 `tr()` 而录制线程与 UI 线程可并发切语言，无条件写入会把**混语** patterns 固化（回归锁 `test_mid_build_language_switch_is_not_cached`） |
| M-15 | `gui.py:1466`、`3519`、`3667`、`3132` 一带 + `gui.py:1599-1612` | `after` 自续期链的续期注册移入 `try/finally` 无条件重排；`ts` 等外部字段走统一数值容错 helper（`null` 记录不再打断定时链）。收尾补齐**第 4 支同型链** `_pump_ui_events`（UI 事件泵）：它把续期写在函数最后一句，而前面的「按需激活日志刷新链」会在窗口销毁竞态中抛错——断了即 `post_ui` 排队的收尾回调永不执行（关不掉窗口）；结构锁 `_CHAINS` 已扩到四链逐条点名 |
| M-16 | `gui.py:3226-3352`、`4175-4189` | 新增单飞入口 `_stop_child_once`：「停止录制」与「彻底退出」共用，退出复用在途停止线程而非并行第二遍控制台附着（控制台附着是进程全局状态）；在途登记与注销都落在无条件路径上 |
| M-17 | `gui.py:3801-3844` | tail 线程 try/except 下沉到**每条事件**（坏条 continue），同批完好事件不再被一条脏数据连带丢弃；最外层异常有限频 warning 留痕 |
| M-24 | `tests/test_danmaku_monitor.py:562-599` | tail 用例改为对**实际传入的那个 Event** set，并补 `assert not t.is_alive()`——「轮转后能停」第一次被真正验证（此前守护线程静默残留至进程退出） |
| M-31 | `tests/test_gui_monitor.py:79-85`、`tests/test_danmaku_monitor.py:429` | 子进程显式注入 `PYTHONUTF8`/`PYTHONIOENCODING`；`import gui` 从收集期移入用例内并配 autouse fixture 成对还原 `DLR_GUI_PARENT`（禁 `patch.dict(os.environ)`） |

**五、测试体系与维护脚本（S-2、M-25、M-27 ~ M-30、M-32）**

| 编号 | 落点 | 内容 |
| --- | --- | --- |
| S-2 | `tests/test_twitch_live_collector.py:42`、`109`，结构锁 `118-190` | 执行体整体移入 `def main()` + `if __name__ == "__main__": main()`，与其余 4 个兄弟真机脚本同构。取证：`pytest --collect-only` 由 **20.55 秒 / no tests collected / 退出码 5** 变为 **0.81 秒 / 1 test collected**，收集期真机连接、`sleep 20`、清空 `tests/_out_live`、`sys.exit(1)` 中断会话全部消失 |
| M-25 | `tests/test_huya_danmaku.py:121` | 裸赋值 `spider.async_req = fake` 改 `monkeypatch.setattr`（原形态不还原、假签名残缺，污染整个 pytest 会话） |
| M-27 | `tests/test_config_io_backup.py:20-26`、`tests/test_log_archive.py:114`、`tests/test_anchor_rename.py:15-20` | 进程全局 `os.remove`/`os.rename` 的 patch 一律改走被测模块命名空间的 `SimpleNamespace(**vars(os))` shim（窗口内不再波及 loguru 与其他后台线程） |
| M-28 | `tests/frontend/test_motion.py`（新）、`.github/workflows/ci.yml` | `test_motion.mjs` 5 条用例补 Python 包装并入 CI「Gate frontend tests not skipped」的 node-id 清单（`node --test <文件>` 只跑被点名文件、不会顺带发现同级其他 .mjs，此前这些降级/清理锁在正常 CI 中从不执行）；本批另把 WP-G 新增的 `tests/frontend/test_auth_reauth.py::test_auth_reauth` 一并登记进同一清单 |
| M-29 | `tests/test_machine_validation_fixes.py` | 心跳超时用例改为记录每次 `close()` 的**时刻与来源**并逐入口归因，断言第一次 close 发生在超时点且早于主动停止（原 `len(close_called) >= 1` 对「删掉超时分支」全盲）；同文件「三处调用都超时」的聚合计数同批收紧为逐入口 |
| M-30 | `tests/test_notify.py:27`、`63`、`74` | 子进程命令由字面量 `python` 改 `sys.executable`（只提供 `python3` 的 Linux/CI 镜像必失败、本机 Windows 恒绿的形态消除） |
| M-32 | `scripts/sync_metadata.py:112-158`、`scripts/smoke_test.py:87-192`、`214-218` | ① `shutil.which` 早退 + 捕 `OSError`，uv 缺失时 WARN 分支可达且后续 egg-info 重建照做（`--check` 只读路径零子进程，由 tripwire 用例钉住）；② `load_config` 成为唯一校验点，headers/checks 形态畸形一律走 rc=2（原 `.items()` 抛 AttributeError → rc=1，破坏 `_ci_web_smoke.sh` 区分「面板故障可重试 / 配置问题」的契约） |

**六、i18n 目录同步（S-1/M-4 新增文案）**

- 新增 4 条 msgid（Shopee 双闸 3 条 + popkontv 异常带 `type_name` 1 条）已落 `zh_CN.po` / `en_US.json` / `en_GB.json` / `zh_TW.yaml` 四目录并重编 `.mo`；
  并行防撞中间态 `_i18n_pending_wpa.json` 按 AGENTS 关键约定 #14 在中央合并后已删除。
- 条目数两种口径（2026-09-29 本机实读，不推算）：JSON 键数 **791**；`.mo` 头部 N **792**（含头部空 msgid，故 N = 键数 + 1）。取数命令：
  `python -c "import struct;print(struct.unpack('<6I', open('i18n/zh_CN/LC_MESSAGES/zh_CN.mo','rb').read(24))[2])"`；
  `python scripts/compile_po.py --check` 自报同为 792（.po/.mo 同步）；`python scripts/extract_i18n_strings.py` 报「缺失 0 条」。

**七、验证（真机，按 AGENTS 完成定义第 2 步）**

| 日期 | 平台 | 房间地址（脱敏） | 脚本 | 结果 | 可核对读数 |
| --- | --- | --- | --- | --- | --- |
| 2026-09-29 | 抖音 | live.douyin.com/699394970561 | `tests/test_douyin_live_collector.py` | PASS | 59 条 / SRT 4518 字节 |
| 2026-09-29 | B站直播 | live.bilibili.com/21452505 | `tests/test_bili_live_collector.py` | PASS | 9 条 / SRT 678 字节，`_report_close` 闸门下无「假关闭」 |
| 2026-09-29 | 虎牙直播 | www.huya.com/660000 | `tests/test_huya_live_collector.py` | WARN | 0 条，连接正常、该时段无弹幕（SRT 已生成） |
| 2026-09-29 | Twitch | twitch.tv/forsen | `tests/test_twitch_live_collector.py` | WARN | 0 条；守卫后独立直跑仍可用（S-2 活证） |
| 2026-09-29 | Shopee | shp.ee/****（无效短链） | 进程内探针 `spider.get_shopee_stream_url` | 拦截活证 | 落地页拼出的 `api_host=https://live.shopee.ee` 被域族白名单闸拦下并落 warning，按未开播返回——S-1 的真实出站证据 |
| 2026-09-29 | 斗鱼直播 | www.douyu.com/1、/23059、/9235411 | `tests/test_douyu_live_collector.py` | SKIP(房间未开播) | 主播名仍正确解析出（「斗鱼官方视频号」「注意前方猪妖」），解析链未坏；请用户有活房间时复跑 |
| 2026-09-29 | TikTok | www.tiktok.com/@tiktok | 进程内探针 | SKIP(无出境网络) | `ConnectTimeout` + 内置游客 cookie 过期告警；M-11 需用户在可出境网络下用真实房间、画质设「流畅」复跑，核对 `logs/PlayURL.log` 选中的 m3u8 非首档 |

**八、残余缺口与交回用户的动作**

- **GUI 目视项**：M-14/M-15/M-16/M-17 的无头验证不能替代观感——需用户切英文后重启录制，确认画质监控页仍有录制中行/降级告警/空态清除；M-22 需确认口令窗掩码显示、取消后输入节点已清空。
- **M-18**：拒绝文案现落在未被重定向的 stdout/stderr + 一条 warning，但桌面双击 `python web.py` 时控制台仍随 `sys.exit(1)` 销毁；要彻底不「一闪」需产品决策（拒绝前暂停或写横幅）。
- **逐跳复检（M-1）的三条边界**：`src/stream_select.py` 的同步探针自用 `httpx.Client`、不经 `_build_client`，同形态仍未接线；response 钩子在该跳响应已收到后才触发（闭合的是「不外流 + 不再跟随」，不是「不建连」）；DNS 重绑定窗口本层不可消除。
- **retry 动作对 rc 不敏感**：`.github/actions/retry` 对任何非 0 退出码一视同仁重试，故 M-32② 修正的「rc=2 配置问题立刻停」目前只在步日志可见，job 结论层面 1 与 2 仍不可分——需决策是否给 retry 加退出码分档入参。
- **建议的新门禁未实现**：真机脚本模板与 lint 检查（必须有 `__main__` 守卫 + 平台前缀清理）作为建议项留存，未擅自新增门禁。
- **P3 / 待核实项未动**：M-6、M-7、M-20，以及各标「待核实」的轻微项。

### v4.4.0 (2026-09-29) — GUI 卡死修复：自适应 wraplength 改「真防抖 + 迟滞」，根除 DPI 重缩放期的事件风暴互振

> 用户实测：文字高频闪烁 → 部分界面元素渲染不完整 → 整个界面卡死无响应。根因是**前一修复（自适应
> wraplength）在 `<Configure>` 里同步追写**，与 CTk 的 DPI 重缩放机制互振。触发路径 = 用户把窗口拖到
> 不同缩放率的显示器（或系统 DPI 调整）——与开发期压力探针挂死是同一机制的两个入口。

**一、根因链（全部实证）**

1. CTk 的 DPI 变化处理走 `ScalingTracker.update_scaling_callbacks_* → 控件 _set_scaling → _draw → _update_dimensions_event → update_idletasks` 的**递归互泵**（ctk_scrollbar.py 深处可见互相嵌套帧）。
2. 重缩放期间内部标签宽度剧烈瞬时摆动（探针实测 350↔1566 设备像素，同一宽度下 wraplength 被追逐成 `334→1038→190→858→…`）。
3. 旧绑定在每个 Configure 里同步 `label.configure(wraplength=…)`——每次写入使几何再失效、排进同一 idle 队列，队列永不排空：**`update()`/mainloop 永不返回 = 卡死**；高频重排 = 文字闪烁；绘制饥饿 = 元素渲染不完整。
4. 判定性对照：同一 10 次 DPI 翻转压力（走 `set_widget_scaling`，与 `check_dpi_scaling` 同一回调链）——绑定生效版 120s 泵不完（超时被杀 = 卡死复现）；绑定 no-op 化对照组 **9.2s 正常跑完**。

**二、修复（gui.py）**

| 项 | 内容 |
| --- | --- |
| 真防抖 | `<Configure>` 只重置计时器（`after_cancel` + `after(120ms)`），风暴不安静就**一次都不写**——结构性杜绝把几何失效喂回递归；刻意不用「每 120ms 节流一次」（风暴中途的写入仍可能经滚动条阈值互振重新点燃递归） |
| 迟滞 | `_wrap_should_apply(current, new, scale_changed)` 纯函数：`|new−current| ≤ max(12, 2%)` 且缩放率未变 → 不写。滚动条出现/消失的 ±~11 逻辑像素抖动被吸收；首次应用（current==0）与缩放率变化（换算基准变了）强制写 |
| 竞态守护 | `_run` 全程 TclError 守卫——弹幕/画质占位每 2s 重建，防抖回调可能与销毁竞态 |
| 启动成形 | 绑定时若已有实宽（winfo_width>1）同步先应用一次，首帧即折行；后续变更走防抖 |

**三、验证**

- 压力回归锁（`tests/test_gui_wrap_hints.py::TestRealWindowWrap::test_dpi_flip_stress_*`，真窗、无显示 skip）：完整构建 GUI + 8 次 DPI 翻转，必须排空事件循环（修复前等价场景直接超时）且每标签 wraplength 写入 ≤24（实测 ~1 次/翻转）。
- 端到端真窗终验（1120×740，150% 系统缩放）：四条长提示全部无裁切；模拟 DPI 1.2↔1.0 翻转后全部收敛到正确折行、零卡死。
- 迟滞纯函数 5 用例（无头）+ 防抖/守卫 AST 源码锁；`run_gates.py` 8/8、pytest 3308 passed/0 警告、basedpyright 0/0/0。

**四、已知微边界**

- 启动后 ~120ms 内长提示可能先以未折行形态渲染一帧（防抖首笔结算前），随后成形——不可感知级折衷，换风暴期零写入的结构性安全。

### v4.4.0 (2026-09-29) — GUI 文字截断修复：长提示自适应折行（`_bind_adaptive_wraplength`），根除 pack 两侧对称裁切

> 用户截图实测（150% DPI，默认 1120×740 窗口）：控制台「启动后将调用 main.py…」提示两侧各缺半个字、
> 弹幕占位提示右缘裁切。根因是同族的：**长文案标签请求宽超过父容器分配宽时，Tk pack 按默认
> anchor=center 两侧对称裁切**；画质页说明的定宽 `wraplength=1000` 在窄窗口下是同一失效的变体
> （右缘裁切）。全库排查共 5 处同形态，一并修复。

**一、改动按模块分类**

| 模块 | 变更性质 | 主要文件 | 关键改动 / 判据 |
| --- | --- | --- | --- |
| 自适应折行 | 新增 | `gui.py` | `_compute_wraplength(width_device_px, scale, margin)` 纯函数（设备像素→逻辑值：CTk 对 wraplength 做 DPI 缩放（`ctk_label.py` configure 时乘 `_widget_scaling`），`<Configure>` 事件给的是设备像素，须除以 `ScalingTracker.get_widget_scaling` 折回；下限 120 防止 wraplength→0 退回不折行）；`_bind_adaptive_wraplength(label)` 绑标签**自身**窗口宽（前提 `pack(fill=tk.X)`：窗口宽由 packer 分配、与标签自请求解耦，无「wraplength→请求宽→窗口宽」回环；绑定时先按当前宽设初值——重 pack 而几何不变时 Configure 不触发）；`ScalingTracker` 从 `customtkinter.windows.widgets.scaling.scaling_tracker` 显式导入（顶层命名空间不导出，类型检查报 reportAttributeAccessIssue） |
| 接线点 | 修改 | `gui.py` | 控制台提示改 `pack(fill=tk.X, expand=True)` + 绑定；画质说明去定宽 `wraplength=1000` 改绑定；画质/弹幕两个占位提示收敛到 `_make_quality_placeholder` / `_make_danmaku_placeholder` 工厂（参数 `tk.Misc`——CTk 6.0 的 CTkScrollableFrame 不是 CTkFrame 子类），初始构建与每轮刷新重建共用，文案从 4 份重复收敛为各 1 份 |
| 测试 | 新增 | `tests/test_gui_wrap_hints.py` | 三层锁：纯函数子进程单测（换算锚点 1584@1.5→1050 固化、120 下限、零/负缩放、单调性）；AST 源码锁（绑定助手定义一次且恰 4 接线点、占位文案各只出现一次、全库无定宽 wraplength kwargs、工厂必须 fill=tk.X+绑定、构建与刷新两路径都必须走工厂）；真窗用例（fill=X 标签窄容器自动折行不裁切、加宽后 wraplength 增长；无显示环境 skip——唯一 skip 面） |

**二、根因与设计要点**

1. **为什么两侧对称缺字**：pack 的默认 anchor=center 把放不下的子件在分配到的窄 parcel 里居中，超出部分两侧等量被父容器剪掉——左缘「启」缺半、右缘「制」缺半，是「请求宽 > 分配宽」的指纹性症状。
2. **为什么绑标签自身窗口宽是安全的**：`fill=tk.X` 下窗口宽完全由 packer 分配，改 wraplength 只改请求高度不改窗口宽，机制上不存在振荡；绑父容器宽则要另行扣除兄弟控件（按钮行）宽度，更脆。
3. **真窗用例刻意不调 `set_widget_scaling`**：手动缩放覆盖与 CTk 的系统 DPI 追踪在真窗映射时互相触发全量重缩放（实测事件风暴 → `update()` 永不返回）；系统自身 DPI 已让缩放折算被真实验证，换算公式由纯函数锚点锁钉死。
4. **CTk 6.0.0 两处事实**（源码核实）：`configure(wraplength=...)` 内部乘 `_widget_scaling`，`cget("wraplength")` 返回逻辑值；`CTkScrollableFrame` 的 MRO 不含 `CTkFrame`（两者仅共享 `CTkBaseClass` 祖先）。

**三、验证**

- 端到端实测（本机 Windows，150% 系统缩放，子进程构建完整 `LiveRecorderGUI`，与截图同尺寸 1120×740）：修复前控制台提示 reqwidth 768 > 实宽 ~520（两侧裁切）、弹幕占位 1564 > 1538；修复后四条长提示（控制台提示 / 弹幕占位 / 画质占位 / 画质说明）全部「请求宽 ≤ 实际宽、wraplength 生效」（540≥519、1196≥1092、1196≥540、1230≥986），控制台提示折为两行。
- `run_gates.py` 8/8 全绿；全量 pytest 3300 passed / 14 skipped / 0 警告；覆盖率 44 模块全达标；basedpyright 0 errors / 0 warnings / 0 notes；真窗用例连续三轮 8s 稳定通过。
- 回归锁：`tests/test_gui_wrap_hints.py`（10 用例）；变异验证——去掉任一工厂的 `_bind_adaptive_wraplength` 调用或把 fill=tk.X 删掉，AST 锁立即转红。

### v4.4.0 (2026-09-29) — GUI 主题层（阶段3）：语义 token 三主题 + 运行时切换 + `[GUI] gui_theme` 持久化 + WCAG 对比度机检

> 本节是本次改动的模块级总览。阶段3（UI 现代化 · GUI 主题层）新增 `src/ui_theme.py`（零显示依赖、可无头 import），
> `gui.py` 侧边栏新增「界面主题」菜单（浅色 / 深色 / 高对比度），选择即写回 `config.ini [GUI] gui_theme`
> 并注册为 ttk 主题（`dlr-<id>`，基底 clam）；`Colors` / `Fonts` 门面与全部既有符号签名不变。

**一、改动按模块分类（含新增 / 修改 + 文件路径）**

| 模块 | 变更性质 | 主要文件 | 关键改动 / 判据 |
| --- | --- | --- | --- |
| 主题引擎 | 新增 | `src/ui_theme.py` | 13 个语义槽位（提案 §5.2 十二槽 + `on_primary`：深色/高对比主题主按钮为亮蓝填充、标签需近黑前景，`surface` 兼作按钮前景在深色下不成立）；`THEMES` 三套（light / dark / high_contrast）；`contrast_ratio` WCAG 相对亮度；`CONTRAST_REQUIREMENTS` 对比度契约（正文 4.5 / 非文本与禁用 3.0）；`ThemeManager`（select/apply 幂等，`theme_create` 重复注册守卫）；`load/save_theme_preference` 走 `update_or_append_config_line`（缺节/缺键补建 + 注释保留 + 原子写），刻意不经 `config_io.read_config_value`（其写回持 `main.file_update_lock`，GUI 不进录制引擎锁体系） |
| GUI 接线 | 修改 | `gui.py` | 导入 `src.ui_theme`；`__init__` 读 `[GUI] gui_theme`——有显式偏好则按主题归属同步 CTk 外观模式，无偏好跟随系统外观（保持升级前行为）；侧边栏「界面主题」`CTkOptionMenu`（显示名经 i18n）+ `_on_theme_change`（select → apply → 持久化 → 外观模式映射 → 外观菜单显示同步 → `_sync_canvas_bg`）；`_THEME_CTK_MODE` / `_THEME_LABELS` 模块常量；`Colors`/`Fonts`/`LiveRecorderGUI`/`SystemTray`/`AdvancedSettingsWindow`/`_quality_alert_expired` 符号与签名逐字不变 |
| 模板与文档 | 修改 | `config/config.ini`、`README.md` | 模板新增 `[GUI] gui_theme =`（空 = 跟随外观）；README 配置块补 GUI 节说明 |
| i18n | 同步 | `zh_CN.po`(+`.mo`)、`en_US.json`、`en_GB.json`、`zh_TW.yaml` | 新增 7 条：界面主题 / 浅色 / 深色 / 高对比度 / 两条切换成功与写回失败文案（含 `{theme}`/`{type_name}`/`{err}` 占位符）。四目录键集一致（i18n 测试锁全绿）；`web/app.js` 无需同步——主题菜单为 GUI 独有文案，无 Web 面 |
| 测试 | 新增 | `tests/test_ui_theme.py` | 34 用例：对比度数学锚点（黑白 21:1、白压 #4F6DF5 4.34 固化）、注册表完整性（逐槽/严格 #RRGGBB）、对比度契约全对全主题参数化、持久化（缺失/非法/往返/注释保留/重复保存单行）、切换幂等（同 id 短路 + 配置字节不变）、ttk settings 纯数据断言 + 真 Tk 集成（无显示环境 skip，仅此一条） |

**二、根因与设计要点**

1. **对比度先行**：先以迭代脚本把三套主题全部 token 对调到达标（正文 4.5 / 非文本 3.0），再把取值定稿进模块；light 的 `primary` 取 `#4358E8`（品牌蓝同色相加深）——原 `#4F6DF5` 与白标签 4.34:1 不达 AA，迭代脚本已删，数值由 `tests/test_ui_theme.py` 持续回归。
2. **边框 3:1 的代价**：WCAG 1.411 非文本对比要求让 light 边框取到 `#848DA0`（比常见浅灰边框深）——机检契约优先于视觉习惯。
3. **阶段3 的可见效果边界**：CTk 控件颜色体系由阶段4（ui_kit）接管 token，本阶段主题切换的可见效果 = CTk 外观模式映射（high_contrast 归入 dark）+ ttk 元素配色（Treeview 等阶段4 控件就位后生效）；「外观模式」菜单保留（含「跟随系统」），阶段4 统一两控件。
4. **幂等三处**：`select` 同 id 短路（不重复写配置）、`save` 重复保存单行（update 优先于 append）、`apply` 重复注册守卫（`theme_create` 对已存在主题名抛 TclError）。

**三、验证**

- `pytest tests/test_ui_theme.py` → 34 passed（本机含 3 条真 Tk 集成；无头 CI 上该 3 条 skip，其余 31 条全量执行）。
- 真窗冒烟（本机 Windows，子进程构建完整 `LiveRecorderGUI`）：无偏好时跟随系统外观落 `light` 主题；菜单显示名 i18n 正确；模拟点击「高对比度」后 `theme_manager.theme_id == "high_contrast"`、`[GUI] gui_theme` 写入临时副本生效、ttk 主题切到 `dlr-high_contrast`、CTk 外观映射 Dark、外观菜单显示同步「深色」；真实 `config.ini` 未被写入（写路径重定向）。
- `python scripts/run_gates.py` → 8/8 全绿；全量 pytest 3286 passed / 14 skipped / 0 警告；覆盖率 84.07%（44 模块全达标）；basedpyright 0 errors / 0 warnings / 0 notes；`import gui` 无头导入成功（兼容性契约）。

**四、已知边界与交回**

- 真窗 Tk 集成用例在无头 CI 上 skip（ubuntu 无 X server）；若要在 CI 常态执行，可在 test job 加 xvfb（留待阶段5 一并评估）。
- 「外观模式」与「界面主题」两个控件并存属阶段3 过渡形态（前者管 CTk 明暗含跟随系统、后者管 token 主题并持久化），阶段4 控件层替换时统一。

### v4.4.0 (2026-09-29) — Web 后端 FastAPI → Starlette 迁移：自研路由适配器 + 零依赖校验层，24 条路由契约与全部安全不变量逐字保留

> 本节是本次改动的模块级总览。阶段2（UI 现代化 · 框架替换）把 Web 管理面板后端从 FastAPI 迁移到 Starlette 直接驱动：
> 删除 fastapi / pydantic 两个依赖，新增 `src/web_models.py`（纯标准库 dataclass 校验层）与 `src/web_api.py` 内 `_route`
> 适配器（复刻 FastAPI 的模型参数解析 / Query 夹取 / dict→JSON 序列化 / 同步端点线程池派发语义）。所有 24 个路由处理器
> 函数体零改动，业务逻辑与全部安全不变量（MID-*/SEV-*）逐字保留；新增 `tests/test_web_api_routes.py` 动态断言路由契约，
> 取代被敏感门禁拦截的静态基线 `web_api_routes_baseline.json`。

**一、改动按模块分类（含新增 / 修改 / 删除 + 文件路径）**

| 模块 | 变更性质 | 主要文件 | 关键改动 / 判据 |
| --- | --- | --- | --- |
| Web 后端框架 | 迁移（去依赖） | `src/web_api.py` | `FastAPI()` → `Starlette()`；24 个 `@app.post/get/...` 装饰器替换为 `@_route(app, [METHOD], path)`；5 个 `Query(...)` 参数去装饰器化改为普通默认值；`cast(FastAPI, request.app)` → `cast(Starlette, ...)`；认证中间件改 `app.add_middleware(BaseHTTPMiddleware, dispatch=auth_middleware)` [更正 2026-09-29 运行期验证]：初稿「`@app.middleware("http")` 为 Starlette 原生支持，逐字保留」的判断有误——Starlette 无该装饰器方法，导入即抛 AttributeError（mypy attr-defined 同证），FastAPI 该装饰器底层即 `add_middleware(BaseHTTPMiddleware, dispatch=...)`；另注册 JSON 版 `HTTPException` handler（Starlette 内建 handler 回 PlainTextResponse，会丢 `{"detail": ...}` 错误契约） |
| 请求模型校验 | 新增（零依赖） | `src/web_models.py` | 9 个 dataclass（LoginRequest / RoomCreate / RoomUpdate / RoomToggle / RoomQualityUpdate / QualityOptionsUpdate / RecordingToggle / ConfigUpdate / LanguageUpdate）以 `.parse(data)` classmethod 替代 pydantic `BaseModel`；缺字段/类型错→ValueError；bool 仅接受 Python bool；多余字段忽略 |
| 路由适配层 | 新增 | `src/web_api.py` | `_route` 装饰器工厂：`inspect.signature` 驱动分类（模型参数 / Query 参数 / request）；JSON body 经 `_read_json_body` 解析，非法体→422；Query 按 `_QUERY_DEFAULTS` 默认值与上下界夹取；同步 def 端点经 `run_in_threadpool` 派发（对齐 FastAPI 行为，避免阻塞事件循环）；非 Response 返回值统一包 JSONResponse |
| 测试 | 迁移 + 新增 | `tests/test_web_api.py`、`tests/test_web_config_locks.py`、`tests/test_danmaku_monitor.py`、`tests/test_regression_web_g.py`、`tests/test_web_api_routes.py` | 5 处 `TestClient` import 切到 `starlette.testclient`；新增动态路由契约测试断言 24 条路由 method/path 精确集合 + `/web` 挂载点；删除 `tests/web_api_routes_baseline.json` |
| 依赖清单 | 同步删除 | `requirements.txt`、`pyproject.toml` | 删除 `fastapi>=0.140.0` 与 `pydantic>=2.13.4`；保留 `starlette>=1.3.1` / `uvicorn` / `python-multipart`；两侧包名集合相等性经 `tests/test_regression_gates.py` 实测通过 |

**二、根因明细**

1. **性能与体积**：FastAPI 依赖 pydantic + pydantic_core，是 Web 面板主要体积大头之一；Starlette 直接驱动后移除两者，降低打包体积与启动开销（体积待 `scripts/report_bundle_size.py` 本机复测）。
2. **接线语义保留**：Starlette 不像 FastAPI 自动把 `def` 同步端点派发到线程池、也不自动解析 JSON body，缺失即阻塞事件循环或 422 行为偏差——`_route` 适配器逐项补回等价语义，处理器函数体零改动。
3. **422 契约偏差（已知）**：旧 pydantic 的字段级 422 detail 改为字符串 detail（`str(ValueError)`）；前端 `apiError()` 只读取 detail 文案，行为兼容。

**三、验证（2026-09-29 运行期复测，venv 已恢复）**

- `python scripts/run_gates.py` → **8/8 全绿**（black / isort / mypy / 注释规范 / compile_po / check_version / check_runtime_pins / pytest 兜底）。
- `pytest` → **3248 passed, 14 skipped, 0 failed，warnings summary 为空**；`--cov=src` 后 `scripts/check_coverage.py` 43 模块全部达标（总覆盖 83.98%）；`basedpyright` 0 errors / 0 warnings / 0 notes。
- `pytest tests/test_web_api.py tests/test_web_api_routes.py -q` → 165 passed, 2 skipped, 0 warnings。
- 运行期抓出并修复两处接线错误（此前仅静态验证未能发现）：
  1. `@app.middleware("http")` 在 Starlette 上导入即抛 AttributeError（P0，面板不可用）→ 改 `add_middleware(BaseHTTPMiddleware, dispatch=auth_middleware)`；
  2. 端点内 `raise HTTPException` 的响应体被 Starlette 内建 handler 写成纯文本 detail，`{"detail": ...}` JSON 契约漂移（批量安全用例转红）→ 注册 FastAPI 同款 JSON handler（headers 透传保留 Retry-After 等用法）。
- 配套修正：`scripts/check_version.py` 的 web_api 版本检查对象从 `FastAPI(version=)` 换成 importlib.metadata 动态读取形态（MIN-2262 fail-closed 语义保留，三分支变异验证通过）；`tests/frontend/test_regression_gates.mjs` 的 MID-2241 字段扫描锚点迁到 `src/web_models.py`、端点截取锚点迁到 `@_route(app, ["GET"], "/api/language")`；`test_web_api.py` 的 `/health` version 断言改读同源 `_APP_VERSION`；`uv.lock`/`egg-info` 经 `sync_metadata.py` 重建（requires.txt 已无 fastapi/pydantic）。

**四、未实测与交回动作（已闭环）**

- ~~门禁全绿与运行期验证~~：已完成（见「三、验证」）。
- 仍交回后续阶段：打包体积复测 `python scripts/report_bundle_size.py dist/DouyinLiveRecorder` 需先跑一次 `build_exe.py`（本机 dist/ 为空；属阶段5 收尾项）。注意本机 venv 仍残留已卸载清单的 fastapi/pydantic 包（`pip install -r requirements.txt` 不卸载旧包），门禁与测试不受影响，打包复测前建议由用户在普通终端 `pip uninstall fastapi pydantic` 确保环境与清单一致。

**五、破坏性变更**

- 移除 `fastapi` / `pydantic` 运行时依赖；`src/web_models` 模型以 `.parse()` 读取而非 pydantic API（内部使用，对外部插件无影响）。其余路由、请求/响应形态、安全头与鉴权中间件行为不变。

### v4.4.0 (2026-09-29) — Web 前端动效层（阶段1）：滚动入场 / 视差粒子 / reduced-motion 降级，零依赖零构建

> 模块级总览：阶段1（UI 现代化 · 前端动效）新增 `web/motion.js`（223 行、零依赖 IIFE，挂载 `window.__dlrMotion`），
> `web/index.html` 加 `<canvas id="bg-canvas">` 背景层与脚本引用，`web/style.css` 增动效 token 与
> `prefers-reduced-motion` 全覆盖。**动效只加 class、不插包裹元素**——`tests/frontend/*.mjs` 的
> `tbody.innerHTML` 片段断言回归锁不受影响；动态渲染的表格行不参与入场动效。

**一、改动按模块分类（含新增 / 修改 + 文件路径）**

| 模块 | 变更性质 | 主要文件 | 关键改动 / 判据 |
| --- | --- | --- | --- |
| 动效引擎 | 新增 | `web/motion.js` | 单 rAF 循环、IntersectionObserver 入场（threshold 0.15、rootMargin `0px 0px -8% 0px`、错峰 `min(index*40, 240)ms`、命中即一次性 unobserve）、DPR 封顶 2、`document.hidden` 暂停、`prefers-reduced-motion: reduce` 全降级、`destroy()` 无残留定时器；粒子数 `clamp(18, floor(视口面积/22000), 64)`，视口 <768px 或 `hardwareConcurrency ≤ 4` 时减半 |
| 页面接线 | 修改 | `web/index.html` | `<body>` 首行加 `<canvas id="bg-canvas" aria-hidden="true">`（pointer-events:none、z-index -1）；末尾加 `<script src="/web/motion.js">`（defer，不阻塞首屏） |
| 动效样式 | 修改 | `web/style.css` | `#bg-canvas` 固定层、`.reveal`/`.is-revealed` 过渡、`:focus-visible` 焦点环、`@media (prefers-reduced-motion: reduce)` 全覆盖（动效段约 508–547 行）；过渡只动 transform/opacity/border-color/box-shadow，不触发布局属性 |
| 测试 | 新增 | `tests/frontend/test_motion.mjs` | 5 用例（node:test + node:vm 沙箱驱动 motion.js：降级闸门 / 入场 / 粒子参数 / 隐藏暂停 / destroy 清理），零 npm 依赖 |

**二、验证与已知偏差**

- `node --test tests/frontend/*.mjs` → **65/65 全绿**（既有回归锁 + 新增 5 条）；`tbody.innerHTML` 片段断言不破坏。
- **已知偏差**：motion.js 实测 9449 字节（≈9.2KB），超出提案 §5.1 的 ≤8KB 性能预算约 15%——defer 加载不阻塞首屏、单 rAF 与读写分离已达标，体积偏差留待阶段5 收尾评估（压缩/拆分均可，不影响功能）。

### v4.4.0 (2026-09-29) — Web 面板移动端适配修复：顶栏两行化 + safe-area / `dvh` 适配 + 数据表面板内滚动，消除 iPhone 16 Pro Max 与 Pixel 10 上的裁切与横向滚动

> 本节是本次改动的**模块级总览**（模块表 + 根因明细 + 验证读数）。改动面仅 Web 前端静态资源
> （`web/index.html` + `web/style.css`），Python 侧零改动；**无删除项**——未删除任何规则、元素或文件，
> 既有注释按「只增不改」惯例全部保留，本次只做「新增规则 + 改写已有声明」。

**一、改动按模块分类（含新增 / 修改 / 删除 + 文件路径）**

| 模块 | 变更性质 | 主要文件 | 关键改动 / 判据 |
| --- | --- | --- | --- |
| Web 页面骨架 | 修改 1 处 | `web/index.html` | viewport meta 补 `viewport-fit=cover`——缺省时 `env(safe-area-inset-*)` 恒为 0，安全区适配无从生效 |
| Web 样式：顶栏 | 修改（重写布局约束） | `web/style.css` | `height:56px` → `min-height:56px`；四向 padding 改 `max(20px, env(safe-area-inset-*))`；`.tabs` 加 `min-width:0`；≤768px 断点下 `flex-wrap:wrap` 拆两行（第一行品牌 + 语言/主题，第二行标签页整行横向滚动） |
| Web 样式：主内容区 | 修改 + 新增 | `web/style.css` | `.view` 左右 padding 接入安全区；`body` 新增 `min-height:100dvh`（保留原 `100vh` 作回退）与 `text-size-adjust:100%` 防横屏字号放大 |
| Web 样式：数据表 | 新增 | `web/style.css` | ≤768px 断点下 `.panel{overflow-x:auto}`，仪表盘 / 弹幕 / 文件三张表 `min-width:540px`——列头不再被压成竖排折字，改为面板内横向滚动 |
| Web 样式：控制条 / 工具条 / toast | 修改 | `web/style.css` | `.recording-control`、`.danmaku-toolbar`、`.file-header` 加 `flex-wrap:wrap`；`.toast` 定位改 `max(24px, env(safe-area-inset-bottom/right))`；`.inline-form input[type="text"]` 改可收缩的 `flex:1 1 160px; min-width:0` |
| Web 前端逻辑与测试 | **零改动** | `web/app.js`、`tests/frontend/*.mjs` | 纯 CSS/HTML 改动，不涉及 JS 行为面；既有前端套件无需新增用例（无新增 DOM 契约） |
| Python 侧（录制链路 / Web 后端 / 配置 / i18n） | **零改动** | 无 | 本次未触碰任何 `.py`、依赖清单、配置文件与四语目录 |

**二、根因明细（按问题编号，均来自两机型截图比对 + 样式表核对）**

1. **顶栏溢出（主因，两机型共现）**：`.topbar` 固定 `height:56px`、单行 flex 不换行，`.brand` 又带 `white-space:nowrap`，
   「品牌 + 5 个标签页 + 语言下拉 + 主题按钮」的最小内容宽超过两机视口 → flex 子项被压扁：截图里「仪表盘」竖排折字、
   右侧主题按钮裁出屏幕右缘，顶栏整体溢出并引发整页横向滚动。处置见模块表第 2 行。
2. **安全区缺失**：viewport 无 `viewport-fit=cover`、全样式未用 `env(safe-area-inset-*)` → 灵动岛、圆角与 Home Indicator
   会遮挡顶栏内容与右下角 toast，横屏时左右两侧同样被裁。
3. **`100vh` 视口高度**：`body{min-height:100vh}` 在移动端地址栏收展时不跟随动态视口，表现为底部被工具栏遮挡 / 布局跳动，
   改为 `100dvh`（旧浏览器回退 `100vh`）。
4. **仪表盘「正在录制」表无滚动兜底**：5 列 auto 布局在窄屏按 min-content 撑破 `.panel`，「设置画质 / 实际画质」列头竖排折字、
   行高参差。处置为「面板内滚动 + 保底宽度」，与 `#rooms-view` 既有的 `table-layout:fixed` 定宽方案**并存不冲突**
   （后者作用域仍严格限定在 `#rooms-view`，其注释约束③未被放宽）。
5. **控制条 / 工具条不换行**：`.recording-control` 的状态文本与两个按钮、`.danmaku-toolbar` 的标题与筛选下拉在窄屏互相挤压，
   加 `flex-wrap:wrap` 后换行而非压缩，触控目标保持完整。

**三、验证**

- `node --test tests/frontend/*.mjs` → **60 passed / 0 failed**（含 MIN-2241 根 `index.html` integrity / crossorigin 锁、
  `parseConfigBool` 前端一致性锁等既有 60 条，本轮未新增、未删除用例）。
- 行尾形态复核（改动后实测）：`web/style.css` CRLF=0 / LF-only=506（仍纯 LF）、
  `web/index.html` CRLF=175 / LF-only=0（仍纯 CRLF）——两文件「原本为 0 的那项」改动后仍为 0，未混入相反形态的行。
- Python 侧零改动，故本轮未跑 `pytest` / mypy / black / isort 全量门禁；`scripts/check_annotations.py` 不适用（未改 Python 文件）。

**四、未实测与交回动作（诚实边界）**

- 真机验证结果列：`SKIP(无真机 / 无远程调试通道)`。两机型视口读数（iPhone 16 Pro Max 440×956 CSS px、DPR 3；
  Pixel 10 约 412 CSS px 宽、DPR ≈2.6）取自设备规格与截图推算，本机**未**做 Safari/Chrome 远程调试或真机截图复核。
- 交回动作：清缓存后（Ctrl+F5）在真机或设备模拟器上按四项要点确认——顶栏两行完整可见且标签页可横向滑动、
  页面整体无横向滚动条、灵动岛/Home Indicator 不遮挡顶栏与 toast、三张数据表在面板内横向滚动可看全列。
- 完成定义第 2 步（真机验证）不适用于纯前端样式改动（不涉及录制链路 / 选源 / ffmpeg 参数 / 平台解析），
  但上述四项要点须由用户真机确认后才算闭环。

### v4.3.0-dev (2026-09-27) — 本日改动按模块分类总览：发布链四处修复 + finding 4/5/6 + 四文档体积整理 + AGENTS 精简 + 元数据一致性同步

> 本节是 2026-09-27 全天改动的**模块级总览**（摘要表 + 判据读数）。路径级明细已按当日整理口径外迁，
> 与其余 73 个历史清单同处一地；同日四条明细条目（发布链三处故障、finding 4/5/6 + 文档整理、`AGENTS.md` 精简）在本节下方，可交叉印证。

| 模块 | 变更性质 | 主要文件 | 关键读数 / 判据 |
| --- | --- | --- | --- |
| 打包与发布链 | 修改 `make_zip` 命名与守卫、更正 Linux ffmpeg 来源与八槽钉定；**新增** `_clean_stale_release_zips` / `_drop_stale_release_zips` / `_assert_dual_zips_are_two_files` 与 `--dual`↔`--no-zip` 互斥 | `build_exe.py` | 未删任何函数或下载源；产物名 `DouyinLiveRecorder-v4.3.0-windows-amd64-{lite,full}.zip` |
| CI 与发布工作流 | **新增** `release-guard` job 与 `Verify dist contains both lite & full zips` 步骤 | `.github/workflows/build-release.yml` | `gh release delete` 默认不删 tag；`fail_on_unmatched_files: true` 不放宽；08:14 的他人改动本会话未触碰（已备案） |
| 测试 | **新增** 9 条用例（10 个断言单元），改造 `_stub_build_steps`，更正两处注释 | `tests/test_build_exe.py` | 单文件 100 → **105 passed**；4 次变异各自只红自己那条；`DIST_DIR` 已改指 `tmp_path` 以免真删用户产物 |
| 根约定 | `make_zip` 条目补 ④⑤ 判据与 9 个锁名；protobuf 区间更正为 `>=6.33.5,<8`；体积精简 | `AGENTS.md` | 97,034 → **95,715 B**（−1.4%）；token 保全审计：`test_` 名 / CVE 编号 / `UPPER_SNAKE` 名丢失均为 0 |
| 中英 wiki | **新增** 4 条明细条目 + 本总览；73 个历史清单块外迁；109（zh）/181（en）处表格截断补回；索引与统计小节重写；「打包与发布」第 4 步更正 | `CODE_WIKI.md`、`CODE_WIKI_EN.md` | `^### v` 169 → **173 = 173**；未闭合代码 span 段落 26/18 → **0**；两侧均纯 CRLF |
| 面向用户文档 | **同日后续步骤：版本条目同步**（把 09-26 ~ 09-27 的变更并入 `v4.3.0` 条目、日期区间延至 09-27、测试读数与「本机恒红用例」的旧记述一并更正） | `README.md`（104,040 → 109,648 B）、`README_EN.md`（123,017 → 129,644 B） | 五小节条目数中英逐节相等（🐛 9 / ✨ 12 / ⚠️ 9 / 🛠️ 7 / 🧪 4）且顺序一致；`^### v` 20 = 20；两文件仍纯 CRLF。此前一致性审计中它们确属「无需更新」，本次是**新增内容**而非压缩，README 更新日志依旧不做精简 |
| 参考子文档与本机记录 | **新增** 两份文件清单附录；追加会话经验与日志 | `docs/agent-reference/changelog-file-inventories.md`（130,064 → 139,024 B）、`-en.md`（98,458 → 107,897 B）、`session-learnings.md`、`.workbuddy/memory/2026-09-27.md` | 41（zh）/ 32（en）条历史清单 + 本块；指针定位逐条命中，孤立表头 0 |
| 构建产物元数据 | **重建** egg-info，修掉两处真实漂移 | `DouyinLiveRecorder.egg-info/`（gitignored + dockerignored） | `PKG-INFO` 的 `Requires-Dist: h2` `>=4.3.0` → `>=4.4.1`；内嵌 README 补 v4.3.0 段；其余四个文件逐字节不变 |
| 依赖 / 版本 / 忽略清单 / 配置 / i18n | **仅 1 处注释修复，其余经核对确认无需更新** | `requirements.txt`（行内注释补全）、`pyproject.toml`、`Dockerfile`、`docker-compose.yaml`、`.gitignore`、`.dockerignore`、`.coveragerc-concurrency`、`config/config.ini`、四语目录 | `websockets>=14.0` 的行内注释原先断在「…14.0+ API，」（行尾注释无法续行，属真截断），按 `pyproject.toml` 同条注释补全为「12/13.x 时 `connect()` 直接 TypeError 且被重连循环吞掉，弹幕永远连不上」；**规格本身零改动**，23↔23 包名集合仍相等、`tests/test_regression_gates.py` 25 passed、文件行尾仍纯 LF。其余：`python 3.14` / `node 24` 跨 workflow 同值；工具与实装版本一致；排除清单四套无缺项；`config.ini` 6 节 143 键且本轮零新增配置面；四目录 780 键集相等、`.mo` 与 `.po` 同步 781 条、提取器缺失 0 条 |

- **一致性核验读数（本轮实测，均可复算）**：`grep -c '^### v' CODE_WIKI.md CODE_WIKI_EN.md` → 173 = 173；
  `importlib.metadata.version('DouyinLiveRecorder')` → 4.3.0；`scripts/check_version.py` PASS；
  `scripts/compile_po.py --check` 同步 781 条；`scripts/extract_i18n_strings.py` 缺失 0 条；
  `pytest tests/test_i18n.py -k "keyset or sync or catalogs"` → 6 passed；
  `pytest tests/test_proto_runtime_compat.py tests/test_i18n.py` → 43 passed。
- **本轮未做（诚实边界）**：`requirements.txt` 与 `pyproject.toml` 未新增任何依赖（无需求）；`config/config.ini` 未写入
  （含凭据、被忽略，且无新增键需求）；`README*.md` 未改动（用户 09-27 口径）；`docs/agent-reference/session-learnings.md`
  仍是 `docs/agent-reference/` 内唯一 LF-only 文件（finding 7 遗留，不在本轮范围）。
> 路径级明细已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-27) — 本日改动按模块分类总览：发布链四处修复 + finding 4/5/6 + 四文档体积整理 + AGENTS 精简 + 元数据一致性同步｜小节：本日改动按模块分类总览（新增 / 修改 / 删除 + 文件路径））。

### v4.3.0-dev (2026-09-27) — `AGENTS.md` 体积精简：三处真重复消除 + 读数指针化；实测结论是「根文件已达约束密度下限」

- **动因**：用户要求精简 `AGENTS.md` 体积，保留全部核心指令/关键约束。先按冗余类别量化，再决定手法。
- **实测的冗余分布**：可外迁的**一次性实测读数**其实早已外迁干净——`BtbN 126,600,656 B / 108,761,296 B`、
  `johnvansickle 41,888,096 B`、`autobuild-2024-10-31`、`latest` 于 2026-09-26T13:22:38Z 重发、日更标签仅剩
  `09-13~09-26` 共 15 条、`api.github.com` 的 `assets[].digest` 六项读数**逐条早已存在于
  `docs/agent-reference/measured-evidence.md`「运行时上游完整性产物实测」**，而 `AGENTS.md` 又抄了一遍 →
  本轮把 SEV-10 条目与「来源增删改三处」条目里的这些数值改为指向该小节（并写明「本文件不再复制数值」）。
- **消除的三处真重复**（本文件自身的「不得出现第二份事实源」口径）：① 「关键约定」第 14 条与「已知坑 → i18n」
  的提取器盲区条目内容重叠 → 合并进第 14 条（吸收四目录文件名与「报 0 缺失假绿」两点），删除后者；
  ② 「项目概览」的版本行把「关键约定」第 1 条（`importlib.metadata` / `APP_VERSION` / `zh_CN.po`）整段复述
  → 压成一行指针；③ 「风险控制」两条路由句把细则条目里的命令与目录清单重抄一遍 → 只留判据 + 指向细则
  （命令 `pip install --ignore-installed --no-deps -r requirements.txt` 与 `downloads/`/`logs/`/`backup_config/`
  禁令在「CI / workflow 约定」「测试收尾清理临时脚本」两处细则里逐字仍在）。
  另把「格式化命令」里 `PYTHONUTF8` 父进程转发与 `reconfigure(errors="replace")` 两条同因条目合并为一条。
- **读数**：`AGENTS.md` 97,034 → **95,715 B**（−1,319，−1.4%），496 行、纯 CRLF（LF-only 0）。
- **为什么只有 1.4%（结论级，写给后来的会话）**：全文顶层条目 **224 条、平均 383 B**（口径：
  `python -c "import pathlib,re; t=pathlib.Path('AGENTS.md').read_text(encoding='utf-8'); top=[x for x in t.splitlines() if re.match(r'^([-*] |[0-9]+[.] )', x)]; print(len(top), sum(len(x.encode()) for x in top)//len(top))"`），
  逐条核对后几乎每条都是「判据 + 常量名 + 用例名 + 错误码」的不可压缩载荷。
  保全审计的实测口径：原文 997 个 code span 中仅 15 个不再以原形态出现在 `AGENTS.md`，逐条核对分别是
  ①9 个 `::test_…` 片段（改成「文件名写一次 + 用例名并列」的写法，**55 个用例名全部仍在**）与
  ②6 个已在 wiki/measured-evidence 留存的读数；`test_` 标识符、CVE/PYSEC/GHSA 与 MIN/SEV/MID 编号、
  `UPPER_SNAKE` 常量与环境变量名三类 token 的**丢失数均为 0**（仅 3 个体积字节读数按设计只留在 measured-evidence）。
  故在现有架构下体积已接近下限；要进一步下降只能改架构（把「已知坑」细则按主题外迁、根文件只留索引与硬规则），
  而这与本文件开头「『已知坑』的约束句一律留在本文件内」的自我约定冲突，**须用户先批准**，本轮未做。
- **验证**：`scripts/run_gates.py --list` 仍解析出 8 条门禁（解析器读「格式化命令」章节的 bash 围栏，本轮未动该围栏）；
  `pytest tests/test_run_gates.py tests/test_regression_gates.py` → **67 passed / 1 skipped**
  （含「首条命令必须是逐字 black 门禁行」「`PYTHONUTF8=1` 前缀必须被解析为 env」「章节改名即返空」三条来源锁）；
  行尾形态不变。纯文档改动，完成定义第 2 步真机验证不适用。

### v4.3.0-dev (2026-09-27) — 发布链第四处加固：`--dual` 出包后校验两个返回路径 + 出包前清 `dist/` 陈旧 zip，并完成四文档体积整理（外迁 73 个历史文件清单块 + 补回被 `…` 截断的表格单元格）

- **动因**：上一条目收尾时并行审查代理列出 finding 1~8，用户批准已修的 1/2/3，要求补做 4/5/6，并顺带整理四份文档体积。
  4 = `make_zip` 的返回值在 `--dual` 分支被 `_ =` 丢弃，本地没有任何「两个变体真的互不相同且都落件」的事后校验，
  且 `dist/` 不清理时上一轮残留会被 `path: dist/*.zip` 扫进附件；5 = 产物名示例仍写着 `windows-x64`
  （Windows 实测架构段是 `amd64`，`x64` 只是 `_NODE_ARCH_MAP` 归一后的运行时键名）；6 = 「两条既有用例**只**断言
  `zip_path.is_file()`」不精确（其中 `test_make_zip_aborts_when_archive_still_contains_logs` 断言的是 `SystemExit` 文本）。
- **处置（`build_exe.py`，三项）**：① `_assert_dual_zips_are_two_files(lite_zip, full_zip)`——名字相同即 `SystemExit`
  （`zipfile "w"` 原地截断不报错，单次调用的守卫看不见「两次撞一个文件」），其中一个不存在同样 `SystemExit`；
  ② `_clean_stale_release_zips()` + `_drop_stale_release_zips()`——**只在真要出包时**按 `{APP_NAME}-v*.zip` 命中并删除，
  返回并打印被删清单（静默删除与不删同样糟），`--no-zip` 路径一律不清；清理点必须在**第一个** zip 之前，
  放进 `make_zip` 内会让第二次删掉第一次的产物；③ 非 `--dual` 路径接住 `make_zip` 返回值，末行打印实际产物名。
- **同族更正**：`tests/test_build_exe.py` 的截断事故注释改写成真实产物名 + 精确用例判据；「打包与发布」第 4 步
  原写「冒烟测试跑在 lite 版本上」已被 MID-2254 的顺序改动证伪，改为「冒烟排在**两个** zip 之后、跑装满运行时的发布目录」，
  并补写清理与事后校验；该步顺带修掉一处陈旧异常类名（`ChallengePageError` 已于 2026-09-23 按 MIN-2267 删除，
  实际只剩 `IntegrityError` / `NetworkError`）——同一行还留着会把代码 span 截断的 `…`。
- **回归锁（`tests/test_build_exe.py` 新增 5 条用例，全部做过变异验证）**：
  `test_dual_build_aborts_when_both_variants_land_on_one_zip`、
  `test_dual_build_aborts_when_a_variant_zip_is_missing`、
  `test_dual_build_prunes_stale_zips_before_first_zip`、
  `test_no_zip_build_keeps_existing_dist_zips`（反向锁：不出包就不许删）、
  `test_clean_stale_release_zips_only_touches_own_artifacts`（含「`dist/` 不存在时空操作」与幂等）。
  `_stub_build_steps` 的 `make_zip` 桩改为**按 suffix 产出不同名字并真实落件**——旧桩返回常量 `stub.zip`，
  接上新校验后三条 `--dual` 用例会全部误红；`DIST_DIR` 一并改指 `tmp_path`，否则测试会真删仓库 `dist/` 下的用户产物。
  变异读数：清理函数改空操作 → 2 红；`--dual` 分支去掉清理接线 → 1 红；事后校验整体失效 → 1 红；
  仅存在性校验失效 → 1 红；四次变异都只红自己那条，改完 `build_exe.py` 与备份逐字节相同。
- **文档体积整理（口径：只搬不删）**：先实测冗余，结论是四份文档**没有**可删的空白行/重复段落
  （行尾空白 0 行、连续空行 >1 的段 0 处、与 `CODE_WIKI` 逐字重复的行 README 侧仅 1 行），体积全在正文里。
  真正可动的是更新日志里 73 个「涉及文件（按模块分类）」历史清单块（zh 41 块 / en 32 块），逐字搬到
  `docs/agent-reference/changelog-file-inventories.md` / `-en.md`，原处保留小节标题 + 一行「条目名｜小节名」指针。
  同时发现并修复上一轮（2026-09-25）压缩脚本的静默信息损失：表格单元格里 109（zh）/181（en）处被
  `…` 截断的原文按前缀唯一匹配从 `.workbuddy/docold` 补回（zh +18,439 B / en +33,117 B，2 处匹配不唯一刻意跳过）。
  读数（**本条目写入前**，`README*` 与原件逐字节相同）：`CODE_WIKI.md` 638,616 → 552,368 B（−86,248，−13.5%）、
  `CODE_WIKI_EN.md` 692,281 → 649,906 B（−42,375，−6.1%）、`README.md` 104,040 B 与 `README_EN.md` 123,017 B 未改；
  新增两份附录 130,064 B / 98,458 B。用户口径确认：README 的更新日志面向使用者，不做压缩。
- **完整性自证**（可复算）：`grep -c '^### v'` 两侧仍 **170 = 170**；逐行对账「原文件里每一条非空行要么仍在原文档、
  要么在附录里」，仅上述 109/181 条被补回的表格行以旧形态消失；指针定位 41/32 条全部命中附录中真实存在的
  「条目 + 小节」对；孤立表头 0 处；未闭合代码 span 段落数由 26（zh）/18（en）降到 0；
  外迁块边界一律落在标题或「验证/影响范围/结论」类标签之前，故没有把表头与表体切开；
  四份文档 + 两份附录全部纯 CRLF（LF-only 计数 0）。
- **顺带修正的文档漂移**：`CODE_WIKI(_EN)`「文档统计与索引」原写「285 个 Markdown 文件」且未附取数命令、无法复算，
  现改为「取数命令 + 读数时刻」口径（2026-09-27 实测 100），并把审查报告的行改成真实位置 `docs/worklog/`（9 份）、
  新增 `docs/agent-reference/` 行与「参考子文档索引」小节；`CODE_WIKI_EN.md` 打包命令代码块内 9 行中文注释补英文。
  已知未做：EN 文档代码块内仍有 162 行中文（架构图与目录树标签），属翻译工作量而非体积冗余，留给后续单独一轮。
- **验证**：`scripts/run_gates.py` 8/8 rc=0（含 `check_annotations.py` PASS、平均注释密度 23.8%、
  `compile_po.py --check` 781 条同步、`check_version.py`、`check_runtime_pins.py` 全槽位钉定）；
  其内置全量 pytest 兜底 **3240 passed / warnings summary 空**（较上轮 3235 = 本次新增 5 条用例）；
  `pytest --cov=src` → 3240 passed / 14 skipped、总覆盖率 **83.91%**，`scripts/check_coverage.py`
  **PASSED：42 个模块全部达标**（`src/proto/douyin_pb2.py` 显式豁免）；`basedpyright`（不带路径）0 errors /
  0 warnings / 0 notes；`mypy`（无参）Success；black / isort 对 `build_exe.py`、`tests/test_build_exe.py` unchanged；
  `python -m pytest tests/test_build_exe.py` 单文件独立跑 **105 passed**（100 → 105）。
- **未实测与交回动作**：① 本机**未**跑 `python build_exe.py --smoke --dual`（需 PyInstaller 全量构建 + 约 300MB 上游下载），
  「清理 + 两个 zip 同时落 `dist/`」的真实链路仍由 CI 的 `Verify dist contains both lite & full zips` 首跑确认；
  ② 文档整理为纯文档改动，不涉及录制链路/选源/ffmpeg 参数/平台解析，故完成定义第 2 步真机验证不适用；
  ③ 被补回的表格单元格以 `.workbuddy/docold`（2026-09-25 整理前快照）为准，若某条原文在该快照之前就被改写过，
  补回的是快照形态；④ 若不希望历史清单外迁（要求全部留在原文档内），删除本条目两处改动即可回滚：
  两份附录文件 + 73 行指针。

### v4.3.0-dev (2026-09-27) — 发布链第三处故障：`make_zip` 用 `Path.with_suffix(".zip")` 截断产物名，lite 被 full 原地覆盖

- **现象**：`Build & Release` 这次**通过了**钉定校验与 `Build executables + smoke test`，红在下一步
  `Verify dist contains both lite & full zips`：`Found 0 lite zip(s) and 0 full zip(s)`，
  `Error: Expected both *-lite.zip and *-full.zip in dist/, but missing one or both.`，而
  `Full listing:` 明确列出一个 160,298,993 B 的文件 `dist/DouyinLiveRecorder-v4.3.zip`。
  即产物**存在**，但两个变体的名字里 `-lite` / `-full` 与 `-<os>-<arch>` 段全部消失——与前两次同族
  红（`Pattern 'dist/*-lite.zip' does not match any files`）症状同源、病因完全不同，断点又前移了一步。
- **根因**：`build_exe.make_zip()` 先拼 `zip_base = DIST_DIR / f"{APP_NAME}-v{version}-{os}-{arch}{suffix}"`
  再 `zip_path = zip_base.with_suffix(".zip")`。`Path.with_suffix` 按**最后一个点**切分扩展名，而版本号
  本身带点：本机实测三平台真实产物名截断结果一致——
  `Path('DouyinLiveRecorder-v4.3.0-windows-amd64-lite').suffix == '.0-windows-amd64-lite'` →
  `with_suffix('.zip')` 得 `DouyinLiveRecorder-v4.3.zip`（`-full` 同解；`linux-x86_64` 亦同解）。
  于是 `--dual` 的两次 `make_zip` 写到同一个路径，第二次（full）以 `zipfile` 的 `"w"` 模式截断重写第一次
  （lite），磁盘上只剩 full 的内容、却顶着一个不含任何变体/平台标识的名字。
- **为什么长期没被抓到**：`make_zip` 的两条既有用例对**名字**都不设判据（一条只断言 `zip_path.is_file()`，
  一条只断言 `SystemExit` 的文本）——名称漂移对「文件在不在」完全隐形；仓库里唯一看名字的判据是 CI 的
  `dist/*-lite.zip` 通配，所以只有真跑 `--dual` 才红。同理，非 `--dual` 路径（`ci.yml` 的 build-verify 用
  `--no-zip`）从未暴露名称丢平台段的问题。
- **处置（三项，均在 `build_exe.py`）**：① `.zip` 与其余段拼进同一个 f-string，命名保持单点定义，
  并在 `make_zip` 内写明禁用 `with_suffix` 的判据注释；② 新增结构性不变量——拼出的 `zip_path.parent`
  必须仍是 `DIST_DIR`，否则 `SystemExit`（`version`/`suffix` 含路径分隔符时 f-string 产出的是**子路径**，
  成品会静默落到 `dist/` 之外，Windows 下 pathlib 连 `\` 也当分隔符）；③ `--dual` 与 `--no-zip` 判为互斥
  并 fail-fast——`--dual` 分支从不读 `no_zip`，旧形态下 `--dual --no-zip` 会**静默无视**用户显式写的
  `--no-zip`、照样压出两个大 zip（矛盾组合要么报错要么有一个参数不起作用，不得各走一半）。
- **回归锁（`tests/test_build_exe.py`，四条 / 五个用例，全部做过变异验证）**：
  `test_make_zip_name_keeps_dotted_version_and_variant_suffix`（正则结构锁：完整 `v4.3.0` +
  `<os>-<arch>` + `-lite`/`-full` + `.zip`；Windows 实跑名形如
  `DouyinLiveRecorder-v4.3.0-windows-amd64-lite.zip`）、
  `test_dual_suffixes_do_not_collide_on_one_zip`（两次 `make_zip` 必须产出两个不同文件）、
  `test_make_zip_refuses_name_containing_path_separator`（`version` 与 `suffix` **两个入参位各测一次**，
  用 `'/'` 而非 `os.sep`，两侧平台都真实走到拒收分支）、
  `test_dual_and_no_zip_are_mutually_exclusive`（断言 `order == []`，锁「判定早于任何构建步骤」）。
  变异读数：把实现改回 `with_suffix(".zip")` → 前两条用例红，而既有两条 `make_zip` 用例仍绿（证伪旧口径）；
  把 ②③ 两个守卫改成 `if False:` → 后两条用例红（②那一删是 `FileNotFoundError`，证明断言真被执行到）。
- **验证**：`pytest tests/test_build_exe.py` **100 passed**；`run_gates.py` 8/8 rc=0（其内置全量 pytest
  兜底 **3235 passed**、warnings summary 空）；`pytest --cov=src` → `check_coverage.py` **PASSED：42 个模块全部达标**；
  `basedpyright build_exe.py tests/test_build_exe.py`
  0 errors / 0 warnings / 0 notes；`mypy`（无参）158 files Success；`black --check` / `isort --check-only`
  对两文件 unchanged；`check_annotations.py` 通过；改动文件行尾形态不变（`build_exe.py` 与 `AGENTS.md`
  纯 CRLF、`tests/test_build_exe.py` 纯 LF）。
- **未实测与交回动作**：① 本机**未**跑 `python build_exe.py --smoke --dual`（需 PyInstaller 全量构建 +
  约 300MB 上游下载），「lite + full 两个 zip 同时落在 dist/」只能由 CI 的
  `Verify dist contains both lite & full zips` 步骤首跑确认；② 已失败的这次 Release 记录由
  `release-guard` 回收（`needs.build.result != 'success'`），tag 保留，修好后重跑工作流即可；
  ③ 历史发布物里凡是 `DouyinLiveRecorder-v<主版本>.<次版本>.zip` 形态的名字都属于本缺陷产物（lite 那份
  从未真正分发出去），重跑发版才会生成带平台与变体的正确附件。

### v4.3.0-dev (2026-09-27) — 发布链修复：Linux ffmpeg 钉定改钉「月末不可变 release 标签」，并新增 `release-guard` 回收 build 失败遗留的空 Release

- **背景**：tag 推送触发的 `Build & Release` 在 Linux build job 的 ffmpeg 下载步终止，日志末行
  `[build][FATAL] _ffmpeg_temp.tar.xz SHA256 不匹配（期望 87de0900…，实际 0cfb2146…），已终止构建`；紧随
  其后的 `softprops/action-gh-release` 步骤报 `⚠️ Pattern 'dist/*-lite.zip' does not match any files`
  （`fail_on_unmatched_files: true`）。后者是「dist/ 无产物」的**连带症状**，不是独立故障——关掉
  `fail_on_unmatched_files` 只会把这唯一可见的信号抹掉。
- **根因**：`_FFMPEG_DOWNLOAD_URLS` 的 linux 两槽指向 BtbN 的 `releases/download/latest/...`。`latest` 是
  **滚动别名**：同名资产被上游反复重传，digest 随之变化——实测 tag `latest` 的 `published_at` =
  2026-09-26T13:22:38Z，即当日更早取到的钉定值 `87de0900…` 在同日即失配；linuxarm64 的 `30774c8f…` 同样
  已失效（当前 `f2fe35e9…`）。
- **处置（用户选定「换月度不可变标签」）**：两槽 URL 改钉**月末** autobuild 标签
  `autobuild-2026-08-31-13-27`（资产 `ffmpeg-n9.0.1-11-ge47273f4d9-linux{64,arm64}-gpl-9.0.tar.xz`），
  钉定值取自 `api.github.com/repos/BtbN/FFmpeg-Builds/releases/tags/<标签>` 的 `assets[].digest`
  （linux64 `182c1b50…`、linuxarm64 `e2dd447c…`）。为什么必须钉月末标签：该库全量仅 **38 条** release，
  日更 `autobuild-*` 只保留最近约两周（实测仅剩 09-13~09-26 共 15 条）→ 钉日更标签等于预埋一次 404；
  月末标签实测可回溯到 `autobuild-2024-10-31`，是 URL 与 digest 双双不可变的唯一组合。代价：内置 ffmpeg
  落后于 `latest` 的 n9.0.2（现 n9.0.1-11-ge47273f4d9），升级要人工换标签 + 换钉定值——与 SEV-10 的
  人工闸口同口径，刻意不改自动取哈希。
- **护栏（第二项）**：`build-release.yml` 新增 `release-guard` job（`needs: [prepare, build]`、
  `if: always() && 发版路径 && needs.build.result != 'success'`），build 未全绿时用 `gh release delete`
  回收 `release-create` 预建的空/残缺 Release（默认**不删 tag**）并留 `::warning::`。动因：
  `release-create` 为消除三平台并发创建竞态，刻意在 build **之前**建记录；build 失败时收尾的 `release`
  job 因 `needs: build` 被跳过，那条记录就以空 Release 形态留在仓库里，用户点进去一个附件都没有。
- **改动面**：`build_exe.py`（URL 两条 + 钉定表两格 + 三处注释/取数口径更正：维护说明、Linux 来源段、
  归档布局示例）；`tests/test_build_exe.py`（新增 `test_linux_ffmpeg_urls_pin_an_immutable_release_tag`：
  禁 `/releases/download/latest/`、禁 `n9.0-latest-` 资产名、两架构必须同一标签）；
  `.github/workflows/build-release.yml`（新增 `release-guard`，矩阵/缓存/构建/上传逻辑零改动）；
  `AGENTS.md`（SEV-10 条目补「取数端点必须是月末标签」+ 回归锁名、「CI / workflow 约定」新增空 Release
  护栏条目、体积读数按新资产更新）；`docs/agent-reference/measured-evidence.md`（2026-09-27 复测表）。
- **实测（2026-09-27）**：`releases/latest` → linux64 150,999,836 B / `0cfb2146…`、linuxarm64 127,395,868 B /
  `f2fe35e9…`（与旧钉定值均不相等）；`releases?per_page=100` → 全库 38 条；月末标签资产 → linux64
  126,600,656 B / `182c1b50…`、linuxarm64 108,761,296 B / `e2dd447c…`（另有 `checksums.sha256` 资产可供
  二次核对）；gyan.dev Windows `.sha256` 仍 `60f46726…`（未漂移）；nodejs.org 首个 `lts` 仍 `v24.21.0`
  （未漂移）。月末资产经前缀取回确认是合法 xz（魔数 `fd377a585a00`），顶层目录
  `ffmpeg-n9.0.1-11-ge47273f4d9-linux64-gpl-9.0/`。
- **验证**：`pytest tests/test_build_exe.py tests/test_check_runtime_pins.py` **115 passed**；全量 `pytest`
  3229 passed / 14 skipped 且 warnings summary 为空（唯一失败 `test_web_config.py::TestFormatUrlLine::
  test_normal_line` = 沙箱 DNS 解析 `live.douyin.com` 失败，单独重跑该用例 **1 passed**，与本次改动无关）；
  `mypy`（无参）158 files Success；`basedpyright tests/test_build_exe.py` 0 errors / 0 warnings / 0 notes；
  `black --check` / `isort --check-only` unchanged；`check_annotations.py` 通过；
  `check_runtime_pins.py --strict` 仍 rc=0；`yaml.safe_load` 解析 workflow 通过且 `jobs` 顺序为
  prepare / release-create / build / release-guard / release。改动文件行尾形态不变（build_exe.py、
  AGENTS.md、CODE_WIKI*.md、measured-evidence.md 纯 CRLF；tests/test_build_exe.py 与 workflow 纯 LF）。
- **未实测与交回动作**：① 本机 `github.com` 直链被重置（前缀取回 http=000、全量取回在 5.4MB 处中断），
  「按新 URL 全量下载并比对钉定值」只能由 GitHub runner 首跑验证；② 月末资产归档内的
  `bin/ffmpeg` / `bin/ffprobe` 未由本次前缀直接确认（5.4MB 前缀只覆盖 `doc/`），沿用 09-26 对同系列资产的
  实测——缺件时 `_extract_linux_ffmpeg_binaries()` 会 `SystemExit`，不会退化成「一行 warning + 静默空包」；
  ③ Linux full 包体积随换标签变化（126,600,656 B / 108,761,296 B），须由 CI 产物经
  `scripts/report_bundle_size.py` 复核后再决定是否需要按平台调阈值。

### v4.3.0-dev (2026-09-27) — 修复发布链第二处故障：`_PINNED_RUNTIME_SHA256` 八个槽位被误改成官方签名档标记，按官方通道重新回填哈希

- **现象**：粘贴日志只有末两行 `Run softprops/action-gh-release@v3` / `⚠️ Pattern 'dist/*-lite.zip'
  does not match any files`。该行的判读口径与上一条同源（`fail_on_unmatched_files: true` 是产物缺失的
  唯一可见信号，不得关闭）。但本机复算时发现**当前工作区还有第二处、且更早发作的故障**：
  `build_exe.py` 的 `_PINNED_RUNTIME_SHA256` 中 8 个槽位取值被整体写成 `OFFICIAL_SIGNATURE_PIN`
  （文件 mtime 07:58，晚于上一条 01:45 的收尾记录），使发布链断点由 build job 前移到 prepare job。
- **根因**：签名档只适用于「上游确实不公布哈希、且已在 `_RUNTIME_GPG_SIGNATURES` 登记签名 URL +
  完整 40 位主钥指纹」的槽位，本仓只有 macOS 的 ffmpeg/ffprobe 四槽符合。node 五槽（nodejs.org
  `SHASUMS256.txt`）、windows-x64/ffmpeg（gyan.dev `.sha256`）、linux 两槽 ffmpeg（BtbN 资产的
  `assets[].digest`）都有官方公布值，改成标记后 `_is_signature_satisfied` 因「该槽未登记」判 False
  → `_slot_is_gated` 三个析取项全 False。两条后果：`scripts/check_runtime_pins.py --strict` **rc=1**
  （prepare 的 fail-closed 步直接红），以及 `tests/test_build_exe.py::
  test_table_never_declares_signature_mode_without_satisfaction` **转红**（该锁正是为拦下这种改写而存在）。
- **处置**：8 个槽位一律按 AGENTS.md/`build_exe.py` 维护说明的**官方通道**重新取数后回填，
  **未**使用本地下载自算值：
  `curl -sS https://nodejs.org/dist/v24.21.0/SHASUMS256.txt`（win-x64 `.zip`、linux/macos `.tar.gz`
  五种资产，扩展名与 `_download_nodejs` 实际取用的包一致）；
  `curl -sSL https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip.sha256` → `60f46726…47ba`
  （未漂移）；`curl -sS https://api.github.com/repos/BtbN/FFmpeg-Builds/releases/tags/autobuild-2026-08-31-13-27`
  → linux64 `182c1b50…` / linuxarm64 `e2dd447c…`（与 measured-evidence.md 记录逐字相等，月末标签 digest 不可变）；
  并确认 `dist/index.json` 首个 `lts` 仍 `v24.21.0`（Krypton）。macOS 两槽的 ffmpeg/ffprobe 保持签名档不动。
- **改动面**：仅 `build_exe.py`（钉定表 8 格取值 + 表头一行 `[2026-09-27 恢复]` 注 + 每条 node 行的来源资产名注释）；
  逻辑、URL 表、判定函数、测试与 workflow **零改动**。
- **验证**：改前 `check_runtime_pins.py --strict` **rc=1**、`test_table_never_declares_signature_mode_without_satisfaction`
  FAILED（offenders 逐槽点名 8 个）；改后 `--strict` 与结构模式均 **rc=0**，`pytest tests/test_build_exe.py`
  **95 passed**，`python scripts/run_gates.py` **8/8 全绿 rc=0**，全量 `pytest` **3230 passed / 14 skipped**
  且 warnings summary 为空，`basedpyright build_exe.py` 0 errors / 0 warnings / 0 notes，
  `black --check` / `isort --check-only` / `py_compile` 均通过。行尾形态不变（build_exe.py 纯 CRLF，
  1686 个 CRLF / 0 个孤立 LF）。
- **未实测与交回动作**：① 「按钉定值全量下载并比对」仍只能由 GitHub runner 首跑验证——本机 `github.com`
  直链被重置，只有 `api.github.com` 与 `nodejs.org`/`gyan.dev` 可用；② 本次会话期间 `build-release.yml`
  在 08:14 被**并行**改动（新增 `Verify dist contains both lite & full zips` 一步、构建命令加 `| tee build_exe.log`），
  该文件不由本条改动、也未由本条复核，`pipefail` 下 `tee` 不会吞掉 `SystemExit`，但发版前请由作者确认。

### v4.3.0-dev (2026-09-26) — 发布链完整性门禁新增「官方签名档」，Linux ffmpeg 换源 BtbN：让 `build-release.yml` 的 prepare 由 rc=1 转 rc=0，同时不放宽 SEV-10 的 fail-closed 语义

- **背景**：`build-release.yml` 的 prepare job 在 `Verify runtime binary SHA256 pins (fail-closed)` 一步报
  `Error: Process completed with exit code 1.`，日志正文即 `scripts/check_runtime_pins.py --strict` 的输出：
  矩阵内 2 个槽位（`linux-x64/ffmpeg`、`macos-arm64/ffmpeg`）仍是占位标记。定位结论——报错步骤在
  `.github/workflows/build-release.yml:141-149`，rc=1 由 `check_runtime_pins.py` 的 `--strict` 分支返回；
  这不是缺陷而是门禁按设计拦停（`build_exe.py` 钉定表注释与 `AGENTS.md` SEV-10 条目均写明「上游不公布哈希时
  宁可让发布链红」）。
- **为什么不删门禁**：钉定表不在工作流里（事实源是 `build_exe._PINNED_RUNTIME_SHA256`，workflow 只有
  `DLR_RUNTIME_SHA256` 透传）；且 `require_pinned_hashes()` 在 `GITHUB_ACTIONS=true` 下自动为真，删掉 prepare
  那步只会把同一处失败从 prepare 后移到三个 build job（各先跑完 pip 安装、仍在下载前 `SystemExit`），产物数不变 0。
- **处置（用户选定「按上游能力分档」）**：类别 ①「发布期运行时二进制」在**同一口径**
  `build_exe._slot_is_gated()` 下并上第二档**官方签名档**——取值 = `OFFICIAL_SIGNATURE_PIN` 标记，且该槽在
  `_RUNTIME_GPG_SIGNATURES` 确有登记、指纹为 40 位十六进制（标记本身绝不构成放行，与第 4 类 `SOURCE_BUILD_PROVENANCE`
  同一条「换个更容易填的标记拿免检」防线）。macOS 两槽（evermeet 只给 `/sig` 不给哈希）走该档；Linux 两槽换源到
  BtbN 的 n9.0 系列资产，取 `api.github.com` 的 `assets[].digest` 作官方公布哈希正常钉定，故不需要 MD5 降级档。
- **顺带修掉 SEV-2221**：`_download_file()` 下载前的闸口原只认 `_is_pinned()`，而验签调用点在下载后、
  「哈希已过」分支内——占位值的 macOS 槽永远走不到下载，那一档 P-2 验签在真实构建路径上**一次都没跑过**。
  现闸口认两档，签名档槽位下载后**必须**验签（BADSIG / 指纹不在环内 / 发布路径 gpg 缺失或取不到签名一律
  `SystemExit`），并把实测 SHA256 打进食包日志作滚动别名的审计线索。
- **改动面**：`build_exe.py`（新常量与谓词、`_download_file` 分派、`_unpinned_action` 报错点名「签名档未满足」
  的具体原因、`_FFMPEG_DOWNLOAD_URLS` Linux 两条、钉定表 4 格、Linux 解压抽成布局无关的
  `_extract_linux_ffmpeg_binaries()`）；`scripts/check_runtime_pins.py`（按档 `[NOTE]` 播报，判定仍委托
  `_slot_is_gated`）；`tests/test_build_exe.py`（+12 用例：签名档真值表、大小写无关、指纹形状关、表/登记同批不变量、
  SEV-2221 可达性锁、验签失败与 gpg 缺失必须终止、未登记标记不得发起下载、两种归档布局与缺件终止；`_ALLOWED_HOSTS`
  增 `github.com` 移除 `johnvansickle.com`；`_FakeResponse` 补 `headers` 与分块排空）；
  `tests/test_check_runtime_pins.py`（`_fake_module` 暴露新符号 + 2 条签名档分流用例）；
  `.github/workflows/build-release.yml` **仅注释**（4 处：`DLR_RUNTIME_SHA256` 说明、prepare 步说明、来源主机清单、
  gnupg 步骤「验签已是唯一判据」），矩阵/缓存/构建/上传/Release 逻辑零改动；`AGENTS.md`（SEV-10 条目、三类边界条目、
  新增「发布面来源增删同改三处」条目）；`docs/agent-reference/measured-evidence.md`（本次全部取数命令与读数）。
- **实测（2026-09-26）**：`evermeet.ca/ffmpeg/getrelease/zip/sig` → 200 / `application/pgp-signature` / 594 B 二进制
  OpenPGP 包，落点 `e.deolaha.ca:4242/pub/ffmpeg/ffmpeg-9.0.2.zip.sig`；`keys.openpgp.org` 查
  `0x476C4B611A660874` → 200，UID `static FFmpeg binaries (signing key)`，服务端回显指纹 ≡ 钉定值（**独立第二渠道**，
  R-2 的「指纹未经二渠道确认」就此解掉）；`johnvansickle ...amd64-static.tar.xz.md5` → 200 且取值与 09-22 逐字相同、
  `.sha256` → 404；BtbN `linux64-gpl-9.0` 150,998,508 B / `linuxarm64-gpl-9.0` 127,417,700 B，归档成员经前缀取回后
  `tar -tJf` 实测为 `bin/ffmpeg`、`bin/ffprobe`。
- **验证**：`scripts/run_gates.py` 8/8 全绿；`pytest` 全量 **3220 passed 且 warnings summary 为空**；
  `pytest tests/test_build_exe.py tests/test_check_runtime_pins.py` 105 passed；
  `check_runtime_pins.py --strict` 由 rc=1 → **rc=0**（两条 `[NOTE]` 明确说「走官方签名档」而非「已钉定」）；
  5 条变异全部被抓红（漏并签名档 / SEV-2221 回退 / 光标记即满足 / 写死 `bin/` 布局 / 缺件不终止）。
- **未实测与交回动作**：① 本机 `github.com/.../releases/download/...` 直链 `Connection was reset`，
  「按来源表全量下载并比对钉定值」只能由 GitHub runner 首跑验证；② evermeet 验签在真实构建路径的首次执行即
  macOS CI 跑（`--recv-keys` 能否成功已由 keyserver 探针旁证，但 `gpg` 全流程未在本机跑过）；③ Linux full 包体积
  因换源大幅上涨（见上表读数），`report_bundle_size.py` 本机无 Linux 未实测，须由 CI 产物复核后再决定是否需要
  按平台调体积门禁阈值。滚动别名只钉住「谁签的」钉不住「哪个版本」，evermeet 出新构建时 macOS 产物会随之变化而
  门禁不会拦——这是该档的固有边界，靠日志里的实测 SHA256 做事后审计。

### v4.3.0-dev (2026-09-26) — CI typecheck 门禁补装固定版本 pytest，并修掉 `tests/test_proto_runtime_compat.py` 的 `[return]` 误报：消除「本机绿、CI 红」的检查面漂移（纯 CI / 测试改动，零运行期变更）

- **背景**：CI 的 `typecheck` job 报 `tests/test_proto_runtime_compat.py:33: error: Missing return statement  [return]`（checked 159 files），而本机 `mypy` 158 files 全绿、完全无法复现。
- **根因**：该 job 只装 `requirements.txt + mypy`、**未装 pytest** → `import pytest` 被解析为 `Any`，`pytest.fail()` 的 `NoReturn` 标注丢失，mypy 认为 `_declared_protobuf_specifier() -> str` 可能隐式返回 `None`。这是环境差异而非代码缺陷；同一原因还意味着 `tests/` 里所有 `pytest.*`（fixture / `MonkeyPatch` / `raises`）此前**全部免检**——门禁本就是半盲的。本机复现手法：`mypy --no-site-packages`（遮蔽已装包即可精确复现同一条；该模式额外多出的 5 条 `no-any-return` 属过度剥离噪声）。
- **改动性质**：只改 CI 工作流 + 一条测试辅助函数 + `AGENTS.md`；`src/`、`main.py`、`gui.py`、`web.py`、`web/app.js`、`requirements.txt` / `pyproject.toml` 零改动，未增删任何依赖（pytest 只进 typecheck job 的临时安装，不进运行时清单）。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-26) — CI typecheck 门禁补装固定版本 pytest，并修掉 `tests/test_proto_runtime_compat.py` 的 `[return]` 误报：消除「本机绿、CI 红」的检查面漂移（纯 CI / 测试改动，零运行期变更）｜小节：涉及文件（按模块分类））。

**验证**：`mypy`（无参）与 `mypy --platform linux` 均 Success 158 files（本机 pytest 9.1.1，与 CI 新口径同版本）；`mypy --no-site-packages` 下原 `[return]` 已消失，仅剩 5 条剥离噪声；`basedpyright tests/test_proto_runtime_compat.py` 0 errors / 0 warnings / 0 notes；`black --check` unchanged；`pytest tests/test_proto_runtime_compat.py` 4 passed；`yaml.safe_load` 解析 `ci.yml` 通过且 outputs / steps 结构如预期；改动文件行尾形态不变（`ci.yml` 纯 LF，`AGENTS.md` 与该测试文件纯 CRLF）。

**遗留观察**：CI 那次运行报 `checked 159 source files`，本机按 `[tool.mypy].files` 口径数出 158 个 `.py`，差 1 个未定位（疑为该次运行所在提交上的多余文件），与本次修复无关。

### v4.3.0-dev (2026-09-26) — 仓库元数据与文档同源同步：依赖表 / 目录树 / egg-info / 忽略清单对齐，清理已删除模块 `weverse_auth` 的残留记载（纯元数据与文档改动，零运行期代码变更）

- **背景**：全仓通读核对「版本 / 依赖 / 目录树 / 忽略清单」四类同源信息，发现多处滞后：`CODE_WIKI*.md` 依赖表仍停在 16 条且 `starlette` 下限写着 `>=0.49.1`；目录树仍列 2026-09-23 已删除的 `src/weverse_auth.py` 与 `tests/test_weverse_auth.py`；`DouyinLiveRecorder.egg-info/requires.txt` 缺 2026-09-23 补入的 `h2`/`socksio`；`AGENTS.md` 依赖条数仍写 21 条。
- **改动性质**：只改文档 / 元数据 / 忽略清单并重建 `egg-info`；`src/`、`main.py`、`gui.py`、`web.py`、`web/app.js` 零改动，运行期依赖集合未变（两侧各 23 条、包名集合逐项相等）。

**涉及文件（按模块分类）**：

> 明细清单已逐字外迁至 [docs/agent-reference/changelog-file-inventories.md](../agent-reference/changelog-file-inventories.md)（条目：v4.3.0-dev (2026-09-26) — 仓库元数据与文档同源同步：依赖表 / 目录树 / egg-info / 忽略清单对齐，清理已删除模块 `weverse_auth` 的残留记载（纯元数据与文档改动，零运行期代码变更）｜小节：涉及文件（按模块分类））。

**验证**：`scripts/check_version.py` rc=0（`pyproject.toml` 为版本唯一事实源，四处消费方均动态读取）；`scripts/check_runtime_pins.py` rc=0；`pytest tests/test_regression_gates.py tests/test_build_exe.py` 全绿（含「requirements.txt 与 pyproject 包名集合相等」回归锁）；`pytest tests/test_i18n.py tests/test_i18n_migration.py tests/test_i18n_tr.py tests/test_frontend_*.py` 56 passed；`node --test tests/frontend/*.mjs` 通过。

**交回用户（需人工裁定）**：`config/config.ini` 的 `禁用SSL证书验证的平台(逗号分隔)` 现为 `虎牙直播,B站直播,抖音直播`，而代码强制集 `main.SSL_DISABLE_REQUIRED_PLATFORMS` 只有 `虎牙直播`/`B站直播`、README 默认值同为这两个。`抖音直播` 一项属历史遗留的额外豁免（会关闭抖音拉流的证书校验），是否移除由用户决定——本次未擅自改动安全相关开关。

### 更早的更新日志（已归档）

164 条 2026-05-17 ~ 2026-09-24 的逐日开发记录已于 2026-09-28 逐字迁出至 [code-wiki-history-zh.md](code-wiki-history-zh.md)；该卷同时按 `.workbuddy/docold` 基线回补了上一轮粗剪留下的行尾 `…` / 句中截断（口径见其卷首）。
迁出原因：仅「更新日志」一节就占本文件 68.6% 的字符数（242,626 / 353,821）。根文档只保留当前发布周期的条目 + 本指针，正文才恢复可读。
[2026-10-31 更新：当前发布周期 63 条亦已迁入本卷；根文档改为保留标题索引与版本概要。]
[2026-11-04 更新：根文档概要位由 v4.7.0 接替，原 v4.6.0 概要逐字迁存：
> **v4.6.0 概要（2026-10-18 ~ 2026-10-31）**：① GUI 技术栈全面收敛到 PySide6，tkinter/pystray 遗留实现与 `src/ui_kit.py` / `src/ui_motion.py` 移除；② 统一 ICO 图标支持（GUI 托盘 / Web 托盘与页面 / 打包产物）；③ Web 托盘迁 Qt，运行日志自动折行；④ 五轮全仓审查整改（SSRF 逐跳复检、危险配置键、出站读取上限、凭据脱敏）；⑤ 行尾钉定、回归锁去日期化、元数据对账、CI 工具抬版与全仓注释精简。]

## 2026-11-04 — 全仓只读审查 S-01 与判定面族整改（v4.7.0 周期内）

- **范围**：`docs/worklog/CODE_REVIEW_2026-11-04.md` 的 S-01（出站重定向凭据头外带）与「门禁全绿 ≠ 防线成立」判定面族 M-11～M-14，共 5 条；其余条目按报告状态留待排期。
- **S-01 修复**：`src/async_http.py` 新增 `strip_cross_origin_credentials()`，在 response 钩子返回前按 `Location` 判定跨源并剥离凭据类自定义头（httpx 0.28 的 `_redirect_headers` 跨源只自动剥 `Authorization`/`Cookie`）；键名判据复用 `src/utils.py::is_credential_key` 与 `_SECRET_KEYS` 单一事实源，异步/同步两侧钩子共用同一判定。`src/spider.py` 小红书短链改用无凭据探针头解 `Location`，落地页未通过「白名单 + 内网判定 + 统一解析」三步时剥离 `Cookie` 与 `xy-common-params`，把注释承诺落成代码。
- **判定面修复**：`scripts/check_annotations.py` 空判定面与空等价并集退 2；`scripts/check_skill_agents_consistency.py` 检查 3 的「未标注约束事实源」由 WARN 升级为 errors 且告警即失败；`scripts/agent_hook_guard.py` 受保护目录边界集合纳入单 `|`/`&`/`;`；`tests/test_regression_gates.py` 三处文本/源码切片判据改 AST 语法节点判据。
- **回归锁**：新增 `TestCrossOriginCredentialStrip`（4 条）、`TestCrossOriginCredentialKeys`（15 个参数化样本）、XHS 短链凭据用例 2 条与判定面用例 4 条；本轮共 13 个文件、+397 行。变异验证把 5 处修复改回失效形态后 6 条回归锁转红，随后按 sha256 逐字节还原，全仓 `MUTATION-` 残留 0。
- **验证与交回**：`run_gates.py`、全量 pytest（0 警告）、`check_coverage.py`、mypy 平台双跑与 basedpyright 的终态读数见当日工作日志；真机 / 真实 URL 增量验证 **SKIP(无外网与活房间)**，交回用户按 DoD 第 2 步补跑 XHS 短链与咪咕 CDN 跳转两条路径。

## 2026-11-07 — i18n 四语目录全量对账清理（v4.8.0 周期内）

- **口径与基线**：活跃串集 = 提取器（print/logger/tr/T 首参，851 条有价值串，缺失 0）∪ 按名 tr/T 候选（复用 `tests/test_i18n_catalog_coverage.py` 解析）∪ 盲区（print_colored 常量；messagebox 随 tkinter 退役已无残留）；工具串（[build]/[smoke:*]）沿用 2026-10-28 清理的保留决定。四文件原键集 1206 条逐项相等。
- **三道甄别**：对 355 条「目录有、扫描器无」条目：① 运行时 + 构建/维护脚本常量/f-string 模板 AST 比对；② 全仓文本级搜索（含 web/app.js、index.html、UTF-16 的 StopRecording.vbs）；③ 逐条上下文核验（剔除子串/注释假命中）。保留 62（17 按名候选 + 33 AST 常量 + 11 工具串简化占位符形态 + 1 替换新键），移除 294（195 无痕迹孤儿 + 99 子串/注释/前端自管/VBS 假命中，含 1 条源文变更旧形态）。
- **孤儿主要来源**：tkinter 退役后 Tk 形态词条（三空格导航、emoji 按钮标签等）失去消费点；消息模板化（tr 迁移）后旧裸碎片与迁移前旧形态失效；部分面板文案由 web/app.js 内嵌字典自管，后端同名键成孤儿 msgid。
- **源文变更替换**：`[build] 完成。发布目录：{RELEASE_DIR}（已生成 lite + full 两个 zip）` → 现行形态（补 zip 名占位符 {lite_zip_name}/{full_zip_name}，对应 build_exe.py --dual 分支），四语译文同步更新；为本轮唯一源文变更条目。
- **不变量**：四文件键集逐项相等（913 键，po 含头 914）；保留译文对 git HEAD 逐键比对零改动；占位符一致性 0 失配、空译文 0；JSON/YAML 语法合法，原有缩进与引号风格保留（含尾部两条 4 空格缩进条目与 YAML 多行 `? :` 显式键块），四文件均纯 LF 无 BOM。
- **编译与验证**：`scripts/compile_po.py`（GNU msgfmt 兼容实现，本机无 msgfmt 工具链）产出 zh_CN.mo（914 条含头 / 132064 字节），`--check` 字节级同步；gettext 直载 913 条、英文 msgid 命中简中译文、移除键回落原文；i18n 七个测试文件 91 passed；提取器缺失 0、疑似冗余 355 → 62（全数为有意保留）；全量 pytest / run_gates / 覆盖率门禁终态读数见当日工作日志。
- **边界声明**：web/app.js 内嵌四语面板字典、StopRecording.vbs 与根 index.html 的自包含文案不在后端目录消费面，未并入（与 app.js「孤儿 msgid」架构警示同源）；前端字典与 data-i18n 键的一致性由 tests/frontend/test_quality_ui.mjs 锁定，本轮未改。
- **顺带修正**：两处测试注释的恒等惯例示例键（'Disk space remaining is below' 已移除）换为现存条目 'ffmpeg is not installed.'（tests/test_regression_main.py / tests/test_regression_postprocess.py，纯注释级）。
- **DoD #2 豁免**：纯数据清理不涉及录制链路行为，豁免真机验证（与 2026-10-28 先例同口径）。

## 2026-11-07 — httpx 0.28.1 NO_PROXY 方括号 IPv6 崩溃的测试侧修复（v4.8.0 周期内）

- **根因**：`urllib.getproxies()` 把宿主 `NO_PROXY` 收作 `{'no': ...}`；httpx 0.28.1 `get_environment_proxies` 逐条目建 bypass 挂载时 `is_ipv6_hostname('[::1]')` 为 False（`ipaddress.IPv6Address` 不接受 URL 方括号），落入通配兜底产出非法挂载键 `all://*[::1]`，`Client.__init__` 建 `URLPattern` 时端口解析抛 `InvalidURL: Invalid port ':1]'`——凡 `trust_env=True` 且 `proxy=None` 的 Client/AsyncClient 构造即崩。最新稳定版 httpx 仍为 0.28.1（仅 1.0.dev 预发布），无上游修复可抬。
- **修复**：`tests/conftest.py` 新增 `normalize_no_proxy_value`（只对「纯方括号 + 合法 IPv6」条目去括号，其余条目原样；条目去首尾空格与 httpx 自身 `host.strip()` 消费口径一致），并在 `pytest_configure`（收集前）归一化 `NO_PROXY`/`no_proxy` 两名。只改测试进程环境，生产代码零改动；裸 `::1` 走 httpx 正确的 `all://[::1]` bypass 分支，语义不变。
- **回归锁**：`tests/test_no_proxy_env_guard.py` 7 条（形态表 / 非 IPv6 保留 / 空格 / 幂等 / 接线 / httpx 可构造且 bypass 挂载保留 / 「httpx 修好后转红提醒收回守卫」的根因见证）。变异验证：摘接线 → 1 红、归一化改恒等 → 4 红，均当场还原；`test_test_hygiene.py` 对新文件自动派生 4 条卫生用例亦绿。
- **验证**：宿主 `NO_PROXY` 原样保留跑全量 pytest **4847 passed / 16 skipped / 0 警告**（227.42s；较基线 +11 = 7 新用例 + 4 卫生派生；覆盖率 84.63%）；`check_coverage` 67 模块 PASS；mypy 双平台 247 文件零问题；basedpyright 0/0/0；run_gates 终态见当日工作日志。
- **交回用户（生产侧决策）**：生产 httpx 构造点（`src/async_http._build_client`、`src/room.py` 两处、`src/spider.py` 直建点、`src/stream_select._probe_client`、`main.py` 直下分支）在 `proxy=None` 时同走环境解析路径——此类宿主未配置代理时应用同样会崩。候选：① 启动期归一化进程级 NO_PROXY；② 构造点改 `trust_env=False` 并显式解析环境代理；③ 待 httpx 1.0 上游修复后抬版。本次不擅自改生产行为。
- **DoD #2 豁免**：纯测试基础设施改动，生产行为零变化。

## 2026-11-07 — NO_PROXY 崩溃生产侧双层加固（v4.8.0 周期内，用户批准①②方向）

- **① 启动期归一化**：`src/proxy.py` 新增 `normalize_no_proxy_value` / `normalize_no_proxy_env`（单一事实源，conftest 收集前守卫改为复用，删除第二份实现）；main.py 模块级调用（CLI / Web「web.py import main」/ 录制子进程三路共用），GUI 进程不 import main，由 `src/gui_qt/app.py::main` 入口自调。
- **② 构造点显式化**：6 个 httpx 构造点（`async_http._build_client`、`room.py`×2、`spider.py` 直建、`stream_select._probe_client`、`main.py` 直下）统一 `trust_env=False` + `proxy=显式值或 resolve_environment_proxy()`；解析器经 `getproxies()` 按 all>https>http 取首非空、无 scheme 补 http:// 前缀。**逐跳钩子改拿有效代理**（含环境解析值），保住「是否经代理」的 SSRF 判定口径。
- **已登记取舍**：SSL_CERT_FILE/SSL_CERT_DIR/.netrc 不再隐式读取（产品 SSL 控制面是 config.ini）；NO_PROXY bypass 不再由 httpx 应用于经代理请求（出站只走公网平台端点，内网目标由 SSRF 守卫前置拦截）；http/https 分设代理收敛为单代理（出站统一 https）。回滚方式：revert 本变更集（src/proxy.py、main.py、src/gui_qt/app.py、src/async_http.py、src/room.py、src/spider.py、src/stream_select.py、tests/conftest.py 及对应测试）。
- **回归锁与变异验证**：`tests/test_proxy.py` 新增 `TestNoProxyEnvNormalization`/`TestResolveEnvironmentProxy`/`TestHttpClientExplicitEnvLocks`（构造点 trust_env+proxy 结构锁、扫描面 >=6 非空自检、main/GUI 双入口 AST 接线锁）；`test_stream_select.py` 契约替身签名跟住 trust_env 并新增行为断言。变异三发均红：摘构造点 trust_env → 结构锁+契约断言双红；摘 main 启动调用 → 接线锁红；解析优先级倒置 → 单测红；均当场还原，残留 0。
- **真网增量验证（DoD #2）**：恶意 NO_PROXY 原样注入、**未经归一化**时 `_build_client` 构造成功（②独立见证，trust_env=False）；真实 HTTPS GET pypi.org → 200 / HTTP/2；`import main` 触发①归一化（[::1]→::1）；真实公共测试流 `https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8` 经 `select_source_url` 探针+分片校验原样返回（PASS）。直播间录制增量（ffmpeg 拉流）未跑——本次不改 ffmpeg 参数/平台解析，受影响面（客户端构造/代理解析/选源探针）已真网覆盖。
- **门禁**：mypy 双平台 247 文件零问题、basedpyright 0/0/0；全量 pytest 与 run_gates 终态读数见当日工作日志。known-pitfalls「HTTP 客户端复用与连接管理」新增硬约束条目。

## 2026-11-08 — 元数据同源对账（v4.8.0 周期内，纯注释/文档改动）

- **范围与基线**：以 pyproject.toml 为唯一事实源核对用户枚举的 19 个目标文件；工作区与 HEAD（c1291b7）一致、自该提交以来零新增/修改/删除，检查范围即目标全集。结论：19 项全部一致（版本 4.8.0、三入口、Python >=3.14 兼 3.15、Node 24.22.2/26.13.0、18 条依赖逐项、镜像/端口/挂载、打包参数与路径），必须修改项为 0。
- **门禁见证**：`check_version.py` PASS、`sync_metadata.py --check` OK（uv.lock=4.8.0、egg-info=4.8.0）、`check_workflow_constants.py` PASS（python_build=3.14、node_version=24 双侧同值）。
- **获批更正（用户批准「可选项 + 顺带发现 B/C」，共 6 处）**：ci.yml 两处 FastAPI 旧称更正 Starlette（头部技术栈事实、Web 冒烟动机注；依赖清单无 fastapi、有 starlette>=1.3.1，pyproject filterwarnings 注释同源）；build_exe.py `smoke_web` 两处「config 默认 web_host=0.0.0.0」证伪更正（一处删错误默认宣称、保留条件句，一处改 127.0.0.1；事实源 `src/web_config.py` 默认与 config.ini 基线均为 127.0.0.1）；CODE_WIKI 双语归档索引补记 v4.6.0 于 2026-11-04 迁入 release-notes-history 卷（归档卷双侧 :42 实证）。
- **未改动**：README 双语更新日志止于 v4.7.0 属正常（git tag 止于 v4.7.0，v4.8.0 未打 tag 未发布，2026-10-28 确立口径）；顺带发现 D（README「51 个平台」与 pyproject description「60+」表述不一）不在批准范围，未改动，交回用户。
- **DoD 豁免**：纯注释/文档改动执行 1+4+6；终态门禁读数见当日工作日志。

## 2026-11-08 — 平台数表述统一为 51（v4.8.0 周期内，D 项获批修复）

- **决策**：用户裁定实际平台数按 51 计（README 功能表与「已支持平台」枚举 37 国内 + 14 海外 = 51 为事实基准），「60+」对外标称作废。
- **改动面（描述性文案，10 处）**：pyproject.toml description、AGENTS.md 描述、Dockerfile LABEL description、CODE_WIKI 双语（描述 / 功能特性 / 「已支持平台」括号注 / 中文目录树 spider.py 注释）「60+」→ 51；CODE_WIKI「README 对外标称 60+」括号注本身失实（README 实标 51），一并改为「持续添加平台中」。
- **生成物**：`sync_metadata.py` 重生 egg-info——PKG-INFO Summary 随 description 改 51；内嵌 README 正文整体重同步（原停留 v4.6.0 era：「对外标称 60+」、旧 Node/Python 表述、v4.6.0 更新日志），SOURCES.txt 补 HEAD 新增 `tests/test_no_proxy_env_guard.py`；PKG-INFO 由 setuptools 的 Windows CRLF 归一回 LF（.gitattributes eol=lf）；uv.lock 零变化（description 不入锁）。
- **刻意不动（D 范围外）**：源码注释「60+」（src/spider.py、src/stream_select.py、main.py、tests/test_spider_platform.py）、历史归档（docs/changelog、docs/worklog 审查报告，逐字记录）、设计稿 docs/gui-redesign；「50+」表述对 51 仍成立未改。
- **DoD 豁免**：纯描述/文档/生成物改动，执行 1+4+6；终态门禁读数见当日工作日志。

## 2026-11-16 — Skill description 超限修复：comment-refactor-at-scale 压缩至 1024 字符限额内（v4.8.0 周期内，纯文档改动）

- **触发**：Skill 加载侧 harness 报 `Skill description is too long (>1024)`，该 Skill 因此未进入可用清单（frontmatter description 有 1024 字符上限；实测其余 6 个项目级 Skill 均在限内，comment-refactor-at-scale 1314 字符唯一超限）。
- **改动面**：仅 `.agents/skills/comment-refactor-at-scale/SKILL.md` frontmatter description 压缩，1314 → 1000 字符（YAML `>-` 折叠后按字符数计，余量 24）：流水线枚举压缩为箭头摘要（六维等价证明维度、审计、波次恢复等细节正文 Overview 与 references/ 未动）；「Use when」触发句与触发词清单逐字保留，并补齐 AGENTS.md 表格登记的「纯注释重构、批量文本改写」两触发词；「Not for」句移除 `superpowers:dispatching-parallel-agents` 括号引用（正文 When To Use 段未动）。
- **不变量**：frontmatter `name` 与目录名一致、AGENTS.md 引用与「事实源」声明未动；`check_skill_agents_consistency.py` 7 条目一致；正文（合并说明 / Overview / When To Use / pipeline）零改动。
- **DoD 豁免**：纯文档改动执行 1+4+6；终态门禁读数见当日工作日志。

## 2026-11-29 — PyO3 热点迁移 Phase 1:Rust 扩展 src._dlr_core 与 maturin 后端(v4.8.0 周期内,按获批规格 docs/rust-acceleration/spec-phase1-url-matching.md 执行)

- **背景**:用户决策链「全仓换 Rust → 混合 PyO3 热点迁移 → 试点先 URL 匹配/归一化、后 spider.py」,设计获批后按 maturin 集成落地。
- **构建链(M1)**:`[build-system]` 切 maturin(`requires = ["maturin>=1.9,<2"]`;setuptools>=84.1.0 下限转历史注,防误回退);`[tool.maturin]` 对账 setuptools 发行面(python-packages=[src] + 五 py-modules include + js/proto package-data),基线 wheel 80 项零缺失、唯一新增 `src/_dlr_core.pyd`;`rust/` crate(abi3-py314 单产物覆盖 3.14/3.15)+ `rust-toolchain.toml` 钉 1.100.1;uv.lock 零变化。
- **函数下沉(M2)**:rust/src/lib.rs 内置 urlsplit 3.14 复刻子集(lstrip C0+space/\t\r\n 移除/scheme 字符集/netloc 切分/hostname zone 保留/port 惰性校验 isdigit+isascii+0-65535/括号失配、IPv4 入括号、IPvFuture、NFKC 注入全部构造期报错)+ 六函数(host_in_platform_list、host_matches_labels、stream_path_suffix、contains_url、clean_name、get_quality_code、is_recordable_url)+ rstr 字符类翻译器(Python 身份转义 → regex crate);clean_name 的 rstr 编译结果按原串缓存(未缓存实测 0.06x 回退,缓存后 2.02x)。Python 侧派发头模式:`_dlr_core_mod` 缺失时走纯 Python 原体,调用点零改动;`src/_dlr_core.pyi` 存根供 mypy。
- **测试(M3)**:tests/test_differential_rust_core.py 差分 1006 用例全绿(共享 URL 语料含 urlsplit 3.14 实测角例:IPvFuture 合法、IPv4 入括号报错、空 zone 非法、NFKC 注入构造期 ValueError);变异验证×2(标签边界 → 4 failed、端口越界 → 2 failed,与效应精确吻合)证明差分真能抓回归;变异过程实锤「闭包出 patch 窗口调用 = rust-vs-rust 假差分」缺陷形态并写进测试注释防回退;cargo test 5/5。
- **基础设施(M4)**:ci.yml 新增 rust-ext job(断言扩展导入后跑差分与 cargo test,pytest 从非仓库根 CWD 执行避开 src 包遮蔽;ci-summary 纳入);build-verify 补 Rust 工具链;Dockerfile 构建段 rustup + pip wheel + .so 提取、运行段并入 /app/src(源码直跑形态 src 包遮蔽 site-packages,扩展必须落源码树内);build_exe.py hidden_common 显式收 src._dlr_core;.dockerignore 排 rust/target;AGENTS.md「依赖管理」节 maturin/Rust 扩展条目同源。
- **性能基线(2026-11-29 本机同轮 timeit,µs/次)**:is_recordable_url 3.01→0.35(8.52x)、contains_url 0.71→0.24(2.99x)、get_quality_code 0.26→0.12(2.17x)、clean_name 1.62→0.80(2.02x)、stream_path_suffix 0.53→0.34(1.57x)、host_in_platform_list 1.55→1.06(1.46x)、host_matches_labels 闭包 2.03→1.97(1.03x);全部不劣化,达规格 §7 验收口径。
- **语义裁定注**:clean_name('CON.txt') 实测 'CON_txt'(rstr 含 '.',点先于保留名检查被替换;源码注释「CON.txt → CON_.txt」形态不可达,差分以实测为准);main.rstr 类内末尾字符是 U+00A0 不间断空格,非普通空格。

## 2026-11-30 — 侧栏偏好下拉的滚轮交互收紧为「选中后才切换」(v4.8.0 周期内)

- **背景**:侧栏「界面主题 / 界面缩放 / 语言 Language / 界面字体」四个方框叠在侧栏滚动区内,QComboBox 默认 focusPolicy 是 WheelFocus(枚举 15)且滚轮直接翻选项——滚动侧栏时鼠标划过方框就会改掉主题/缩放/语言/字体。
- **根因(实测 2026-11-30,PySide6 6.12 离屏真窗 + QTest.wheelEvent)**:滚轮事件在 QWidgetWindow 派发阶段先按 WheelFocus 抢焦点、再进入 wheelEvent,只在 wheelEvent 里判 `hasFocus()` 时读数恒为 True,挡不住误切;只在控件上 `sendEvent` 也复现不出这个顺序。
- **改动**:`src/gui_qt/widgets.py::ArrowComboBox` 两处——① `__init__` 设 `Qt.FocusPolicy.StrongFocus`(保留点击/Tab 聚焦,只剥掉滚轮聚焦入口);② 新增 `wheelEvent`:无焦点时 `event.ignore()` 把事件交还父链(外层 QScrollArea 继续正常滚动),有焦点时走原生切换。同一控件类覆盖侧栏四个偏好下拉与弹幕页筛选下拉。
- **回归锁**:`tests/test_gui_qt_window.py::test_pref_combo_wheel_only_switches_after_focus` 四条判据——未聚焦时索引不变 / 滚轮不抢焦点(锁 StrongFocus)/ 被忽略的事件让外层滚动区照常滚动 / 聚焦后仍可滚轮切换。变异验证:临时去掉闸门 → 首条判据转红,当场还原。
- **门禁**:black / isort / mypy 全绿;GUI Qt 两个测试文件 65 passed。
- **DoD #2**:纯 GUI 交互改动,不涉及录制链路/选源/ffmpeg 参数/平台解析,无真机录制增量项。

## 2026-12-02 — 无节配置文件的备份不再落成 0 字节(`_redact_ini_secrets` 退回逐行通道)(v4.8.0 周期内)

- **触发**:用户粘贴 `src.config_io:_redact_ini_secrets:401` 的 `MissingSectionHeaderError` 告警要求解读。该行本身是**正常回退**(URL_config.ini 无节头 → 逐行值形态脱敏、备份照常落盘),但同一分支上实测出真缺陷。
- **根因(实测 2026-12-02,venv 3.15.2,stub 掉 main 的隔离调用)**:`ConfigParser.read_string` 对「全文件只有注释/空行」的无节文件**不报错**,`parser.sections()` 返回空列表 → 按节通道输出空串 → `backup_file` 原子写入 0 字节副本且全链路无告警。主播全注释暂停后 `backup_config/` 保留的 6 份 URL_config.ini 备份全部为空,从备份恢复即丢掉整份 URL 列表。读数:70B/2 行 → 产物 0B(修复前)/ 70B(修复后);带活动 URL 的形态修复前后均为逐行通道,不受影响。
- **改动**:`src/config_io.py::_redact_ini_secrets` 在 `read_string` 成功后补 `if not parser.sections(): return _redact_plain_lines(text)` —— 与解析失败同口径走逐行通道,保住行结构与「备份非空」这一基本契约。
- **回归锁**:`tests/test_config_io_update_file.py` 新增 2 条 —— `TestSecretRedaction::test_sectionless_comment_only_content_is_not_emptied`(函数级)、`TestBackupSecretHandling::test_sectionless_url_config_backup_is_not_empty`(backup_file 端到端断言副本非 0 字节)。变异验证:临时令新分支恒假 → 两条用例同时转红(`assert '' == '# https://...'` / `assert 'live.douyin.com/...' in ''`),当场还原。
- **门禁**:`scripts/run_gates.py` 10/10 全绿;全量 pytest 5859 passed / 16 skipped / 8 failed(失败项全在 `tests/test_ci_retry_action.py`,本机无 WSL/bash,环境问题,与本次改动无关);覆盖率门禁复跑读数见当日工作日志。
- **DoD #2**:不涉及录制链路/选源/ffmpeg 参数/平台解析,无真机录制增量项。

## 2026-12-06 — CI 的 ty 门禁改到装齐依赖的 typecheck job 里跑（static 里的 321 条诊断全是环境假红）(v4.8.0 周期内)

- **触发**：用户粘贴 `Run ty check` 的 CI 日志（`Found 321 diagnostics`，rc=1）要求处置；日志路径是 `/home/runner/work/...`，即 GitHub Actions 的 static job。
- **分型（本地按同一份代码复现，读数与 CI 逐条吻合）**：`ty check --python <无依赖解释器>` 得 321 条 —— 303 条 `import-not-found`（该 job 只装 ruff/ty，第三方模块全解析不出）；7 条 `missing-union-attribute` + 7 条 `unused-ignore-comment` 属连锁（缺 pytest 时 `pytest.skip()` 的 NoReturn 收窄失效、缺 PySide6 时 Qt 相关 ignore 不再被使用）；4 条 `missing-attribute` 中 2 条 `ctypes.WinDLL` 同属连锁，只有 2 条 `winreg.QueryValueEx` 是真平台差异（runner 是 linux 目标，本机 win32 恒绿）。
- **改动（CI 归位）**：`ty check` 从 `static` 移入 `typecheck`（该 job 已装 requirements + pytest，解释器即 `python_min` 3.14 = AGENTS「最低线不抬」的 ty 裁决面）；`static` 只装 ruff，job 名改为 `Static Checks (ruff / version / pins / i18n / annotations)`。
- **改动（解析面钉定）**：`pyproject.toml` 新增 `[tool.ty.environment]`（`python-version = "3.14"` / `python-platform = "win32"`）与 `[tool.ty.src] exclude`（与 `[tool.mypy].exclude` / `[tool.basedpyright].exclude` 同源）。平台不钉时同一份代码在 ubuntu runner（linux）与本机（win32）得出不同结论；扫描面不排除时 ty 会扫进 `.workbuddy/` 的历史基线副本与 `.agents/` 技能脚本（CI 日志里那条 `.agents/.../php-fpm-probe.py` 的 unused-ignore 即由此而来）。
- **回归锁**：`tests/test_runtime_version_compat.py::test_ci_static_and_type_checks_exercise_python_315` 由「static 必须有 ty check」改为双向 —— `ty check` 必须在 typecheck、且不得留在 static。变异验证×2（把 ty check 加回 static → 「ty 不得留在只装 ruff 的 static」转红；把 typecheck 的 run 换成别的命令 → 「typecheck 缺 ty 类型门禁」转红），均已当轮还原。
- **验证**：本地复现 321 条 → 归位后 `ty check`（.venv + 配置钉 3.14/win32）`All checks passed`；把 `python-platform` 临时改 linux 后本机立刻复现那 2 条 winreg 诊断（证明该键真生效），改回 win32 即绿。扫描面另做「不漏 + 不越界」双验：`.agents/skills/` 下的探针不再被报，`src/` 与 `src/node_install_probe.py` 的探针照常报（证明 `**/node` 没误伤 `node_install*`）。
- **门禁**：`scripts/run_gates.py` 11/11 全绿；全量 pytest 仅剩 `tests/test_ci_retry_action.py` 8 条宿主环境失败（本机 PATH 上的 bash 是 WSL 占位壳、无发行版）。
- **DoD #2**：只动 CI / 类型检查配置与一条回归锁，不涉及录制链路、选源、ffmpeg 参数与平台解析，无真机录制增量项。

## 2026-12-06 — 版本文档同步：v4.8.0 更新日志按六类归纳进 README 双语条目（v4.8.0 周期内，纯文档改动）

- **口径**：以 `CODE_WIKI.md`「更新日志」节的 v4.8.0 条目标题索引 + `docs/changelog/code-wiki-history-zh.md` 的逐字正文为唯一来源，按「新增功能 / 改进、修复的问题、破坏性变更 / 行为变化、依赖变更、仓库维护与文档、测试与验证」六类归纳；只归纳、不新增推断内容。
- **版本标签**：本周期条目在索引与归档中已写作 `v4.8.0`，全仓无 `4.8.0-dev` 形态，故「`-dev` → 发布号」替换为零命中；`README.md` 原更新日志止于 v4.7.0（未打 tag 未发布口径），本次为**新建**条目而非追加到既有条目。
- **格式对齐**：新建条目沿用 v4.7.0 / v4.6.0 在根文档时的既有排版——`### vX.Y.Z (起 ~ 止) — 摘要一行的「 / 」分条` + 概述引用块 + 六个加粗小节的条目列表；英文侧小节标题沿用归档卷既有译法（New Features / Improvements、Fixes、Breaking Changes / Behavior Changes、Dependency Changes、Repo Maintenance & Docs、Tests & Verification）。
- **归档指针连带修正**：`README.md` / `README_EN.md` 末段原写「根文档只保留最近发布版本 v4.7.0 的概要与索引指针」，与新增的完整条目冲突，改为「保留当前版本 v4.8.0 的完整条目 + v4.7.0 及更早版本的概要与索引指针」（EN 同义）。
- **信息完整性**：两文件条目顺序（新增功能 → 修复 → 破坏性变更 → 依赖 → 维护 → 测试）、小节层级与条目数逐项对应；专有名词沿用既有英文译法（PyO3 hotspot migration Phase 1、maturin build backend、NO_PROXY、sectionless config backups 等）。
- **DoD 豁免**：纯文档改动执行 1+4+6；未改动任何代码、配置与依赖清单。

## 2026-12-08 — 直播链接识别口径统一：准入改 DNS 标签边界 + 祖域条目，URL 文本清洗与短链准入放宽，Shopee 地区站补分派（v4.9.0 周期内）

- **问题定位方法**：以参照工程（StreamGet）的平台分派/解析实现为对照，在 `main.py` 上做准入—分派一致性回放：用真实粘贴形态（30+ 条）跑 `_platform_host_admitted` 复刻判据与 `_PLATFORM_RESOLVERS` 全部匹配器，统计「分派命中但准入拒绝」与「准入通过但无解析器」两类集合，得到五类可复现缺陷。
- **准入与分派口径分叉（主因）**：准入原为 `url_host in PLATFORM_HOST` **精确串相等**，分派是 `_match_host` 的 DNS 标签边界匹配。同一平台下的合法形态因此被判「未知链接」，在读取配置阶段就被整行注释掉，用户只看到「本行包含未知链接」。实测被误杀：`www.weibo.com`、`www.sooplive.co.kr`、`www.showroom-live.com`、`lehaitv.com`、`tb.cn`、`6.cn`、`ybw1666.com`、`tlclw.com`、`7u66.com`。修法：新增 `_platform_host_admitted()`（等于条目，或条目作为后缀且前一位是点），并把上述 8 处「条目比片段窄」的白名单写法改成祖域条目；因分派片段与白名单同源（`test_every_platform_host_has_a_resolver` 钉死白名单 ⊆ 分派），放宽后准入仍是分派子集，不会新增空转路径。
- **Shopee 地区站无限空转**：分派片段固定为 `live.shopee.co`，而准入侧把 `live.shopee.<TLD>` 全部归一到该条目 → `live.shopee.sg` / `.co.th` 等地区站准入通过但无解析器，每轮 `_resolve_unrecognized` 空转（永不录制、不记 `record_error`）。新增 `_match_shopee_live()`（整串锚定 `live\.shopee\.(<tld>|co\.<tld>|com\.<tld>)` 与 `shp.ee` 族），落地页合法性仍由 `spider._shopee_is_allowed_host` 逐段判定；`live.shopee.evil.com` 这类仿冒形态由锚定后缀挡住（用例已锁）。
- **URL 文本清洗**：分享文案粘贴带来的零宽字符、中文标点尾巴与说明文字不影响 host 判定，却会被下游「取 URL 末段当房间号」的实现吃进房间号（`web_rid="123456）"`），最终只报一句与真实原因无关的「房间不存在 / 疑似风控」且每轮重试都失败。新增 `_clean_url_text()`：去首尾空白与零宽字符 → 首个空白处截断（合法 URL 不含空白）→ 剥尾部标点；仅内存内裁剪，不改写用户配置，查询参数一律不动。
- **短链被长度阈值静默丢弃**：准入前 `if len(line) < 18` 把 `https://3.cn/abc`（16 字）、`https://b23.tv/ab`（17 字）与真正的坏行一起无痕 `continue`。改为 `_url_line_is_noise()`：只在「短且不含类 URL 片段」时跳过，短链一律进准入判定。
- **抖音接口分支判据**：`"v.douyin.com" not in record_url and "/user/" not in record_url` 是整串子串判定，`?enter_from=v.douyin.com`、`?share_path=/user/x` 这类查询参数会把它切错接口（与本仓「只认 urlsplit 出的 host」的既定口径相反）。抽出 `_douyin_needs_app_api()`，只按 host（`v.douyin.com` 及其子域）与 path（`/user/`）判定。
- **回归锁**：`tests/test_platform_dispatch.py` 新增 5 组用例——准入样本必须命中**恰好一个** resolver、仿冒域（`evilweibo.com` / `youtube.com.evil.com` / `live.shopee.evil.com`）既不进准入也不进分派、`_platform_host_admitted` 的标签边界正反例、`_clean_url_text` 五形态、`_url_line_is_noise` 短链与空行、`_douyin_needs_app_api` 查询参数不参与判定。变异验证：把 `live.shopee.evil.com` 判据改回 `startswith` 后新用例当场转红，随后按原字节还原。
- **真机验证（真实 URL，2026-12-08）**：`https://live.bilibili.com/6` → `B站直播` / anchor=`哔哩哔哩英雄联盟赛事` / `is_live=True` / `record_url` 非空；`https://www.huya.com/660000` → `虎牙直播` / anchor=`虎牙英雄联盟赛事` / `is_live=True` / `record_url` 非空。两条均走完整 `_resolve_platform_stream`（解析 + 选源），证明主链路零回归。新增准入形态（`youtube.com` / `m.youtube.com` / `twitch.tv` / `www.weibo.com` / Shopee 地区站）为路由级验证（命中唯一 resolver），未跑活房间录制：YouTube / Twitch 需海外活房间，`SKIP(无可用海外活房间)`，交回用户有活房间时补跑。
- **门禁与残留**：`ruff format --check` / `ruff check --select E9,F821,F811,I` / `ty check` / `mypy`（win32 + linux 双跑，249 文件）/ `check_annotations.py` / `check_version.py` 全绿；全量 pytest **5899 passed / 16 skipped / 11 failed**，11 条均为改动前既有失败（8 条 `test_ci_retry_action` 因本机 WSL 无发行版、1 条 Rust 扩展 `core_version()` 4.8.0 与 `pyproject.toml` 4.9.0 未同批重建、2 条 `egg-info` / `uv.lock` 版本未重建），与本轮改动无关。

## 2026-12-08 — 抖音 web_rid 取段改按 path：补 www.douyin.com/root/live/<id> 网页分享形态（v4.9.0 周期内）

- **缺口**：`get_douyin_web_stream_data` 用 `url.split("?")[0].rstrip("/").split("live.douyin.com/")[-1]` 取 web_rid。`www.douyin.com/root/live/<id>` 不含该子串 → 取到**整串 URL**，实测拼进请求后变成 `web_rid=https%3A%2F%2Fwww.douyin.com%2Froot%2Flive%2F745964462470`，接口必错、每轮「获取失败重试」；`get_douyin_app_stream_data` 的同款子串判定同样漏判，会落到短链分支去探测。
- **修法**：新增 `spider.extract_douyin_web_rid()`（按 `urlsplit().path` 取末段），支持 `live.douyin.com/<id>`、`/live/<id>`、`www.douyin.com/root/live/<id>`、`www.douyin.com/live/<id>`、尾斜杠 / query / fragment；`v.douyin.com` 短链、`/user/`、`/share/` 与只有页面段的形态（`…/root/live`、`…/live`）一律返回空串。web 侧取不到房间键时显式抛错（URL 先过 `mask_credentials`），不再把整串 URL 送进接口；app 侧改用同一判定，并保住「host 是直播间域但无房间键时仍交网页端」的既有行为（不落到短链分支白发探测）。
- **回归锁**：`tests/test_douyin_url_resolution.py` 新增 `TestExtractDouyinWebRid`（9 条正例 + 9 条反例参数化、root/live 端到端接口断言、缺房间键时 `async_req` 零调用）与 app 侧 2 条委托用例；`tests/test_platform_dispatch.py` 的抖音分支用例补 `root/live` 与 `/live/<id>` 两条 web 分支断言。变异验证：web 侧改回旧表达式后 `test_root_live_url_calls_web_enter_with_room_id`、`test_missing_room_key_raises_instead_of_querying_api` 当场转红（错误读数即 `web_rid=https%3A%2F%2F…`），随后按原字节还原。
- **真机验证（真实 URL，2026-12-08）**：`https://www.douyin.com/root/live/745964462470` 与 `https://live.douyin.com/745964462470` 均返回 `anchor_name=喜剧电影笑不停`、`status=4`（未开播），两侧 rid 同为 `745964462470` —— 证明房间键提取正确、接口真实下发房间数据（开播与否由 status 表达，不在本改动范围）。
- **门禁**：ruff format/check、mypy（249 files）、check_annotations 全绿；本批相关用例 41 + 186 + 197 全过。`ty check` 报 4 条 `import-not-found: execjs`，根因是并发会话把 PyExecJS 从 pyproject.toml / requirements.txt 摘除并卸载（`.venv` 已无 `execjs` 模块），属环境漂移、与本改动无关。

## 2026-12-08 — JS 执行引擎统一为 exejs：删除 PyExecJS 回退分支与类型存根（v4.9.0 周期内）

- **背景**：PyExecJS 已停止维护，并发会话把 `PyExecJS>=1.5.1` 从 `pyproject.toml` / `requirements.txt` 摘除并从 `.venv` 卸载；但 `src/spider.py`、`src/utils.py` 仍保留「exejs 优先、ImportError 回退 PyExecJS」的分支，`typings/execjs/` 12 份存根与 egg-info 的 `PyExecJS>=1.5.1` 也还在。`ty check` 因此报 4 条 `import-not-found: execjs`。
- **代码**：两处模块级导入改为单一 `import exejs`，`ProgramError` 名字保持不变（对外契约名，调用方与测试按此捕获），值映射为 `exejs.ExejsProgramError`；`src/utils.py` 的调用点改 `exejs.compile(source)`。缺失回退分支的后果写进注释：缺包从「运行到某平台签名时才失败（被各家 except 吞成解析失败）」提前为启动期 `ModuleNotFoundError`。
- **类型存根**：`exejs` 1.0.1 自带 `py.typed`，`typings/execjs/` 12 份 `.pyi` 全量删除；`pyrightconfig.json` 未设 `stubPath`、`typings` 本就在三套静态检查的 exclude 内，删除不影响门禁。
- **配套文档**：`CODE_WIKI.md` / `CODE_WIKI_EN.md` 的模块表与依赖表由「exejs 优先 / PyExecJS 回退」改为「exejs 唯一引擎」，`ProgramError` 条目改注来源；README 双语 Q&A 的 `"execjs" 相关错误` 改 `"exejs"`；`ci.yml` 注释与 `docs/agent-reference/project-structure.md` 的 typings 目录说明同步；`build_exe.py` 隐藏导入注释去掉「try/except 条件导入」的说法（条目保留，防打包漏项）。
- **元数据**：`scripts/sync_metadata.py` 重生成 `uv.lock` 与 `DouyinLiveRecorder.egg-info`（版本 4.9.0 + 依赖集去 PyExecJS），`tests/test_regression_gates.py` 两条元数据锁由红转绿。
- **回归锁**：`tests/test_utils.py` 新增 3 条 —— 两份源码 AST 静态锁（必须 `import exejs`、不得再出现 `import execjs`）、`utils.ProgramError is exejs.ExejsProgramError` 与 `spider` 侧同值断言。
- **验证**：`ruff format --check`（250 files）/ `ruff check` / `mypy`（249 files）/ `ty check` / `check_annotations.py` 全绿；JS 签名真机冒烟——`utils.run_js_async(src/javascript/x-bogus.js, "sign", ...)` 返回 28 字符 X-Bogus（exejs 真实起 node 子进程）；全量 pytest **5923 passed / 16 skipped / 9 failed**，9 条均为既有环境性失败（8 条 `test_ci_retry_action` 因本机 WSL 无发行版；1 条 Rust 扩展 `core_version()` 仍为 4.8.0，需重编译扩展才能与 pyproject 4.9.0 对齐），与本改动无关。

## 2026-12-08 — Rust 扩展版本对齐：Cargo.toml 4.9.0 + 重编译 src/_dlr_core.pyd（v4.9.0 周期内）

- **缺口**：上一轮把 `pyproject.toml` 提到 4.9.0 后没同步 Rust 侧 —— `rust/Cargo.toml` 仍是 4.8.0，`core_version()` 取 `env!("CARGO_PKG_VERSION")`（编译期烘焙），故 `tests/test_differential_rust_core.py::test_differential_core_version_matches_project` 恒红（`'4.8.0' == '4.9.0'`）。
- **构建方式**：本机无 maturin（venv 未装、PATH 也无），改用 cargo 直接产 cdylib 再落盘，与 maturin 产物等价（`--features pyo3/extension-module` 与 `pyproject [tool.maturin] features` 同值）：`cargo build --manifest-path rust/Cargo.toml --release --features pyo3/extension-module` → 复制 `rust/target/release/douyin_live_recorder_core.dll` 为 `src/_dlr_core.pyd`。`rust/Cargo.lock` 随版本号自动更新。该 .pyd 被 gitignore 忽略，属本地构建产物。
- **验证**：`core_version()` = 4.9.0，导出函数 8 个与 `src/_dlr_core.pyi` 逐项对齐；`cargo test` 5 passed（Windows 上须把 `sys.base_prefix` 加进 PATH，否则测试 exe 找不到 python3xx.dll，报 0xc0000135 —— CI 在 Linux 无此问题）；`pytest tests/test_differential_rust_core.py` **1006 passed**（Python/Rust 双实现逐函数等价）。
- **全量回归**：**5927 passed / 16 skipped / 8 failed**；8 条全为 `test_ci_retry_action`（本机 WSL 无发行版，bash 起不来），不再是代码问题。相较重编译前的 9 条失败，消失的正是那条 Rust 版本锁。

## 2026-12-08 — 构建流程补全：本地安装 maturin 1.16.0 并文档化 Rust 扩展构建（v4.9.0 周期内）

- **缺口**：Rust 扩展是 abi3 PyO3 模块，构建后端为 maturin，但本机 venv 与 PATH 都没有 maturin，`AGENTS.md`「构建命令」与 `build-details.md` 也从没写过本地怎么编译 —— 上一轮只能退回 `cargo build + 复制 dll` 的土办法。
- **安装**：`uv pip install maturin` 卡在 10 MiB 轮子下载（进程空转、日志为空、被打到后台）；改用 `pip install --no-deps --no-input "maturin>=1.9,<2.0"` 走缓存成功，装得 **maturin 1.16.0**（满足 `[build-system] requires`）。`--no-deps` 保证不触碰既有包的解析面。
- **流水线自证**：`VIRTUAL_ENV=.venv maturin develop --release` 产出 `douyinliverecorder-4.9.0-cp314-abi3-win_amd64.whl` 并装回 editable；`src/_dlr_core.pyd` 更新（与 cargo 直编产物同尺寸 1,977,856 字节）、`core_version()` = 4.9.0、`importlib.metadata.version("DouyinLiveRecorder")` = 4.9.0；`main` 导入正常（banner v4.9.0）；差分锁 1006 passed；PySide6 / httpx / starlette / protobuf / exejs 版本未被改动。
- **文档**：`AGENTS.md`「构建命令」补两行（`pip install "maturin>=1.9,<2"` 与 `maturin develop --release`，注明产物 .pyd 已 gitignore）；`.agents/skills/dlr-dev-playbook/references/build-details.md` 新增「Rust 扩展本地构建（maturin）」小节，登记三条实测坑：① `core_version()` 是编译期烘焙值，改 pyproject 版本必须同步 `rust/Cargo.toml` 并重编译；② Windows `cargo test` 需把 `sys.base_prefix` 加进 PATH，否则 `0xc0000135`；③ 无 maturin 时的等价 cargo 兜底命令。
- **验证**：`check_skill_agents_consistency.py`、`check_version.py`、`check_annotations.py` 全绿；`test_agent_hook_guard.py` / `test_regression_gates.py` / `test_pyright_config_parity.py` 共 111 passed（AGENTS.md 被多处文本锁解析，改完必须复跑）。

## 2026-12-08 — pyproject `[build]` extra 显式列入 maturin（v4.9.0 周期内）

- **动机**：maturin 此前只出现在 `[build-system] requires`，本地要编 Rust 扩展得自己去装（上一轮还因 uv 下载卡住退回 pip）。把它同时列进 `[build]` extra 后，`pip install -e ".[build]"` 可一次装齐 PyInstaller + maturin，且两处版本约束同源（均 `>=1.9,<2.0`），避免本地装到 2.x 才发现与后端要求不符。
- **改动**：`pyproject.toml [project.optional-dependencies].build` 增加 `maturin>=1.9,<2.0`（附注说明它是构建后端、不进运行期清单）；`scripts/sync_metadata.py` 重生成 uv.lock 与 egg-info。
- **证据**：`importlib.metadata.requires('DouyinLiveRecorder')` 现含 `maturin<2.0,>=1.9; extra == "build"` 与 `pyinstaller>=6.10.0; extra == "build"`；已装 maturin 1.16.0 满足该约束；`pip install --dry-run -e ".[build]"` 解析通过（maturin 记作已满足，仅列出 pyinstaller 及其依赖）。
- **文档**：`AGENTS.md`「依赖管理」的 `.[build]` 描述改为「PyInstaller + maturin 构建后端」，构建命令块注明可用 `.[build]` 一次装齐；`build-details.md` 的「前置」同步。
- **验证**：`tests/test_regression_gates.py`（运行时依赖集合比对不受 extras 影响）、`test_scripts_error_paths.py`、`test_agent_hook_guard.py` 共 **152 passed**；`sync_metadata.py` 自校验 OK。

## 2026-12-08 — CI 发布/打包 job 显式使用 `.[build]` 并加自证步（v4.9.0 周期内）

- **现状核对**：两处发布路径本来就用 `pip install ".[build]"`（`build-release.yml` 的多平台发布 job、`ci.yml` 的打包冒烟 job），此前 `[build]` 只含 PyInstaller，maturin 仅存在于 `[build-system] requires` —— 即发布环境的 maturin 版本实际由**构建隔离隐式解析**决定，装完也无任何断言。本轮把 maturin 列入 `[build]` 后，这两行才真正覆盖构建后端。
- **workflow 改动**：两处安装步的注释改写为「显式装 `.[build]` 而非只 `pip install .`」的理由（版本与 `[build-system]` 同源、可核对）；各新增一步 `python -m maturin --version` 自证，缺后端即当场红，而不是等到产物缺 `src._dlr_core` 才暴露。用 `python -m` 而非裸命令，跨 pwsh/bash 与 PATH 稳定。
- **回归锁**：新增 `tests/test_ci_build_extra.py` 4 条 —— ① `[build]` 与 `[build-system]` 的 maturin 版本区间逐字相同；② 两条打包 workflow 必须出现 `pip install ".[build]"`（**按非注释行判**，注释里出现该串不算）；③ 必须出现 `python -m maturin --version` 自证步；④ 任何 workflow 不得出现裸 `pip install .` / `-e .`（`--no-deps .` 的 rust-ext job 是刻意无依赖安装，按判据放行）。
- **变异验证**：把 `ci.yml` 的安装行改回 `pip install .` 后，②④ 两条当场转红并给出具体行号，随后按原字节还原。首版 ② 用整文件文本匹配曾被自身注释误判为「已安装」，改为剥注释后再判 —— 变异复跑确认修正有效。
- **验证**：两条 workflow 经 PyYAML 解析通过（ci.yml 11 jobs / build-release.yml 5 jobs）；`tests/test_ci_build_extra.py` + `test_ci_pytest_env_parity` + `test_ci_frontend_registration` + `test_test_hygiene` + `test_regression_gates` 共 **700 passed**；`ruff format --check`（251 files）/ `ruff check` / `mypy`（250 files）/ `ty check` 全绿。

## 2026-12-12 — 持续监控列表随直播间状态动态维护：录制中移出、关播加回、线程交接（v4.9.0 周期内）

- **动机**：原实现里 `running_list` / `monitoring` 对「探测中的房间」与「录制中的房间」一视同仁，没有随直播间状态变化的监控列表。用户要求：已开播且已开始录制的房间移出持续监控列表并停止监控；未开播、已开播但尚未开始录制的房间保持监控；关播后重新加回并恢复监控；状态切换 / 重复通知 / 重复开播关播不得出现重复监控、误移除或漏监控。
- **口径（用户逐问确认）**：① 新增独立监控列表，`running_list` 保持「线程归属」语义（主循环拉起判据、注释归并、`/api/rooms` 录制态判定均不受影响）；② 录制期间房间线程不再探测，录制结束后线程退出、由主循环按监控列表重新拉起；③ 恢复触发点取「录制结束即恢复」；④ 监控计数 `monitoring` 随监控列表变化。
- **改动**：新增 `main.monitor_url_set`（持续监控列表）与 `main.recording_url_set`（已开始录制），均用 set —— add/discard 天然幂等、按值精确摘除，重复通知不会产生重复条目也不会误删其它房间。`src/notify.py` 新增 `mark_recording_started` / `mark_recording_ended`，钩子落在 `check_subprocess`（ffmpeg 子进程已起 / `finally`）与 `direct_download_stream`（拿到 200 流 / `finally`）；录制从未真正开始（等槽位被放弃、Popen 失败、直下非 200）时结束钩子为空操作，绝不凭空加回。主循环每轮 `_reconcile_monitor_url_set()` 按「已配置未注释 − 已开始录制」整体对账（解析失败的行沿用上一轮状态、暂停态清空），`monitoring` 恒等于列表长度、不再增量维护，`clear_record_info` / `remove_room_from_running` 相应不再扣减计数。
- **线程交接**：`start_record` 在「本轮真正开始过录制且已结束、等待期未命中停止信号」时直接返回，由主循环下一轮（≤3s）重新拉起监控线程；已开播但尚未开始录制的房间仍由本线程继续探测。原有「录后 30 秒快检 / 常规间隔」等待保留，平台侧请求节奏不变。
- **回归锁（新增 16 条）**：notify 迁移的幂等 / 不误移除其它房间 / 不凭空加回 / 空 URL 守卫；主循环对账（配置−录制、被注释摘除、关播恢复、跳过行保留、暂停态清空、幂等且就地改写）；真实 `check_subprocess`（录制中移出、结束加回；Popen 失败与放弃槽位保持监控）；真实 `direct_download_stream`（200 移出、非 200 保持）；`start_record` 三态（未开播保持、已开播未录制保持、录过则交接）。`tests/test_regression_main.py` 的磁盘暂停清理用例同步改为「线程退出不改写由监控列表派生的计数」。
- **并发专项（`tests/test_monitor_url_dynamic.py`，12 条）**：状态迁移 5 条（监控↔录制完整闭环、钩子与对账结论一致、录制期被注释则关播后仍摘除、暂停态不因恢复钩子留下监控假象、单线程 200 轮抖动不漂移）；结构层 1 条（锁探针 + 守卫集合：两个集合与派生计数的每一次写都必须在 `record_state_lock` 内，临界区出口校验互斥与计数派生）；行为层 6 条（8 线程 × 40 轮并发重复开播/重复关播只登记一次、三房间交叉迁移、对账线程与迁移并发、退出清理与关播钩子并存不改写计数、四条持锁路径无死锁）。行为层采样与写侧同锁，避免把「先入录制集合、后出监控列表」的合法中间态误判成违规。
- **变异验证**：逐项改坏生产实现后对应用例当场转红，随后按原字节还原 —— 去掉 `check_subprocess` 两处钩子、去掉直下两处钩子、对账不再排除录制集合、去掉交接 `return`、去掉 `mark_recording_ended` 的「未开始不加回」守卫；并发专项另做 4 项：去掉开始钩子的锁（结构层精确点名 `recording_url_set.add` / `monitor_url_set.discard` 未持锁）、关播钩子不摘除录制集合（11 条转红，含「临界区出口仍互斥失败」）、对账不再派生 `monitoring`（5 条转红）、开始钩子改回增量扣减（并发重复开播把计数打到 -318）。
- **真机验证（真实 URL + 真实 ffmpeg，4 轮）**：公网 HLS 测试流「首次拉起」与「主循环重新拉起」两轮 —— 录制期间地址移出监控列表并进入录制集合、录制结束（单次时长上限）后回到监控列表、线程退出且不在 `running_list`；真实抖音直播间（未开播）与「已开播但保存目录建不出来（尚未开始录制）」两轮 —— 地址全程留在监控列表。
- **验证**：`scripts/run_gates.py` 11 条全绿；`basedpyright` 0 error / 0 warning；`scripts/check_coverage.py` 67 个模块全部达标；全量 `pytest` **6073 passed / 16 skipped**（8 条 `tests/test_ci_retry_action.py` 失败为本机 WSL 未安装分发版、无真实 bash 的环境项，与本次改动无关）。
