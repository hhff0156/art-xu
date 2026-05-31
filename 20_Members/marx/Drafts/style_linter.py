#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
style_linter.py — 风格卡确定性断言器(杀手锏一:文风量化 linter 的离线版)

【这是什么】
  读一份「风格卡」(style-card)+ 一篇中文正文,跑**确定性**度量并断言:
    1. 平均句长达标(偏离风格卡 ±容忍带 → 红)
    2. 禁用词命中(套话/翻译腔词 → 列出)
    3. 虚词密度(的/了/着/地/得 占比超上限 → 翻译腔风险)
    4. 对白占比偏离(叙述/对白失衡)
  全程不调 LLM、可重复、可进 run_eval.py 回归。= Claude-Book style-linter 的中文版。

【为什么确定性】
  报告杀手锏一:把"作家风格"从散文式软描述(易漂移、不可校验)升级成
  可断言、可回归测试的量化规则。LLM-judge 只做语义兜底,不单独依赖。

【跨平台】 Python 3.8+ 纯标准库,零依赖(不引 pyyaml,按 §5.x)。入口写 python。

【用法】
  python style_linter.py --prose 跑鞋小说.md --card style-card.txt
  # 不给 --card 用内置默认阈值(通用严肃文学档)
  可选:
    --narration-only   先剥表格/标题/引用/代码块(同 entity_scan,只量散文)
    --json             以 JSON 输出(喂 eval / CI)
  返回码:0=全过  2=有断言失败(可当门用)  1=调用错误

【风格卡格式】 极简 key=value 文本(零依赖,不用 YAML):
    平均句字数=18
    句长容忍带=0.20
    虚词密度上限=0.12
    对白占比=0.45
    对白占比容忍带=0.20
    禁用词=然后,其实,仿佛,似乎,的时候

【治理】 本脚本 Drafts 草稿。目标技能「作家风格大师」属治理类,
  落地须 review→Move→PR。本文件不改任何 skill。
