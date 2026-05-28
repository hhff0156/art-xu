#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_banned.py · 从稿件自动抽「被替换/删除的旧词」→ 候选 banned 词表 (PoC v0.1)
================================================================================

痛点:cascade 残留之所以漏,是因为 banned 词表要人肉维护、谁都懒得记。
本脚本扫稿件的 Changelog / 状态行,把「全文替换 X」「X 改为 Y」「删除 X」这类
版本说明里的**旧词**抽出来,生成候选 banned 表 —— 以后 qc.py 就能自动盯着它。

输出仅是**候选**(分高/低置信),要你过一眼再落进 {故事}-qc-config.json 的 "banned"。
高置信 = 带引号的旧词(「X」"X");低置信 = 无引号靠关键词邻近猜的。

跨平台:Python 3 标准库。
入口:  python gen_banned.py <稿件.md> [--json]
"""

import argparse
import json
import pathlib
import re
import sys

# 触发"这是个被弃用的旧词"的关键词
DROP_KW = r"(?:全文替换|替换为|替换|改为|改成|改称|删除|删去|去掉|移除|换成|更名|改名|弃用)"

# 引号里的词(高置信)
QUOTED = re.compile(r"[「『\"“”']([^「』\"“”'，。、\s]{1,12})[」』\"“”']")


def harvest(text):
    high, low = set(), set()
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        # 只看带替换/删除关键词的行(多在 changelog / 状态行)
        if not re.search(DROP_KW, line):
            continue

        quoted = QUOTED.findall(line)
        if quoted:
            # 「全文替换"傻瓜"」→ 旧词通常是关键词"后面"第一个引号词;
            # 「X 改为 Y」→ 旧词是关键词"前面"的引号词。两边都收,人来定。
            for q in quoted:
                high.add(q)
        else:
            # 无引号:抓关键词前面的 2-6 个中文字当低置信候选
            for m in re.finditer(r"([一-鿿]{2,6})\s*" + DROP_KW, line):
                low.add(m.group(1))
            for m in re.finditer(DROP_KW + r"\s*([一-鿿]{2,6})", line):
                low.add(m.group(1))
    # 去掉一些明显不是"词"的噪声
    noise = {"内容", "说明", "方向", "部分", "版本", "全文", "如下", "上游", "下游"}
    high = {w for w in high if w not in noise}
    low = {w for w in low - high if w not in noise}
    return sorted(high), sorted(low)


def main():
    ap = argparse.ArgumentParser(description="从稿件 changelog 自动抽候选 banned 词表(cascade 旧词)")
    ap.add_argument("manuscript", help="稿件 .md")
    ap.add_argument("--json", action="store_true", help="直接输出 qc-config.json 片段")
    a = ap.parse_args()
    p = pathlib.Path(a.manuscript)
    if not p.exists():
        sys.exit(f"[gen_banned] 找不到: {a.manuscript}")
    high, low = harvest(p.read_text(encoding="utf-8"))

    if a.json:
        print(json.dumps({"story": p.stem, "banned": high,
                          "_banned_低置信待核": low}, ensure_ascii=False, indent=2))
        return

    print(f"# {p.name} · 候选 banned 词(请人工核对后落进 config)\n")
    print(f"## 高置信(带引号的旧词)· {len(high)} 个")
    print("  " + ("、".join(high) if high else "(无)"))
    print(f"\n## 低置信(无引号,靠关键词邻近猜)· {len(low)} 个")
    print("  " + ("、".join(low) if low else "(无)"))
    print("\n> 提示:确认是『改稿后本不该再出现』的旧词,才填进 {故事}-qc-config.json 的 banned。")
    print("> 像「傻瓜→傻宝77」这种,填 banned:[\"傻瓜\"];正文若还有它就报警。")


if __name__ == "__main__":
    main()
