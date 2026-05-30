#!/usr/bin/env python3
# canon-guard pre-commit hook
# 阻止对 canon / 超canon / _canon-* / task/lessons / 方法论银行 的 staged 写盘。
# 覆盖:CANON_WRITE_OK=1 git commit ...
#
# 跨平台 Python 3 标准库(per CLAUDE.md §5.x)。
# 安装:cp 到 .git/hooks/pre-commit 并 chmod +x(Windows 通过 Git Bash 跑)。

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import PurePosixPath

CANON_SEGMENTS = {"canon", "超canon"}
CANON_PREFIX = "_canon-"
SINGLE_GUARD_SEGMENTS = {"方法论银行"}
PAIR_GUARDS = [("task", "lessons")]


def staged_paths() -> list[str]:
    """Return all staged path strings (added / modified / deleted / renamed)."""
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-only"],
        capture_output=True,
        text=True,
        check=True,
    )
    return [line for line in out.stdout.splitlines() if line]


def block_reason(path: str) -> str | None:
    """Return human-readable reason if path is in a guarded zone, else None."""
    parts = PurePosixPath(path).parts
    for i, seg in enumerate(parts):
        if seg in CANON_SEGMENTS:
            return f"canon segment '{seg}'"
        if seg.startswith(CANON_PREFIX):
            return f"sub-canon segment '{seg}'"
        if seg in SINGLE_GUARD_SEGMENTS:
            return f"protected segment '{seg}'"
        for parent_seg, child_seg in PAIR_GUARDS:
            if seg == parent_seg and i + 1 < len(parts) and parts[i + 1] == child_seg:
                return f"protected pair '{parent_seg}/{child_seg}'"
    return None


def main() -> int:
    if os.environ.get("CANON_WRITE_OK") == "1":
        print("[canon-guard] CANON_WRITE_OK=1 set, bypassing.", file=sys.stderr)
        return 0

    blocked: list[tuple[str, str]] = []
    for path in staged_paths():
        reason = block_reason(path)
        if reason:
            blocked.append((path, reason))

    if not blocked:
        return 0

    print(
        "\n[canon-guard] commit blocked. Staged path(s) hit protected zones:",
        file=sys.stderr,
    )
    for path, reason in blocked:
        print(f"  - {path}    ←  {reason}", file=sys.stderr)
    print(
        "\nIf you really intend to write canon / 超canon / _canon-* / task/lessons / "
        "方法论银行\n"
        "(e.g. you are the IP owner doing an intentional canon update), re-run with:\n"
        "    CANON_WRITE_OK=1 git commit ...\n"
        "\n"
        "See: CLAUDE.md §0 (Canon 路径的特殊保护)\n"
        "     20_Members/marx/Drafts/多机vault协作SOP-20260530/README.md §3\n",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
