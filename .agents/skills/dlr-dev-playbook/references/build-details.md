# 打包与冒烟测试详情

> 打包（`build_exe.py`）或查产物体积时才需要读本节。
> 唯一事实源仍是 `AGENTS.md`；本文件展开详细背景。

## Rust 扩展本地构建（maturin）

- **前置**：Rust 工具链由 `rust/rust-toolchain.toml` 钉定（1.100.1），rustup 首次调用自动拉取；maturin 是**构建后端**（`[build-system] requires = ["maturin>=1.9,<2.0"]`），不进运行期清单。本地可用 `pip install -e ".[build]"`（PyInstaller + maturin 一次装齐）或单独 `pip install "maturin>=1.9,<2"`。
- **标准命令**：`maturin develop --release`。必须让 `VIRTUAL_ENV` 指向仓库 `.venv`（缺省时 maturin 会在当前目录找 `.venv`）；产物落在 `src/_dlr_core.pyd`，该文件**已 gitignore**，属各机自建产物。
- **版本联动（易漏）**：`core_version()` 返回 `env!("CARGO_PKG_VERSION")`，是编译期烘焙值，源头是 `rust/Cargo.toml`。改 `pyproject.toml` 版本后**必须**同步 `rust/Cargo.toml` 并重编译，否则 `tests/test_differential_rust_core.py::test_differential_core_version_matches_project` 恒红（2026-12-08 实例：pyproject 4.9.0 / 扩展 4.8.0）。`rust/Cargo.lock` 由 cargo 自动跟随，不手改。
- **无 maturin 时的等价兜底**：`cargo build --manifest-path rust/Cargo.toml --release --features pyo3/extension-module`（`extension-module` 与 `[tool.maturin] features` 同值），再把 `rust/target/release/douyin_live_recorder_core.dll` 复制为 `src/_dlr_core.pyd`。
- **Windows 上跑 `cargo test`**：测试 exe 链接 `python3xx.dll`，须先把 `sys.base_prefix`（如 `C:\Users\<user>\AppData\Local\Python\pythoncore-3.15-64`）加进 `PATH`，否则退出码 `0xc0000135`（STATUS_DLL_NOT_FOUND）；CI 的 `rust-ext` job 跑在 Linux，无此问题。
- **安装工具链的坑**：本机 `uv pip install maturin` 曾卡在 10 MiB 轮子下载（进程空转、日志为空）；改用 `pip install --no-deps --no-input "maturin>=1.9,<2"` 走缓存即成功。装完用 `maturin --version` 与「`core_version()` == `pyproject.version`」两条自证。

## 打包与冒烟测试语义（build_exe.py）

- 打包入口一次产出 CLI / GUI / Web 三个 exe + 共享 `_internal/`（`.github/workflows/build-release.yml` 的 build job 逐平台跑 `--smoke`；平台数与 runner 标签以 ci-workflow.md 的「发布矩阵为四平台」条目为唯一事实源）。
- 冒烟判定：`FATAL_MARKERS = ("Traceback (most recent call last)", "ModuleNotFoundError", "ImportError")`；`_finish()` 仅当进程已退出且输出含 FATAL_MARKERS 才判失败（进程存活时 Traceback 视为良性）；GUI 冒烟用 `ignore_patterns=("Failed to dock icon",)` 忽略 headless 良性堆栈。

## 产物体积门禁（2026-09-24 定稿）

- **度量侧唯一入口**: `python scripts/report_bundle_size.py dist/DouyinLiveRecorder`（`--top N`/`--json F`/`--compare F`/`--strict`）。体积结论**只以本机实跑为准**，不估算。
- **排除侧唯一入口**: `build_exe.py` 的 `BLOAT_EXCLUDES` 由 `SPEC_TEMPLATE` 生成 `excludes_bloat` 挂在**三个** Analysis 上（必须三处都挂，否则合并去重后等于没排）。新增排除项准入：① 指出运行期不可达；② 复测体积；③ 本地 `--smoke --no-runtime` 三入口通过。判据是「不可达」不是「看着没用」。
- **已知体积大头（固定成本，不可删）**: `python314.dll`、`libcrypto`/`libssl`（HTTPS）、Tcl/Tk（GUI）三项一律按固定成本对待。逐文件 MB 读数见 [体积读数]；新合计须本机复测后填写。
- **已评估未采纳（勿重复提议）**: ① `strip=True`——Windows 无 strip 可执行文件；② `upx=True`——提高杀软误报率，本产物未签名。

[体积读数]: docs/agent-reference/measured-evidence.md#产物体积大头读数
