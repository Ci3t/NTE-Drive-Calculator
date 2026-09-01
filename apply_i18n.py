# -*- coding: utf-8 -*-
"""Apply i18n translations to literal-position Chinese strings.

Safe by construction:
- Only AST string-constant nodes in a *translatable* position are touched: not
  dict keys, not set members, not module/function/class docstrings.
- The exact literal text comes from ``ast.get_source_segment`` (Python's
  col_offset/end_col_offset are unreliable for wide CJK columns, so we never
  trust end_col_offset directly). The start offset (col_offset) is reliable, so
  we splice using start + len(segment).
- Before replacing we verify ``src[start:start+len(segment)] == segment``.
  Merged adjacency ("a" "b") and escapes fail this and are skipped, so a
  neighbouring literal can never be clobbered.
- Only values in TRANSLATE are applied. f-string segment replacements are
  inserted verbatim (no surrounding quotes) and any translation containing a
  brace is rejected so interpolation is preserved.

Everything else (SKIP entries, structured diagnostics, SQL, regex, property_id
paths, config/data keys) is left untouched.
"""
from __future__ import annotations

import ast
import json
import os
import sys

import i18n_map
SKIP = i18n_map.SKIP
TRANSLATE = i18n_map.TRANSLATE

SRC_ROOT = "src"
EXCLUDE = {"i18n_map.py", "apply_i18n.py"}
CST = ast.Constant


def collect_docstring_ids(tree: ast.AST) -> set[int]:
    ids: set[int] = set()

    def first_of(body):
        if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, CST):
            if isinstance(body[0].value.value, str):
                ids.add(id(body[0].value))

    first_of(tree.body)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            first_of(node.body)
    return ids


def is_translatable(node: CST, parent: ast.AST, doc_ids: set[int]) -> bool:
    if id(node) in doc_ids:
        return False
    if isinstance(parent, ast.Dict) and node in parent.keys:
        return False
    if isinstance(parent, ast.Set):
        return False
    return True


def line_starts(src: str) -> list[int]:
    starts = [0]
    for i, ch in enumerate(src):
        if ch == "\n":
            starts.append(i + 1)
    return starts


def process(path: str) -> tuple[int, dict[str, set[str]]]:
    src = open(path, encoding="utf-8").read()
    tree = ast.parse(src, filename=path)
    doc_ids = collect_docstring_ids(tree)
    starts = line_starts(src)

    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            setattr(child, "_parent", parent)

    edits: list[tuple[int, int, str]] = []
    unmapped: dict[str, set[str]] = {}

    for node in ast.walk(tree):
        if not (isinstance(node, CST) and isinstance(node.value, str)):
            continue
        value = node.value
        parent = getattr(node, "_parent", None)
        if not is_translatable(node, parent, doc_ids):
            continue
        if value in SKIP:
            continue
        # AST ``col_offset`` is measured in UTF-8 bytes of the line while
        # ``starts`` records character offsets, so convert before splicing.
        # ASCII-prefixed lines (the common case) are unaffected: bytes == chars.
        _line_end = starts[node.lineno] if node.lineno < len(starts) else len(src)
        _col_bytes = src[starts[node.lineno - 1] : _line_end].encode("utf-8")[: node.col_offset]
        start = starts[node.lineno - 1] + len(_col_bytes.decode("utf-8"))
        segment = ast.get_source_segment(src, node)
        if (
            segment is None
            or not (len(segment) >= 1 and segment[0] in ('"', "'"))
            or isinstance(parent, ast.JoinedStr)
            or src[start : start + len(segment)] != segment
        ):
            if any("\u4e00" <= ch <= "\u9fff" for ch in value):
                unmapped.setdefault(path, set()).add(value)
            continue
        en = TRANSLATE.get(value)
        if not en or "{" in en or "}" in en:
            if any("\u4e00" <= ch <= "\u9fff" for ch in value):
                unmapped.setdefault(path, set()).add(value)
            continue
        # Rebuild a valid Python literal for the original delimiter. json.dumps
        # escapes newlines/quotes/backslashes, so the result is a single valid
        # literal; we only swap the surrounding quotes to match the source so
        # we never introduce a quote that closes a surrounding (f-)string.
        seg = segment
        is_triple = seg[:3] in ('"""', "'''")
        lit = json.dumps(en)
        if is_triple:
            out = seg[:3] + lit[1:-1] + seg[-3:]
        elif seg[0] == "'":
            out = "'" + lit[1:-1].replace("'", "\\" + "'") + "'"
        else:
            out = lit
        edits.append((start, start + len(segment), out))

    if edits:
        edits.sort(key=lambda e: e[0], reverse=True)
        for start, end, replacement in edits:
            src = src[:start] + replacement + src[end:]
        open(path, "w", encoding="utf-8").write(src)
        return len(edits), {}
    return 0, unmapped


def main() -> int:
    changed = 0
    unmapped: dict[str, set[str]] = {}
    for root, _dirs, files in os.walk(SRC_ROOT):
        for name in files:
            if not name.endswith(".py") or name in EXCLUDE:
                continue
            path = os.path.join(root, name)
            n, um = process(path)
            changed += n
            for k, v in um.items():
                unmapped.setdefault(k, set()).update(v)
    print(f"translations applied: {changed}")
    print(f"unmapped CJK literals (left untouched): {sum(len(v) for v in unmapped.values())} across {len(unmapped)} files")
    for path, vals in unmapped.items():
        print(f"  {path}: {len(vals)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
