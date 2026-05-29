#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tmw-check.py · transmodal-workstation 文档时效性回归(确定性锁)

field report 20260528-002817:skill 加入 vault 后 2-3 天连出 7 个体验 hotfix
(per-user 身份 / 多 tab / 跨会话引用 / ESC 中断 / sparkle 反馈),但 SKILL.md 缺一个
集中的「首次使用须知」入口,关键交互散落各章,新员工首次部署逐一踩坑。本锁确保该节
存在、覆盖 5 个关键交互、并把文档版本锚定到 source;同时校验 setup.sh 末尾打印须知 banner。

注:本轮 GPT 评委 JSON 未能解析,断言取 Opus 4.7 + Gemini 3.1 Pro 两家共识。
为什么不用 run_eval.py:run_eval 的 op 只对 skill 输出文本断言;这里校验 SKILL.md /
setup.sh 的结构与覆盖度(静态文件),故用专用脚本。跨平台:仅 Python3 标准库。
跑法:python tmw-check.py   退出码 0=全绿。
"""
import re
import sys
import pathlib


def find_vault_root(start: pathlib.Path) -> pathlib.Path:
    for d in [start, *start.parents]:
        if (d / ".claude" / "skills").is_dir():
            return d
    raise SystemExit("✗ 找不到 vault 根(向上未发现 .claude/skills)")


ROOT = find_vault_root(pathlib.Path(__file__).resolve())
SKILL = ROOT / ".claude" / "skills" / "transmodal-workstation"
SKILLMD = SKILL / "SKILL.md"
SETUP = SKILL / "setup.sh"
text = SKILLMD.read_text(encoding="utf-8")

# 抽「首次使用须知」章节正文(到下一个 ## 标题为止)
m = re.search(r"##\s*首次使用须知.*?\n(.*?)(?=\n##\s)", text, re.S)
sect = m.group(1) if m else ""

fails: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("  PASS " if cond else "  FAIL ") + msg)
    if not cond:
        fails.append(msg)


print("=== transmodal-workstation 文档时效性 ===")
check(m is not None, "SKILL.md 含 H2『首次使用须知 / Read Before First Open』")
check("ESC" in sect, "  该节提到 ESC 中断")
check("tab" in sect, "  该节提到 tab(多会话)")
check("sparkle" in sect or "视觉" in sect, "  该节提到 sparkle / 视觉反馈")
check("per-user" in sect or "身份" in sect or "WORKSTATION_USER" in sect, "  该节提到 per-user 身份")
check(".workstation" in sect or "历史" in sect, "  该节提到历史落盘 / .workstation")
check(len(sect) >= 200, f"  该节正文 ≥ 200 字(实际 {len(sect)})")
check("last-verified" in text, "SKILL.md 含 last-verified 文档版本锚点")
if SETUP.exists():
    setup_text = SETUP.read_text(encoding="utf-8")
    check("FIRST-RUN" in setup_text or "首次使用" in setup_text, "setup.sh 末尾含 FIRST-RUN TIPS banner")
else:
    print("  (跳过 setup.sh 检查:文件不存在)")

print("\n" + ("ALL PASS" if not fails else f"FAIL: {len(fails)} 项"))
sys.exit(1 if fails else 0)
