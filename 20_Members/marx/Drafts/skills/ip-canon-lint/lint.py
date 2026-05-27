#!/usr/bin/env python3
"""
ip-canon-lint · canon 路径强保护
====================================

按 CLAUDE.md "Canon 路径的特殊保护",拒绝任何对以下路径段的写入:
  - 段名 == "canon"
  - 段名 == "超canon"
  - 段名以 "_canon-" 开头(如 "_canon-XX特定")

调用:
  python lint.py <target_path>

返回码:
  0 → OK
  1 → 调用错误
  2 → BLOCK
"""
from __future__ import annotations

import pathlib
import sys


def is_canon_path(p: pathlib.Path) -> str | None:
    """返回违规理由(中文),或 None"""
    for seg in p.parts:
        if seg == "canon":
            return "路径段名 'canon' 命中"
        if seg == "超canon":
            return "路径段名 '超canon' 命中"
        if seg.startswith("_canon-"):
            return f"路径段名 '{seg}' 以 '_canon-' 开头"
    return None


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: lint.py <target_path>", file=sys.stderr)
        return 1
    target = pathlib.Path(argv[1])
    reason = is_canon_path(target)
    if reason:
        print(
            f"BLOCK: {target} 是 canon 路径({reason}),"
            "按 CLAUDE.md 默认禁止 AI 写入"
        )
        return 2
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
