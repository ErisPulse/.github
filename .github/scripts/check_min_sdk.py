#!/usr/bin/env python3
"""组件 MIN_SDK 声明静态检查（read-only，AST 解析，不导入组件代码）。

覆盖四类组件入口点组：
- ``erispulse.adapter`` / ``erispulse.module``：类属性或 ``get_meta()`` 返回字面量
- ``erispulse.driver.*``（含旧组 ``erispulse.storage.backends``）：类属性
- ``erispulse.cli.commands``：类属性

断言（对 pyproject 每个受检入口点类）：
1. 存在 ``min_sdk_version`` 声明（``get_meta()`` 优先于类属性，与运行时 resolver 口径一致）
2. 声明为字符串字面量且 PEP440 可解析
3. 不高于运行环境已安装的 ErisPulse 版本
4. pyproject ``[tool.erispulse].min_sdk``（若存在）与类声明一致

入口点可指向类（``module:Class``）或模块（``module``，驱动自注册形态）：
模块形态下驱动取 ``register_*`` 调用引用的类，CLI 取 ``Command`` 子类。

用法：``python check_min_sdk.py [repo_root]``（默认当前目录）。
依赖：``packaging``（pytest/build 传递依赖）与已安装的 ErisPulse 元数据；Python 3.10 另需 ``tomli``（pytest 传递依赖）。
"""

import ast
import importlib.metadata
import sys

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib
from pathlib import Path

from packaging.version import InvalidVersion, Version

SKIP_DIRS = {".venv", "__pycache__", "tests", "test", ".git", "build", "dist"}

FIXED_GROUPS = (
    "erispulse.adapter",
    "erispulse.module",
    "erispulse.cli.commands",
    "erispulse.storage.backends",
)
DRIVER_PREFIX = "erispulse.driver."


def checked_groups(eps: dict) -> list[str]:
    return [g for g in eps if g in FIXED_GROUPS or g.startswith(DRIVER_PREFIX)]


def module_roots(root: Path, module: str) -> list[Path]:
    """入口点模块的候选路径（兼容 src 布局与文件/包两种形态）。"""
    rel = module.replace(".", "/")
    bases = [root, root / "src"]
    out = []
    for base in bases:
        f = base / (rel + ".py")
        d = base / rel
        if f.is_file():
            out.append(f)
        if d.is_dir():
            out.append(d)
    return out


def iter_py(path: Path):
    if path.is_file():
        yield path
        return
    for p in sorted(path.rglob("*.py")):
        if any(part in SKIP_DIRS for part in p.relative_to(path).parts[:-1]):
            continue
        yield p


def parse_py(path: Path):
    try:
        return ast.parse(path.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return None


def find_class(root: Path, module: str, cls: str):
    candidates = module_roots(root, module)
    if not candidates:
        raise FileNotFoundError(f"entry-point 模块不存在: {module}")
    for path in candidates:
        for f in iter_py(path):
            tree = parse_py(f)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and node.name == cls:
                    return f, node
    raise FileNotFoundError(f"未找到组件类 {module}:{cls}")


def find_module_classes(root: Path, module: str, group: str):
    """模块形态入口点：定位组件类（驱动=register_* 引用的类；CLI=Command 子类）。"""
    candidates = module_roots(root, module)
    if not candidates:
        raise FileNotFoundError(f"entry-point 模块不存在: {module}")
    classes: dict[str, tuple[Path, ast.ClassDef]] = {}
    registered: set[str] = set()
    for path in candidates:
        for f in iter_py(path):
            tree = parse_py(f)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    classes.setdefault(node.name, (f, node))
                if group.startswith(DRIVER_PREFIX) or group == "erispulse.storage.backends":
                    if isinstance(node, ast.Call):
                        fn = node.func
                        name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else "")
                        if name.startswith("register"):
                            for arg in node.args:
                                if isinstance(arg, ast.Name):
                                    registered.add(arg.id)
    if group.startswith(DRIVER_PREFIX) or group == "erispulse.storage.backends":
        picked = [(classes[n][0], classes[n][1]) for n in sorted(registered) if n in classes]
    else:
        picked = [
            (f, node)
            for f, node in classes.values()
            if any(
                (isinstance(b, ast.Name) and b.id == "Command")
                or (isinstance(b, ast.Attribute) and b.attr == "Command")
                for b in node.bases
            )
        ]
    if not picked:
        raise FileNotFoundError(f"模块 {module} 中未定位到组件类（{group}）")
    return picked


