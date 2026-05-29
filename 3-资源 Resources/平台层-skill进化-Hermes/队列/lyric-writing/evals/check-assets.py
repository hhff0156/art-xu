#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check-assets.py · lyric-writing 资产健康度回归(确定性锁)

为什么不用 run_eval.py:run_eval 的 op(contains/regex/line1_max)只对 skill 的
"输出文本"做断言;而 lyric-writing 的核心资产是结构化数据(中华新韵 18 部表),
需要"解析韵部 / 行内去重 / 跨文件 header 一致 / description anchor 计数"这类
结构断言,不是文本正则能表达的。故用本专用脚本做 evals 规范 §1 的 ② 确定性锁。

跑法:  python check-assets.py     (mac 同学 alias python=python3)
退出码:0 = 全绿;1 = 有失败(详情打印)。
来源 field report:20260528-002817。跨平台:仅用 Python3 标准库。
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
SKILL = ROOT / ".claude" / "skills" / "lyric-writing"
ASSET = SKILL / "assets" / "中华新韵-18部.md"
REF = SKILL / "references" / "zh" / "押韵分类.md"
SKILLMD = SKILL / "SKILL.md"

fails: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("  PASS " if cond else "  FAIL ") + msg)
    if not cond:
        fails.append(msg)


def parse_rhyme_table(text: str) -> dict[str, str]:
    """解析形如 | 1 | 麻韵 | ... | 例字 | 的主表行,返回 {韵部名: 例字串}。"""
    rows: dict[str, str] = {}
    for line in text.splitlines():
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        rows[cells[1]] = cells[-1]
    return rows


asset_text = ASSET.read_text(encoding="utf-8")
ref_text = REF.read_text(encoding="utf-8")
skill_text = SKILLMD.read_text(encoding="utf-8")

print("=== lyric-writing 资产健康度 ===")

# 1. 18 部齐全(主表编号 1..18)
nums = sorted({int(n) for n in re.findall(r"^\|\s*(\d+)\s*\|", asset_text, re.M) if int(n) <= 18})
check(nums == list(range(1, 19)), f"中华新韵主表 18 部齐全(发现 {len(nums)} 部)")

# 2. 无口语化注释
check("不算" not in asset_text, "assets 不含『不算』口语注释")
check("!" not in asset_text and "！" not in asset_text, "assets 不含感叹号注释")

# 3. 每个韵部行内例字唯一(跳过占位 —)
asset_rows = parse_rhyme_table(asset_text)
dup_found = []
for name, ex in asset_rows.items():
    if "—" in ex or not ex:
        continue
    chars = [re.sub(r"[(（].*?[)）]", "", c).strip() for c in re.split(r"[、，,]", ex)]
    chars = [c for c in chars if c]
    if len(set(chars)) != len(chars):
        dup = sorted({c for c in chars if chars.count(c) > 1})
        dup_found.append(f"{name}:{dup}")
check(not dup_found, "每韵部行内例字唯一" + (f" — 重复:{dup_found}" if dup_found else ""))

# 4. 跨文件 header 一致(assets 主表 vs references 主表 的韵部名集合)
asset_names = {n for n in asset_rows if n.endswith("韵")}
ref_names = {n for n in parse_rhyme_table(ref_text) if n.endswith("韵")}
diff = asset_names ^ ref_names
check(asset_names == ref_names,
      f"assets/references 韵部 header 集合一致(assets {len(asset_names)} / ref {len(ref_names)}"
      + (f";差异 {diff}" if diff else "") + ")")

# 5. description 含 TRIGGER-PHRASES-ANCHOR 且 phrase >= 22
m = re.search(r"TRIGGER-PHRASES-ANCHOR:\s*\[([^\]]+)\]", skill_text)
check(m is not None, "SKILL.md description 含 TRIGGER-PHRASES-ANCHOR 行")
if m:
    phrases = [p for p in m.group(1).split("|") if p.strip()]
    check(len(phrases) >= 22, f"anchor phrase 数 >= 22(实际 {len(phrases)})")

print("\n" + ("ALL PASS" if not fails else f"FAIL: {len(fails)} 项"))
sys.exit(1 if fails else 0)
