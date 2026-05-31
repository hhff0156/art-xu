#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ai_slop_gate.py — AI 味检测门(杀手锏四:中文降 AI 味的确定性第一层)

【这是什么】
  插在 P3 责编与 Hermes gate2 之间的一道**确定性**门,抓中文两类典型 AI 味:
    ① 翻译腔 / 译制片味(Claude 中文默认病):套话句式 + 虚词堆砌 + 欧化长句 + "被…所"
    ② 文采炫技 / 堆砌(DeepSeek/豆包病):过度对仗排比 + 四字成语轰炸
  输出每类命中清单 + 判定(翻译腔嫌疑 / 堆砌嫌疑 / 通过),退出码 2 可当门用。

【与 style_linter 的关系】
  **复用** style_linter 的引擎(切句 / CJK 计数 / 虚词密度 / 剥元文本),不复制 parser
  (CLAUDE.md §5:revealjs 复用 html parser 同理)。style_linter 管"是否贴合某作者风格卡"
  (按 IP 校准);本门管"像不像 AI 写的"(跨作者的通用 slop 模式)。两者正交、可叠用。

【为什么先做确定性这层】 Claude-Book 用小模型困惑度门;本门是它的零依赖前置——
  规则表已能抓大部分,且可重复、可进 run_eval.py。第二层(本地 GPU 小模型困惑度)后评估。

【跨平台】 Python 3.8+ 纯标准库,零依赖。入口写 python。
【用法】
  python ai_slop_gate.py --prose 某章.md [--narration-only] [--json]
  返回码:0=通过  2=有 AI 味嫌疑(当门用)  1=调用错误
【治理】 Drafts 草稿。落地涉及责编 skill / Hermes rubric / eval = 治理类,
  须 review→Move→PR(改 rubric 影响全队打分校准,务必单独 PR)。本文件不改任何 skill。
