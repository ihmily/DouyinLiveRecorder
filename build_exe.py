#!/usr/bin/env python3
# -*- encoding: utf-8 -*-
#
# DouyinLiveRecorder 可执行文件打包脚本（本地 / GitHub Actions 通用）
# 一次构建产出三个入口（CLI / GUI / Web），共享同一发布目录的依赖与资源；对应关系见下方「产物布局」。
#
# 用法：
#     python build_exe.py             # 打包并生成 zip 产物
#     python build_exe.py --smoke     # 打包后额外运行冒烟测试（CI 推荐）
#     python build_exe.py --no-zip    # 只打包不压缩
#     python build_exe.py --no-runtime # 跳过 ffmpeg/node 打包（交由用户运行时自动下载，减小分发体积）
#     python build_exe.py --dual      # 同时生成 lite（无运行时）与 full（下载并打包 ffmpeg+node）两个 zip
#     python build_exe.py --require-pinned # 运行时二进制缺 SHA256 钉定即终止构建（CI 默认开启，fail-closed）
#     python build_exe.py --pin-source verify # 拉取官方清单与内置钉定表比对（默认 off：不联网、行为不变）
#
# 产物布局（onedir + contents_directory='_internal'）：
#     dist/DouyinLiveRecorder/
#     ├── DouyinLiveRecorder{,-GUI,-Web}(.exe)   三个入口，见上表
#     ├── config/ · ffmpeg/ · node/              运行时资源，一律与 exe 同级（不进 _internal/）
#     └── _internal/                             依赖包 + src/ 及打包资源（i18n/ web/ src/javascript）
#     划分依据：经 __file__ 定位的资源随 contents_directory 收进 _internal/；经 sys.argv[0]/
#     sys.executable 定位的（config/ ffmpeg/ node/）由本脚本在 COLLECT 之后复制到 exe 同级（见
#     copy_external_binaries / _prepare_config_dir），二者经 src/logger._app_root() 收敛到同一目录。
#     多入口共享依赖必须用 .spec 文件（命令行不支持多 Analysis），故本脚本动态生成 spec 后调用 PyInstaller。
#
# 产物：
#     dist/DouyinLiveRecorder/                          发布目录（3 个 exe + 运行时目录 + _internal/ 依赖）
#     dist/DouyinLiveRecorder-v{ver}-{os}-{arch}{suffix}.zip  压缩包（普通构建 suffix 为空，--dual 为 -lite/-full）
#
import argparse
import calendar
import contextlib
import fnmatch
import hashlib
import http.client
import json
import os
import platform
import re
import shutil
import signal
import subprocess
import sys
import tarfile
import time
import urllib.request
import zipfile
from pathlib import Path
from typing import Any, Generator, cast
from urllib.parse import urlsplit

PROJECT_ROOT = Path(__file__).resolve().parent
APP_NAME = "DouyinLiveRecorder"
DIST_DIR = PROJECT_ROOT / "dist"
RELEASE_DIR = DIST_DIR / APP_NAME
SPEC_PATH = PROJECT_ROOT / "DouyinLiveRecorder.spec"
# 与下方 spec 模板中的 contents_directory 保持一致：冻结后所有资源落在 _internal/
CONTENTS_DIR = "_internal"
IS_WIN = sys.platform == "win32"
EXE_SUFFIX = ".exe" if IS_WIN else ""

# 应用图标（多分辨率 ICO：16/24/32/48/64/128/256）。
# [为什么必须多分辨率] Windows 按场景从 ICO 里挑最接近的一档：托盘与标题栏取 16，资源管理器
# 「大图标」/ Alt+Tab 取 256。只带单分辨率时缺失的一档被缩放——16 缺则糊、256 缺则发虚，
# 且这类问题只在肉眼看得出，构建期无任何报错。
APP_ICON_RELPATH: str = os.path.join("assets", "app.ico")
APP_ICON_PATH: Path = PROJECT_ROOT / "assets" / "app.ico"

# 体积优化：运行期不可达模块的排除清单（每项体积为 2026-09-24 本机 Windows lite 构建实测值，基线发布目录
# 82.77MB）。进表判据只有一条：能指出它在产物里、且运行期不可达——靠「看着像没用」排除会在某个平台/分支上
# 变成 ModuleNotFoundError（冻结产物里该错误只在运行时炸，测试覆盖不到）。新增项须：① scripts/report_bundle_size.py
# 复测体积；② 本地 `python build_exe.py --smoke --no-runtime` 三入口冒烟通过后才可提交。
BLOAT_EXCLUDES: tuple[str, ...] = (
    # pydantic v1 兼容层的 mypy 插件：pydantic/v1/mypy.py 顶层 `from mypy.errorcodes import ErrorCode`
    # 会把整个 mypy 包（0.71MB / 69 个文件）拖进产物，是基线里唯一一处「开发工具链泄漏」。
    # [历史注] pydantic 已随 Web 后端阶段2 移出依赖树与 import 面（本地 venv 仍有残留），本条为纯防御。
    "pydantic.v1.mypy",
    # Pillow 插件：PIL 已不在依赖树里（随遗留 pystray 托盘退役摘除，托盘图标改由 QPainter 现画），本组条目为纯
    # 防御——构建 venv 里 Pillow 仍装着，一旦被重新拉进依赖图，这几个插件就是最大的一块死重量。容错依据：
    # PIL/ImageFont.py 的 `from . import _imagingft` 与 PIL/Image.py 的插件 init() 都是 try/except
    # ImportError，缺失只在真调用时报错，不会在导入期炸。
    "PIL._avif",  # 7.52MB：Pillow 12 自带 libavif，是产物内最大的单个非解释器文件
    "PIL._imagingft",  # 2.07MB：FreeType；全仓无 ImageFont / truetype 调用点
    "PIL._webp",  # 0.40MB
    "PIL._imagingcms",  # 0.26MB
    "PIL._imagingmath",  # 0.02MB
    # uvicorn 的可选实现依赖：web.py 用 uvicorn.Server(uvicorn.Config(...))，http/loop/ws 三项均为
    # 默认 "auto"，其内部就是「try 可选实现 except ImportError 回退」（httptools→h11、uvloop→asyncio、
    # wsproto→websockets）；watchfiles 仅 --reload 用，冻结产物从不 reload。故排除只影响本仓没有的用法。
    "httptools",  # 0.17MB
    "watchfiles",  # 0.61MB
    "uvloop",  # 仅 POSIX 安装；Windows 无此包，写明以免将来换平台构建时漏排
    "zuvloop",
    "wsproto",
    # 开发 / 测试工具链：都不在 requirements.txt 里、运行期不会导入，但一个误加的顶层 import 就
    # 会被静默带进对外分发的 zip（mypy 正是这样进来的）。显式排除把「误收集」变成「不可能发生」。
    "pytest",
    "_pytest",
    "mypy",
    "mypyc",
    "mypy_extensions",
    "basedpyright",
    "black",
    "blackd",
    "blib2to3",
    "isort",
    "coverage",
    "pip",
    "pygments",
    "nodejs_wheel",  # 114MB：本仓 venv 里有而 requirements.txt 没有，误收集即炸体积
    "py",
    "iniconfig",
    "pluggy",
)

# Qt 死重清理（GUI 迁移 PySide6 后实测）：hook-PySide6.py 按「插件类型整目录」收集 Qt 插件（只按类型
# 过滤、不逐个判断），插件的链接依赖再被递归带进包。判据与 BLOAT_EXCLUDES 同源（能指出它在产物里 +
# 运行期不可达），但 excludes 只对模块生效、管不到 hook 收集的 DLL，故只能在 COLLECT 之后按文件名删。
# 实测判据：对 _internal/PySide6/ 下全部 dll/pyd 做链接依赖扫描，下列文件零反向引用（除彼此与那两个
# 插件本体）；正向扫描确认删掉后不出现无法解析的导入。
QT_BLOAT_FILES: tuple[str, ...] = (
    # Mesa 软件 OpenGL（19.68MB，产物内最大单文件）：hook 的 collect_extra_binaries 无条件收它
    # （_collect_all_or_none(['opengl32sw.dll'])），不看应用是否真用 OpenGL。本仓 GUI 是纯
    # QtWidgets，走 Qt6Gui 的 raster 后端，不创建任何 GL 上下文。
    "opengl32sw.dll",
    # Qt VirtualKeyboard 是 Qml/Quick 系列 DLL 进包的唯一入口链：插件 qtvirtualkeyboardplugin.dll
    # （platforminputcontexts 整目录收集）→ Qt6VirtualKeyboard → Qt6Quick → Qt6Qml / Qt6QmlModels /
    # Qt6QmlMeta / Qt6QmlWorkerScript / Qt6OpenGL。本仓无虚拟键盘用法，整条链一并剪掉（约 15.1MB）。
    "Qt6VirtualKeyboard.dll",
    "Qt6Quick.dll",
    "Qt6Qml.dll",
    "Qt6QmlModels.dll",
    "Qt6QmlMeta.dll",
    "Qt6QmlWorkerScript.dll",
    # 只被 Qt6Quick 链接（QtWidgets 不链它），1.90MB。
    "Qt6OpenGL.dll",
    # 只被 imageformats/qpdf.dll 链接，本仓不渲染 PDF，4.41MB。
    "Qt6Pdf.dll",
    # 两个插件本体：删了它们才不会在运行时 dlopen 上面那批 DLL（插件是运行时按目录尝试加载的，
    # 只删 DLL 不删插件，Qt 仍会去加载插件并因缺依赖报错）。
    "plugins/imageformats/qpdf.dll",
    "plugins/platforminputcontexts/qtvirtualkeyboardplugin.dll",
)


# i18n 资源清单（替代整目录拷贝）：运行时只消费 .mo / .json / .yaml（见 i18n.py 的加载优先级），
# *.po 是翻译源、冻结产物里属死重量（0.12MB）。按文件逐个列出而非写 ('i18n','i18n')，因为目录形态
# 会把 .po 一起带进分发包；新增语言只要把文件放进 i18n/ 就会被本函数自动纳入，不必改 spec 模板。
def icon_spec_value() -> str:
    # EXE(icon=...) 的实参（spec 是 Python 源码，故这里产出的是**源码文本**）。两种情形都回 "None"：
    # ① 图标文件缺失——PyInstaller 对不存在的图标会在 Analysis 阶段报错并中断整轮打包，而图标是装饰性
    #   资源，「图标没换」不该让构建红掉；② 非 Windows——macOS 的 --icon 只接受 .icns（传 .ico 被拒），
    #   Linux 的 ELF 没有图标资源，逐平台生成 .icns 属另一件事。
    if not IS_WIN:
        return "None"
    if not APP_ICON_PATH.is_file():
        print(f"[build] 未找到 {APP_ICON_RELPATH}，本次构建不带应用图标（资源管理器将显示系统默认图标）")
        return "None"
    return repr(str(APP_ICON_PATH))


def icon_datas_entries() -> list[tuple[str, str]]:
    # 把图标收进 _internal/assets/：冻结后 src 模块位于 _internal/src/，ui_icons.default_icon_path()
    # 的兜底根（__file__ 上两级）正好落在 _internal，于是「exe 同级 assets/ 被误删」时仍有这份兜底。
    # 与 EXE(icon=) 是两条独立通道：前者决定**exe 文件本身**的资源（资源管理器/任务栏），
    # 后者供**运行期**读取（Qt 窗口图标、托盘、/favicon.ico）——只配前者会出现「任务栏有图标、
    # 面板标签没图标」。
    if not APP_ICON_PATH.is_file():
        return []
    return [(APP_ICON_RELPATH, "assets")]


def i18n_datas_entries() -> list[tuple[str, str]]:
    root = PROJECT_ROOT / "i18n"
    if not root.is_dir():
        return []
    entries: list[tuple[str, str]] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix == ".po":
            continue
        subdir = path.parent.relative_to(root).as_posix()
        dest = "i18n" if subdir == "." else f"i18n/{subdir}"
        entries.append((path.relative_to(PROJECT_ROOT).as_posix(), dest))
    return entries


# 动态生成的 PyInstaller spec 模板：
# - 三个 Analysis / EXE，共用一个 COLLECT（依赖去重，体积约为独立打包的 1/3）
# - 数据文件只挂在 CLI 的 Analysis 上即可（COLLECT 合并时统一落盘）
SPEC_TEMPLATE = """\
# -*- mode: python ; coding: utf-8 -*-
# 本文件由 build_exe.py 自动生成，请勿手工编辑（修改请改 build_exe.py）
from PyInstaller.utils.hooks import collect_submodules

# 体积优化排除项（清单与每项实测体积见 build_exe.py 的 BLOAT_EXCLUDES）
excludes_bloat = {bloat_excludes}

datas = [
    ('src/javascript', 'src/javascript'),   # JS 签名脚本（src/__init__.py 经 __file__ 定位 → _internal/src/javascript）
    *{i18n_datas},   # 翻译目录（剔除 *.po 源文件；由 build_exe.i18n_datas_entries() 生成）
    ('web', 'web'),                         # Web 面板静态资源（src/web_api.py 经 __file__ 定位 → _internal/web）
    *{icon_datas},   # 应用图标（assets/app.ico；由 build_exe.icon_datas_entries() 生成，缺失即空表）
]
# 注意：config/ 不在此处（不进 _internal），由 copy_external_binaries 复制到 exe 同级，
# 以便程序在运行时直接读写配置。ffmpeg/ node/ 同理。
# excludes 里的 'tkinter' / 'customtkinter' / 'pystray' / 'PIL' / 'fastapi' 均为防御口径：
# tkinter GUI 技术栈已从产品代码完全移除，其余依赖也已摘除但构建 venv 仍可能有残留——
# 排除项保证任何残留引用不能把包重新拖回 _internal。
#
# [2026-10-17] GUI 入口改走 PySide6（src/gui_qt/），收集由 PyInstaller 自带的 hook-PySide6.py 完成
# （Qt6 平台插件 / ANGLE / ICU 等）：本 spec 不加任何 collect 调用——hook 已按「实际导入的 Qt 模块」
# 逐个收，而 collect_all('PySide6') 会把整个 647MB 的轮子（含 194MB 的 Qt6WebEngineCore）拖进产物。
# 故 'PySide6' 只出现在 CLI 的 excludes 上；GUI 与 Web（2026-10-20 托盘迁 QSystemTrayIcon 后）必须收它。

hidden_common = [
    'i18n',                          # main.py 内部延迟导入
    'src.async_http',              # main.py 经 __import__ 动态导入
    'h2',                            # httpx[http2] 懒加载依赖
    'exejs',                         # JS 签名执行引擎（PyExecJS 的继任者）；显式收集防打包漏项
    'src._dlr_core',                 # PyO3 扩展：try/except 条件导入需显式收集；扩展缺失时
                                     # 派发头自动降级纯 Python（缺隐藏导入只告警不中断打包），
                                     # 但带 Rust 工具链的打包环境（CI rust-ext）必须产出扩展包。
]
# uvicorn 的协议/事件循环模块均为运行时按字符串导入，必须全量收集
hidden_web = hidden_common + collect_submodules('uvicorn')

# 注意：PyInstaller 6.x 已移除 cipher / zipped_data / zipfiles，spec 语法为 v6 风格。
# excludes 一律以 excludes_bloat 打头：三个入口共用同一个 _internal（COLLECT 合并去重），只在
# 某一个 Analysis 上排除没有意义——只要 GUI 收了它，CLI 的产物里照样带着。
a_cli = Analysis(['main.py'], pathex=[], datas=datas, hiddenimports=hidden_common,
                 excludes=excludes_bloat + ['tkinter', 'customtkinter', 'pystray', 'PIL',
                           'fastapi', 'uvicorn', 'starlette', 'brotlicffi', 'PySide6'],
                 noarchive=False)
a_gui = Analysis(['gui.py'], pathex=[], datas=[], hiddenimports=hidden_common,
                 excludes=excludes_bloat + ['fastapi', 'uvicorn', 'starlette', 'brotlicffi'], noarchive=False)
a_web = Analysis(['web.py'], pathex=[], datas=[], hiddenimports=hidden_web,
                 excludes=excludes_bloat + ['tkinter', 'customtkinter', 'pystray', 'brotlicffi'],
                 noarchive=False)

pyz_cli = PYZ(a_cli.pure)
pyz_gui = PYZ(a_gui.pure)
pyz_web = PYZ(a_web.pure)

# icon={icon}：三个 exe 共用同一份 ICO（资源管理器 / 任务栏 / 标题栏三处显示一致——
# 它们读的是同一个 exe 资源，故只需挂一次；窗口内图标另由 ui_icons 在运行期按配置覆盖）。
exe_cli = EXE(pyz_cli, a_cli.scripts, [], exclude_binaries=True,
              name='{app}', console=True, icon={icon}, contents_directory='_internal')
exe_gui = EXE(pyz_gui, a_gui.scripts, [], exclude_binaries=True,
              name='{app}-GUI', console=False, icon={icon}, contents_directory='_internal')
exe_web = EXE(pyz_web, a_web.scripts, [], exclude_binaries=True,
              name='{app}-Web', console=True, icon={icon}, contents_directory='_internal')

coll = COLLECT(
    exe_cli, a_cli.binaries, a_cli.datas,
    exe_gui, a_gui.binaries, a_gui.datas,
    exe_web, a_web.binaries, a_web.datas,
    strip=False, upx=False, name='{app}',
)
"""


