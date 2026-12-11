#!/usr/bin/env python3
"""适配器 MIN_SDK 声明静态检查（read-only，AST 解析，不导入适配器代码）。

断言（对 pyproject 每个 ``erispulse.adapter`` entry-point 类）：
1. 存在 ``min_sdk_version`` 声明（类属性或 ``get_meta()`` 返回字面量）
2. 声明为字符串字面量且 PEP440 可解析
3. 不高于运行环境已安装的 ErisPulse 版本
4. pyproject ``[tool.erispulse].min_sdk``（若存在）与类声明一致

用法：``python check_min_sdk.py [repo_root]``（默认当前目录）。
依赖：``packaging``（pytest/build 传递依赖）与已安装的 ErisPulse 元数据。
"""

import ast
import importlib.metadata
import sys
import tomllib
from pathlib import Path

from packaging.version import InvalidVersion, Version

SKIP_DIRS = {".venv", "__pycache__", "tests", "test", ".git"}


def find_class(root: Path, module: str, cls: str):
    base = root / module.replace(".", "/")
    if not base.is_dir():
        raise FileNotFoundError(f"entry-point 模块目录不存在: {base}")
    for path in sorted(base.rglob("*.py")):
        if any(part in SKIP_DIRS for part in path.relative_to(base).parts[:-1]):
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef) and node.name == cls:
                return path, node
    raise FileNotFoundError(f"未找到适配器类 {module}:{cls}")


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
    eps = pp.get("project", {}).get("entry-points", {}).get("erispulse.adapter", {})
    if not eps:
        print('::error::pyproject 缺少 [project.entry-points."erispulse.adapter"]')
        return 1
    sdk_version = Version(importlib.metadata.version("ErisPulse"))
    mirror = pp.get("tool", {}).get("erispulse", {}).get("min_sdk")
    errors = []
    seen = set()
    for reg_name, spec in eps.items():
        module, _, cls = spec.partition(":")
        if (module, cls) in seen:
            continue
        seen.add((module, cls))
        label = f"{reg_name} ({module}:{cls})"
        err_count = len(errors)
        try:
            path, node = find_class(root, module, cls)
        except (FileNotFoundError, SyntaxError) as e:
            errors.append(f"{label}: {e}")
            continue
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