"""

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import style_linter as sl   # noqa: E402  复用引擎

# ── 翻译腔套话黑名单(中文 AI / 译制腔的典型 tell)──
CLICHES = [
    "不禁", "一丝", "一抹", "一缕", "仿佛", "似乎",
    "无法言说", "难以言喻", "难以言表", "无法形容", "无以名状",
    "不争的事实", "的事实", "涌上心头", "油然而生", "五味杂陈",
    "静静地", "缓缓地", "深深地", "轻轻地", "默默地",
    "这一刻", "那一刻", "某种程度上", "值得一提的是",
]
# "被……所……" 欧化被动
BEI_SUO_RE = re.compile(r"被[^,，。！？；、\s]{0,12}所")
# 句内逗号(用于判断长句是否"无切分")
COMMA_RE = re.compile(r"[,，]")
# 切段(找对仗/排比/成语:按标点和空白切短语)
SEG_SPLIT_RE = re.compile(r"[，,、。.！!？?；;：:\s]+")
# 恰好 4 个 CJK 字的短语(成语/四字对仗的近似);注意要整串匹配,非单字
FOUR_CJK_RE = re.compile(r"[一-鿿]{4}\Z")
# 叙事常用字:含这些的四字段更可能是"动作小句"(她爬起来/摔了一下)而非成语,
# 据此把"成语轰炸"从"短句动作排比"里摘出来(实测 跑鞋/充电宝 误报根因)。
COMMON_PROSE = set("她他我你它了的着地得过一不是在这那有就都很和与把被让向来去到说看想")
# "的"——欧化名词化堆叠的标记(被…所 已单列在套话)
DE_RE = re.compile("的")

DEFAULTS = {
    "套话门槛": 3,          # 套话(含被…所)总命中 >= 此 → 翻译腔(实测:人类稿~2,故 3)
    "虚词密度上限": 0.15,    # 复用 style_linter 口径
    "欧化句字数": 45,        # 单句 CJK 字数 > 此
    "欧化句的密度": 0.12,    # 且句内"的"密度 > 此(名词化堆叠);否则只是长句/意识流
    "欧化句门槛": 2,         # 欧化长句数 >= 此 → 翻译腔(单句不独判,防误杀)
    "成语run门槛": 4,        # 连续"成语式"四字短语 run >= 此 → 堆砌(排除动作小句)
}


def is_idiom_like(seg):
    """4 个 CJK 字、且不含叙事常用字 → 近似成语/书面对仗(非动作小句)。"""
    return bool(FOUR_CJK_RE.match(seg)) and not (set(seg) & COMMON_PROSE)


def detect_cliches(text):
    hits = {}
    for w in CLICHES:
        c = text.count(w)
        if c:
            hits[w] = c
    bs = BEI_SUO_RE.findall(text)
    if bs:
        hits["被…所"] = len(bs)
    return hits


def detect_ouhua(text, max_len, de_density):
    """返回 [(句, 字数)] —— 单句够长 且 句内"的"密度高(名词化堆叠=真欧化)。
    只长不够(意识流/英文串/动作流也长),必须叠加"的"密度才算欧化,防误杀。"""
    out = []
    for s in sl.split_sentences(text):
        n = sl.cjk_count(s)
        if n <= max_len:
            continue
        de = len(DE_RE.findall(s))
        if de / n > de_density:
            out.append((s.strip(), n))
    return out


def detect_parallel(text):
    """堆砌:相邻"成语式"四字短语的最长连续 run(排除动作小句)+ 计数。"""
    segs = [s for s in SEG_SPLIT_RE.split(text) if s]
    idiom = [is_idiom_like(s) for s in segs]
    best = run = 0
    for f in idiom:
        run = run + 1 if f else 0
        best = max(best, run)
    idiom_count = sum(idiom)
    return best, idiom_count


def analyze(text, cfg):
    cliches = detect_cliches(text)
    cliche_total = sum(cliches.values())

    total_cjk = sl.cjk_count(text)
    fw = sum(text.count(w) for w in sl.FUNCTION_WORDS)
    fw_density = round(fw / total_cjk, 3) if total_cjk else 0.0

    ouhua = detect_ouhua(text, cfg["欧化句字数"], cfg["欧化句的密度"])
    run, idiom_count = detect_parallel(text)

    # —— 判定(确定性)——
    translationese = (
        cliche_total >= cfg["套话门槛"]
        or fw_density > cfg["虚词密度上限"]
        or len(ouhua) >= cfg["欧化句门槛"]
    )
    purple = run >= cfg["成语run门槛"]
    verdict = []
    if translationese:
        verdict.append("翻译腔嫌疑")
    if purple:
        verdict.append("堆砌嫌疑")
    if not verdict:
        verdict = ["通过"]

    return {
        "套话命中": cliches,
        "套话总数": cliche_total,
        "虚词密度": fw_density,
        "虚词超标": fw_density > cfg["虚词密度上限"],
        "欧化长句": ouhua,
        "成语式最长run": run,
        "成语式短语数": idiom_count,
        "判定": verdict,
    }


def render(r, cfg):
    L = ["# AI 味检测门报告\n"]
    passed = r["判定"] == ["通过"]
    L.append(f"- 判定: {' + '.join(r['判定'])}" + (" ✅" if passed else " ⚠"))
    L.append(f"- 套话命中: {r['套话总数']}(门槛 {cfg['套话门槛']})")
    L.append(f"- 虚词密度: {r['虚词密度']}(上限 {cfg['虚词密度上限']}"
             + (" · 超标" if r['虚词超标'] else "") + ")")
    L.append(f"- 欧化长句: {len(r['欧化长句'])} 句(门槛 {cfg['欧化句门槛']})")
    L.append(f"- 成语式最长 run: {r['成语式最长run']}(门槛 {cfg['成语run门槛']}) · "
             f"成语式短语 {r['成语式短语数']}\n")

    if r["套话命中"]:
        L.append("## 套话句式命中(翻译腔)\n")
        L.append(", ".join(f"`{w}`×{c}" for w, c in r["套话命中"].items()) + "\n")
    if r["欧化长句"]:
        L.append("## 欧化长句(翻译腔)\n")
        for s, n in r["欧化长句"][:5]:
            L.append(f"- ({n}字) {s[:60]}…")
        L.append("")
    if r["成语式最长run"] >= cfg["成语run门槛"]:
        L.append(f"## 过度对仗 / 成语轰炸(堆砌):连续 {r['成语式最长run']} 个成语式四字短语\n")
    L.append("> 确定性第一层,只抓「嫌疑」给人工/Hermes 参考,不替代三模型评委会。"
             "四字短语按「标点切段后等长」近似,非成语词典,趋势可信、个案需核。")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="AI 味检测门(杀手锏四第一层)")
    ap.add_argument("--prose", required=True, help="中文正文 .md")
    ap.add_argument("--narration-only", action="store_true",
                    help="先剥表格/标题/引用/代码块,只检测散文")
    ap.add_argument("--json", action="store_true", help="JSON 输出(喂 eval/CI)")
    args = ap.parse_args()

    p = Path(args.prose)
    if not p.is_file():
        print(f"错误:正文不存在 -> {args.prose}", file=sys.stderr)
        sys.exit(1)

    _, body = sl.split_frontmatter(p.read_text(encoding="utf-8", errors="ignore"))
    if args.narration_only:
        body = sl.strip_meta(body)

    r = analyze(body, DEFAULTS)
    suspicious = r["判定"] != ["通过"]

    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print(render(r, DEFAULTS))

    sys.exit(2 if suspicious else 0)


if __name__ == "__main__":
    main()