# 解析 pyproject.toml 中的 version 字段（版本唯一事实源），返回版本字符串；解析失败回退 "0.0.0"
def read_version() -> str:
    text = (PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    m = re.search(r'^version\s*=\s*["\'](.+?)["\']', text, re.M)
    return m.group(1) if m else "0.0.0"


# 从 pyproject.toml 的 [tool.douyin-live-recorder].node_versions 取受支持的 Node.js 主版本（去重）。
# 为什么构建期要读它：_download_nodejs 取的是「最新 LTS」，上游一旦把新主版本转 LTS，构建就会自动
# 跳到未声明/未回归的主版本上（CI 矩阵只覆盖声明的那两条线）。把选择面收紧到声明主版本内，
# 补丁/次版本仍随上游自动跟进，跨主版本则必须人工更新声明——这就是「保持现有依赖版本约束」。
# 解析失败返回空元组 = 不做主版本限制（只在 pyproject 被单独拷走等异常场景出现），由调用方告警。
def read_supported_node_majors() -> tuple[int, ...]:
    try:
        import tomllib

        data: Any = tomllib.loads((PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        declared = data["tool"]["douyin-live-recorder"]["node_versions"]
        return tuple(dict.fromkeys(major for major in map(_node_major, declared) if major > 0))
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(
            f"[build][warn] 无法读取 pyproject.toml 的 node_versions（{type(e).__name__}: {e}），本次不限制 Node 主版本"
        )
        return ()


# "v26.14.0" / "26.14.0" → 26；形态异常返回 -1（调用方据此把该条目排除，而不是崩在 int() 上）。
def _node_major(version: object) -> int:
    head = str(version).strip().lstrip("vV").partition(".")[0]
    try:
        return int(head)
    except ValueError:
        return -1


# 在 dist/index.json 的 LTS 列表（上游按新→旧排序）里选**声明主版本内最新**的一条。
# 无声明（pyproject 读不到）时退回首条 LTS；声明范围内一条都没有时终止构建并给出更新声明的动作，
# 绝不静默跨主版本——那会把未经回归的运行时直接打进发布包。
def _select_node_lts(lts: list[dict[str, Any]]) -> str:
    majors = read_supported_node_majors()
    if not majors:
        print("[build][warn] 未取得声明范围内的 Node 主版本，按 dist/index.json 首条 LTS 选择（不限制主版本）")
        return str(lts[0]["version"])
    chosen = next((entry for entry in lts if _node_major(entry.get("version", "")) in majors), None)
    if chosen is None:
        raise SystemExit(
            f"[build][FATAL] Node.js LTS 列表里没有声明范围内的主版本 {sorted(majors)}"
            f"（首条 LTS 为 {lts[0].get('version')}），已终止构建：不自动跨主版本升级。"
            f"确需跟进新主版本时，先更新 pyproject.toml 的 [tool.douyin-live-recorder].node_versions "
            f"与 CI 矩阵/回归锁，再重跑。"
        )
    version = str(chosen["version"])
    if version != str(lts[0]["version"]):
        print(
            f"[build] Node.js 最新 LTS 为 {lts[0]['version']}，但不在声明范围 {sorted(majors)} 内；"
            f"改用范围内最新 LTS {version}（保持依赖版本约束，不自动跨主版本）"
        )
    return version


# 打包前预编译所有入口脚本与 src/ 源码，提前以文件名+行号暴露语法错误
def preflight_syntax_check() -> None:
    # 本预检拦的失效形态：文件头被破坏（首行丢 '#' 或混入脏字节）要等到 PyInstaller Analysis 阶段才以
    # IndentationError 暴露、且混在长日志里难定位；提前编译可在几秒内以明确的文件名+行号失败。
    import py_compile

    targets = [PROJECT_ROOT / name for name in ("main.py", "gui.py", "web.py", "i18n.py", "msg_push.py")]
    targets += sorted((PROJECT_ROOT / "src").rglob("*.py"))
    for path in targets:
        if not path.is_file():
            continue
        try:
            _ = py_compile.compile(str(path), doraise=True)
        except py_compile.PyCompileError as exc:
            print(f"[build] 预检失败：{path.relative_to(PROJECT_ROOT)} 存在语法错误：\n{exc.msg}")
            sys.exit(1)
        # 额外守护：首行以空白开头即文件头被破坏（py_compile 已能捕获丢 '#' 的情形，
        # 这里再堵 BOM 以外的不可见前缀，防编辑器/网页端粘贴引入脏字节）。
        head = path.read_bytes()[:16]
        if head[:1] in (b" ", b"\t"):
            print(f"[build] 预检失败：{path.relative_to(PROJECT_ROOT)} 首行以空白开头（文件头可能被破坏）")
            sys.exit(1)
    print(f"[build] 预检通过：{len(targets)} 个源码文件语法正常")


# 生成 spec 模板并调用 PyInstaller 完成 CLI/GUI/Web 三入口 onedir 打包
def run_pyinstaller() -> None:
    preflight_syntax_check()
    _ = SPEC_PATH.write_text(
        SPEC_TEMPLATE.format(
            app=APP_NAME,
            bloat_excludes=list(BLOAT_EXCLUDES),
            i18n_datas=i18n_datas_entries(),
            icon_datas=icon_datas_entries(),
            icon=icon_spec_value(),
        ),
        encoding="utf-8",
    )
    print(f"[build] 已生成 spec：{SPEC_PATH}")
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", str(SPEC_PATH)]
    print(f"[build] PyInstaller 命令：\n  {' '.join(cmd)}")
    _ = subprocess.run(cmd, check=True, cwd=PROJECT_ROOT)
    prune_qt_bloat()


# COLLECT 之后按文件名剪除 Qt 死重（清单与每项判据见 QT_BLOAT_FILES）
def prune_qt_bloat() -> None:
    # 放在 run_pyinstaller 末尾而不是 main 里：--dual 只跑一次 PyInstaller 就出两个 zip，
    # 挂在这里才能保证两条路径都剪到；且剪除对象是 COLLECT 的产物，紧邻生成点最不易漏。
    qt_dir = RELEASE_DIR / CONTENTS_DIR / "PySide6"
    if not qt_dir.is_dir():
        print("[build] 产物内无 PySide6 目录，跳过 Qt 死重剪除")
        return
    freed = 0
    removed = 0
    for rel in QT_BLOAT_FILES:
        target = qt_dir / rel
        if not target.is_file():
            # 清单里的名字随 Qt/PyInstaller 版本可能变化：跳过而不是报错——少剪一项只是体积没降，
            # 多报错一次会让整轮构建在别人机器上红掉。
            continue
        freed += target.stat().st_size
        target.unlink()
        removed += 1
    if removed:
        print(f"[build] 已剪除 Qt 死重 {freed / 1048576:.2f}MB（{removed}/{len(QT_BLOAT_FILES)} 项命中）")


# 将仓库内 ffmpeg/node/config 复制到发布根目录（exe 同级），运行时可直接读写
def copy_external_binaries(include_runtime: bool = True) -> None:
    # 三者是运行时资源，必须与最终 exe 同级（而非收进 _internal/），程序才能直接读写配置、
    # 调用 FFmpeg / Node.js。仓库内缺失时不报错：运行时会下载对应平台的 ffmpeg / node；
    # include_runtime=False（--no-runtime）时跳过 ffmpeg/node，交用户首跑自动下载。
    # 若仓库内的 ffmpeg/node 是 Windows 二进制而当前平台非 Windows，同样跳过——否则产物里会
    # 带上一份跑不动的 exe。
    if include_runtime:
        for name in ("ffmpeg", "node"):
            src = PROJECT_ROOT / name
            if not src.is_dir():
                continue
            has_exe = any(p.suffix == ".exe" for p in src.iterdir())
            if has_exe and not IS_WIN:
                print(f"[build] 跳过 {name}/（Windows 二进制，与当前平台不符）")
                continue
            dst = RELEASE_DIR / name
            _ = shutil.copytree(src, dst, dirs_exist_ok=True)
            print(f"[build] 已复制 {name}/ -> {dst}")
    else:
        print("[build] --no-runtime：跳过 ffmpeg/ 与 node/（用户首次运行时自动下载）")

    # **绝不能整目录原样复制**：仓库根的 config/config.ini 与 config/URL_config.ini 含真实凭据（平台 Cookie /
    # 代理账密 / Web 口令 / 内嵌 query token 的房间地址），而 make_zip 会把发布目录整棵树压成对外分发的
    # zip——继 .gitignore 与 .dockerignore 之后的第三条外发通道。处置：按「模板化」逐个写入（结构保留、
    # 凭据置空），并由 make_zip 内的凭据断言兜第二道：这里是「不产生」，那里是「产生了就拦住」，同源判据但互不替代。
    _prepare_config_dir()
    _copy_app_icon()


def _copy_app_icon() -> None:
    # 图标复制到发布根（exe 同级 assets/）：运行期 app_root 就是 exe 同级目录，
    # ui_icons.default_icon_path() 的第一条探测根正是它；_internal 里那份（datas 收集）是兜底。
    # 两条根有意冗余：onedir 布局下任一条失效（用户清理、换打包布局）都不至于让图标整体消失。
    if not APP_ICON_PATH.is_file():
        return
    dst_dir = RELEASE_DIR / "assets"
    try:
        dst_dir.mkdir(parents=True, exist_ok=True)
        dst = dst_dir / APP_ICON_PATH.name
        _ = shutil.copy2(APP_ICON_PATH, dst)
        print(f"[build] 已复制 {APP_ICON_RELPATH} -> {dst}")
    except Exception as e:
        # 图标是装饰性资源：复制失败只提示，不中断构建（同 icon_spec_value 的取舍口径）
        print(f"[build] 复制应用图标失败（产物仍可用，仅缺图标）: {type(e).__name__}: {e}")


# 发布目录内**绝不允许**存在的凭据文件。与 .dockerignore 的 `config/config.ini` / `config/URL_config.ini`
# 两条排除项同源——同一批文件、同一份敏感判定，只是作用在「外发 zip」通道上。
CREDENTIAL_FILE_NAMES: tuple[str, ...] = ("config.ini", "URL_config.ini")


def _sanitized_config_text(text: str, *, fallback_header: str = "") -> str:
    # 把 config.ini 文本按「敏感键置空」重写为可分发模板，保留注释与节结构（产物仍是用户可直接编辑的
    # 模板，而非空文件）。敏感判定复用 src/web_config（is_sensitive_item + _looks_like_secret_value），不另写
    # 一份正则：那会造出第二份「什么算敏感」的事实源，两侧迟早漂移。
    # [历史注] M-06（2026-10-30）：原实现用 configparser 逐节重建，头注释却承诺「保留注释与节结构」——
    # 注释不在 parser 模型内，输出 0 注释（实测源 175 行/11 条注释 → 输出 164 行/0 条），发布 zip 里的
    # 模板成了无注释裸版。现改按行重写（与 _force_loopback_web_host 同手法）；configparser 仍保留一道
    # **有效性闸门**——损坏/异构 ini 不得按行原样外发（可能含凭据），维持「解析失败回空白模板」的
    # fail-closed 语义不变。键/节认法仍对齐 configparser 语义：`=`/`:` 均可、全行注释前缀 #/;、
    # 缩进行视作上一键的值续行（敏感键的续行同样不得外发）。
    import configparser

    from src import web_config

    probe = configparser.ConfigParser(interpolation=None)
    try:
        probe.read_string(text)
    except configparser.Error:
        # 解析不了（损坏/异构 ini）：**不得**退回「原样复制」——那正是本次要堵的形态。
        # 返回只含表头的空模板，宁可让用户重新填，也不外发可能含凭据的原文。
        return fallback_header or "# config.ini 解析失败，已置为空白模板（原文件未分发）\n"

    # 敏感判定与旧实现逐字同源：非空值且命中 is_sensitive_item（节白名单 Cookie/账号密码/
    # Authorization + 键名模式：令牌/密码/授权码/token/secret/passwd/password/api_key/推送接口链接/
    # 推送地址/代理地址）或 _looks_like_secret_value（兜住「键名正常但值里嵌 token」）才置空；
    # 空值（未启用）本就不含凭据，原样保留。
    section = ""
    current_key_sensitive = False
    out: list[str] = []
    for raw_line in text.splitlines():
        stripped = raw_line.strip()
        if not stripped:
            out.append(raw_line)
            continue
        if stripped.startswith("[") and stripped.endswith("]"):
            section = stripped[1:-1].strip()
            current_key_sensitive = False
            out.append(raw_line)
            continue
        if stripped.startswith("#") or stripped.startswith(";"):
            # 全行注释（configparser 同款前缀，缩进与否均算）：原样保留——这是「保留注释」承诺的主体
            current_key_sensitive = False
            out.append(raw_line)
            continue
        if raw_line[:1] in (" ", "\t"):
            # 缩进行 = 上一键的值续行（configparser 语义）：敏感键的续行同样不得外发
            out.append("" if current_key_sensitive else raw_line)
            continue
        key_match = re.match(r"^([^=:]+)[=:](.*)$", stripped)
        if key_match:
            key = key_match.group(1).strip()
            value = key_match.group(2).strip()
            if value and (web_config.is_sensitive_item(section, key) or web_config._looks_like_secret_value(value)):
                current_key_sensitive = True
                out.append(f"{key} = ")
            else:
                current_key_sensitive = False
                out.append(f"{key} = {value}")
            continue
        # 非键非节非续行的杂散行：原样透传（configparser 容忍的形态按行保留即可）
        current_key_sensitive = False
        out.append(raw_line)
    return "\n".join(out).rstrip("\n") + "\n"


def _sanitized_url_config_text() -> str:
    # URL_config.ini 一律重写为**单行注释样例**：该文件通篇是房间地址，而地址的 query 里可能内嵌平台 token
    # （本仓在 _looks_like_secret_value 里已承认这一形态）。样例串与 _prepare_url_config() 逐字同源。
    return "#https://live.douyin.com/000000000000\n"


def _credential_template_for(path: Path) -> str:
    # 凭据文件的脱敏模板按**文件名**分派、不按所在层级：子目录里的同名文件同样是凭据面。
    # config.ini 走 _sanitized_config_text（解析失败落空模板，绝不退回「原样复制」那条老路），
    # URL_config.ini 走单行注释样例；两者与顶层写入点逐字同源，不得各自演化。
    if path.name == "URL_config.ini":
        return _sanitized_url_config_text()
    return _sanitized_config_text(path.read_text(encoding="utf-8-sig", errors="replace"))


def _prepare_config_dir() -> None:
    # 把发布目录的 config/ 写成**脱敏模板**（凭据红线的「不产生」一侧）。形态 = 「复制即判定」：顶层
    # 两份无条件落模板（缺源也落模板），其余条目**递归**复制并保持结构；安全性不再看文件名白名单
    # （白名单漏一个名字＝那个文件带着真实凭据进对外 zip 且不触发任何检查），而由
    # assert_no_credentials_in_release 的 ③（全树凭据扫描）判定；子目录里的同名凭据文件按模板重写
    # （见 _credential_template_for）。
    cfg_dst = RELEASE_DIR / "config"
    cfg_dst.mkdir(parents=True, exist_ok=True)
    cfg_src = PROJECT_ROOT / "config"

    known = set(CREDENTIAL_FILE_NAMES)
    # 1) 凭据文件：从仓库源读取后脱敏重写（源不存在时落空白模板，绝不跳过）
    ini_src = cfg_src / "config.ini"
    template = (
        _sanitized_config_text(ini_src.read_text(encoding="utf-8-sig", errors="replace"))
        if ini_src.is_file()
        else "[录制设置]\n"
    )
    _ = (cfg_dst / "config.ini").write_text(template, encoding="utf-8")
    _ = (cfg_dst / "URL_config.ini").write_text(_sanitized_url_config_text(), encoding="utf-8")
    print(f"[build] 已生成脱敏配置模板 config/config.ini + config/URL_config.ini -> {cfg_dst}")

    # 2) 其余条目递归复制：目录照样建以保持结构；子目录里出现的同名凭据文件一律按模板
    #    重写、绝不原样带过去；其它文件照样复制，但复制不再自带安全假设——③ 的全树扫描才是判据。
    if cfg_src.is_dir():
        for item in sorted(cfg_src.rglob("*")):
            rel = item.relative_to(cfg_src)
            if item.is_dir():
                (cfg_dst / rel).mkdir(parents=True, exist_ok=True)
                continue
            target = cfg_dst / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if item.name in known:
                # 顶层那两份已在上面无条件落模板（缺源也要落模板），这里只会命中嵌套形态
                _ = target.write_text(_credential_template_for(item), encoding="utf-8")
                print(f"[build] 嵌套凭据文件按脱敏模板写入 config/{rel.as_posix()} -> {target}")
                continue
            _ = shutil.copy2(item, target)
            print(f"[build] 已复制 config/{rel.as_posix()} -> {target}")


def assert_no_credentials_in_release() -> None:
    # 凭据红线的「产生了就拦住」一侧：make_zip **之前**校验发布目录确实不含敏感键的真实值，
    # 命中即非零退出——与 .dockerignore 同源口径。zip 一旦生成就可能已被 copy/上传，事后再删已无意义；
    # 判据也不是「文件是否存在」（文件**必须**存在，用户要能在 exe 同级编辑），而是逐键比对源值。
    # ①② 管「模板有没有落对」，③（全树凭据扫描）管「复制过去的东西里有没有凭据」，三段互不替代。
    from src import web_config

    assert RELEASE_DIR.is_dir(), f"{RELEASE_DIR} 不存在，无从校验"
    cfg_dst = RELEASE_DIR / "config"

    problems: list[str] = []

    # ① URL_config.ini：必须是注释样例（_sanitized_url_config_text 的口径），不得含有效房间行
    url_cfg = cfg_dst / "URL_config.ini"
    if url_cfg.is_file():
        for n, line in enumerate(url_cfg.read_text(encoding="utf-8-sig", errors="replace").splitlines(), 1):
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                problems.append(f"config/URL_config.ini:{n} 含未注释的有效行（可能内嵌房间/token）：{stripped[:80]!r}")

    # ② config.ini：逐键比对**仓库源文件的真实值**——命中即说明脱敏漏了该键。判据取「实际泄漏的事实」
    #    而不是「键名敏感」的推断，且这样也覆盖「键名不在敏感表里但值确实是凭据」的漏网情形；比对位置
    #    是发布侧**同一个 (节, 键)** 的值，不是全文子串。
    #    [历史注 2026-11-01] 原判据「源值作为子串出现在发布文件全文」在真实基线上系统性误报（v4.6.0
    #    四平台发布构建同红，[推送配置] 六键全报「长度 4/5」）：该节整节在 SENSITIVE_SECTIONS 白名单
    #    内、值却多为 true/false/1800 泛化开关值，而脱敏模板里 [录制设置] 等非敏感节**合法保留**同一批
    #    字面量，全文子串必然命中。守卫集合（谁需要查）与脱敏侧保持同源不变，只把搜索位置收到同键位；
    #    泛化值在**自己的键位**原样出现依旧是脱敏失败，fail-closed 不回退。
    src_ini = PROJECT_ROOT / "config" / "config.ini"
    dst_ini = cfg_dst / "config.ini"
    src_pairs = _read_ini_pairs(src_ini) if src_ini.is_file() else []
    if src_ini.is_file() and dst_ini.is_file():
        dst_values = {(section, key): value.strip() for section, key, value in _read_ini_pairs(dst_ini)}
        for section, key, value in src_pairs:
            v = value.strip()
            # 只拦「有实质内容且确实敏感」的值；空值不算凭据（长度滤网只挡近空值）。
            if len(v) < 4:
                continue
            if not (web_config.is_sensitive_item(section, key) or web_config._looks_like_secret_value(v)):
                continue
            if dst_values.get((section, key)) == v:
                problems.append(f"config/config.ini 的 [{section}] {key} 真实值未被脱敏（长度 {len(v)}）")

    # ③ 「复制即判定」的第二半：config/ 下**任何**被复制进来的文件（含子目录、不看文件名白名单）
    #    都要过凭据判据。①② 只覆盖 CREDENTIAL_FILE_NAMES 那两份，第三个名字（cookies.json /
    #    proxy.ini / profiles/alice.ini 之类）此前会带着真实凭据进对外 zip 而不触发任何检查。两条互补判据：
    #      (a) 字节级：仓库源 config.ini 里「确实敏感且有实质内容」的值原样出现在被复制文件里即为泄漏；
    #          对二进制（字体等）同样有效，且零误报。
    #      (b) 文本级：逐行按 `键 = 值` / `键: 值`（ini 与 json 形态一并覆盖）过 web_config 的同一份判据
    #          （键名命中 **或** 值本身形如凭据）——刻意复用 ①② 的判定入口，两份「什么算敏感」迟早漂移。
    #    代价是可能误拦「键名像凭据、其实是普通文本」的附属文件，按「宁可停下来问」处理（对外分发的
    #    zip 不可撤回）；命中时只打文件 + 行号 + 键名，**不打值本身**（凭据红线见 AGENTS「风险控制（前置）」条）。
    guarded_values: list[str] = []
    for section, key, value in src_pairs:
        v = value.strip()
        if len(v) < 4:
            continue
        if web_config.is_sensitive_item(section, key) or web_config._looks_like_secret_value(v):
            guarded_values.append(v)

    known_names = set(CREDENTIAL_FILE_NAMES)
    if cfg_dst.is_dir():
        for path in sorted(cfg_dst.rglob("*")):
            if not path.is_file() or path.name in known_names:
                continue
            rel_name = f"config/{path.relative_to(cfg_dst).as_posix()}"
            try:
                raw = path.read_bytes()
            except OSError as e:
                # 读不动的文件不能当成「没内容」：留一条命中交人工看，与 ①② 同档 fail-closed。
                problems.append(f"{rel_name} 无法读取（{type(e).__name__}: {e}），无法证明其不含凭据")
                continue
            for value in guarded_values:
                if value.encode("utf-8", errors="replace") in raw:
                    problems.append(f"{rel_name} 含仓库配置里的凭据真实值（长度 {len(value)}）")
                    break
            if b"\x00" in raw[:8192]:
                continue  # 二进制：(a) 已经跑过，(b) 的逐行判据对它无意义
            for n, line in enumerate(raw.decode("utf-8", errors="replace").splitlines(), 1):
                stripped = line.strip()
                if not stripped or stripped in ("{", "}", "[", "]", "},", "],"):
                    continue
                if stripped[:1] in ("#", ";"):
                    continue  # 注释行不参与键值判定（与录制链「已被注释检查在前」同一保守口径）
                if stripped.startswith("[") and stripped.endswith("]"):
                    continue  # ini 的节头（`[录制设置]`）与 json 的数组行都不含键值对
                key_part, sep, value_part = stripped.partition("=")
                if not sep:
                    key_part, sep, value_part = stripped.partition(":")
                if not sep:
                    continue
                key = key_part.strip().strip("{}").strip("\"'")
                value = value_part.strip().rstrip(",").strip("\"'")
                if len(value) < 4:
                    continue
                if web_config.is_sensitive_key(key) or web_config._looks_like_secret_value(value):
                    problems.append(f"{rel_name}:{n} 的 {key!r} 值形如凭据（M-99①：请脱敏后再随包分发）")
                    break

    if problems:
        print("[build][FATAL] 发布目录内检出凭据（SEV-2213：外发 zip 不得包含配置凭据）：", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        raise SystemExit(1)
    print("[build] 发布目录凭据校验通过：config/ 内无敏感键真实值")


def _read_ini_pairs(path: Path) -> list[tuple[str, str, str]]:
    # 读 ini 为 (节, 键, 值) 三元组列表；解析失败返回空（由 assert_no_credentials_in_release 的
    # 成品侧检查兜底，此函数自身不参与放行判定）。
    import configparser

    parser = configparser.ConfigParser(interpolation=None)
    parser.optionxform = str  # type: ignore[method-assign,assignment]  # 同上：保留键名原样大小写  # ty: ignore[invalid-assignment] - 测试替身赋值
    try:
        parser.read(path, encoding="utf-8-sig")
    except configparser.Error:
        return []
    return [(section, key, value) for section in parser.sections() for key, value in parser.items(section)]


# ==================== 运行时二进制下载（--dual full 版本） ====================

# 运行时二进制的「槽位」标识：与下载点一一对应，刻意**不**用下载文件名做键——ffmpeg 的临时文件名
# 是通用的 _ffmpeg_temp.zip / _ffmpeg_temp.tar.xz（三平台共用的两支不同构建），node 的文件名又随
# 「最新 LTS」每次构建都可能变化，按文件名钉定既无法分平台表达、也无法表达「这一份还没核实」。
RUNTIME_SLOTS: tuple[str, ...] = ("ffmpeg", "node")

# 某些平台还有「与 ffmpeg 分家发布」的可执行件（macOS 的 ffprobe），同样需要一个下载槽位。
# 这类槽位按运行时键登记在 _EXTRA_EXECUTABLE_URLS、**不并进本元组**：并进来会让 windows/linux 三键
# 凭空多出没有公布值的钉定义务。查「这个键该有几个槽」一律用 runtime_slots_for()。

# 发布矩阵覆盖的运行时键（<os>-<arch>），与 .github/workflows/build-release.yml 的四平台矩阵同源；
# scripts/check_runtime_pins.py 校验钉定表对它的覆盖完整性。
RELEASE_RUNTIME_KEYS: tuple[str, ...] = ("windows-x64", "linux-x64", "linux-arm64", "macos-x64", "macos-arm64")

# 尚未核实官方哈希的占位标记。判定「是否已钉定」只看形状（64 位十六进制），
# 故任何非 hex 值（含本标记）都等价于「未钉定」，无需在别处复制本常量。
UNVERIFIED_PIN = "UNVERIFIED-OFFICIAL-SHA256-FILL-ME"

# 官方签名档的表值标记：该槽**没有**上游公布的 SHA256 可比对，完整性判据换成「上游公布的分离
# GPG 签名 + 带外钉死的完整 40 位主钥指纹」。这一档比哈希钉定更强而不是更弱：哈希钉定的期望值与
# 产物走同一条通道（gyan.dev 的 .sha256 文档就是它自己服务器发的），通道被劫持时两者一起被换；而
# 签名档的判据是「这份产物由那把钥匙签出」，公钥按指纹从 keys.openpgp.org 这一**独立**通道导入。
# 该档自带两处硬条件，缺一即视为未管住（见 _is_signature_satisfied）：① 槽位必须在
# _RUNTIME_GPG_SIGNATURES 里确有登记；② 指纹必须是 40 位十六进制。光填标记拿不到放行。
OFFICIAL_SIGNATURE_PIN = "PINNED-OFFICIAL-GPG-SIGNATURE"

# 已钉定的运行时二进制 SHA256，按运行时键分列：{ "<os>-<arch>": { "<槽位>": "<sha256>" } }。
# 发布路径为 **fail-closed**：CI（GITHUB_ACTIONS）默认 --require-pinned，缺钉定/形状非法即在
# **下载之前** SystemExit（不浪费 300MB 带宽，也不落盘未校验产物）。
# 维护方式（每次升级运行时版本都要走一遍）：
#   1) 只从官方渠道取公布值：nodejs.org 的 SHASUMS256.txt、gyan.dev 的 <name>.zip.sha256，BtbN 资产
#      取 api.github.com 的 releases/tags/<钉定标签> → assets[].digest（形如 "sha256:<64hex>"）。
#      不要用 releases/latest：那是滚动别名，digest 每次上游重传都变，取完当天就可能失配。
#      三条取数命令与读数时刻记在 docs/agent-reference/measured-evidence.md 对应小节。
#   2) 把 64 位十六进制小写值替换下表的 UNVERIFIED_PIN（**不得凭本地下载结果填写**——那只会把
#      「构建机已中毒」固化成基线）；上游确实只给签名不给哈希时改填 OFFICIAL_SIGNATURE_PIN，并把
#      「签名 URL + 完整 40 位主钥指纹」同批登记进 _RUNTIME_GPG_SIGNATURES（只改表不登记 = 未满足，
#      --strict 照旧拦，见 _is_signature_satisfied）。
#   3) 也可不改本表、由 CI 用 DLR_RUNTIME_SHA256（JSON）注入同一批值，把「发布密钥」与代码仓分离；
#      两种来源都接受槽位名或下载文件名做键。**注入的槽位优先于在线值**（复现构建/应急锁定的逃生门，
#      见 _pinned_slots 的 fixed_slots）：想跟随上游就别注入该槽，注入了就按注入值判定并告警差异。
# 表内仍是占位值时，`python scripts/check_runtime_pins.py --strict` 与 CI 发布链一律失败——这是刻意
# 设计，不得为了「让 CI 变绿」而回填自算哈希或放宽判定。
#
# 当前取值（2026-12-06 起）：node × 5 段全部取自 nodejs.org/dist/v26.14.0/SHASUMS256.txt，并与同版本
# SHASUMS256.txt.asc 的明文本体逐条复核一致（仅取值一致性复核，**未验签**）。node 版本由 _download_nodejs
# 在 pyproject 声明的兼容主版本内选最新 LTS（见 read_supported_node_majors）。
# [2026-12-06 用户批准 · 自动跟进上游] 原「上游一发新 LTS 本表即失配并由 --strict 拦下发布、必须人工
#   回填」的人工闸口**作废**：发布路径（--pin-source adopt）下，node 的判据来自 GPG 验签通过的在线
#   SHASUMS、ffmpeg 三槽来自当日官方清单（linux 月末标签按「最高稳定代次」自动跟进），版本/哈希漂移
#   无需再改本表即可完成构建；本表退为**离线回退基线**（在线不可用时按它比对，漂移照旧 fail-closed）。
#   仍需人工介入的只剩三种：换签发钥匙（_PIN_SOURCE_TABLE 的指纹集合）、node 跨主版本（pyproject
#   node_versions）、上游不再提供某代次（改内置直链与哈希）。改动不得放开：在线值仍须过验签/放行标记，
#   本表仍须保持可离线复现的一组自洽值（URL+哈希整对）。
# [2026-11-01] 发布路径已改走在线来源层 adopt 档（build-release.yml 显式 --pin-source adopt）：node 的
# 判据来自「GPG 验签通过的官方 SHASUMS」（发布钥匙指纹钉在 _PIN_SOURCE_TABLE，三通道同值登记），上游
# 发新 LTS 不再打断发布；本表退为 off 档回退基线（在线验签失败时仍按本表比对，漂移照旧 fail-closed）。
# [2026-11-01 第二次改定，用户批准] ffmpeg 三槽（windows-x64 / linux-x64 / linux-arm64）同样改走 adopt：
#   判据 = 构建期拉取的当日官方清单值（windows=gyan 滚动别名 .sha256；linux=月末标签解析，见
#   _parse_monthly_releases 注释——留意 _PIN_KIND_GITHUB_MONTHLY）。上游不发布签名，清单与产物同源
#   （advisory），这是经批准的显式供应链取舍（ADVISORY_ADOPT_ACK 逐槽登记）；本表三槽哈希退为回退
#   基线：在线拉取失败时按内置值比对——windows 回退后滚动产物对旧哈希失配即 fail-closed；linux 回退
#   后连直链一起回退到内置的月末不可变标签（URL+哈希整对一致），发布继续但版本滞后并显式告警。
#   · windows-x64/ffmpeg：gyan.dev 官方 .sha256（滚动别名与 packages/ 下版本化包的 .sha256 两端点互证），
#     2026-12-06 实测对应 ffmpeg 9.1；上游发新版本即失配，需重新核对后回填。
#   · macos 两架构 ffmpeg/ffprobe：OFFICIAL_SIGNATURE_PIN——evermeet 不公布 sha256，只给与产物同名追加
#     `.sig` 的 detached 签名；两槽是同一份 x86_64 产物、同一把钥匙，故取值必须相等
#     （tests/test_build_exe.py 锁此项）。
#   · linux 两架构 ffmpeg：BtbN n9.1 系列资产的 digest 字段（属平台公布的哈希文档，不是本地下载自算），
#     标签必须是**月末** autobuild（现钉 autobuild-2026-11-30-12-45）：latest 是滚动别名、日更标签只
#     保留约两周（实测仅剩 09-13~09-26 共 15 条），只有月末标签让 URL 与 digest 双双不可变（实测可
#     回溯到 autobuild-2024-10-31）；代价是内置版本落后于上游 latest，升级须人工换标签 + 换钉定值。
# [历史注] 早期形态为「有校验框架、未钉定仅告警后继续」（fail-open），因约 300MB 无校验二进制直接进
#   分发包而改为上方 fail-closed。Linux 两槽曾用 johnvansickle（只发 *.md5、无 SHA256，导致 --strict
#   长期红），2026-09-26 换源到 BtbN，代价是体积（linux64 150,998,508 B vs amd64-static 41,888,096 B；
#   linuxarm64 108,761,296 B）。上游 node 曾以 v24.22.0 替换 v24.21.0 触发四平台 SHA256 同时失配，
#   按上述官方通道重取后回填。2026-11-01 同型再现：v26.13.0（Lithium，2026-10-28 转 LTS）令首条
#   lts 从 Krypton 系漂走，四平台 node SHA256 又同时失配（CI 报的实际值与官方 SHASUMS256 逐位
#   一致，纯版本漂移而非完整性告警），再次按官方通道重取回填。
# [2026-12-06 重钉与 ffmpeg 9.1] 上游 v26.14.0（Lithium，2026-11-30）令首条 lts 再漂一版：CI 报的实际
#   哈希与官方 SHASUMS256.txt / .asc 明文本体逐位一致 → 纯版本漂移（第三次同型）。同批把内置 ffmpeg 抬到
#   9.1：BtbN 月末标签已改发 `-gpl-9.1.tar.xz`（9.0 资产消失，旧 glob 命中 0 个 → adopt 静默回退 8 月的
#   9.0.1 直链），gyan 滚动别名与 evermeet 版本化直链同步到 9.1，维持「三平台同代次」。
_PINNED_RUNTIME_SHA256: dict[str, dict[str, str]] = {
    # node 各段取值均来自 https://nodejs.org/dist/v26.14.0/SHASUMS256.txt（来源与复核方式见上方注释）
    "windows-x64": {
        # gyan.dev ffmpeg-release-essentials.zip.sha256（滚动别名，2026-12-06 实测对应 ffmpeg 9.1）
        "ffmpeg": "b9bbbb3acece000cbeec994f856649354e52c773807841e78908374b24d658fd",
        # node-v26.14.0-win-x64.zip（_download_nodejs 在 Windows 下取 .zip）
        "node": "3a86e25cddbf8d669289f91130c59ba6b0d4a0f4726a5a1d85f26ea50806920c",
    },
    "linux-x64": {
        # BtbN autobuild-2026-11-30-12-45 的 ffmpeg-n9.1-7-gb19b76de55-linux64-gpl-9.1.tar.xz
        # （api.github.com releases/tags/<标签> → assets[].digest，2026-12-06）
        "ffmpeg": "1baa4ab43583a6c9882e7c7e61ed3bf16f8f09254c9a4265d616c30fe1fdf173",
        # node-v26.14.0-linux-x64.tar.gz（非 .tar.xz：_download_nodejs 统一取 tar.gz）
        "node": "a7fa9204c3f21869de0e3e6658ad8fbd119ade99de373d5791c3b72a7f34341c",
    },
    "linux-arm64": {
        # 同一标签的 linuxarm64 资产；与上一条同一次取数（2026-12-06）
        "ffmpeg": "4d1269102e02fc809d6564c8c914b955e8210c7cda4a0ae6abaa8601a6388c0f",
        "node": "206121672327663b8b41d73a3a72bd412f4e5d336aad55cbdb3abe4af06787c7",
    },
    "macos-x64": {
        # evermeet 版本化直链 ffmpeg-9.1.zip：官方只给同名 .sig 的 GPG 签名，无 SHA256 → 走官方签名档
        "ffmpeg": OFFICIAL_SIGNATURE_PIN,
        "ffprobe": OFFICIAL_SIGNATURE_PIN,
        # node-v26.14.0-darwin-x64.tar.gz
        "node": "beb83702da2b17cef03a9b714ece776ccdc4cc424c21d6403e4f5d12d9a74ce8",
    },
    "macos-arm64": {
        # 与 macos-x64 同一份 evermeet 构建（上游不发布 arm64，见 _FFMPEG_DOWNLOAD_URLS 注释）：
        # 同一来源 → 同一档；两槽的取值必须保持相等（tests/test_build_exe.py 锁此项）
        "ffmpeg": OFFICIAL_SIGNATURE_PIN,
        "ffprobe": OFFICIAL_SIGNATURE_PIN,
        # node-v26.14.0-darwin-arm64.tar.gz
        "node": "1c65aaa7d4f1a86e3448f09c536ea45f6e23e2ef472390eee080e9a8deb9a1fe",
    },
}

_SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")
# 钉定指纹的形状关：与哈希同理，只看形状、不看语义。39 位/带空格/非十六进制一律算「没钉指纹」，
# 于是签名档不可能靠填个像样的字符串凑过判定（_is_pinned 的同类设计）。
_FINGERPRINT_PATTERN = re.compile(r"^[0-9a-f]{40}$")

# 命令行对「必须钉定」的显式覆盖：None = 沿用默认判定（CI 环境变量自动开启）。
# 由 main() 在解析参数后写入，_download_file 通过 require_pinned_hashes() 读取。
_REQUIRE_PINNED_OVERRIDE: bool | None = None

# 平台 → node dist 目录命名 / 本机架构归一（_download_nodejs 与运行时键共用同一份映射，
# 避免两处各自演化出「同一台机器两种键名」的漂移）
_NODE_PLATFORM_MAP = {"win32": "win", "darwin": "darwin", "linux": "linux"}
_NODE_ARCH_MAP = {"x86_64": "x64", "amd64": "x64", "arm64": "arm64", "aarch64": "arm64"}


# 当前机器对应的运行时键，如 "windows-x64"
def runtime_slot_key() -> str:
    os_tag = {"win32": "windows", "darwin": "macos"}.get(sys.platform, "linux")
    arch = _NODE_ARCH_MAP.get(platform.machine().lower(), "x64")
    return f"{os_tag}-{arch}"


# 解析 DLR_RUNTIME_SHA256（JSON）。接受三种形态并统一收敛为「槽位/文件名 → 哈希」：
#   ① {"ffmpeg": "...", "node": "..."}                          —— 扁平（只作用于当前运行时键）
#   ② {"windows-x64": {"ffmpeg": "..."}, "any": {...}}          —— 按运行时键分列（CI 主用法）
#   ③ {"node-v24.1.0-win-x64.zip": "..."}                       —— 按下载文件名（历史兼容）
def _env_pins() -> dict[str, str]:
    raw = os.environ.get("DLR_RUNTIME_SHA256", "").strip()
    if not raw:
        return {}
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        print("[build][warn] DLR_RUNTIME_SHA256 不是合法 JSON，已忽略")
        return {}
    if not isinstance(data, dict):
        print("[build][warn] DLR_RUNTIME_SHA256 应为 JSON 对象，已忽略")
        return {}
    current = runtime_slot_key()
    merged: dict[str, str] = {}
    for key, value in data.items():
        if isinstance(value, dict):
            # 分列形态：只取「本运行时键」与「any/*」两段，其它平台的钉定不参与判定
            if str(key) == current or str(key).lower() in ("any", "*"):
                merged.update({str(k): str(v) for k, v in value.items()})
        elif value is not None:
            merged[str(key)] = str(value)
    return {str(k): str(v).strip().lower() for k, v in merged.items()}


def _pinned_slots() -> dict[str, str]:
    # 合并内置钉定表（当前运行时键那一段）与环境变量覆盖（环境变量优先，便于 CI 注入）。
    # 在线来源层排在两者之后、且只在被显式开启时才动作（默认 off，见该节头注释）。
    # DLR_RUNTIME_SHA256 显式注入的槽位是**人工钉死**的值（复现构建/应急锁定的逃生门），在线值不得
    # 覆盖它——否则「注入精确哈希」会被当日最新值顶掉，可复现性名存实亡。冲突时按注入值判定并告警。
    merged = {str(k): str(v).strip().lower() for k, v in _PINNED_RUNTIME_SHA256.get(runtime_slot_key(), {}).items()}
    injected_pins = _env_pins()
    merged.update(injected_pins)
    _apply_online_pin_source(merged, fixed_slots=set(injected_pins))
    return merged


def _is_pinned(value: str) -> bool:
    # 「已钉定」的唯一判据是形状：64 位小写十六进制。占位标记、空串、截断值一律算未钉定，
    # 因此新增占位写法不需要改判定逻辑（也不可能靠「填个非空字符串」蒙过门禁）。
    return bool(_SHA256_PATTERN.fullmatch(value))


# ==================== 第 4 类完整性口径：源码可复现构建（W1） ====================

# 为什么需要第四类而不是「把 CI 自算哈希塞进 _PINNED_RUNTIME_SHA256」：CI 自源码构建的产物**没有上游
# 公布值**，而「把构建机算出的哈希当基线」正是钉定口径明令禁止的形态。本类把闸口从「产物哈希」换成
# 「输入可钉定 + 过程可追溯」，三件证据齐备才算满足：source_sha256（上游官方**源码 tarball** 的 SHA256）、
# recipe_sha256（configure 参数串的 SHA256，配方变即基线失效、逼后来的人重核）、provenance_ref（产出该
# 二进制的 workflow/attestation 引用，空 = 无过程证据）。两条硬防绕过要求：① 标记本身**绝不构成放行**；
# ② 声明为第 4 类的槽位**不得再走下载路径**（它的产物是构建出来的，走下载等于「换个标记拿免检」）。
SOURCE_BUILD_PROVENANCE = "SOURCE-BUILD-PROVENANCE"
SOURCE_BUILD_EVIDENCE_FIELDS: tuple[str, ...] = ("source_sha256", "recipe_sha256", "provenance_ref")

# {运行时键: {槽位: {证据字段: 值}}}。当前**为空**是刻意状态：本轮只落口径，路线 A 的构建步骤
# 尚未获批实施，没有真实证据可登记。空表 = 第 4 类一个都不满足 = --strict 照旧拦。
_SOURCE_BUILD_EVIDENCE: dict[str, dict[str, dict[str, str]]] = {}


def _source_build_evidence(key: str, slot: str) -> dict[str, str]:
    entry = _SOURCE_BUILD_EVIDENCE.get(key, {}).get(slot, {})
    return {field: str(entry.get(field, "")).strip() for field in SOURCE_BUILD_EVIDENCE_FIELDS}


def _is_source_build_marker(value: str) -> bool:
    # 比较一律大小写无关：_pinned_slots() 会把内置表与环境变量的取值统一 .strip().lower()，
    # 若按常量原样逐字比，注入进来的标记就永远认不出——等于第 4 类的拒下载判定形同虚设
    # （这条正是 tests/test_build_exe.py::test_env_injected_marker_also_refuses_download 抓出来的）。
    return value.strip().lower() == SOURCE_BUILD_PROVENANCE.lower()


def _is_source_build_satisfied(value: str, key: str, slot: str) -> bool:
    # 证据值同样要过形状关：「填个占位字符串凑数」与「空表 + warn 后继续」是同一族失效。
    if not _is_source_build_marker(value):
        return False
    evidence = _source_build_evidence(key, slot)
    if not evidence["provenance_ref"]:
        return False
    return bool(
        _SHA256_PATTERN.fullmatch(evidence["source_sha256"].lower())
        and _SHA256_PATTERN.fullmatch(evidence["recipe_sha256"].lower())
    )


def _is_signature_marker(value: str) -> bool:
    # 与 _is_source_build_marker 同理：比较一律大小写无关，否则 CI 经 DLR_RUNTIME_SHA256 注入的
    # 标记永远认不出（_pinned_slots() 会把取值统一 .strip().lower()）。
    return value.strip().lower() == OFFICIAL_SIGNATURE_PIN.lower()


def _is_signature_satisfied(value: str, key: str, slot: str) -> bool:
    # 标记本身**绝不构成放行**（与第 4 类同一条防线）：必须同时满足「该槽在 _RUNTIME_GPG_SIGNATURES
    # 里确有登记」且「登记的指纹过 40 位十六进制形状关」，否则「换个更容易填的标记」就成了绕闸通道。
    if not _is_signature_marker(value):
        return False
    entry = _RUNTIME_GPG_SIGNATURES.get(key, {}).get(slot)
    if entry is None:
        return False
    return bool(_FINGERPRINT_PATTERN.fullmatch(str(entry[1]).strip().lower()))


def _slot_is_gated(value: str, key: str, slot: str) -> bool:
    # 「这个槽位今天算不算被管住了」的**唯一**口径 = 已钉定的官方哈希 ∨ 证据齐备的第 4 类 ∨ 官方签名档。
    # scripts/check_runtime_pins.py 必须调本函数而不是自己判 _is_pinned，否则会出现两份判定、
    # 某一个析取项在某一侧被漏认（AGENTS「禁止并行事实源」同一条）。
    return (
        _is_pinned(value) or _is_source_build_satisfied(value, key, slot) or _is_signature_satisfied(value, key, slot)
    )


def _declares_source_build(value: str) -> bool:
    # 只看标记、不看证据：用于下载路径的处置——声明走第 4 类的槽位根本不该下载。
    return _is_source_build_marker(value)


# 发布路径是否要求「必须有钉定」。CI 默认开启（GITHUB_ACTIONS=true），本地默认关闭但会告警；
# 命令行 --require-pinned / --allow-unpinned 可显式覆盖两者。
def require_pinned_hashes() -> bool:
    if _REQUIRE_PINNED_OVERRIDE is not None:
        return _REQUIRE_PINNED_OVERRIDE
    return os.environ.get("GITHUB_ACTIONS", "").strip().lower() == "true"


# 未钉定时的处置：发布路径终止构建，本地路径打印实际哈希供人工核对官方值后再钉定。
def _unpinned_action(
    slot: str, dest: Path, desc: str, declared_source_build: bool = False, declared_signature: bool = False
) -> None:
    # declared_source_build 由调用方传入**已合并环境变量后的实际取值**（而不是只查内置表），
    # 否则「CI 用 DLR_RUNTIME_SHA256 注入第 4 类标记」这条通道会绕过下面的拒下载判定。
    key = runtime_slot_key()
    if declared_source_build:
        # 声明为第 4 类却走到下载：说明产物应由构建步骤产出而非从上游拉取。放行就等于「换个标记拿免检」，
        # 因此**两侧都终止**（不受 require_pinned_hashes 影响），并把证据要求原样打出来。
        raise SystemExit(
            f"[build][FATAL] {desc}（槽位 {key}/{slot}）声明为第 4 类 {SOURCE_BUILD_PROVENANCE}，"
            f"不该走下载路径。该类的满足条件 = {SOURCE_BUILD_EVIDENCE_FIELDS} 三件证据齐备且过形状关"
            f"（见 _SOURCE_BUILD_EVIDENCE）。已终止构建，未开始下载。"
        )
    if declared_signature:
        # 声明了官方签名档却没被认下，只可能是「该槽未在 _RUNTIME_GPG_SIGNATURES 登记」或「登记的指纹
        # 形状不符」两种原因。报错必须点名这两种，否则维护者会去核对一个本就不存在的「缺失的哈希」。
        msg = (
            f"{desc}（槽位 {key}/{slot}）声明为官方签名档 {OFFICIAL_SIGNATURE_PIN!r} 但未满足："
            f"需该槽在 _RUNTIME_GPG_SIGNATURES 有登记，且登记的指纹为 40 位十六进制"
        )
        if require_pinned_hashes():
            raise SystemExit(f"[build][FATAL] {msg}。已终止构建，未开始下载。")
        print(f"[build][warn] {msg}——本地构建继续，但**该产物不得用于发布**")
        return
    msg = f"{desc}（槽位 {key}/{slot}）未钉定 SHA256"
    if require_pinned_hashes():
        raise SystemExit(
            f"[build][FATAL] {msg}。发布路径为 fail-closed（--require-pinned / CI 默认开启）："
            f"请先从官方渠道核对并填入 build_exe.py 的 _PINNED_RUNTIME_SHA256"
            f"（当前为占位值 {UNVERIFIED_PIN!r} 视为未钉定），"
            f"或由 CI 注入 DLR_RUNTIME_SHA256；"
            f"上游确实不公布哈希时改走第 4 类（{SOURCE_BUILD_PROVENANCE} + 三件证据，见 W1）。已终止构建，未开始下载。"
        )
    print(f"[build][warn] {msg}——本地构建继续，但**该产物不得用于发布**")


# ==================== 官方 GPG 签名核验 ====================

# {运行时键: {槽位: (签名 URL, 完整公钥指纹)}}。SHA256 钉定只回答「下到的是不是先头核过的那一份」，
# 它**自身不带来源认证**——期望值与实际产物取自同一 HTTPS 通道，域名/CDN 被劫持时两者一起被换；
# 签名核验补的正是「这份产物确实由那把钥匙签出」，且公钥按**完整 40 位指纹**导入而不是 key id（只有 16 位，可碰撞、可仿冒）。
# 只登记**上游确实公布 detached 签名**的槽位：evermeet（macOS 两架构）为每份产物发布同名追加 `.sig`
# 的签名；gyan.dev / johnvansickle 实测不公布签名文件，**不得**为了「看起来全都验了」伪造配置。
# macOS 两槽的 _PINNED_RUNTIME_SHA256 取值即本表的官方签名档，「登记了签名」是**判据本体**：
# 本表缺某槽条目即由 _is_signature_satisfied 判未管住（--strict 红）。
# 指纹信任来源要知情：取自上游自己的页面/文档，属「同一通道带回来的钥匙」，强度等同 TOFU-of-key；
# 要再上一格需从第二渠道（密钥服务器上的签名网络 / 与维护者当面核对指纹）确认。
_RUNTIME_GPG_SIGNATURES: dict[str, dict[str, tuple[str, str]]] = {
    "macos-x64": {
        "ffmpeg": (
            "https://evermeet.ca/ffmpeg/ffmpeg-9.1.zip.sig",
            "20F6EA3E0CFD6B4C53447A73476C4B611A660874",
        ),
        # ffprobe 归档与 ffmpeg 归档同页同钥：实测两份 .sig 的签发者都是主钥
        # 20F6EA3E0CFD6B4C53447A73476C4B611A660874 名下的子钥 4E7BEC998E920EE1
        # （RSA-4096 / SHA-512，2026-09-18 签），_verify_gpg_artifact 按「主钥+子钥指纹集合」判归属，
        # 故沿用同一个已钉主钥指纹，不需要另立第 4 把钥匙。
        "ffprobe": (
            "https://evermeet.ca/ffmpeg/ffprobe-9.1.zip.sig",
            "20F6EA3E0CFD6B4C53447A73476C4B611A660874",
        ),
    },
    "macos-arm64": {
        # 与 macos-x64 同一份产物、同一把钥匙（见 _FFMPEG_DOWNLOAD_URLS 注释）
        "ffmpeg": (
            "https://evermeet.ca/ffmpeg/ffmpeg-9.1.zip.sig",
            "20F6EA3E0CFD6B4C53447A73476C4B611A660874",
        ),
        "ffprobe": (
            "https://evermeet.ca/ffmpeg/ffprobe-9.1.zip.sig",
            "20F6EA3E0CFD6B4C53447A73476C4B611A660874",
        ),
    },
}


def _run_gpg(args: list[str], timeout: int = 180) -> subprocess.CompletedProcess[bytes] | None:
    # 返回 None 表示「gpg 这个工具不可用」（未安装 / 超时 / 无法启动），调用方据此区分
    # 「工具缺失」与「验签失败」——后者无论本地还是发布路径都必须终止构建，前者只在发布路径终止。
    # 输出**一律按字节**返回且不开 text=True：--status-fd 的机器行是判定依据，而中文 Windows 上
    # locale 解码会让 subprocess 的 reader 线程抛 UnicodeDecodeError、把 stdout 变成 None
    # （AGENTS.md「探测子进程输出一律按字节比较」同源坑）。
    try:
        return subprocess.run(
            ["gpg", *args],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            timeout=timeout,
            check=False,
        )
    except OSError, subprocess.SubprocessError:
        return None


def _verify_official_signature(dest: Path, slot: str, desc: str) -> bool:
    # 未登记签名的槽位（gyan.dev 与 BtbN 均不公布 detached 签名文件）返回 False——跳过是显式状态，不是
    # 「静默通过」：--strict 仍会因该槽位未钉定而拦下发布。官方签名档槽位（macOS 两槽）以本函数为唯一
    # 完整性判据，故那里不可能走到「跳过」：_is_signature_satisfied 已要求该槽确有登记。
    # M-07（2026-10-30）：返回值改为 bool 并要求调用方接收——本地路径（非发布、非 strict）下
    # gpg 缺失/签名取不到时 _skip_or_fail 打「核验跳过」后回 False 不抛，调用方若不看返回值，
    # 控制流会继续落到「官方签名核验通过」的审计行，两行日志自相矛盾、审计线索失真。
    entry = _RUNTIME_GPG_SIGNATURES.get(runtime_slot_key(), {}).get(slot)
    if entry is None:
        return False
    sig_url, fingerprint = entry
    print(f"[build] 核验 {desc} 的官方 GPG 签名（指纹 {fingerprint[-16:]}）")
    # 签名文件只活在临时目录里：落到 target_dir 会被 make_zip 一起打进对外分发包。
    import tempfile

    with tempfile.TemporaryDirectory(prefix="dlr-gpg-") as tmp:
        return _verify_gpg_artifact(dest, Path(tmp) / "artifact.sig", sig_url, (fingerprint,), desc)


def _verify_gpg_artifact(
    dest: Path,
    sig_path: Path,
    sig_url: str,
    fingerprints: tuple[str, ...],
    desc: str,
    *,
    strict: bool = True,
    inline_document: bool = False,
) -> bool:
    # 判据一律来自 --status-fd 的机器行，而不是 gpg 的退出码：退出码 0 只说明「签名能被钥匙环里
    # 某把钥匙验通」，不核对签名者身份时，任意一把可导入的钥匙签过的产物都能蒙过去。
    # strict=True（默认）= 产物侧的唯一口径。
    # strict=False = 仅供**在线清单**复核用：那时「验不过」的处置是「不采用这份清单」，而不是终止构建——
    # 内置钉定表仍在，真正的 fail-closed 闸口在产物下载那一步（见 _unpinned_action）。
    # fingerprints 是**允许的签发钥匙集合**（40 位主钥指纹）：产物侧（_RUNTIME_GPG_SIGNATURES）传单元素，
    # 在线清单侧（node）传官方登记的多把发布钥匙——node 每次发版由不同 release manager 签名，单钥口径
    # 会把合法清单判成失败（2026-12-06 v26.14.0 由 Antoine du Hamel 签发，而表里只钉了 Richard Lau）。
    # 集合不是放宽：环内仍只导入集合内的钥匙，签名者必须落在「已导入那把钥匙的主钥/子钥集合」里。
    # 返回 True 只在「GOODSIG + VALIDSIG 且签名钥匙属于集合内某把钥匙」时成立，调用方不得用
    # 「没抛异常」代替本返回值（下面每一条早返回都是验签未成立）。

    def _skip_or_fail(msg: str, ci_hint: str) -> bool:
        # 「取不到签名文件」/「gpg 不可用」属工具或网络缺失：发布路径终止，本地路径留痕后跳过，
        # 两侧都不许出现「什么都没发生」的形态。
        if not strict:
            print(f"[build][warn] {desc} 在线清单验签无法进行，本次不参与判定——{msg}")
            return False
        if require_pinned_hashes():
            raise SystemExit(f"[build][FATAL] {desc} 签名核验失败——{msg}{ci_hint}")
        print(f"[build][warn] {desc} 签名核验跳过——{msg}；本地构建继续，产物不得发布")
        return False

    def _hard_fail(msg: str) -> bool:
        # 判据类失败（指纹不在环内 / BADSIG / 无 VALIDSIG）：**本地与发布路径都终止**，
        # 因为这类失败说的是「这份产物不可信」，而不是「这次没法验」。
        if not strict:
            print(f"[build][warn] {desc} 在线清单验签未通过，本次不参与判定——{msg}")
            return False
        raise SystemExit(f"[build][FATAL] {desc} {msg}")

    # 指纹集合为空 = 没有任何可比对的身份锚点，与「签名档未登记」同档，绝不降级放行。
    # 归一化放在两个分级处置函数定义之后：空集合要走 _hard_fail 的分级语义（在线清单层只告警不采用）。
    wanted = tuple(dict.fromkeys(item.strip().lower() for item in fingerprints if item.strip()))
    if not wanted:
        return _hard_fail("签名配置未登记任何 40 位主钥指纹，签名核验终止（不降级放行）")

    # 空 sig_url 必须在这里显式分流：urlopen("") 抛的是 **ValueError**（unknown url type）而不是 OSError，
    # 不分流就会穿透下面的 except、以未处理异常终止整个构建——既绕过 `_skip_or_fail` 的分级处置
    # （发布路径终止 / 本地路径留痕跳过），也让在线清单那一层（strict=False，「验不过就不采用这份清单」）
    # 变成「整条构建炸掉」。条目漏配 sig_url 属配置形态问题，判据与「取不到签名文件」同档，走同一条 _skip_or_fail。
    if not str(sig_url).strip():
        return _skip_or_fail(
            "签名配置条目缺 sig_url（签名文件 URL 为空，无从取签名）", "（发布路径 fail-closed，已终止构建）"
        )
    # 异常面扩到 ValueError/TypeError：malformed URL（含 scheme 缺失）与「条目里塞了非字符串」
    # 都属「这份签名配置本身不可用」，处置与网络失败一致，不得升级成构建崩溃。
    # 本处需要 as 绑定来打异常类型，故按 AGENTS.md 的例外写回带括号形态（PEP 758 无括号形式不支持 as）。
    try:
        with urllib.request.urlopen(sig_url, timeout=60) as resp:
            sig_path.write_bytes(resp.read())
    except (OSError, ValueError, TypeError) as e:
        return _skip_or_fail(
            f"取不到 {sig_url} 的签名文件：{type(e).__name__}: {e}", "（发布路径 fail-closed，已终止构建）"
        )

    if _run_gpg(["--batch", "--quiet", "--keyserver", "hkps://keys.openpgp.org", "--recv-keys", *wanted]) is None:
        return _skip_or_fail("gnupg 不可用（未安装或无法启动 gpg）", "；CI runner 需先装 gnupg")

    # 钉定的指纹必须是**导入成功的那把钥匙**的主钥指纹：用 --with-colons 的 fpr 记录核对，
    # 顺带拿到主钥 + 全部子钥的指纹集合（下面判签名者用）。集合内某把钥匙在钥匙服务器上取不到时
    # gpg 只是少列它、整体仍可验签——故判据是「至少落环一把」而不是「全部落环」：少一把钥匙只会
    # 让由它签出的清单回退内置表（fail-closed），不会让别的钥匙越权通过。
    listed = _run_gpg(["--batch", "--quiet", "--list-keys", "--with-colons", *wanted])
    key_fprs: set[bytes] = set()
    if listed is not None:
        key_fprs = {
            line.split(b":")[9].strip().lower()
            for line in (listed.stdout or b"").splitlines()
            if line.startswith(b"fpr:") and len(line.split(b":")) > 9
        }
    present = [item for item in wanted if item.encode("ascii") in key_fprs]
    if listed is None or not present:
        return _hard_fail(f"无法在钥匙环中确认指纹 {', '.join(wanted)}，签名核验终止（不降级放行）")

    # inline_document=True（clearsigned 清单，见 _PIN_SIG_CLEARTEXT）：签名与明文同在一份文件里，
    # 单文件验签——两文件式 `gpg --verify sig doc` 对 cleartext 输入会 NODATA（真链路预演实测），
    # 此形态下 dest 不参与命令，签名文档本体就是被验对象。
    verify_args = ["--verify", str(sig_path)] if inline_document else ["--verify", str(sig_path), str(dest)]
    checked = _run_gpg(["--batch", "--quiet", "--status-fd", "1", *verify_args])
    if checked is None:
        return _hard_fail("gpg --verify 无法执行，签名核验终止")
    status = checked.stdout or b""
    # 判据三条同时成立：GOODSIG + VALIDSIG（签名可被环内钥匙验通）、无 ERRSIG/BADSIG、
    # 且**实际签名的那把钥匙属于集合内某把已钉主钥的主钥/子钥集合**。
    # 最后一条为什么要用集合而不是逐字比钉定值：GnuPG 的 VALIDSIG 首字段报的是**签名子钥**
    # 指纹，若上游用子钥签名而这里硬比主钥指纹，就会把合法产物判成失败（假红比漏检更难排查）。
    lines = status.splitlines()
    good = any(line.startswith(b"[GNUPG:] GOODSIG ") for line in lines)
    bad = any(line.startswith(b"[GNUPG:] ERRSIG") or line.startswith(b"[GNUPG:] BADSIG") for line in lines)
    signer = {
        line.split()[2].lower() for line in lines if line.startswith(b"[GNUPG:] VALIDSIG ") and len(line.split()) >= 3
    }
    if not good or bad or not signer or not signer <= key_fprs:
        # status 仅用于把状态行原文打进报错供人看，不参与判定
        return _hard_fail(
            f"签名核验未通过（需 GOODSIG+VALIDSIG，且签名钥匙属于已钉定的 {len(wanted)} 把主钥之一）:\n"
            + status.decode("latin-1")
        )
    signer_text = "、".join(sorted(item.decode("ascii").upper() for item in signer))
    print(f"[build] {desc} GPG 签名核验通过（签发者 {signer_text}）")
    return True


# ==================== 运行时钉定的在线来源（默认关闭） ====================
#
# 为什么要有这一层：_PINNED_RUNTIME_SHA256 是「维护者在某时刻从官方渠道抄下来的带外基线」，强度来自
# 通道独立，代价是上游一发新版本就失配、且只能靠构建失败才发现。本层补的是「不必等构建失败就知道上游
# 换了版本」，但**不取代**那张表——两者的分工由下方信任档界定，内置表始终是唯一事实源。
#
# 三态开关（--pin-source / DLR_RUNTIME_PIN_SOURCE），默认 off：
#   off    完全只用内置表，一次网络请求都不发（引入本层前后的构建行为逐字相同）。
#   verify 拉取官方清单后**只与内置表比对**：一致 = 印证内置表仍有效；不一致 = 上游已发新值，发布路径
#          终止并提示「请把新值回填内置表」，本地路径告警且继续用内置表。永不把拉到的值写进期望值。
#   adopt  在线值升格为本次构建的判据。准入两条路（_pin_source_is_adoptable）：signed 档须清单验签
#          通过（钉定 40 位主钥指纹，如 node）；advisory 档须该槽**逐条登记** ADVISORY_ADOPT_ACK
#          放行标记（2026-11-01 用户批准，如 windows/linux ffmpeg——上游不发布签名，「动态取当日
#          官方值」只剩同源清单一条路）。未过门的槽位一律拒绝采用并回退内置表。
PIN_SOURCE_OFF = "off"
PIN_SOURCE_VERIFY = "verify"
PIN_SOURCE_ADOPT = "adopt"
_PIN_SOURCE_MODES: tuple[str, ...] = (PIN_SOURCE_OFF, PIN_SOURCE_VERIFY, PIN_SOURCE_ADOPT)

# 信任档：决定「拉到的这个哈希能不能当判据」。这条是整层的命门，判错了整层就退化成安全剧场。
#   signed —— 该清单**另有独立认证**：配套发布的分离 GPG 签名 + 本条目 fingerprint 里钉住的完整 40 位
#             主钥指纹。这一档天然可 adopt：判据是「这份清单由那把钥匙签出」，与「清单自己说什么」
#             无关——通道被劫持时，没有私钥的人签不出能过验签的清单。
#   advisory —— 清单与产物**同源同服务器**（gyan.dev 的 .sha256 就是它自己发的；api.github.com 的
#             digest 与产物同在 github.com）。中间人换掉 zip 的同时就把 .sha256 一起换了，于是
#             「拉清单 → 当期望值 → 比对产物」三步恒等通过。因此本档**默认只用于 verify 比对与提示**；
#             [2026-11-01 用户批准的例外] 仅当槽位在来源表里逐条登记下方 ADVISORY_ADOPT_ACK 放行
#             标记时才允许 adopt——那是一次有意识的供应链取舍（判据新鲜度 ⇄ 放弃带外认证），不许
#             全局开关，新槽位必须先经人工评估再登记。
PIN_TRUST_SIGNED = "signed"
PIN_TRUST_ADVISORY = "advisory"

# advisory 档 adopt 的显式放行标记（取值形态参考 OFFICIAL_SIGNATURE_PIN：一眼可辨、不可误填）。
# 未登记本标记的 advisory 槽位维持旧行为：verify 只比对、adopt 一律拒绝（_pin_source_is_adoptable）。
# 现登记槽位及理由：windows-x64 / linux-x64 / linux-arm64 的 ffmpeg——上游（gyan.dev / BtbN）不发布
# 任何 GPG 签名，「动态取当日官方值」只剩同源清单一条路；用户批准接受该降级，换取上游漂移不再打断
# 发布。静态表（_PINNED_RUNTIME_SHA256）退为回退基线：在线拉取失败时按内置值比对，该内置值仍是
# 带外基线，不随在线值漂移。
ADVISORY_ADOPT_ACK = "ADVISORY-ADOPT-ACKNOWLEDGED"

# 清单的解析形态（各上游公布的文档格式不同，但形状关只有 _SHA256_PATTERN 一个）：
#   raw      响应体就是哈希本身，形如 "<64hex>" 或 "<64hex>  <文件名>"（gyan.dev 的 .sha256）。
#   shasums  多行 "<64hex>  <文件名>"，按文件名取对应那一行（nodejs.org 的 SHASUMS256.txt）。
#   github   GitHub Release JSON，按 assets[].name 精确匹配后取该资产的 digest（"sha256:<64hex>"）。
#   github-monthly  GitHub releases **列表** JSON：解析「最新月末 autobuild 标签」，在该标签下按
#             asset_glob 选**最高稳定代次**的唯一资产，取它的 digest 与直链（代次不写死在 glob 里，
#             上游发新稳定代次自动跟进；同一代次多份仍拒绝，见 _parse_monthly_releases）。
#             与固定标签档（github）的差别在于 URL/资产名/摘要不再静态互证，而是**在同一次 API
#             响应里成套产出**、由解析时刻决定新鲜度（判据与下载直链必须取自同一次解析）。
_PIN_KIND_RAW = "raw"
_PIN_KIND_SHASUMS = "shasums"
_PIN_KIND_GITHUB = "github"
_PIN_KIND_GITHUB_MONTHLY = "github-monthly"

# 签名档的两种物理形态（决定验签命令形态与「判据值从哪份字节里取」，不得靠猜）：
#   clearsigned —— 签名文档**内嵌明文**（nodejs.org 的 SHASUMS256.txt.asc 即此形态）：单文件
#                  `gpg --verify <asc>` 验签，判据值必须从验签通过的那份文档本体里解析——明文清单
#                  与签名档分两次拉取、各自可被调包，从明文取值会让「签名覆盖 A、采纳 B」的缝隙
#                  常开；且两文件式 `gpg --verify sig doc` 对 cleartext 输入直接 NODATA（签名档里
#                  没有独立签名包可拆，2026-11-01 真链路预演实测）。
#   detached    —— 分离签名（evermeet 的 <artifact>.sig 即此形态）：两文件 `gpg --verify sig doc`，
#                  签名绑定到明文清单那份字节，值取自该明文（被签名覆盖的那份）。
_PIN_SIG_CLEARTEXT = "clearsigned"
_PIN_SIG_DETACHED = "detached"

# {运行时键: {槽位: {字段: 值}}}。**未登记的槽位一律跳过、不拉取**（evermeet 根本不公布哈希，macOS
# 两槽因此维持「官方签名档」这一档，不会被本层打扰）。
# url / sig_url 里的 {version} 由 _download_nodejs 解析出的**本次实际版本**代入：node 的下载点是从
# nodejs.org/dist/index.json 选出的最新 LTS，版本每次构建都可能不同，硬写某个版本会拉到别的版本的清单、
# 恒失配——且失配原因会被误读成「内置表填错了」。
# asset 只在 shasums / github 两档需要（清单里的文件名 / GitHub 资产名），留空时按本次下载文件名匹配。
# fingerprints 只在 signed 档需要（空白分隔的 40 位主钥指纹）：留空 / 任一项形状非法 = 未登记 =
# 该槽**不可 adopt**（见 _pin_fingerprint_set 与 _pin_source_is_adoptable），没钉住钥匙指纹的「signed」
# 等于没验。单钥时代该字段名为 fingerprint，2026-12-06 起改为集合以容纳 node 的多位 release manager。
_PIN_SOURCE_TABLE: dict[str, dict[str, dict[str, str]]] = {
    # "*" = 对所有运行时键生效，与 _env_pins() 接受 "any"/"*" 同一口径：node 的清单 URL 与平台
    # 无关（同一份 SHASUMS256.txt 里按文件名分列），写五遍只会埋下「改了四个忘了第五个」的漂移。
    "*": {
        "node": {
            "url": "https://nodejs.org/dist/{version}/SHASUMS256.txt",
            "sig_url": "https://nodejs.org/dist/{version}/SHASUMS256.txt.asc",
            # node 的 .asc 是内嵌明文的 cleartext 签名（非 detached）：验签形态与取值来源见
            # _PIN_SIG_CLEARTEXT 注释——本字段缺省按 detached 处理，两文件式对 node 必 NODATA。
            "sig_kind": _PIN_SIG_CLEARTEXT,
            "trust": PIN_TRUST_SIGNED,
            "kind": _PIN_KIND_SHASUMS,
            # Node.js 发布钥匙的**完整 40 位主钥指纹集合**（2026-12-06 扩充为官方在位全量）。
            # 为什么从单钥改成集合：node 每次发版由不同 release manager 签名（v26.13.0 是 Richard Lau
            # C82FA3AE…，v26.14.0 是 Antoine du Hamel 5BE8A3F6…），单钥口径令 adopt 在上游换人签发时
            # 必然 ERRSIG/NO_PUBKEY 回退，等于「动态判据」每逢换人就失效一次。
            # 取值来源只有一个：nodejs/node 官方 README「Release keys」段的 **Primary GPG keys for
            # Node.js Releasers** 全量（2026-12-06 实测 8 把），逐项为完整 40 位主钥指纹；核对通道
            # ① 该段明文；② keys.openpgp.org 按指纹 recv 后 --list-keys 的 fpr 行——即构建期取钥通道。
            # 集合不是放宽判定：验签仍须 GOODSIG+VALIDSIG，且签名者必须落在集合内已导入钥匙的主钥/
            # 子钥集合里；新增/更换签发钥匙须人工重核官方 README 后改这一处，不得按「让本次过」回填。
            # 取数读数记 docs/agent-reference/measured-evidence.md（2026-12-06 节）。
            "fingerprints": (
                "5BE8A3F6C8A5C01D106C0AD820B1A390B168D356 "  # Antoine du Hamel（v26.14.0 签发者）
                "DD792F5973C6DE52C432CBDAC77ABFA00DDBF2B7 "  # Juan José Arboleda
                "CC68F5A3106FF448322E48ED27F5E38D5B0A215F "  # Marco Ippolito
                "890C08DB8579162FEE0DF9DB8BEAB4DFCF555EF4 "  # Rafael Gonzaga
                "C82FA3AE1CBEDC6BE46B9360C43CEC45C17AB93C "  # Richard Lau（v26.13.0 签发者）
                "108F52B48DB57BB0CC439B2997B01419BD92F80A "  # Ruy Adorno
                "655F3B5C1FB3FA8D1A0CA6BDE4A7D232B936D2FD "  # Stewart X Addison
                "A363A499291CBBC940DD62E41F10027AF002F8B0"  # Ulises Gascón
            ),
            # asset 模板由 _format_pin_url 代入本次解析出的下载文件名（文件名含版本与平台，硬写会漂移）。
            "asset": "{filename}",
        },
    },
    "windows-x64": {
        "ffmpeg": {
            # gyan.dev 的滚动别名 .sha256（实测 303 重定向到 packages/ 下的版本化同名 .sha256，
            # 两端点同源同值）；下载侧的 ffmpeg-release-essentials.zip 滚动别名与它一起滚动，判据与
            # 产物始终指向同一版本。清单与产物同源（advisory），2026-11-01 用户批准显式放行 adopt。
            "url": "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip.sha256",
            "trust": PIN_TRUST_ADVISORY,
            "kind": _PIN_KIND_RAW,
            "adopt_ack": ADVISORY_ADOPT_ACK,
        },
    },
    "linux-x64": {
        "ffmpeg": {
            # releases **列表**接口（一次请求给出全部标签与资产；实测月末标签长期保留、最新一页必含）。
            # 刻意不用 releases/latest：那是滚动别名，同名资产被上游重传即换字节——月末解析档要的
            # 正是「标签不可变 + 判据新鲜」的组合，见 _parse_monthly_releases。
            "url": "https://api.github.com/repos/BtbN/FFmpeg-Builds/releases?per_page=100",
            "trust": PIN_TRUST_ADVISORY,
            "kind": _PIN_KIND_GITHUB_MONTHLY,
            # 月末标签下的资产名内嵌版本与 commit hash（如 ffmpeg-n9.1-7-gb19b76de55-…）。glob **不写死代次**：
            # `-gpl-[0-9]*` 只要求 `-gpl-` 后紧跟数字，天然排除 `-gpl-shared-9.1`（多一段 shared）与
            # `ffmpeg-N-…-gpl.tar.xz`（夜间构建，gpl 后无版本）；代次的取舍交给 _parse_monthly_releases
            # 的「最高稳定代次」规则。这样上游把 9.1 换成 9.2/10.0 时无需改表（2026-12-06 实况：写死 9.0
            # 的旧 glob 在上游只发 9.1 后命中 0 个，adopt 静默回退旧直链）。
            "asset_glob": "ffmpeg-n*-linux64-gpl-[0-9]*.tar.xz",
            "adopt_ack": ADVISORY_ADOPT_ACK,
        },
    },
    "linux-arm64": {
        "ffmpeg": {
            # 与 linux-x64 同一列表端点；glob 按 arm64 资产后缀区分（实测资产名 linuxarm64）。
            "url": "https://api.github.com/repos/BtbN/FFmpeg-Builds/releases?per_page=100",
            "trust": PIN_TRUST_ADVISORY,
            "kind": _PIN_KIND_GITHUB_MONTHLY,
            "asset_glob": "ffmpeg-n*-linuxarm64-gpl-[0-9]*.tar.xz",
            "adopt_ack": ADVISORY_ADOPT_ACK,
        },
    },
}

# --pin-source 的显式覆盖（None = 沿用环境变量/默认），与 _REQUIRE_PINNED_OVERRIDE 同一手法。
_PIN_SOURCE_OVERRIDE: str | None = None

# 进程内缓存：(运行时键, 槽位) → (取数时刻, 已过形状关的在线值)。_pinned_slots() 每次下载都要跑一遍、
# 同一槽位一轮构建里被问多次，对同一清单反复请求既慢又容易被上游限流。**只缓存成功值**：一次超时不该
# 把整轮构建的在线核对钉死在「拉不到」上——失败路径保持可重试，代价只是多一次请求（清单只有几 KB）。
_PIN_ONLINE_CACHE: dict[tuple[str, str], tuple[float, str]] = {}

# 本次构建每个槽位**实际按哪一份值校验**（(运行时键, 槽位) → 短说明）。只用于日志与失败报文：
# 上游漂移时最常见的问题是「到底是内置表还是在线值在起作用」，把来源写进校验行与 FATAL 报文，
# 排障不必再从整段构建日志里倒推。不参与任何判定，也不跨进程保留。
_PIN_DECISION: dict[tuple[str, str], str] = {}

# _download_nodejs 解析出的本次版本与下载文件名：node 清单 URL 的 {version} 与 shasums 的
# 文件名匹配都靠它。置空 = 还没解析，此时含占位符的清单一律跳过（不拼残缺 URL）。
_NODE_RESOLVED_VERSION = ""
_NODE_RESOLVED_FILENAME = ""


def pin_source_mode() -> str:
    # 优先级：命令行 > 环境变量 > off。未识别的环境值明确告警后按 off，**绝不猜成别的档**
    # （"verfiy" 这类拼写错误若被当成 verify，等于在维护者不知情时打开了联网路径）。
    if _PIN_SOURCE_OVERRIDE is not None:
        return _PIN_SOURCE_OVERRIDE
    raw = os.environ.get("DLR_RUNTIME_PIN_SOURCE", "").strip().lower()
    if not raw:
        return PIN_SOURCE_OFF
    if raw not in _PIN_SOURCE_MODES:
        print(f"[build][warn] DLR_RUNTIME_PIN_SOURCE={raw!r} 不是 {_PIN_SOURCE_MODES} 之一，按 {PIN_SOURCE_OFF} 处理")
        return PIN_SOURCE_OFF
    return raw


def _pin_env_float(name: str, default: float) -> float:
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    try:
        value = float(raw)
    except ValueError:
        print(f"[build][warn] {name}={raw!r} 不是数字，按默认 {default} 处理")
        return default
    return value if value >= 0 else default


def _pin_cache_ttl() -> float:
    # 默认 24h：一轮构建远短于此，故进程内缓存实际只在「同一进程多次问同一槽位」时生效。
    # 设 0 = 每次都重取（排查「上游刚发新版」时有用）；设很大 = 全程只拉一次。
    return _pin_env_float("DLR_PIN_CACHE_TTL", 86400.0)


def _pin_fetch_timeout() -> float:
    # 清单都是几 KB 的文档，超时给得比产物下载（180s）短得多：在线核对不该拖慢构建。
    return _pin_env_float("DLR_PIN_FETCH_TIMEOUT", 30.0)


def _pin_resolved_node() -> tuple[str, str]:
    # 本次构建解析出的 (node 版本, 下载文件名)；未解析时两个都是空串。
    return _NODE_RESOLVED_VERSION, _NODE_RESOLVED_FILENAME


def _format_pin_url(template: str, slot: str) -> str:
    # 代入 {version} / {filename}；模板里没有占位符就原样返回。返回空串 = 无法代入。
    if "{" not in template:
        return template
    version, filename = _pin_resolved_node()
    if "{version}" in template and not version:
        # 明确跳过而不是拼出 https://nodejs.org/dist//SHASUMS256.txt 这种残缺 URL：
        # 它恒 404，而报错会指向「上游挂了」，把真正的原因（版本还没解析）藏起来。
        print(f"[build][warn] 槽位 {slot} 的在线清单需要 {{version}}，但本次构建尚未解析 node 版本，跳过在线拉取")
        return ""
    if "{filename}" in template and not filename:
        print(f"[build][warn] 槽位 {slot} 的在线清单需要 {{filename}}，但本次构建尚未解析 node 文件名，跳过在线拉取")
        return ""
    return template.replace("{version}", version).replace("{filename}", filename)


def _parse_online_sha256(payload: str, kind: str, asset: str) -> str:
    # 从上游清单里抠哈希。**唯一出口**：要么 64 位小写十六进制，要么空串。
    # 空响应体 / HTML 错误页 / 截断值 / 非 sha256 的算法前缀一律落空串——形状关永远只有
    # _SHA256_PATTERN 一处，与「已钉定」的判定同口径（本项目对钉定值的定义就只有这一个形状）。
    token = ""
    if kind == _PIN_KIND_RAW:
        parts = payload.split()
        token = parts[0] if parts else ""
    elif kind == _PIN_KIND_SHASUMS:
        for line in payload.splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[1].strip() == asset:
                token = parts[0]
                break
    elif kind == _PIN_KIND_GITHUB:
        try:
            data: Any = json.loads(payload)
        except json.JSONDecodeError:
            return ""
        assets = data.get("assets") if isinstance(data, dict) else None
        if isinstance(assets, list):
            for item in assets:
                if isinstance(item, dict) and str(item.get("name", "")) == asset:
                    token = str(item.get("digest", ""))
                    break
    else:
        # 未知 kind = 配置写错。**不猜格式**：猜错就会把 HTML 页面里的某段文本当成哈希。
        return ""
    token = token.strip().lower()
    if token.startswith("sha256:"):  # GitHub 资产 digest 的前缀形态
        token = token[len("sha256:") :]
    return token if _SHA256_PATTERN.fullmatch(token) else ""


def _pin_fingerprint_set(entry: dict[str, str]) -> tuple[str, ...]:
    # signed 档登记的是**允许签发钥匙集合**（`fingerprints`，空白分隔的 40 位主钥指纹）。
    # 形状关与单钥时代同一条判据：任何一个 token 不是 40 位十六进制即整条判空——只取合法 token
    # 会让「拼错一把钥匙」静默变成「少钉一把」，与「填个像样字符串就放行」是同一族失效。
    tokens = entry.get("fingerprints", "").split()
    if not tokens or any(not _FINGERPRINT_PATTERN.fullmatch(token.lower()) for token in tokens):
        return ()
    return tuple(dict.fromkeys(token.lower() for token in tokens))


def _pin_source_is_adoptable(entry: dict[str, str]) -> bool:
    # adopt 的准入门，两条互斥路径：
    #   signed   —— 指纹集合必须已登记且逐项过形状关（见 _pin_fingerprint_set）。尤其集合为空时：
    #               没钉住钥匙就说「走签名档」，等于把验签这一步省掉，adopt 会退化成「同源清单做什么
    #               就是什么」——正是 PIN_TRUST_ADVISORY 注释里点名的失效形态。
    #   advisory —— 仅当该槽**逐条登记**了 ADVISORY_ADOPT_ACK 放行标记（2026-11-01 用户批准的
    #               供应链取舍，理由与登记槽位见该常量注释）。未登记即维持旧行为：永不采纳。
    trust = entry.get("trust", "")
    if trust == PIN_TRUST_SIGNED:
        return bool(_pin_fingerprint_set(entry))
    if trust == PIN_TRUST_ADVISORY:
        return entry.get("adopt_ack", "").strip() == ADVISORY_ADOPT_ACK
    return False


# 在线钉定清单的运行时主机门（纵深防御）：来源表是硬编码常量、不经任何用户输入，这道门拦的是
# 「表被改坏/被注入内网或云元数据地址后构建机照拉不误」的形态（2026-11-01 Mimosa SSRF 提示采纳）。
# 只认 https + 白名单主机；tests/test_build_exe.py::_ALLOWED_HOSTS 是同源静态锁，新增主机两处同改。
_PIN_SOURCE_ALLOWED_HOSTS = frozenset({"www.gyan.dev", "evermeet.ca", "github.com", "api.github.com", "nodejs.org"})


def _pin_source_url_allowed(url: str) -> bool:
    # urlsplit 而非字符串切分：hostname 已剥掉端口与 userinfo（防 user@evil.com 类形态），
    # 解析失败（非 https / 畸形）一律 False。from-import 而非经 build_exe.urllib 属性访问：
    # 测试会把 build_exe.urllib 整体换成桩，主机门作为纯函数必须照常工作。
    try:
        parts = urlsplit(url)
    except ValueError:
        return False
    if parts.scheme != "https" or not parts.hostname:
        return False
    return parts.hostname.lower() in _PIN_SOURCE_ALLOWED_HOSTS


# 月末解析产物暂存：<（运行时键, 槽位）> → {"tag","asset","digest","url"}。判据 digest 进 _PIN_ONLINE_CACHE，
# 下载直链进本表；两者来自**同一次** API 响应（见 _fetch_online_pin 的 monthly 分支），_ffmpeg_source_url
# 据此把下载直链换成本次解析出的那份资产——判据是 A 标签的 digest、下载却走内置直链 = 恒失配的假红。
_MONTHLY_RESOLVED: dict[tuple[str, str], dict[str, str]] = {}

# 月末 autobuild 标签的形状关：autobuild-YYYY-MM-DD-HH-MM，日期与月份实际末日相等才入选（闰年由
# calendar.monthrange 处理）；「latest」「日更标签」在 fullmatch 处被整体排除——滚动别名重传即换字节，
# 会让同一构建的判据与产物脱钩，月末标签实测 URL 与 digest 双双不可变（可回溯到 2024-10-31）。
_MONTHLY_TAG_PATTERN = re.compile(r"^autobuild-(\d{4})-(\d{2})-(\d{2})-\d{2}-\d{2}$")
# 资产名尾部的稳定代次（`…-gpl-9.1.tar.xz` / `…-gpl-8.1.tar.xz`）。**只认紧跟在 `-gpl-` 后的数字**：
# shared 变体（`-gpl-shared-9.1.tar.xz`）与夜间构建（`-gpl.tar.xz`）因此天然落空，不会被当成候选。
# 代次用 tuple[int, ...] 比较，(10, 0) > (9, 1) 成立，不依赖字符串序。
_MONTHLY_ASSET_VERSION_PATTERN = re.compile(r"-gpl-(?P<version>\d+(?:\.\d+)*)\.tar\.xz$")


def _monthly_asset_version(name: str) -> tuple[int, ...]:
    # 解析资产名里的稳定代次；不是「-gpl-<数字>」收尾的一律返回空元组（由调用方按「glob 太宽」拒绝）。
    matched = _MONTHLY_ASSET_VERSION_PATTERN.search(name)
    if not matched:
        return ()
    return tuple(int(part) for part in matched.group("version").split("."))


def _parse_monthly_releases(raw_text: str, glob: str, slot: str) -> dict[str, str] | None:
    # 月末解析（**纯解析、无网络**）：从 releases 列表 JSON 里选最新月末标签 → 在该标签内选**最高稳定代次**
    # 的唯一资产 → 取 digest/直链。任何一步不成即 None，由调用方按「本次不参与判定」处置并回退内置表——
    # 解析失败属于「回退档接管」，与「产物完整性存疑必须终止」是两类事。
    # 为什么按「最高代次」而不是「锁定某个代次」：上游把 9.0 换成 9.1 时旧 glob 命中 0 个，adopt 会
    # 静默回退到旧直链（2026-12-06 实况）。代次不写死在 glob 里，上游发新稳定代次即可自动跟进；
    # 同一代次出现多份（复建/多 commit）时仍拒绝——那种歧义无法用「更高」消解，宁可回退也不猜。
    if not glob:
        print(f"[build][warn] 槽位 {slot} 的月末解析条目缺 asset_glob 配置，本次不参与判定")
        return None
    try:
        releases = json.loads(raw_text)
    except json.JSONDecodeError as e:
        print(f"[build][warn] 槽位 {slot} 月末标签列表不是合法 JSON（{e}），本次不参与判定")
        return None
    if not isinstance(releases, list):
        print(f"[build][warn] 槽位 {slot} 月末标签列表响应不是 JSON 数组，本次不参与判定")
        return None
    # 只信任标签自身的日期形状并按 (年, 月, 日) 排序，不依赖 API 的排序约定。
    monthend: list[tuple[int, int, int, str, dict[str, Any]]] = []
    for rel in releases:
        if not isinstance(rel, dict):
            continue
        matched = _MONTHLY_TAG_PATTERN.fullmatch(str(rel.get("tag_name", "")))
        if not matched:
            continue
        year, month, day = int(matched.group(1)), int(matched.group(2)), int(matched.group(3))
        if day == calendar.monthrange(year, month)[1]:
            monthend.append((year, month, day, str(rel.get("tag_name", "")), rel))
    if not monthend:
        print(f"[build][warn] 槽位 {slot} 在标签列表里未找到月末 autobuild 标签，本次不参与判定")
        return None
    monthend.sort(key=lambda item: item[:3], reverse=True)
    tag, release = monthend[0][3], monthend[0][4]
    # 资产按形态匹配后选**最高稳定代次**：0 个说明标签内容变了；命中的资产名不带 `-gpl-<代次>` 后缀
    # 说明 glob 放得太宽；同一代次多份说明无法消解歧义——三种都宁可回退也不猜（猜错一次就把「判据」
    # 钉到别的资产上）。
    candidates = [
        asset
        for asset in release.get("assets", [])
        if isinstance(asset, dict) and fnmatch.fnmatchcase(str(asset.get("name", "")), glob)
    ]
    if not candidates:
        print(f"[build][warn] 槽位 {slot} 在 {tag} 下按 {glob} 匹配到 0 个资产，本次不参与判定")
        return None
    ranked: dict[tuple[int, ...], list[dict[str, Any]]] = {}
    unversioned: list[str] = []
    for asset in candidates:
        asset_name = str(asset.get("name", ""))
        version = _monthly_asset_version(asset_name)
        if not version:
            unversioned.append(asset_name)
            continue
        ranked.setdefault(version, []).append(asset)
    if unversioned:
        print(
            f"[build][warn] 槽位 {slot} 在 {tag} 下命中了不带稳定代次后缀的资产 {unversioned[:3]}"
            f"（共 {len(unversioned)} 个），glob 过宽，本次不参与判定"
        )
        return None
    generation = max(ranked)
    selected = ranked[generation]
    if len(selected) != 1:
        print(
            f"[build][warn] 槽位 {slot} 在 {tag} 下代次 {'.'.join(map(str, generation))} 命中 "
            f"{len(selected)} 个资产（同一代次多份，无法消歧），本次不参与判定"
        )
        return None
    name = str(selected[0].get("name", ""))
    download_url = str(selected[0].get("browser_download_url", ""))
    digest = str(selected[0].get("digest", ""))
    if digest.startswith("sha256:"):  # GitHub 资产 digest 的前缀形态，与 _parse_online_sha256 同口径
        digest = digest[len("sha256:") :]
    if not (_SHA256_PATTERN.fullmatch(digest) and name and download_url.startswith("https://")):
        print(f"[build][warn] 槽位 {slot} 的月末资产字段不齐（digest/名称/直链任一非法），本次不参与判定")
        return None
    if not _pin_source_url_allowed(download_url):
        # 下载直链的主机也过同一道门：直链与清单虽同源（advisory），主机面仍不得漂出允许清单。
        print(f"[build][warn] 槽位 {slot} 的月末直链主机不在允许清单内（{download_url}），本次不参与判定")
        return None
    resolved = {"tag": tag, "asset": name, "digest": digest, "url": download_url}
    print(
        f"[build] 槽位 {slot} 月末解析：{tag} / {name}"
        f"（代次 {'.'.join(map(str, generation))}，候选 {len(candidates)} 个取最高，digest {digest[:12]}…）"
    )
    return resolved


def _fetch_online_pin(entry: dict[str, str], slot: str) -> str:
    # 拉一份官方清单并返回其中的哈希；任何一步不成就返回空串（调用方据此回退内置表）。
    if not entry:
        return ""
    url = _format_pin_url(entry.get("url", ""), slot)
    asset_tpl = entry.get("asset", "")
    asset = _format_pin_url(asset_tpl, slot)
    if not url or (asset_tpl and not asset):
        return ""
    if not _pin_source_url_allowed(url):
        # 在线层唯一的取数咽喉：清单 URL 未过 https/主机白名单 = 表被改坏/被注入，按「本次不参与
        # 判定」处置并回退内置表（与拉取失败同档，不终止构建——配置错误不是完整性告警）。
        print(f"[build][warn] 槽位 {slot} 的在线清单 URL 未过 https/主机白名单（{url}），本次不参与判定")
        return ""
    try:
        with urllib.request.urlopen(url, timeout=_pin_fetch_timeout()) as resp:
            raw = resp.read()
    # 加括号是 PEP 758 的硬性要求（无括号形式不能带 `as` 绑定），即本仓「需要 as 绑定时回退加括号」约定的适用处。
    except (OSError, ValueError) as e:
        # 超时 / DNS / TLS / 4xx-5xx 都归到「本次拉不到」：URLError 与 HTTPError 都是 OSError
        # 子类，故这一条足以覆盖全部网络侧失败，不需要再列 http.client 的异常类型。
        print(f"[build][warn] 槽位 {slot} 在线清单拉取失败（{type(e).__name__}: {e}），本次不参与判定")
        return ""
    if entry.get("kind", "") == _PIN_KIND_GITHUB_MONTHLY:
        # 月末解析档：digest 与下载直链在同一次响应里成套产出。判据 digest 走本函数返回值，
        # 直链暂存 _MONTHLY_RESOLVED 供 _ffmpeg_source_url 取用——两边必须同源（同一次响应），
        # 判据是 A 标签的 digest、下载却走内置直链 = 恒失配的假红。advisory 档无签名可验，能否
        # adopt 由 _apply_online_pin_source 的 _pin_source_is_adoptable 标记门决定，本层只负责取值。
        resolved = _parse_monthly_releases(raw.decode("utf-8", errors="replace"), entry.get("asset_glob", ""), slot)
        if resolved is not None:
            _MONTHLY_RESOLVED[(runtime_slot_key(), slot)] = resolved
            return resolved["digest"]
        return ""
    value = _parse_online_sha256(raw.decode("utf-8", errors="replace"), entry.get("kind", ""), asset)
    if not value:
        print(f"[build][warn] 槽位 {slot} 在线清单未解析出 64 位十六进制值（来源 {url}），本次不参与判定")
        return ""
    if entry.get("trust", "") == PIN_TRUST_SIGNED:
        # signed 档：值可用与否取决于**清单本身的验签结果**，而不是它长得像不像哈希。
        if not _pin_source_is_adoptable(entry):
            print(
                f"[build][warn] 槽位 {slot} 声明为 {PIN_TRUST_SIGNED} 档但未登记 40 位主钥指纹，"
                f"不采用在线值（没钉住钥匙的「签名档」等于没验）"
            )
            return ""
        import tempfile

        with tempfile.TemporaryDirectory(prefix="dlr-pinman-") as tmp:
            document = Path(tmp) / "manifest"
            document.write_bytes(raw)
            sig_path = Path(tmp) / "manifest.sig"
            desc = f"在线清单 {slot}"
            # 判据与产物侧**同一份**（_verify_gpg_artifact），本层不自造第二套验签口径；
            # strict=False 的语义见该函数：这里是「不采用」，不是「终止构建」。
            # clearsigned 档：签名与明文在同一份文件 → 单文件验签，且**判据值必须重新从签名文档
            # 本体里解析**——上面的 value 来自明文清单那份字节，而明文与签名档是两次独立拉取、
            # 各自可被调包；只有从验签通过的那份字节里取值，「签名覆盖什么就采纳什么」才成立。
            inline = entry.get("sig_kind", _PIN_SIG_DETACHED) == _PIN_SIG_CLEARTEXT
            ok = _verify_gpg_artifact(
                document,
                sig_path,
                _format_pin_url(entry.get("sig_url", ""), slot),
                _pin_fingerprint_set(entry),
                desc,
                strict=False,
                inline_document=inline,
            )
            if not ok:
                return ""
            if inline:
                value = _parse_online_sha256(
                    sig_path.read_text(encoding="utf-8", errors="replace"), entry.get("kind", ""), asset
                )
                if not value:
                    print(
                        f"[build][warn] 槽位 {slot} 验签通过的签名文档里未解析出 64 位十六进制值"
                        f"（asset {asset}），本次不参与判定"
                    )
                    return ""
    return value


def _online_pin_entry(slot: str) -> dict[str, str]:
    # 键的优先级与 _env_pins() 同口径：先查本运行时键那一段，再查通配段 "*"。
    per_key = _PIN_SOURCE_TABLE.get(runtime_slot_key(), {})
    if slot in per_key:
        return per_key[slot]
    return _PIN_SOURCE_TABLE.get("*", {}).get(slot, {})


def _online_pin(slot: str) -> str:
    # 带缓存的在线值；取不到返回空串。进程内缓存的意义见 _PIN_ONLINE_CACHE 注释。
    key = runtime_slot_key()
    cached = _PIN_ONLINE_CACHE.get((key, slot))
    if cached is not None and (time.monotonic() - cached[0]) < _pin_cache_ttl():
        return cached[1]
    value = _fetch_online_pin(_online_pin_entry(slot), slot)
    if value:
        _PIN_ONLINE_CACHE[(key, slot)] = (time.monotonic(), value)
    return value


def _apply_online_pin_source(merged: dict[str, str], *, fixed_slots: set[str] | None = None) -> None:
    # 在线来源层的落点（默认 off，语义见本节头注释）。**只增不改**：在线值要么被采纳、要么只用于
    # 比对与提示；内置表与 DLR_RUNTIME_SHA256 已经给出的值永不被在线值静默覆盖——否则上游一次
    # 重传就能改写判据，钉定也就不再是一条独立的证据。
    # fixed_slots = 由 DLR_RUNTIME_SHA256 显式注入的槽位：那是操作者钉死的复现基线，在线值只用于
    # 告警、绝不覆盖（想跟随上游就别注入该槽）。
    fixed = fixed_slots or set()
    mode = pin_source_mode()
    if mode == PIN_SOURCE_OFF:
        return
    key = runtime_slot_key()
    for slot in runtime_slots_for(key):
        entry = _online_pin_entry(slot)
        if not entry:
            continue  # 该槽没有可拉的官方清单（evermeet 不公布哈希），维持它原有的满足方式
        online = _online_pin(slot)
        if not online:
            _PIN_DECISION[(key, slot)] = "内置钉定表（在线清单未参与判定）"
            continue  # 拉取失败 / 形状非法已在 _fetch_online_pin 里说明，此处不重复打印
        pinned = merged.get(slot, "")
        if not pinned:
            # 内置表这一槽本来就空：在线值只作提示。放行与否仍由 _download_file 的既有闸口决定
            # （那个闸口按 require_pinned_hashes() 决定终止还是告警），本层不抢它的判定。
            _PIN_DECISION[(key, slot)] = "内置表未钉定（在线值仅供核对）"
            print(f"[build][warn] 槽位 {key}/{slot} 内置表未钉定，在线清单值 {online} 仅供人工核对，不参与判定")
            continue
        if slot in fixed:
            _PIN_DECISION[(key, slot)] = "DLR_RUNTIME_SHA256（人工注入，在线值不覆盖）"
            if online != pinned:
                print(
                    f"[build][warn] 槽位 {key}/{slot} 在线清单与人工注入值不一致（注入 {pinned[:12]}…、"
                    f"在线 {online[:12]}…）；按注入值判定——复现构建优先于跟随上游"
                )
            else:
                print(f"[build] 槽位 {key}/{slot} 在线清单与人工注入值一致（{online[:12]}…）")
            continue
        if online == pinned:
            _PIN_DECISION[(key, slot)] = "内置表（在线清单与之一致）"
            print(f"[build] 槽位 {key}/{slot} 在线清单与内置钉定一致（{online[:12]}…）")
            continue
        # 走到这里 = 上游清单与内置表不一致，即上游已发新版本（或内置值需要重新核对）。
        if mode == PIN_SOURCE_VERIFY:
            # verify 档**绝不写入**：把它写进期望值就等于跳过「人工回填内置表」这道闸口，
            # 而那道闸口同时也是「发布前重新确认版本代次 / 体积 / 冒烟」的触发点。
            _PIN_DECISION[(key, slot)] = "内置表（verify 档：在线值仅比对）"
            shown = pinned if pinned else UNVERIFIED_PIN
            msg = (
                f"槽位 {key}/{slot} 的上游清单与内置钉定表不一致：内置 {shown}、在线 {online}。"
                f"请核对后回填 build_exe.py 的 _PINNED_RUNTIME_SHA256"
            )
            if require_pinned_hashes():
                raise SystemExit(f"[build][FATAL] {msg}。发布路径为 fail-closed，已终止构建，未开始下载。")
            print(f"[build][warn] {msg}——本地构建继续用内置值，但**该产物不得用于发布**")
            continue
        if not _pin_source_is_adoptable(entry):
            # advisory 档：清单与产物同源同服务器，把它当判据等于把钉定降级成 TOFU——除非该槽
            # 已逐条登记 ADVISORY_ADOPT_ACK 放行标记（那是一次经用户批准的有意识取舍）。
            _PIN_DECISION[(key, slot)] = "内置表（advisory 档未登记放行标记）"
            print(
                f"[build][warn] 槽位 {key}/{slot} 的在线清单属 {PIN_TRUST_ADVISORY} 档"
                f"（清单与产物同源同服务器，无独立认证），且未登记 {ADVISORY_ADOPT_ACK} 放行标记，"
                f"adopt 已跳过、沿用内置值；在线值 {online} 仅供人工核对"
            )
            continue
        reason = (
            "清单已过钉定指纹验签"
            if entry.get("trust", "") == PIN_TRUST_SIGNED
            else f"该槽已登记 {ADVISORY_ADOPT_ACK}（同源清单的显式放行，2026-11-01 用户批准）"
        )
        _PIN_DECISION[(key, slot)] = (
            "在线清单（adopt：signed 验签通过）"
            if entry.get("trust", "") == PIN_TRUST_SIGNED
            else "在线清单（adopt：advisory 已登记放行）"
        )
        print(f"[build] 槽位 {key}/{slot} 采用在线清单值（{online[:12]}…）：{reason}")
        merged[slot] = online


# 下载文件到 dest 并打印进度（自动跟随重定向）；完成后按钉定值校验完整性，发布路径
# （CI / --require-pinned）缺钉定即在下载前终止。
# slot 为**必填关键字参数**：三平台的 ffmpeg 临时文件名都是 _ffmpeg_temp.zip / _ffmpeg_temp.tar.xz，
# 靠 dest.name 兜底查表既分不出平台、也永远命中不了按槽位分列的钉定表。
# [历史注] 原默认值 slot="" 曾让 macOS/Linux 分支漏传而静默降级（本地退化成无校验下载）；
# 去掉默认值后同类遗漏变成 TypeError + mypy 报错。
def _download_file(url: str, dest: Path, desc: str, *, slot: str) -> None:
    # 先解析钉定值再决定是否下载：fail-closed 的意义包含「不要在未校验的 300MB 上浪费带宽」
    pins = _pinned_slots()
    expected = pins.get(slot, "") if slot else ""
    if not expected:
        expected = pins.get(dest.name, "")
    # 满足口径取 _slot_is_gated 的两个析取项（哈希档 / 官方签名档），**不得**只认 _is_pinned：
    # 只认哈希会让声明为签名档的槽位（macOS 两槽）在下载前即终止，于是「上游确实只给签名」这一档
    # 永远不会被真实构建路径执行到（失效形态：验签代码写在下载后、闸口卡在下载前，看着有防线一次没跑过）。
    signature_mode = _is_signature_satisfied(expected, runtime_slot_key(), slot)
    if not (_is_pinned(expected) or signature_mode):
        _unpinned_action(
            slot or dest.name, dest, desc, _declares_source_build(expected), _is_signature_marker(expected)
        )

    # 下载文件到 dest（带进度输出）；重定向由 urllib 自动跟随。
    print(f"[build] 下载 {desc}：{url}")
    with urllib.request.urlopen(url, timeout=180) as resp:
        total = int(resp.headers.get("Content-Length", 0))
        downloaded = 0
        with open(dest, "wb") as f:
            while True:
                chunk = resp.read(65536)
                if not chunk:
                    break
                f.write(chunk)
                downloaded += len(chunk)
                if total:
                    pct = downloaded * 100 // total
                    print(f"\r[build] {desc}: {downloaded // 1024}KB / {total // 1024}KB ({pct}%)", end="", flush=True)
        print()

    # 完整性校验：钉定值不匹配即终止构建，避免污染产物被分发。
    h = hashlib.sha256()
    with open(dest, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    actual = h.hexdigest()
    source = _PIN_DECISION.get((runtime_slot_key(), slot), "官方签名档（GPG 验签）" if signature_mode else "内置钉定表")
    if _is_pinned(expected):
        if expected != actual:
            raise SystemExit(
                f"[build][FATAL] {dest.name} SHA256 不匹配（期望 {expected}，实际 {actual}；"
                f"本次判据来源：{source}），已终止构建。若为上游版本漂移，请确认在线清单可用，"
                f"或按官方渠道核对后回填 build_exe.py 的 _PINNED_RUNTIME_SHA256"
            )
        print(f"[build] {dest.name} SHA256 校验通过（{slot or dest.name}，判据来源：{source}）")
        # 签名核验只在**哈希已过**之后做：对一份连内容都没核过的产物验签没有意义。
        _verify_official_signature(dest, slot, desc)
    elif signature_mode:
        # 本档没有可比对的公布哈希：**验签本身**就是完整性判据，不能再挂在「哈希已过」的分支里。
        # _verify_gpg_artifact 对 BADSIG/ERRSIG/指纹不在环内一律 SystemExit，发布路径下
        # 「gpg 不可用」与「取不到签名文件」同样 SystemExit，因此 True 分支里控制流能走到打印
        # 就等于这份产物已由钉定指纹那把钥匙（或其子钥）签出并被 GnuPG 判为 GOOD。
        # M-07（2026-10-30）：返回值必须接收——本地路径下 _skip_or_fail 打「核验跳过」后回 False
        # 不抛，旧实现无条件落「核验通过」审计行，与跳过日志自相矛盾。
        signature_ok = _verify_official_signature(dest, slot, desc)
        # 签名档没有可比对的公布哈希：把实测哈希留在构建日志里作事后审计线索（发布产物版本异常时
        # 唯一的可比对记录）。取数点已是 evermeet 版本化直链（现为 ffmpeg-9.1.zip），URL 本身即钉住版本——
        # 旧滚动别名端点只钉得住「谁签的」、钉不住「哪个版本」的历史限制不再成立。
        if signature_ok:
            print(f"[build] {desc} 官方签名核验通过（{slot}），实测 SHA256={actual}")
        else:
            print(f"[build][warn] {desc} 官方签名未通过核验或未能核验（产物不得发布），实测 SHA256={actual}")
    else:
        # 仅本地路径可达（发布路径已在下载前终止）：打出实际哈希，供人工核对官方值后钉定
        print(f"[build][warn] {desc} 未钉定 SHA256，请核对官方值后填入 _PINNED_RUNTIME_SHA256：{actual}")


# 下载链的临时件都落在 target_dir（= RELEASE_DIR）里，而 make_zip 压的是**整棵发布目录树**：
# 「下到一半失败」的那次构建会把 100+MB 的归档与 `_node_extract/` 留在 dist/<APP_NAME>/ 下，下一次
# make_zip（或 --dual 的第二趟）把它们整包打进对外 zip。清理因此必须落 finally：两处下载入口的
# except 只捕 Exception，而钉定哈希不匹配与「解包缺件」走的是 SystemExit（BaseException，穿得过
# except），finally 是唯一同时覆盖「正常返回 / 被 except 兜住 / SystemExit 穿透」三条路径的位置。
# 名字口径与 _download_ffmpeg / _download_nodejs 的落盘名同源，改落盘名必须同批改这里。
RELEASE_TEMP_ARCHIVE_GLOBS: tuple[str, ...] = (
    "_*temp.zip",
    "_*temp.tar.xz",
    "node-*.zip",
    "node-*.tar.gz",
)
RELEASE_TEMP_DIR_NAMES: tuple[str, ...] = ("_node_extract",)


def _purge_release_temp_files(paths: list[Path]) -> list[str]:
    # 删除发布目录内的临时归档/解压目录，返回被删条目的文件名。与 _clean_runtime_artifacts_from_release
    # 同口径：删了什么都要打出来，不留静默删除；清理本身失败只 warning，**不得**把「清理没成」升级成
    # 「构建失败」——残留由 _assert_no_release_temp_residue 在压缩前按实物拦下（判实物不判返回值）。
    removed: list[str] = []
    for path in paths:
        try:
            if path.is_dir():
                shutil.rmtree(path)
            elif path.is_file():
                path.unlink()
            else:
                continue
        except OSError as e:
            print(f"[build][warn] 清理临时件 {path.name} 失败：{type(e).__name__}: {e}（压缩前的残留断言会拦下）")
            continue
        removed.append(path.name)
    if removed:
        print(f"[build] 已清理发布目录内的临时件：{', '.join(sorted(set(removed)))}")
    return removed


def _assert_no_release_temp_residue() -> None:
    # 压缩前的残留断言（清理链的第二道）：finally 已经清过，但 Windows 上 rmtree/unlink 会被杀软或
    # 句柄占用挡住而只留一行 warning——那种残留正是「半截构建产物进了对外 zip」的形态，
    # 所以在**实物**上再查一次、命中即终止（与 _assert_zip_has_no_runtime_artifacts 同为「以实物为准」）。
    if not RELEASE_DIR.is_dir():
        return
    leftovers = sorted({path.name for pattern in RELEASE_TEMP_ARCHIVE_GLOBS for path in RELEASE_DIR.glob(pattern)})
    leftovers += sorted(name for name in RELEASE_TEMP_DIR_NAMES if (RELEASE_DIR / name).is_dir())
    if leftovers:
        raise SystemExit(
            f"[build][FATAL] 发布目录残留临时件，已终止压缩（这些内容会被打进对外 zip）：{', '.join(leftovers)}"
        )


# 下载并解压匹配当前平台的 Node.js LTS 到 target_dir/node/，返回是否成功
def _download_nodejs(target_dir: Path) -> bool:
    # 用官方 dist 源（https://nodejs.org/dist/）在**声明兼容主版本内**选取最新 LTS × 当前平台/架构的包
    # 并解压到 target_dir/node/。补丁/次版本随上游自动跟进（发布路径的判据来自 GPG 验签通过的在线
    # 清单，见 _PIN_SOURCE_TABLE），跨主版本必须人工改 pyproject 声明——理由见 read_supported_node_majors。
    # 两个临时件在 try **之前**声明，finally 才能在「版本清单已取到、归档还没建起来」这类
    # 早失败上也照样执行（未创建的条目由 _purge_release_temp_files 的存在性判定自然跳过）。
    archive: Path | None = None
    extract_tmp: Path | None = None
    try:
        with urllib.request.urlopen("https://nodejs.org/dist/index.json", timeout=30) as resp:
            versions = json.loads(resp.read())
        lts = [v for v in versions if v.get("lts")]
        if not lts:
            print("[build] 未找到 Node.js LTS 版本，跳过 node 下载")
            return False
        version = _select_node_lts(lts)  # 如 "v26.14.0"；限定在 pyproject 声明的主版本内

        # 平台/架构映射与运行时钉定键共用模块级常量（见 _NODE_PLATFORM_MAP 上方注释）
        node_plat = _NODE_PLATFORM_MAP.get(sys.platform)
        node_arch = _NODE_ARCH_MAP.get(platform.machine().lower(), "x64")
        if not node_plat:
            print(f"[build] 不支持的平台：{sys.platform}，跳过 node 下载")
            return False

        ext = "zip" if IS_WIN else "tar.gz"
        filename = f"node-{version}-{node_plat}-{node_arch}.{ext}"
        # 供在线钉定来源层代入清单 URL 的 {version} / {filename}：必须在 _download_file 之前写入，
        # 否则那一层只能跳过（它会明确告警说「版本尚未解析」，而不是拼一条恒 404 的残缺 URL）。
        global _NODE_RESOLVED_VERSION, _NODE_RESOLVED_FILENAME
        _NODE_RESOLVED_VERSION = version
        _NODE_RESOLVED_FILENAME = filename
        url = f"https://nodejs.org/dist/{version}/{filename}"
        archive = target_dir / filename
        _download_file(url, archive, f"Node.js {version}", slot="node")

        extract_tmp = target_dir / "_node_extract"
        if extract_tmp.exists():
            shutil.rmtree(extract_tmp)
        extract_tmp.mkdir()
        if IS_WIN:
            with zipfile.ZipFile(archive) as zf:
                zf.extractall(extract_tmp)
        else:
            with tarfile.open(archive, "r:gz") as tf:
                # 显式传 filter="data"，不依赖 Python 3.12+ 的默认值，
                # 防止将来在更低版本解释器上构建时回归出路径穿越
                tf.extractall(extract_tmp, filter="data")

        extracted = extract_tmp / f"node-{version}-{node_plat}-{node_arch}"
        node_dir = target_dir / "node"
        if node_dir.exists():
            shutil.rmtree(node_dir)
        shutil.move(str(extracted), str(node_dir))

        # 这里不再各自 unlink/rmtree——清理点收敛到下面的 finally 一处（单一出口）。
        # 留在原地会形成「成功路径两份清理代码 + 失败路径没有」的形态，失败面正是残留断言要找的洞。
        print(f"[build] Node.js {version} 已安装到 {node_dir}")
        return True
    except Exception as e:
        print(f"[build] Node.js 下载失败：{type(e).__name__}: {e}")
        return False
    finally:
        # 见 _purge_release_temp_files 上方注释：SystemExit（钉定哈希不匹配）穿得过上面的 except，
        # 只有 finally 能把那一路的残留也一并收掉。
        _ = _purge_release_temp_files([path for path in (archive, extract_tmp) if path is not None])


# full zip 的 ffmpeg 来源表：**按运行时键（<os>-<arch>）一条**，与 _PINNED_RUNTIME_SHA256 的分列口径同构
# （同一份键，才能既查「有没有钉定」又查「钉的是哪一份」）。来源与可信度依据：
#   windows → gyan.dev：ffmpeg.org 官方 Windows 条目推荐的构建站，**公布 .sha256 文档**，滚动别名与版本化
#             包两个端点取值互证。
#   macos   → evermeet：ffmpeg.org 官方 macOS 条目的自包含构建，**只有 x86_64**（上游从不存在 arm64 产物；
#             按 arm64 现场拼 URL 恒 404、被 except 吞掉时 Apple Silicon 的 full zip 会静默不含 ffmpeg），
#             Apple Silicon 经 Rosetta 2 执行同一份构建；不公布 SHA256，只给与产物同名追加 `.sig` 的 GPG 签名。
#             旧的 Download API（getrelease[/…]/zip[/sig]）已被上游下架（页面写明 "This endpoint has been
#             removed due to exorbitant abuse"，实测 410 + JSON `{"code":410}`），本表改用页面直接列出的
#             **版本化直链**（现为 ffmpeg-9.1.zip；9.0.2 时代实测 Content-Length 26,198,325 B）：URL 与签名对象双双不可变，
#             代价是升级要人工换版本号并重核签名。页面虽另列 `./apple-silicon-arm` 条目，是否已有原生
#             arm64 构建**未实测**，上方结论在实测前维持不变。刻意不用 Homebrew bottle：其 11 个
#             runtime_deps（dav1d/lame/libvmaf/libvpx/openssl@3/opus/sdl2-compat/svt-av1/x264/x265/xz）的
#             dylib 位于 Homebrew 前缀下的**其他 formulae**、不在 tarball 内，直接打进去只会得到
#             `dyld: Library not loaded` 的坏产物。
#   linux   → BtbN FFmpeg-Builds 的 n9.1 系列资产：选它是因为有**可人工核对的公布哈希**——api.github.com
#             的 release asset 带 `digest: sha256:<64hex>`（平台公布的哈希文档，不是本地下载自算）；取
#             `-gpl-9.1` 与 gyan/evermeet 的 9.1 同代次，避免三平台各拉一条不同代次的 ffmpeg。标签必须钉
#             **月末 autobuild**（现钉 autobuild-2026-11-30-12-45），绝不用 `latest` 或日更标签：`latest` 是
#             滚动别名（同名资产反复重传，digest 天天变），日更标签实测只保留约两周（钉它等于预埋一次 404），
#             月末标签实测保留到 2024-10-31、URL 与 digest 双双不可变。代价：内置版本落后于上游 latest
#             （现为 n9.1-7-gb19b76de55，与上游 9.1 同步），升级须人工换标签 + 换钉定值；资产体积
#             实测 2026-12-06：linux64 64,532,092 B、linuxarm64 54,513,760 B，体积门禁须按
#             report_bundle_size.py 实跑复核，不估算。
#   [2026-11-01 第二次改定，用户批准] linux 两槽直链升级为「构建期解析最新月末标签」（adopt 档，
#   见 _PIN_SOURCE_TABLE 与 _parse_monthly_releases），本表静态直链退为**回退基线**：在线解析失败时
#   整对回退（URL+内置哈希同批一致、不可变、带外可验），版本滞后但显式告警；windows 槽滚动别名保持
#   静态，其判据（.sha256）与产物同版本滚动，回退后旧哈希对滚动产物失配即 fail-closed。
#   [2026-12-06 抬到 9.1] BtbN 月末标签 autobuild-2026-11-30-12-45 下只发 9.1 资产（9.0 已消失），
#   adopt 的 `-gpl-9.0` glob 命中 0 个而静默回退到 8 月的 9.0.1；本表直链与钉定值同批换到该标签，
#   gyan 滚动别名（页面 release-version 9.1）与 evermeet 版本化直链（ffmpeg/ffprobe-9.1.zip，签名
#   主钥/子钥未变）同批抬版，三平台继续同代次。
#   [历史注] linux 两槽曾用 johnvansickle static 构建，换走的唯一原因是它只发 *.md5、无 SHA256，导致
#   --strict 长期拦下发布（体积读数见钉定表上方历史注）。两条运行期源（src/ffmpeg_install.py /
#   src/ffmpeg_master_download.py，类别 ②）与本表**互不覆盖**：那里仍按「gyan.dev 为默认唯一自动路径、
#   BtbN master 由 FFMPEG_MASTER_ALLOWED 默认关闭」执行，本表换源不改动那一侧，也不构成对
#   「BtbN master 无 .sha256 文档」结论的反驳。
_FFMPEG_DOWNLOAD_URLS: dict[str, str] = {
    "windows-x64": "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip",
    "macos-x64": "https://evermeet.ca/ffmpeg/ffmpeg-9.1.zip",
    "macos-arm64": "https://evermeet.ca/ffmpeg/ffmpeg-9.1.zip",
    "linux-x64": (
        "https://github.com/BtbN/FFmpeg-Builds/releases/download/"
        "autobuild-2026-11-30-12-45/ffmpeg-n9.1-7-gb19b76de55-linux64-gpl-9.1.tar.xz"
    ),
    "linux-arm64": (
        "https://github.com/BtbN/FFmpeg-Builds/releases/download/"
        "autobuild-2026-11-30-12-45/ffmpeg-n9.1-7-gb19b76de55-linuxarm64-gpl-9.1.tar.xz"
    ),
}


def _macos_pinned_ffmpeg_generation() -> tuple[int, ...]:
    # 从内置的 evermeet 版本化直链里反解代次（如 ffmpeg-9.1.zip → (9, 1)）。macOS 链没有在线抬版层，
    # 只用于把「linux 已自动跟进、macOS 仍停在旧代次」这件事显式告警；解析不出就返回空元组、不告警。
    matched = re.search(r"/ffmpeg-(\d+(?:\.\d+)*)\.zip$", _FFMPEG_DOWNLOAD_URLS.get("macos-x64", ""))
    if not matched:
        return ()
    return tuple(int(part) for part in matched.group(1).split("."))


def _ffmpeg_source_url() -> str:
    # 未登记的架构组合回落到同族 x64 构建（Windows ARM64 走 x64 仿真；macOS 本就只有 x86_64），
    # **但绝不静默回落**：连同族项都没有时抛 KeyError，由调用方按「组件下载失败」报告——
    # 「拼出一条不存在的 URL 再被 except 吞掉」正是来源表 macos 条要防的失效形态。
    key = runtime_slot_key()
    # adopt 档的月末解析：linux 槽的下载直链与判据 digest 必须同源（同一次 API 响应），URL 随判据
    # 一起换成本次解析出的资产——判据是本次解析标签的 digest、下载却走内置直链 = 恒失配的假红。
    # 先触发 _online_pin（带缓存）把 _MONTHLY_RESOLVED 填上，再取直链。解析不可用时回退内置直链：
    # 那是最后一次人工核对过的不可变标签，与内置哈希整对一致，只是版本滞后（显式告警，不静默）。
    entry = _online_pin_entry("ffmpeg")
    if pin_source_mode() == PIN_SOURCE_ADOPT and entry.get("kind", "") == _PIN_KIND_GITHUB_MONTHLY:
        _ = _online_pin("ffmpeg")  # 触发解析（带缓存）；digest 由 _download_file 的钉定比对消费
        resolved = _MONTHLY_RESOLVED.get((key, "ffmpeg"))
        if resolved:
            generation = _monthly_asset_version(resolved["asset"])
            generation_text = ".".join(map(str, generation)) if generation else resolved["asset"]
            print(f"[build] ffmpeg 下载采用在线解析直链（{resolved['tag']}，最新月末构建，代次 {generation_text}）")
            # 跨平台代次提示：linux 跟随上游自动抬版，macOS 仍是内置的版本化直链（那条链靠签名钉定、
            # 上游发新版不会自动跟进）。两者不同代次属预期代价，但**必须显式打出来**，否则「三平台同代次」
            # 的旧约束会被静默打破；确认要抬 macOS 时改 _FFMPEG_DOWNLOAD_URLS / _EXTRA_EXECUTABLE_URLS
            # 与对应 .sig 后重核验签。
            macos_generation = _macos_pinned_ffmpeg_generation()
            if generation and macos_generation and generation != macos_generation:
                macos_text = ".".join(map(str, macos_generation))
                print(
                    f"[build][warn] ffmpeg 代次跨平台差异：linux 采用 {generation_text}，macOS 内置直链仍为 "
                    f"{macos_text}（自动跟进上游的预期代价；macOS 抬版需人工改 URL 并重核签名）"
                )
            return resolved["url"]
        print("[build][warn] ffmpeg 月末解析不可用，回退内置钉定直链（版本可能滞后于上游 latest）")
    if key in _FFMPEG_DOWNLOAD_URLS:
        return _FFMPEG_DOWNLOAD_URLS[key]
    os_tag = key.partition("-")[0]
    fallback = _FFMPEG_DOWNLOAD_URLS.get(f"{os_tag}-x64")
    if fallback is None:
        raise KeyError(f"ffmpeg 来源表既无 {key!r} 也无 {os_tag}-x64 回落项")
    print(f"[build][warn] 运行时键 {key} 未登记 ffmpeg 来源，回落使用同族 x64 构建")
    return fallback


# 「与 ffmpeg 分家发布」的第二可执行件：{运行时键: {槽位: 归档 URL}}。
# 目前只有 macOS 一支：evermeet 的 ffmpeg-9.1.zip 里**只有 ffmpeg**，ffprobe 要在同页面另下一份
# （ffprobe-9.1.zip；其 .sig 与 ffmpeg 同为已钉主钥的子钥 4E7BEC998E920EE1 签出，2026-12-06 解析签名包实测）。
# gyan.dev 与 BtbN 的归档里 ffmpeg+ffprobe 同包，完整性已由该平台的 ffmpeg 槽一并覆盖，故本表
# **不含** windows/linux 键——给同包成员另立一个没有独立公布值的钉定槽，等于凭空造一个假闸门。
# 本表的键集合就是「哪些运行时键多一个下载槽位」的唯一事实源：runtime_slots_for() 与
# scripts/check_runtime_pins.py 的槽位覆盖面都由它推导，不得在第二处再列一遍槽位名。
_EXTRA_EXECUTABLE_URLS: dict[str, dict[str, str]] = {
    "macos-x64": {"ffprobe": "https://evermeet.ca/ffmpeg/ffprobe-9.1.zip"},
    "macos-arm64": {"ffprobe": "https://evermeet.ca/ffmpeg/ffprobe-9.1.zip"},
}


def runtime_slots_for(key: str) -> tuple[str, ...]:
    # 该运行时键**实际存在**的下载槽位 = 通用槽位 + 该平台独有的独立归档槽位。
    # 用它而不是全局 RUNTIME_SLOTS 来圈定钉定表的义务范围：ffprobe 只在 macOS 需要单独钉定，
    # 按全局槽位查会让 windows/linux 三键因「缺 ffprobe 钉定项」被判结构缺陷（rc=2）。
    return (*RUNTIME_SLOTS, *tuple(_EXTRA_EXECUTABLE_URLS.get(key, {})))


def _extra_executable_urls() -> dict[str, str]:
    # 当前机器需要另行下载的槽位及其归档 URL；空字典 = 本平台所有可执行件都随主归档同包。
    # 回落规则与 _ffmpeg_source_url 一致（未登记架构回落同族 x64），否则会出现
    # 「ffmpeg 拿到了回落项、ffprobe 查不到键」的半拉子形态。
    key = runtime_slot_key()
    entry = _EXTRA_EXECUTABLE_URLS.get(key) or _EXTRA_EXECUTABLE_URLS.get(f"{key.partition('-')[0]}-x64")
    return dict(entry or {})


# 解包 Linux 的 ffmpeg 归档，把 ffmpeg/ffprobe 取到 ffmpeg_dir（与平台分支解耦，便于在任一
# 开发机上直接驱动真 tarfile + 真目录查找，不必靠 skipif 让 CI 静默丢掉这条锁）。
def _extract_linux_ffmpeg_binaries(archive: Path, ffmpeg_dir: Path) -> None:
    import tempfile

    # 布局一律**递归按名查**（_find_runtime_binary），不硬编码顶层目录形态：johnvansickle 曾是
    # `ffmpeg-<ver>-<arch>-static/ffmpeg` 平铺，BtbN 是 `<资产名去后缀>/bin/ffmpeg`。写死任一种，另一种
    # 产物会「解包成功但一件没拷」，而调用方对此并无感知——唯一兜底只剩出包前的 verify_runtime_binaries。
    missing: list[str] = []
    with tempfile.TemporaryDirectory(dir=ffmpeg_dir.parent) as tmp:
        with tarfile.open(archive, "r:xz") as tf:
            # 显式传 filter 而非依赖解释器默认值（与 _download_nodejs 同一判据），防止在更低版本解释器上回归出路径穿越
            tf.extractall(tmp, filter="data")
        root = Path(tmp)
        for binary in ("ffmpeg", "ffprobe"):
            found = _find_runtime_binary(root, (binary,))
            if found is None:
                missing.append(binary)
                continue
            # 赋给 _ 只为消除 basedpyright reportUnusedCallResult，非功能所需
            _ = shutil.copy2(found, ffmpeg_dir / binary)
    if missing:
        # 抛 SystemExit 而不是 return False：BaseException 不被调用方的 `except Exception` 吞掉。
        # 「归档里没有可执行件」必须终止构建，不能降级成一行 warning（那正是 arm64 404 长期隐身的路径）。
        raise SystemExit(f"[build][FATAL] Linux ffmpeg 归档内找不到 {'、'.join(missing)}，已终止构建")


# 从 zip 归档里按成员名取可执行件到 dest_dir（Windows 的 gyan zip 与 macOS 的 evermeet zip 共用）：
# 同一份「解包」语义不得两条分支各写一遍（darwin 分支此前直接 `zf.extractall()`，下面三条硬要求一处都没有，
# 复制粘贴的分支会各自演化）。三条硬要求：
#   ① 成员名取自压缩包自述、可含 `../../`，手工写成员又绕过了 zipfile.extractall 的路径净化（它会剥离
#      `..` 与盘符）——配合无哈希校验可写到任意已存在目录。故逐成员做 realpath 前缀校验
#      （与 src/utils.unzip_file 同判据），并限制为期望的可执行文件名。
#   ② 缺件必须 SystemExit 而不是静默出空目录（与 _extract_linux_ffmpeg_binaries 同一条判据）：上游一改
#      内部层级，「解包成功但一件没拷」不得又落回「一行 warning + 出包成功」。
#   ③ set_exec_bit：ZipFile.extract 系列**不还原**归档外部属性里的 unix mode，只按「成员是否只读」决定
#      要不要去掉写位，落盘即 0o666 & ~umask（macOS 上 0o644）。evermeet 的 ffmpeg 在归档里本是 0o755，
#      解出来却没有可执行位，产物自检直接 PermissionError [Errno 13]（2026-09-26 macOS 实测）；Windows
#      无此概念，传 False。
def _install_executables_from_zip(
    archive: Path,
    dest_dir: Path,
    allowed_names: tuple[str, ...],
    *,
    require_bin_dir: bool,
    set_exec_bit: bool,
    required: tuple[str, ...],
) -> None:
    dest_root = os.path.realpath(dest_dir)
    written: set[str] = set()
    with zipfile.ZipFile(archive) as zf:
        for member in zf.namelist():
            if member.endswith("/"):
                continue
            if require_bin_dir:
                # gyan.dev zip 内结构：ffmpeg-release-essentials/bin/{ffmpeg,ffprobe}.exe
                if "/bin/" not in member:
                    continue
                name = member.split("/bin/")[-1]
            else:
                # evermeet zip 是平铺布局（成员名即文件名），取 basename 后与白名单比
                name = member.rsplit("/", 1)[-1]
            if not name or name not in allowed_names:
                continue
            target_path = os.path.realpath(dest_dir / name)
            if not target_path.startswith(dest_root + os.sep):
                raise SystemExit(f"[build][FATAL] 压缩包成员路径越界，已终止构建：{member}")
            with zf.open(member) as src, open(target_path, "wb") as dst:
                shutil.copyfileobj(src, dst)
            if set_exec_bit:
                os.chmod(target_path, 0o755)
            written.add(name)
    # 判「有没有取到」按**词干**而不是全名：Windows 侧白名单同时收 ffmpeg 与 ffmpeg.exe，
    # 只比全名会把已经取到的件误判成缺件。
    missing = [stem for stem in required if not any(w == stem or w.split(".")[0] == stem for w in written)]
    if missing:
        raise SystemExit(
            f"[build][FATAL] {archive.name} 内没取到 {'、'.join(missing)}（白名单 {list(allowed_names)}，"
            f"实际命中 {sorted(written)}），已终止构建"
        )


# 按平台下载并解压 ffmpeg/ffprobe 到 target_dir/ffmpeg/，返回是否成功
def _download_ffmpeg(target_dir: Path) -> bool:
    # URL 一律取自 _FFMPEG_DOWNLOAD_URLS（按运行时键查表；来源与可信度依据写在该表上方注释，
    # 勿在此重复），本函数只按平台决定**解压与取用方式**。
    ffmpeg_dir = target_dir / "ffmpeg"
    if ffmpeg_dir.exists():
        shutil.rmtree(ffmpeg_dir)
    ffmpeg_dir.mkdir(parents=True)
    url = _ffmpeg_source_url()

    # 本函数在 target_dir（= RELEASE_DIR）里落的临时归档由 finally 统一清理（为什么必须在 finally，
    # 见 RELEASE_TEMP_ARCHIVE_GLOBS 上方注释）：成功路径之外的两条路留在发布目录里，
    # 就会被 make_zip 整包打进对外 zip。
    temp_paths: list[Path] = []
    try:
        if IS_WIN:
            archive = target_dir / "_ffmpeg_temp.zip"
            temp_paths.append(archive)
            _download_file(url, archive, "ffmpeg (gyan.dev release-essentials)", slot="ffmpeg")
            _install_executables_from_zip(
                archive,
                ffmpeg_dir,
                ("ffmpeg.exe", "ffprobe.exe", "ffmpeg", "ffprobe"),
                require_bin_dir=True,
                set_exec_bit=False,
                required=("ffmpeg", "ffprobe"),
            )

        elif sys.platform == "darwin":
            # 两架构共用 evermeet x86_64 构建（上游无 arm64 产物，依据与失效形态见 _FFMPEG_DOWNLOAD_URLS
            # 注释），Apple Silicon 经 Rosetta 2 执行；**不得**再按 machine 拼 arm64 专用 URL。
            archive = target_dir / "_ffmpeg_temp.zip"
            temp_paths.append(archive)
            _download_file(url, archive, "ffmpeg (evermeet.ca release)", slot="ffmpeg")
            # 归档成员名是 ffmpeg（evermeet 平铺、无扩展名），执行位要显式补回来
            _install_executables_from_zip(
                archive,
                ffmpeg_dir,
                ("ffmpeg",),
                require_bin_dir=False,
                set_exec_bit=True,
                required=("ffmpeg",),
            )
            # ffprobe 在 evermeet 上是**另一支归档**（依据见 _EXTRA_EXECUTABLE_URLS 注释）：
            # 上面那支里只有 ffmpeg，漏掉这一步会让 macOS 的 full 包长期缺 ffprobe——而 ffmpeg 本身
            # 是好的，缺件要到出包前自检才暴露。列表为空即该平台无需另下。
            for slot, extra_url in sorted(_extra_executable_urls().items()):
                extra_archive = target_dir / f"_{slot}_temp.zip"
                temp_paths.append(extra_archive)
                _download_file(extra_url, extra_archive, f"{slot} (evermeet.ca release)", slot=slot)
                _install_executables_from_zip(
                    extra_archive,
                    ffmpeg_dir,
                    (slot,),
                    require_bin_dir=False,
                    set_exec_bit=True,
                    required=(slot,),
                )

        else:  # Linux
            archive = target_dir / "_ffmpeg_temp.tar.xz"
            temp_paths.append(archive)
            _download_file(url, archive, "ffmpeg (BtbN FFmpeg-Builds n9.1)", slot="ffmpeg")
            _extract_linux_ffmpeg_binaries(archive, ffmpeg_dir)

        print(f"[build] ffmpeg 已安装到 {ffmpeg_dir}")
        return True
    except Exception as e:
        print(f"[build] ffmpeg 下载失败：{type(e).__name__}: {e}")
        return False
    finally:
        _ = _purge_release_temp_files(temp_paths)


def _find_runtime_binary(root: Path, names: tuple[str, ...]) -> Path | None:
    # 按名字**递归**找：各上游压缩包内部层级并不统一（Windows 平铺、node 的 tar.gz 带 bin/），
    # 只查根目录会把「布局不同」误判成「组件缺失」。0 字节不算命中——下载被截断时文件是在的。
    if not root.is_dir():
        return None
    for name in names:
        for hit in sorted(root.rglob(name)):
            if hit.is_file() and hit.stat().st_size > 0:
                return hit
    return None


# 每个组件的「版本探针」取值（唯一事实源，_probe_runnable 按此查表）：三者的 CLI 解析器互不通用——
# 实测 `node --version` 返回码 0、`node -version` 报 bad option + 返回码 1；`ffmpeg --version` 返回码 8、
# `ffmpeg -version` 返回码 0；`ffprobe -version` 返回码 0（2026-09-26 三平台 build-release 日志）。
# 取值与运行期自动安装侧保持一致（src/node_install.py 用 `node -v`、src/ffmpeg_install.py 用
# `ffmpeg -version`），免得同一组件在两条路径上被问两个问题。
VERSION_PROBE_ARGS: dict[str, str] = {"ffmpeg": "-version", "ffprobe": "-version", "node": "--version"}


def _probe_runnable(binary: Path, component: str) -> str | None:
    # 跑一次版本探针：文件存在不等于能用，能抓到「在包里但跑不动」与「解包丢了可执行位（PermissionError）」
    # 两类。取值一律查 VERSION_PROBE_ARGS，不在本函数内写死：三平台共用 `-version` 曾让 full 包一支都
    # 出不来（node 判它非法选项），反向统一成 `--version` 同样错（ffmpeg 返回码 8）。输出按字节读、
    # 显式解码失败也不参与判定（AGENTS.md「探测子进程输出一律按字节比较」）。
    probe_arg = VERSION_PROBE_ARGS[component]
    try:
        proc = subprocess.run(
            [str(binary), probe_arg],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=60,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as e:
        # 需要 e 时必须加括号：PEP 758 的无括号写法不支持 as 绑定（AGENTS.md 已记此坑）
        return f"无法执行：{type(e).__name__}: {e}"
    if proc.returncode != 0:
        first = (proc.stderr or b"").splitlines()[:1]
        detail = first[0].decode("latin-1", errors="replace") if first else f"退出码 {proc.returncode}"
        return f"执行 `{probe_arg}` 失败：{detail}"
    return None


def verify_runtime_binaries(target_dir: Path) -> list[str]:
    # full 包出包前的产物自检；返回问题清单（空 = 就绪）。为什么必须查**产物**而不是下载函数的
    # 返回值：download_runtime_binaries 刻意「单组件失败不中断」（两个组件各自 except 后只 return
    # False），于是「缺 ffmpeg 的 full 包」能被静默做出来——macOS arm64 下载点 404 时就是那个形态。
    problems: list[str] = []
    ffmpeg_dir = target_dir / "ffmpeg"
    node_dir = target_dir / "node"

    ffmpeg_bin = _find_runtime_binary(ffmpeg_dir, ("ffmpeg.exe", "ffmpeg"))
    if ffmpeg_bin is None:
        problems.append(f"{ffmpeg_dir} 内找不到非空的 ffmpeg 可执行文件")
    else:
        why = _probe_runnable(ffmpeg_bin, "ffmpeg")
        if why:
            problems.append(f"ffmpeg ({ffmpeg_bin}) {why}")

    ffprobe_bin = _find_runtime_binary(ffmpeg_dir, ("ffprobe.exe", "ffprobe"))
    if ffprobe_bin is None:
        problems.append(f"{ffmpeg_dir} 内找不到非空的 ffprobe 可执行文件")
    else:
        why_probe = _probe_runnable(ffprobe_bin, "ffprobe")
        if why_probe:
            problems.append(f"ffprobe ({ffprobe_bin}) {why_probe}")

    node_bin = _find_runtime_binary(node_dir, ("node.exe", "node"))
    if node_bin is None:
        problems.append(f"{node_dir} 内找不到非空的 node 可执行文件")
    else:
        why_node = _probe_runnable(node_bin, "node")
        if why_node:
            problems.append(f"node ({node_bin}) {why_node}")
    return problems


def download_runtime_binaries(target_dir: Path) -> None:
    # 下载 ffmpeg + node 到 target_dir（用于 --dual 的 full 版本）；单个组件失败不中断，仅打印警告。
    # 完整性例外：完整性判定抛的是 SystemExit（BaseException），不被下面两处 `except Exception` 吞掉——
    # 「缺钉定 / 哈希不匹配」属于「不得进包」，不是「组件下载失败」。但下载之后还有一道产物自检：「不中断」
    # 只在「有人查产物齐不齐」时才安全，否则它等于把缺件静默送进分发链。
    print("[build] 开始下载运行时二进制（ffmpeg + Node.js）...")
    _ = _download_ffmpeg(target_dir)
    _ = _download_nodejs(target_dir)
    problems = verify_runtime_binaries(target_dir)
    for problem in problems:
        print(f"[build][error] full 包产物自检：{problem}")
    if problems:
        if require_pinned_hashes():
            raise SystemExit(
                "[build][FATAL] full 包缺少可用运行时组件，已终止（发布路径不允许缺件）：\n  " + "\n  ".join(problems)
            )
        print("[build][warn] 上述缺件的 full 产物**不得用于发布**（本地路径仅告警继续）")
    else:
        print("[build] full 包产物自检通过：ffmpeg / ffprobe / node 均可执行")


# 发布目录内**绝不允许**进包的开发/运行期产物。与 .gitignore / .dockerignore
# 对同名目录的排除同源，只是作用在「对外分发 zip」这条通道上。
RUNTIME_ARTIFACT_DIR_NAMES: tuple[str, ...] = ("logs", "backup_config", "downloads")


def _clean_runtime_artifacts_from_release() -> list[str]:
    # 压缩前删除发布目录里的运行期产物，返回被删条目的相对路径（供日志打印）。
    # 为什么必须删：冒烟以 cwd=RELEASE_DIR 连跑 CLI 25s / Web 90s / GUI 8s，src/logger.py 会在包根落下
    # streamget.log / PlayURL.log / web_console.log（含 runner 绝对路径、用户名与告警堆栈），「缺键补写」
    # 还会改写包内 config.ini；随包分发即信息外泄。主修法是「先压缩、后冒烟」（见 main()），本函数是
    # 第二道：清掉上一次构建或本地手工跑过残留在 dist/ 里的同类产物（PyInstaller 的 --clean 只清自己的
    # 缓存）。rmtree 用 ignore_errors=True：Windows 偶发句柄占用不应让打包整体失败，leftovers 由
    # _assert_zip_has_no_runtime_artifacts 在实物上兜住。
    removed: list[str] = []
    for name in RUNTIME_ARTIFACT_DIR_NAMES:
        victim = RELEASE_DIR / name
        if victim.is_dir():
            shutil.rmtree(victim, ignore_errors=True)
            removed.append(f"{name}/")
    # __pycache__ 可能出现在任意层级（源码复制、包内脚本被跑过），按目录名自顶向下剔除
    for root, dirs, _files in os.walk(RELEASE_DIR):
        if "__pycache__" in dirs:
            victim = Path(root) / "__pycache__"
            shutil.rmtree(victim, ignore_errors=True)
            dirs.remove("__pycache__")
            removed.append(f"{victim.relative_to(RELEASE_DIR)}/")
    return removed


def _zip_member_is_runtime_artifact(name: str) -> bool:
    # 判定 zip 成员名（`unzip -l` 看到的那一列）是否为不得分发的运行期产物。
    # 成员名一律以 `DouyinLiveRecorder/` 打头（_zip_release_dir 的写法，与旧 shutil.make_archive 同构），
    # 故先剥掉该前缀再按相对路径判定；zip 规范的分隔符恒为 '/'（不用 os.sep，否则 Windows 上未必判得出、
    # Linux CI 上又恰好能过——「本地绿 CI 绿但判据不同」）。
    parts = [p for p in name.replace("\\", "/").split("/") if p and p != "."]
    if parts and parts[0] == APP_NAME:
        parts = parts[1:]
    if not parts:
        return False
    return parts[0] in RUNTIME_ARTIFACT_DIR_NAMES or "__pycache__" in parts


def _assert_zip_has_no_runtime_artifacts(zip_path: Path) -> None:
    # 发布产物清单断言：zip 内不得出现 logs/ backup_config/ downloads/ 或任意 __pycache__。
    # 清理之后还要在实物上再查一次：清理是 best-effort（ignore_errors），而真正分发出去的是 zip——以实物
    # 为准才自证。本条等价于把「人工 unzip -l 看一眼」固化成机器断言；删掉它即重新引入「日志随包外发」
    # 这条失效路径（凭据校验只判凭据真实值，对不含凭据却泄露环境信息的日志完全无感，两者互不替代）。
    with zipfile.ZipFile(zip_path) as zf:
        bad = sorted({name for name in zf.namelist() if _zip_member_is_runtime_artifact(name)})
    if bad:
        raise SystemExit(
            "[build][FATAL] 发布 zip 含运行期产物，已终止（这些内容会随包外发给用户）：\n  " + "\n  ".join(bad[:20])
        )


# 把发布目录压成 zip；成员名一律 `<APP_NAME>/<相对路径>`（与旧实现 shutil.make_archive(root_dir=DIST_DIR,
# base_dir=APP_NAME) 逐字同构——_assert_zip_has_no_runtime_artifacts 的判据就是按这个前缀剥的，改了前缀
# 等于让那条断言永远绿）。不用 make_archive 是因为它固定用默认压缩级别、无法指定 compresslevel：实测
# 同一发布目录 level=9 比默认再小 1.36%（lite 54.84MB → 54.09MB）。
def _zip_release_dir(zip_path: Path) -> None:
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(RELEASE_DIR.rglob("*")):
            if path.is_file():
                zf.write(path, f"{APP_NAME}/{path.relative_to(RELEASE_DIR).as_posix()}")


# 将发布目录压缩为带平台/架构标识的 zip（suffix 用于 --dual 区分 lite / full），返回路径
def make_zip(version: str, suffix: str = "") -> Path:
    # 压缩是**对外分发的最后一道口**，故两道检查都放在这里而不是调用方，使「--no-zip 跳过压缩」与
    # 「压缩即校验」两条路径都不可能出「绕开校验的 zip」：凭据校验（敏感键真实值即退出）管
    # 「不得外发真实值」，运行期产物清理 + 实物断言管「不得外发环境信息」；判据不同、互不替代。
    removed = _clean_runtime_artifacts_from_release()
    if removed:
        print(f"[build] 压缩前已剔除发布目录内的运行期产物：{', '.join(removed)}")
    assert_no_credentials_in_release()
    # 压缩前再按**实物**查一次临时件残留（下载链的 finally 是第一道）。
    # 顺序必须在 _zip_release_dir 之前——zip 一旦生成，残留就已经在对外分发的产物里了。
    _assert_no_release_temp_residue()
    os_tag = {"win32": "windows", "darwin": "macos"}.get(sys.platform, "linux")
    arch = platform.machine().lower()
    # `.zip` 必须与其余段拼进同一个 f-string，**不得**改用 Path.with_suffix(".zip")：版本号本身
    # 带点（如 4.3.0），with_suffix 把最后一个点之后的全部内容当旧扩展名整段丢弃——实测 DouyinLiveRecorder-v4.3.0-
    # windows-amd64-lite → DouyinLiveRecorder-v4.3.zip，lite 与 full 落到同一路径、full 静默覆盖 lite（平台/
    # 架构标识也一起没了）。[历史注] CI 实红即此形态：build-release.yml 的 lite/full 校验与 dist/*-lite.zip 上传通配双双落空。
    zip_path = DIST_DIR / f"{APP_NAME}-v{version}-{os_tag}-{arch}{suffix}.zip"
    # version / suffix 一旦含路径分隔符，f-string 拼出的就不再是**单个文件名**而是子路径，
    # 成品会落到 DIST_DIR 之外（Windows 下 pathlib 把 `\` 当分隔符，实测 `make_zip("4.3.0\p1")`
    # 的目标是 dist/DouyinLiveRecorder-v4.3.0/p1-<os>-<arch>.zip）。读版本失败时会回退 "0.0.0"，
    # 静默写到别处比报错更难查，故按「父目录必须还是 dist/」这一结构性不变量拦住（同时覆盖 suffix）。
    if zip_path.parent != DIST_DIR:
        raise SystemExit(f"[build][FATAL] zip 产物名含路径分隔符，会写到 {DIST_DIR} 之外：{zip_path}")
    _zip_release_dir(zip_path)
    _assert_zip_has_no_runtime_artifacts(zip_path)
    print(f"[build] 压缩包已生成：{zip_path}（{zip_path.stat().st_size / 1024 / 1024:.1f} MB）")
    return zip_path


# 压缩前剔除 dist/ 里上一次构建残留的 zip，并把被删名字打进日志（与 _clean_runtime_artifacts_from_release
# 同口径：删了什么都要写出来，不留静默删除）
def _clean_stale_release_zips() -> list[str]:
    # 只按 `{APP_NAME}-v*.zip` 命中，不通配 dist/ 下的一切：用户自己放在 dist/ 里的其它压缩包不归本次构建。
    # 为什么必须删：build-release.yml 的附件上传用 `path: dist/*.zip`，凡是复用工作区的 runner（自建 / 手动
    # 反复跑 `--dual`）都会把上一轮的 zip 连同本轮一起扫进附件——包括 with_suffix 截断缺陷时期那种名字里
    # 既无平台也无变体的 `DouyinLiveRecorder-v4.3.zip`。必须在**第一个** zip 之前调用：放进 make_zip 内
    # 会让第二次删掉第一次的产物。
    removed: list[str] = []
    for victim in sorted(DIST_DIR.glob(f"{APP_NAME}-v*.zip")):
        victim.unlink()
        removed.append(victim.name)
    return removed


def _drop_stale_release_zips() -> None:
    stale = _clean_stale_release_zips()
    if stale:
        print(f"[build] 压缩前已剔除 dist/ 内的陈旧 zip：{', '.join(stale)}")


def _assert_dual_zips_are_two_files(lite_zip: Path, full_zip: Path) -> None:
    # make_zip 只自证**单次调用**的名字结构；「两次调用算出同一个路径」这种病（with_suffix 截断即此形态）
    # 只有事后比对两个返回值才看得见——第二次以 zipfile "w" 打开同名文件是原地截断，不报错、
    # 退出码 0。判据与 CI 的 `Verify dist contains both lite & full zips` 同源，区别只是那条在 runner 上、
    # 这条在出包的那台机器上，本地跑 `--dual` 不必等 CI 就能看到红。
    if lite_zip == full_zip:
        raise SystemExit(f"[build][FATAL] --dual 的 lite 与 full 落到同一个文件，后者已覆盖前者：{lite_zip}")
    missing = [zip_path.name for zip_path in (lite_zip, full_zip) if not zip_path.is_file()]
    if missing:
        raise SystemExit(f"[build][FATAL] --dual 已声称出包，但下列产物不存在：{', '.join(missing)}")


# ==================== 冒烟测试 ====================

FATAL_MARKERS = ("Traceback (most recent call last)", "ModuleNotFoundError", "ImportError")


# 准备 URL 配置文件：若为空则写入一条注释示例 URL，避免 CLI 阻塞在 input()。
# 配置在 exe 同级目录（而非 _internal），故写到 RELEASE_DIR/config；样例串与
# _sanitized_url_config_text() 逐字同源，两处不得各自演化。
def _prepare_url_config() -> None:
    url_cfg = RELEASE_DIR / "config" / "URL_config.ini"
    url_cfg.parent.mkdir(parents=True, exist_ok=True)
    if not url_cfg.exists() or not url_cfg.read_text(encoding="utf-8-sig", errors="ignore").strip():
        _ = url_cfg.write_text("#https://live.douyin.com/000000000000\n", encoding="utf-8")


# 以独立进程组/会话启动子进程，便于冒烟结束一次性杀掉整棵进程树（含应用 spawn 的 ffmpeg
# 子进程），避免子进程孤儿化被 runner 清理时刷屏
def _launch(exe: Path, extra_env: "dict[str, str] | None" = None) -> subprocess.Popen[str]:
    # Unix 用 start_new_session=True（子进程成为新会话首领，PGID == 其 PID），Windows 用
    # creationflags=CREATE_NEW_PROCESS_GROUP（新进程组，配合 taskkill /T 递归终止）；两个参数均
    # 显式传递（非本平台的分支取默认 0/False），既满足类型检查又保持跨平台语义。
    # extra_env 合并到 os.environ 后注入子进程（不覆盖其余变量），为单个冒烟入口预留环境变量开关；
    #   Web 冒烟已不用它——护栏以回环覆盖应对（见 _loopback_web_host），不再注入 DOUYIN_WEB_ALLOW_INSECURE。
    start_new_session = not IS_WIN
    creationflags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0) if IS_WIN else 0
    launch_env = os.environ.copy()
    if extra_env:
        launch_env.update(extra_env)
    return subprocess.Popen(
        [str(exe)],
        cwd=RELEASE_DIR,
        env=launch_env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        start_new_session=start_new_session,
        creationflags=creationflags,
    )


# 杀掉整个进程树（应用本体及其 ffmpeg 子进程），跨平台处理 Windows/Unix。
def _kill_tree(proc: subprocess.Popen[str]) -> None:  # pylint: disable=not-callable,no-member
    # 仅杀父进程会留下孤儿化的 ffmpeg，最终被 runner 的 orphan-process 清理收尸，
    # 产生大量 "Terminate orphan process" 噪声；此处连根拔起避免之。
    pid = proc.pid
    if IS_WIN:
        # taskkill /T 递归终止进程树，/F 强制；进程已退出时忽略错误。
        # timeout=30：taskkill 是秒级系统命令，无上限在异常环境会挂住收尾线程。
        _ = subprocess.run(
            ["taskkill", "/T", "/F", "/PID", str(pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=30,
        )
        return
    # Unix：kill 整个进程组（子进程已是新会话首领，PGID == PID）。
    # getpgid/killpg 为 POSIX-only，用 getattr 兼容类型检查与跨平台运行。
    getpgid = getattr(os, "getpgid", None)
    if getpgid is None:
        return
    try:
        pgid = getpgid(pid)  # type: ignore[misc]  # pylint: disable=not-callable
    except ProcessLookupError:
        return
    killpg = getattr(os, "killpg", None)
    if killpg is None:
        return
    try:
        killpg(pgid, getattr(signal, "SIGKILL", 9))  # type: ignore[misc]  # pylint: disable=not-callable
    except ProcessLookupError:
        pass


# 收尾：终止进程并检查输出中是否有崩溃堆栈（可按 ignore_patterns 豁免良性输出）
def _finish(
    proc: subprocess.Popen[str],
    name: str,
    expect_alive: bool,
    ignore_patterns: "tuple[str, ...]" = (),
) -> None:
    # ignore_patterns：headless CI 等环境下某些库会打印无害堆栈而应用实际仍正常运行，
    # 这类已知良性输出应从致命判定中排除；真正的崩溃（进程退出或真实堆栈）仍会被捕获。
    # [历史注] 豁免示例 "Failed to dock icon" 出自 pystray（已随遗留 tkinter 托盘退役移出依赖树），现为纯防御保留。
    still_running = proc.poll() is None
    if still_running:
        _kill_tree(proc)
    try:
        out = proc.communicate(timeout=10)[0] or ""
    except subprocess.TimeoutExpired:
        out = ""
    tail = "\n".join(out.splitlines()[-20:])
    print(f"[smoke:{name}] 进程输出（末尾 20 行）：\n{tail}")
    benign = any(p in out for p in ignore_patterns)
    # 仅当进程已自行退出时，才把 FATAL_MARKERS 视为真实崩溃信号：进程仍存活（still_running）时输出
    # 里的 Traceback 多为应用捕获并记录的异常（asyncio 对未处理任务异常的默认处理会打印完整
    # Traceback 但 loop 继续运行；API 偶发网络错误重试时也会记录堆栈）。真正的崩溃（导入失败 /
    # 未捕获异常）会致进程退出，此时下方 returncode 校验与本判定共同覆盖该情形。
    if not still_running and any(m in out for m in FATAL_MARKERS) and not benign:
        raise RuntimeError(f"[smoke:{name}] 检测到导入错误 / 崩溃堆栈，冒烟测试失败")
    if expect_alive and not still_running and proc.returncode not in (0, None):
        raise RuntimeError(f"[smoke:{name}] 进程异常退出，退出码 {proc.returncode}")
    print(f"[smoke:{name}] 通过 ✅")


# 冒烟：运行 CLI 数秒确认进入监控循环且无崩溃堆栈
def smoke_cli(timeout: int = 25) -> None:
    exe = RELEASE_DIR / f"{APP_NAME}{EXE_SUFFIX}"
    print(f"[smoke:cli] 启动 {exe}（最长 {timeout}s）...")
    proc = _launch(exe)
    start = time.time()
    while time.time() - start < timeout and proc.poll() is None:
        time.sleep(0.5)
    _finish(proc, "cli", expect_alive=True)


# 冒烟：启动 Web 后 HTTP 探活首页（IPv4+localhost），能返回即视为面板可用
@contextlib.contextmanager
def _loopback_web_host() -> Generator[None, None, None]:
    # 把发布目录 config/config.ini 的 [Web] web_host 临时改写为 127.0.0.1，退出时按**原始字节**
    # 还原。用上下文的理由：冒烟任一步抛错（探活失败 / 进程起不来）时也必须还原，否则发布目录里
    # 留下被改过的配置，后续 make_zip 会把冒烟用配置打进对外 zip。
    # 只改 web_host 一行，其余内容（含注释与行尾形态）逐字节保留：本项目 config.ini 是 CRLF 的
    # 脱敏模板，整份 read_text/write_text 重写会静默转行尾。
    cfg = RELEASE_DIR / "config" / "config.ini"
    try:
        original = cfg.read_bytes()
    except OSError:
        # 配置不存在时退回「不做任何覆盖」：此时 Web 冒烟会因护栏拒绝启动而失败，属 fail-closed，
        # 但不会把风险变成「给面板开无认证 + 0.0.0.0」。
        print(f"[smoke:web] 未找到 {cfg}，跳过 web_host 覆盖（护栏保持生效）")
        yield
        return
    patched = _force_loopback_web_host(original)
    if patched is None:
        print(f"[smoke:web] {cfg} 无 [Web] 节，跳过 web_host 覆盖（护栏保持生效）")
        yield
        return
    try:
        cfg.write_bytes(patched)
        yield
    finally:
        cfg.write_bytes(original)


def _force_loopback_web_host(raw: bytes) -> "bytes | None":
    # 在 [Web] 节内把 web_host 的值改为 127.0.0.1（有则替换、无则追加到该节末尾）；无 [Web] 节返回 None。
    # 按行操作而非 configparser 往返：往返会丢注释、把键名小写化、可能改行尾，而这份文件要原样还原。
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None
    newline = "\r\n" if "\r\n" in text else "\n"
    lines = text.splitlines(keepends=True)
    in_web = False
    insert_at: "int | None" = None
    for index, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            if in_web:
                insert_at = index  # [Web] 节的下一个节头：追加点
                break
            in_web = stripped[1:-1].strip().casefold() == "web"
            if in_web:
                insert_at = index + 1
            continue
        if in_web and "=" in stripped and stripped.split("=", 1)[0].strip().casefold() == "web_host":
            indent = line[: len(line) - len(line.lstrip())]
            lines[index] = f"{indent}web_host = 127.0.0.1{newline}"
            return "".join(lines).encode("utf-8")
    if not in_web or insert_at is None:
        return None
    lines.insert(insert_at, f"web_host = 127.0.0.1{newline}")
    return "".join(lines).encode("utf-8")


def smoke_web(timeout: int = 90, port: int = 8000) -> None:
    # 探测地址同时覆盖 IPv4(127.0.0.1) 与主机名(localhost)：web_host=0.0.0.0 时两者均可达；
    # 若 web_host 改为 localhost，macOS 会优先解析为 IPv6(::1)，仅探 IPv4 会误判失败。
    # timeout 取较大值：macOS arm64 冷启动加载 uvicorn/starlette/httpx 较重，40s 易超时（平台性能差异，
    # 非应用缺陷）。
    # 用 ProxyHandler({}) 构造「无代理」opener：macOS 上 urllib 默认读系统代理配置（SystemConfiguration），
    # CI runner 的 localhost 请求可能被路由到不存在的代理而挂起，即便服务已正常监听。
    # 安全护栏（web.py C1）：未启用 Web 认证时拒绝监听非回环地址（config 默认 web_host=127.0.0.1）。
    # 冒烟不得靠注入 DOUYIN_WEB_ALLOW_INSECURE=1 放行：绑定 0.0.0.0 即对所有网卡可达，自建/长期存活的
    # CI runner 上，最长 90 秒的窗口内任何人都能以**无认证**身份读写全部配置、遍历 downloads、启停录制。
    # 改为把本次冒烟的配置**显式覆盖为回环地址**（护栏保持生效）：临时改写发布目录 config/config.ini 的
    # [Web] web_host，冒烟后按字节还原（不改变发布物内容），探活仍走 127.0.0.1 且验证真实启动路径；
    # 写失败时退回「不注入任何变量」——Web 冒烟因护栏拒绝启动而失败，属可接受的 fail-closed。
    exe = RELEASE_DIR / f"{APP_NAME}-Web{EXE_SUFFIX}"
    hosts = ("127.0.0.1", "localhost")
    print(f"[smoke:web] 启动 {exe}，探活 http://127.0.0.1:{port}/（最长 {timeout}s）...")
    # M-05（2026-10-30）：补丁的 with 窗口必须包住整个探活循环（至少到子进程被 _finish 终止）。
    # 原实现只包住 _launch——finally 的按字节还原在 spawn 后毫秒级执行，而冻结 exe 要经解释器启动
    # + import 链之后才读配置（秒级之后），补丁对子进程从未生效过（当前模板 web_host=127.0.0.1 恰好
    # 使补丁字节恒等才没显形）；模板一旦改回 0.0.0.0，无认证时子进程会读到还原值触发 C1 闸门拒绝启动。
    with _loopback_web_host():
        proc = _launch(exe)
        ok = False
        start = time.time()
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:
            while time.time() - start < timeout and proc.poll() is None:
                for host in hosts:
                    try:
                        with cast(http.client.HTTPResponse, opener.open(f"http://{host}:{port}/", timeout=3)) as resp:
                            if resp.status == 200:
                                ok = True
                                break
                    except Exception:
                        continue
                if ok:
                    break
                time.sleep(1)
        finally:
            _finish(proc, "web", expect_alive=True)
    if not ok:
        raise RuntimeError(f"[smoke:web] {timeout}s 内 HTTP 探活失败（端口 {port} 被占用或启动过慢也会导致此错误）")
    print("[smoke:web] HTTP 探活成功 ✅")


# 冒烟：启动 GUI 数秒确认窗口存活，无显示环境自动跳过
def smoke_gui(timeout: int = 8) -> None:
    if sys.platform not in ("win32", "darwin") and not os.environ.get("DISPLAY"):
        print("[smoke:gui] 无显示环境（DISPLAY 未设置），跳过 GUI 冒烟测试")
        return
    exe = RELEASE_DIR / f"{APP_NAME}-GUI{EXE_SUFFIX}"
    print(f"[smoke:gui] 启动 {exe}（运行 {timeout}s 后终止）...")
    proc = _launch(exe)
    start = time.time()
    while time.time() - start < timeout and proc.poll() is None:
        time.sleep(0.5)
    # GUI 为 windowed 模式，stdout 通常为空；崩溃时进程会提前非零退出。豁免 headless（无系统托盘）环境下
    # 托盘库打印的良性 "Failed to dock icon" 堆栈（机理与出处见 _finish 注释）。
    _finish(proc, "gui", expect_alive=True, ignore_patterns=("Failed to dock icon",))


# 依次运行 CLI/Web/GUI 冒烟测试，全部通过才算成功
def smoke_test() -> None:
    _prepare_url_config()
    smoke_cli()
    smoke_web()
    smoke_gui()
    print("[smoke] 全部冒烟测试通过 ✅")


def _ensure_utf8_streams() -> None:
    # Windows CI 的 stdout/stderr 默认 cp1252，输出中文日志会抛 UnicodeEncodeError；重配置为 UTF-8，并让
    # 后续派生的 Python 子进程也用 UTF-8。
    # errors 必须显式给 "replace"：reconfigure 只传 encoding 时会把错误处理器**重置为 "strict"**。本函数在
    # pytest 进程内被调用时（tests/test_build_exe.py 三条用例经 main() 调用），sys.stdout/stderr 正是 pytest
    # fd 捕获的 EncodedFile（原 errors="replace"），裸调等于把框架资产就地改成 strict，此后任何非 UTF-8 字节
    # 落进捕获文件都会在收尾读回时抛 UnicodeDecodeError，表现为「pytest 整轮无结论 + 无关用例报 FAILED/ERROR」
    # （故障根因见 DIAGNOSIS_2026-09-23_pytest-teardown-crash.md）。与 scripts/run_gates.py 的
    # 同款实现同一口径，改一侧须同步另一侧（那里已是 replace）。
    os.environ["PYTHONUTF8"] = "1"
    for s in (sys.stdout, sys.stderr):
        reconfigure = getattr(s, "reconfigure", None)
        if callable(reconfigure):
            try:
                _ = reconfigure(encoding="utf-8", errors="replace")
            except ValueError, OSError:
                pass


# 解析命令行参数并驱动打包/可选冒烟/可选压缩的全流程
def main() -> None:
    global _PIN_SOURCE_OVERRIDE, _REQUIRE_PINNED_OVERRIDE
    _ensure_utf8_streams()
    parser = argparse.ArgumentParser(description=f"{APP_NAME} 打包脚本")
    _ = parser.add_argument("--smoke", action="store_true", help="打包后运行冒烟测试")
    _ = parser.add_argument("--no-zip", action="store_true", help="跳过 zip 压缩")
    _ = parser.add_argument("--no-runtime", action="store_true", help="跳过 ffmpeg/node 打包（用户运行时自动下载）")
    _ = parser.add_argument(
        "--dual", action="store_true", help="同时生成 lite（无运行时）与 full（下载并打包 ffmpeg+node）两个 zip"
    )
    # 发布路径 fail-closed。CI 未显式传参时也自动开启（GITHUB_ACTIONS=true）；
    # 这两个参数存在的意义是让「本地也要严格」与「临时放宽排障」两种意图都写在命令行里。
    _ = parser.add_argument(
        "--require-pinned",
        action="store_true",
        default=False,
        help="运行时二进制缺钉定时终止构建（CI 默认已开启，本参数用于本地显式严格化）",
    )
    _ = parser.add_argument(
        "--allow-unpinned",
        action="store_true",
        default=False,
        help="仅本地排障：即使在 CI 环境下也对未钉定的运行时二进制只告警不终止（不得用于发布）",
    )
    # 在线来源层默认关闭：开启后才会联网拉官方清单（语义见「运行时钉定的在线来源」节头注释）。
    _ = parser.add_argument(
        "--pin-source",
        choices=list(_PIN_SOURCE_MODES),
        default=None,
        help=(
            "运行时钉定的在线来源策略：off（默认，只用内置表、不联网）/ "
            "verify（拉取官方清单后只与内置表比对，不一致即告警或终止）/ "
            "adopt（signed 槽位验签通过即采纳；advisory 槽位须逐槽登记 "
            "ADVISORY-ADOPT-ACKNOWLEDGED 放行标记才采纳）"
        ),
    )
    args = parser.parse_args()
    smoke = cast(bool, args.smoke)
    no_zip = cast(bool, args.no_zip)
    no_runtime = cast(bool, args.no_runtime)
    dual = cast(bool, args.dual)
    if args.require_pinned and args.allow_unpinned:
        raise SystemExit("[build][FATAL] --require-pinned 与 --allow-unpinned 互斥")
    # --dual 与 --no-zip 互斥：--dual 分支从不读 no_zip，静默无视会照样压出 lite + full 两个大 zip；
    # 矛盾参数组合必须 fail-fast，而不是让其中一个不起作用。
    if dual and no_zip:
        raise SystemExit("[build][FATAL] --dual 与 --no-zip 互斥（--dual 只产出 lite + full 两个 zip）")
    if args.require_pinned:
        _REQUIRE_PINNED_OVERRIDE = True
    elif args.allow_unpinned:
        _REQUIRE_PINNED_OVERRIDE = False
    if args.pin_source:
        _PIN_SOURCE_OVERRIDE = str(args.pin_source)

    version = read_version()
    print(f"[build] 项目版本：v{version}，平台：{sys.platform}/{platform.machine()}")
    strict = "是（缺钉定即终止构建）" if require_pinned_hashes() else "否（仅本地构建，产物不得发布）"
    print(f"[build] 运行时二进制钉定：槽位 {runtime_slot_key()}，要求钉定={strict}，在线来源={pin_source_mode()}")

    if dual:
        # --dual：PyInstaller 只跑一次，先产 lite 再产 full，避免重复打包。
        run_pyinstaller()
        # 顺序：lite zip → 下载运行时 → full zip → 冒烟。冒烟必须排在**两个** zip 之后——它会往包根写运行期
        # 产物（判据细节见 _clean_runtime_artifacts_from_release 注释），旧顺序让这些产物进了对外 full 包。
        # 这不削弱冒烟：跑的还是 dist/<APP_NAME>/ 那三个 exe 本体（与 zip 内容逐文件同源）；清理 + 实物断言只是第二道，顺序是第一道。
        # 1) lite 版本：仅 config，不含运行时
        _drop_stale_release_zips()
        copy_external_binaries(include_runtime=False)
        _prepare_url_config()  # 确保配置就绪（冒烟测试也需要）
        lite_zip = make_zip(version, suffix="-lite")
        # full 版本：下载并打包 ffmpeg + node
        download_runtime_binaries(RELEASE_DIR)
        full_zip = make_zip(version, suffix="-full")
        _assert_dual_zips_are_two_files(lite_zip, full_zip)
        if smoke:
            smoke_test()
        print(f"[build] 完成。发布目录：{RELEASE_DIR}（已生成 lite + full 两个 zip：{lite_zip.name}、{full_zip.name}）")
        return

    run_pyinstaller()
    copy_external_binaries(include_runtime=not no_runtime)

    # 同上（--dual 分支）：先压缩、后冒烟，zip 内容永不含冒烟产物
    zip_path: Path | None = None
    if not no_zip:
        _drop_stale_release_zips()
        zip_path = make_zip(version)

    if smoke:
        smoke_test()

    print(f"[build] 完成。发布目录：{RELEASE_DIR}" + (f"（产物：{zip_path.name}）" if zip_path else ""))


if __name__ == "__main__":
    main()
