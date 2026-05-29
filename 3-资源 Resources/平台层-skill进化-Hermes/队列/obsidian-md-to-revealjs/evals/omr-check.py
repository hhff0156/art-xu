#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
omr-check.py · obsidian-md-to-revealjs 用法可见性回归(确定性锁)

field report 20260528-002817:新 agent 凭直觉用位置参数 `convert.py <src> -o <out>`
被 argparse 拒绝;SKILL.md 的 --source/--output 用法埋在第 73 行,description 全是
触发词、零调用提示 → 触发到了但不会用。本锁确保「最小调用语法」出现在 agent 第一屏。

为什么不用 run_eval.py:run_eval 的 op 只对 skill 的"输出文本"断言;这里要校验的是
SKILL.md 头部信息架构(静态文件 meta),故用专用脚本。
跑法:  python omr-check.py     (mac 同学 alias python=python3)
退出码:0 = 全绿;1 = 有失败。跨平台:仅用 Python3 标准库。
"""
import sys
import pathlib


def find_vault_root(start: pathlib.Path) -> pathlib.Path:
    for d in [start, *start.parents]:
        if (d / ".claude" / "skills").is_dir():
            return d
    raise SystemExit("✗ 找不到 vault 根(向上未发现 .claude/skills)")


ROOT = find_vault_root(pathlib.Path(__file__).resolve())
SKILLMD = ROOT / ".claude" / "skills" / "obsidian-md-to-revealjs" / "SKILL.md"
text = SKILLMD.read_text(encoding="utf-8")
head = text[:1400]  # agent 节流读 SKILL.md 时大致覆盖的第一屏

fails: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("  PASS " if cond else "  FAIL ") + msg)
    if not cond:
        fails.append(msg)


print("=== obsidian-md-to-revealjs 用法可见性 ===")
check("--source" in head, "SKILL.md 第一屏含 --source flag")
check("--output" in head, "SKILL.md 第一屏含 --output flag")
check("Quick Usage" in head, "SKILL.md 第一屏含 Quick Usage 块")
check("positional" in head.lower() or "位置参数" in head, "第一屏点明不接受位置参数")

print("\n" + ("ALL PASS" if not fails else f"FAIL: {len(fails)} 项"))
sys.exit(1 if fails else 0)