def str_literal(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def declaration(cls_node):
    """按运行时 resolver 口径提取声明：get_meta() 优先于类属性。"""
    for stmt in cls_node.body:
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)) and stmt.name == "get_meta":
            for sub in ast.walk(stmt):
                if not isinstance(sub, ast.Return) or sub.value is None:
                    continue
                value = sub.value
                if isinstance(value, ast.Dict):
                    for key, val in zip(value.keys, value.values):
                        if isinstance(key, ast.Constant) and key.value == "min_sdk_version":
                            return str_literal(val), "get_meta()"
                elif isinstance(value, ast.Call):
                    for kw in value.keywords:
                        if kw.arg == "min_sdk_version":
                            return str_literal(kw.value), "get_meta()"
    for stmt in cls_node.body:
        targets = []
        if isinstance(stmt, ast.Assign):
            targets = stmt.targets
        elif isinstance(stmt, ast.AnnAssign):
            targets = [stmt.target]
        if any(isinstance(t, ast.Name) and t.id == "min_sdk_version" for t in targets):
            return str_literal(stmt.value), "类属性"
    return None, None


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    pp = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    eps = pp.get("project", {}).get("entry-points", {})
    groups = checked_groups(eps)
    if not groups:
        print('::error::pyproject 缺少受检入口点组（erispulse.adapter / erispulse.module / erispulse.driver.* / erispulse.cli.commands）')
        return 1
    sdk_version = Version(importlib.metadata.version("ErisPulse"))
    mirror = pp.get("tool", {}).get("erispulse", {}).get("min_sdk")
    errors = []
    seen = set()
    for group in groups:
        for reg_name, spec in eps[group].items():
            module, _, cls = spec.partition(":")
            if (group, module, cls) in seen:
                continue
            seen.add((group, module, cls))
            label = f"{reg_name} ({group} {module}:{cls})" if cls else f"{reg_name} ({group} {module})"
            err_count = len(errors)
            try:
                if cls:
                    targets = [find_class(root, module, cls)]
                else:
                    targets = find_module_classes(root, module, group)
            except (FileNotFoundError, SyntaxError) as e:
                errors.append(f"{label}: {e}")
                continue
            for path, node in targets:
                value, where = declaration(node)
                if value is None:
                    errors.append(
                        f"{label}: 缺少 min_sdk_version 声明"
                        f"（类属性或 get_meta() 字面量，位置 {path.relative_to(root)}）"
                    )
                    continue
                try:
                    declared = Version(value)
                except InvalidVersion:
                    errors.append(f"{label}: min_sdk_version '{value}' 不是合法 PEP440 版本")
                    continue
                if declared > sdk_version:
                    errors.append(
                        f"{label}: min_sdk_version {value} 高于当前环境 ErisPulse 版本 {sdk_version}"
                    )
                if mirror is not None:
                    try:
                        if Version(str(mirror)) != declared:
                            errors.append(
                                f"{label}: pyproject [tool.erispulse].min_sdk '{mirror}' "
                                f"与{where}声明 '{value}' 不一致"
                            )
                    except InvalidVersion:
                        errors.append(f"{label}: pyproject min_sdk '{mirror}' 不是合法 PEP440 版本")
            if len(errors) == err_count:
                print(f"ok: {label} min_sdk_version={value} ({where}) <= ErisPulse {sdk_version}")
    if errors:
        for msg in errors:
            print(f"::error::{msg}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())