"""

import argparse
import json
import re
import sys
from pathlib import Path

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.DOTALL)
META_LINE_RE = re.compile(r"^\s*(\||#{1,6}\s|>|```|~~~)")
# 句子终止符(中英全半角)
SENT_END = "。！？!?…；;"
# 虚词(中文功能词,翻译腔/欧化长句的指标)
FUNCTION_WORDS = ["的", "了", "着", "地", "得"]
# 对白引号对:「」/ 中文“” / 直引号 "...".
# 真实 IDB 稿用直引号 " 居多(中文 vault 实测),不止全角,故三种都认。
DIALOG_RE = re.compile(r'[「“][^」”]*[」”]|"[^"]*"')
CJK_RE = re.compile(r"[一-鿿]")

DEFAULT_CARD = {
    "平均句字数": 20.0,
    "句长容忍带": 0.30,
    "虚词密度上限": 0.15,
    "对白占比": 0.40,
    "对白占比容忍带": 0.30,
    "禁用词": ["然后", "其实", "仿佛", "似乎", "的时候", "进行了", "做出了"],
}


def split_frontmatter(text):
    m = FM_RE.match(text)
    if not m:
        return "", text
    return m.group(1), text[m.end():]


def strip_meta(body):
    """剥非叙事行:表格/标题/引用/代码块,只留散文(同 entity_scan 口径)。"""
    out, in_fence = [], False
    for line in body.splitlines():
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence or META_LINE_RE.match(line):
            continue
        out.append(line)
    return "\n".join(out)


def load_card(path):
    card = dict(DEFAULT_CARD)
    if not path:
        return card
    for raw in Path(path).read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k, v = k.strip(), v.strip()
        if k == "禁用词":
            card[k] = [w.strip() for w in re.split(r"[,，]", v) if w.strip()]
        else:
            try:
                card[k] = float(v)
            except ValueError:
                pass
    return card


def cjk_count(text):
    return len(CJK_RE.findall(text))


def split_sentences(text):
    """按句末标点切句,返回非空句列表(只看含 CJK 的句)。"""
    buf, sents = [], []
    for ch in text:
        buf.append(ch)
        if ch in SENT_END:
            s = "".join(buf).strip()
            if cjk_count(s):
                sents.append(s)
            buf = []
    tail = "".join(buf).strip()
    if cjk_count(tail):
        sents.append(tail)
    return sents


def measure(prose, card):
    total_cjk = cjk_count(prose)
    sents = split_sentences(prose)
    sent_lens = [cjk_count(s) for s in sents if cjk_count(s)]
    avg_len = sum(sent_lens) / len(sent_lens) if sent_lens else 0.0

    fw_total = sum(prose.count(w) for w in FUNCTION_WORDS)
    fw_density = fw_total / total_cjk if total_cjk else 0.0

    dialog_chars = sum(cjk_count(m) for m in DIALOG_RE.findall(prose))
    dialog_ratio = dialog_chars / total_cjk if total_cjk else 0.0

    banned = {}
    for w in card["禁用词"]:
        c = prose.count(w)
        if c:
            banned[w] = c

    return {
        "总字数": total_cjk,
        "句数": len(sent_lens),
        "平均句字数": round(avg_len, 1),
        "虚词密度": round(fw_density, 3),
        "对白占比": round(dialog_ratio, 3),
        "禁用词命中": banned,
    }


def assertions(m, card):
    """返回 [(名称, pass?, 详情)]。确定性,可回归。"""
    res = []

    target, band = card["平均句字数"], card["句长容忍带"]
    lo, hi = target * (1 - band), target * (1 + band)
    ok = lo <= m["平均句字数"] <= hi
    res.append(("平均句长达标", ok,
                f"实测 {m['平均句字数']} 字,目标 {target}±{int(band*100)}% → [{lo:.1f}, {hi:.1f}]"))

    ok = not m["禁用词命中"]
    detail = "无命中" if ok else ", ".join(f"{w}×{c}" for w, c in m["禁用词命中"].items())
    res.append(("禁用词", ok, detail))

    limit = card["虚词密度上限"]
    ok = m["虚词密度"] <= limit
    res.append(("虚词密度(翻译腔)", ok,
                f"实测 {m['虚词密度']},上限 {limit}"))

    dt, db = card["对白占比"], card["对白占比容忍带"]
    lo2, hi2 = dt * (1 - db), dt * (1 + db)
    ok = lo2 <= m["对白占比"] <= hi2
    res.append(("对白占比", ok,
                f"实测 {m['对白占比']},目标 {dt}±{int(db*100)}% → [{lo2:.2f}, {hi2:.2f}]"))
    return res


def render(m, asserts, card):
    L = ["# 风格 linter 报告\n"]
    n_fail = sum(1 for _, ok, _ in asserts if not ok)
    L.append(f"- 总字数(CJK): {m['总字数']} · 句数: {m['句数']}")
    L.append(f"- 断言: {len(asserts)-n_fail}/{len(asserts)} 通过"
             + (f" · ⚠ {n_fail} 项失败" if n_fail else " · ✅ 全过") + "\n")
    L.append("## 确定性断言\n")
    L.append("| 断言 | 结果 | 详情 |")
    L.append("|---|---|---|")
    for name, ok, detail in asserts:
        L.append(f"| {name} | {'✅' if ok else '❌'} | {detail} |")
    L.append("")
    L.append("## 度量明细\n")
    L.append(f"- 平均句字数: {m['平均句字数']}")
    L.append(f"- 虚词密度(的/了/着/地/得): {m['虚词密度']}")
    L.append(f"- 对白占比: {m['对白占比']}")
    if m["禁用词命中"]:
        L.append(f"- 禁用词命中: " + ", ".join(f"{w}×{c}" for w, c in m["禁用词命中"].items()))
    L.append("")
    L.append("> 确定性度量,可重复、可进 run_eval.py 回归。LLM-judge 只做语义兜底。"
             "中文按字(非词)计;虚词/对白占比为子串近似,趋势可信、绝对值勿苛求。")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="风格卡确定性断言器(杀手锏一)")
    ap.add_argument("--prose", required=True, help="中文正文 .md")
    ap.add_argument("--card", help="风格卡 key=value 文本;省略用内置默认")
    ap.add_argument("--narration-only", action="store_true",
                    help="先剥表格/标题/引用/代码块,只量散文")
    ap.add_argument("--json", action="store_true", help="JSON 输出(喂 eval/CI)")
    args = ap.parse_args()

    p = Path(args.prose)
    if not p.is_file():
        print(f"错误:正文不存在 -> {args.prose}", file=sys.stderr)
        sys.exit(1)

    card = load_card(args.card)
    _, body = split_frontmatter(p.read_text(encoding="utf-8", errors="ignore"))
    if args.narration_only:
        body = strip_meta(body)

    m = measure(body, card)
    asserts = assertions(m, card)
    n_fail = sum(1 for _, ok, _ in asserts if not ok)

    if args.json:
        print(json.dumps({
            "metrics": m,
            "assertions": [{"name": n, "pass": ok, "detail": d} for n, ok, d in asserts],
            "fail": n_fail,
        }, ensure_ascii=False, indent=2))
    else:
        print(render(m, asserts, card))

    sys.exit(2 if n_fail else 0)


if __name__ == "__main__":
    main()
