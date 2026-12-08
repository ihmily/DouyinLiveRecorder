# 构建后端（maturin）的「声明 ↔ 安装面」一致性锁。
#
# 背景：maturin 既是 PEP 517 构建后端（`[build-system] requires`），又列在
# `[project.optional-dependencies].build` 里，目的是让发布/打包 job 用一条
# `pip install ".[build]"` 同时拿到 PyInstaller 与构建后端。两种写法若漂移：
#   ① 只留 `[build-system]`：发布环境退回「靠构建隔离临时解析」，maturin 版本不受 [build]
#      约束，装完也没有任何断言能发现它缺失；
#   ② job 退回裸 `pip install .`：同上，且与 [build] 声明彻底脱节。
# 两类漂移都不会让任何现有用例变红，只会在真正出包时才以「产物缺 src._dlr_core」的形式暴露，
# 故用本文件把三条契约钉住（纯文本 + tomllib，不联网、不跑 pip）。

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PYPROJECT = ROOT / "pyproject.toml"
WORKFLOWS = ROOT / ".github" / "workflows"

# 发布/打包路径上的两处安装行（ci.yml 的打包冒烟 job 与 build-release.yml 的多平台发布 job）
_PACKAGING_WORKFLOWS = ("ci.yml", "build-release.yml")
_BUILD_EXTRA_INSTALL = 'pip install ".[build]"'
# 装完必须能自证后端在场：跨 shell/PATH 用 `python -m`
_MATURIN_PROBE = "python -m maturin --version"


def _active_lines(text: str) -> list[str]:
    # 去掉整行与行尾注释后再判据：本文件的注释里就写着 `pip install .` 这类反例文本，
    # 不剥注释会把文档说明当成真实安装行。
    return [stripped for raw in text.splitlines() if (stripped := raw.split("#", 1)[0].rstrip()).strip()]


def _is_bare_project_install(line: str) -> bool:
    # `pip install .` / `pip install -e .`（不含 extra）——它只靠构建隔离解析后端，属被禁形态。
    # `--no-deps` 的 rust-ext job 是刻意的无依赖安装（只编译扩展），不在此列。
    # 判据取「install 之后的安装目标」而非整行正则：`pip install "ruff==..."` 这类也会以引号收尾，
    # 用整行尾匹配会误报。
    if "--no-deps" in line or ".[" in line:
        return False
    tokens = line.replace("&&", " ").split()
    if "install" not in tokens:
        return False
    index = tokens.index("install")
    if index + 1 >= len(tokens):
        return False
    target = tokens[index + 1].strip("\"'")
    if target in {"-e", "--editable"} and index + 2 < len(tokens):
        target = tokens[index + 2].strip("\"'")
    return target == "."


def _requirements_named(name: str) -> list[str]:
    data = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))
    if name == "build-extra":
        return list(data["project"]["optional-dependencies"]["build"])
    return list(data["build-system"]["requires"])


def _maturin_spec(requirements: list[str]) -> str:
    specs = [req for req in requirements if req.strip().lower().startswith("maturin")]
    assert len(specs) == 1, f"maturin 声明应恰好一条，实际 {specs}"
    return specs[0].strip()


def test_build_extra_declares_same_maturin_range_as_build_system() -> None:
    # 两处版本区间必须逐字相同：发布 job 装的是 [build] 这一份，构建隔离解析的是 [build-system]
    # 那一份，区间漂移等于「本地/CI 装到的后端版本可能互不相同」。
    assert _maturin_spec(_requirements_named("build-extra")) == _maturin_spec(_requirements_named("build-system")), (
        "pyproject [build] 与 [build-system] 的 maturin 版本区间不一致"
    )


def test_packaging_workflows_install_build_extra_explicitly() -> None:
    # 必须按「非注释行」判据：注释里出现 `.[build]` 不能算已安装（本文件的说明文字就带着该串）。
    missing = [
        name
        for name in _PACKAGING_WORKFLOWS
        if _BUILD_EXTRA_INSTALL not in "\n".join(_active_lines((WORKFLOWS / name).read_text(encoding="utf-8")))
    ]
    assert not missing, f"以下 workflow 未显式安装 {_BUILD_EXTRA_INSTALL}（会退回构建隔离隐式解析）: {missing}"


def test_packaging_workflows_assert_maturin_is_present() -> None:
    # 只有安装行不够：extra 声明与安装面脱节时 pip 不会报错，必须有一步当场自证后端在场。
    missing = [
        name
        for name in _PACKAGING_WORKFLOWS
        if _MATURIN_PROBE not in "\n".join(_active_lines((WORKFLOWS / name).read_text(encoding="utf-8")))
    ]
    assert not missing, f"以下 workflow 缺少 `{_MATURIN_PROBE}` 自证步骤: {missing}"


def test_no_workflow_installs_project_without_build_extra() -> None:
    offenders: list[str] = []
    for name in (*_PACKAGING_WORKFLOWS, "docker-publish.yml", "trivy.yml"):
        path = WORKFLOWS / name
        if not path.exists():
            continue
        for line in _active_lines(path.read_text(encoding="utf-8")):
            if _is_bare_project_install(line):
                offenders.append(f"{name}: {line.strip()}")
    assert not offenders, f"以下安装行只靠构建隔离解析后端，应改为 `{_BUILD_EXTRA_INSTALL}`: {offenders}"
