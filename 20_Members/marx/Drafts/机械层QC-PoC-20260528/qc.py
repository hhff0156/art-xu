#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
机械层 QC · gate2 前置确定性扫描 (PoC v0.1)
============================================

定位:在「三模型评委 / 责编 persona」之前,先用纯本地正则做一道确定性体检。
确定性问题(cascade 残留词 / 永不揭项 / AI-slop 陈词 / 标点格式 / 句式均匀度)
就别浪费 LLM 算力和人脑了 —— 红了直接退回。

设计要点(为什么不是一条 grep):
  * 分区感知:把稿子切成 frontmatter / 代码块 / changelog / 相关笔记 / 正文。
    同一个词出现在【正文】是真残留(ERROR),出现在【changelog/状态行】通常无害(INFO)。
    —— 杯水「傻瓜」全在 changelog(无害),化妆镜「银戒」在正文(真残留),靠这一层区分。
  * 严重度:CRITICAL(永不揭项) > ERROR(正文残留) > WARN(slop/标点) > INFO(元区提及/统计)
  * 退出码:有 CRITICAL/ERROR → 1(可当回归 gate);--strict 时 WARN 也算失败。

跨平台:Python 3 标准库,pathlib,UTF-8;无任何 mac/Unix 专属命令。
入口:  python qc.py <稿件.md> [--config x.json] [--out 报告.md] [--strict]
       (mac 同学 alias python=python3;Windows 默认就是 python)
"""

import argparse
import json
import pathlib
import re
import sys
from collections import Counter

# ---------- 默认 AI-slop 词表(保守起步,按 IP 口味在 config 里增删)----------
# 注意:IDB 等 IP 会"故意"用某些克制句式(如韩江式「她笑了」),
#       所以默认表只放普适的 AI 腔/营销腔,创作陈词放 slop-default.txt 由你自己调。
DEFAULT_SLOP_FALLBACK = [
    # 英文 AI tell(翻译腔里最常漏进来的)
    "delve", "tapestry", "testament to", "vibrant", "pivotal",
    "it's not just", "in today's", "a profound sense", "barely above a whisper",
    # 中文公文/营销腔
    "值得注意的是", "众所周知", "总而言之", "不言而喻", "彰显", "赋能", "闭环", "抓手",
    "在某种程度上", "无疑", "进一步",
]

CJK = r"一-鿿㐀-䶿"
CJK_RE = re.compile(f"[{CJK}]")

# 区域标记
Z_FRONT = "frontmatter"
Z_CODE = "代码块"
Z_CHANGELOG = "changelog"
Z_RELATED = "相关笔记"
Z_STATUS = "状态/元行"
Z_BODY = "正文"

META_ZONES = {Z_FRONT, Z_CODE, Z_CHANGELOG, Z_RELATED, Z_STATUS}


def classify_lines(text):
    """逐行分区,返回 [(行号(1基), 区域, 原文行), ...]。"""
    lines = text.splitlines()
    out = []
    in_front = False
    in_code = False
    cur_section = None  # None / 'changelog' / 'related'
    for i, raw in enumerate(lines, start=1):
        line = raw.rstrip("\n")
        stripped = line.strip()

        # frontmatter:文件最顶端 --- ... ---
        if i == 1 and stripped == "---":
            in_front = True
            out.append((i, Z_FRONT, line))
            continue
        if in_front:
            out.append((i, Z_FRONT, line))
            if stripped == "---":
                in_front = False
            continue

        # 代码块 ``` 围栏(IDB 档案、diff 等都在这里)
        if stripped.startswith("```"):
            in_code = not in_code
            out.append((i, Z_CODE, line))
            continue
        if in_code:
            out.append((i, Z_CODE, line))
            continue

        # 章节切换:## Changelog / ## 相关笔记
        h = re.match(r"^#{1,6}\s*(.+?)\s*$", stripped)
        if h:
            title = h.group(1).lower()
            if "changelog" in title or "更新日志" in title or "变更" in title:
                cur_section = "changelog"
            elif "相关笔记" in title or "相关" == title.strip():
                cur_section = "related"
            else:
                cur_section = None
            out.append((i, Z_BODY, line))
            continue

        if cur_section == "changelog":
            out.append((i, Z_CHANGELOG, line))
            continue
        if cur_section == "related":
            out.append((i, Z_RELATED, line))
            continue

        # 引用块里的"状态行/元信息行"(> 状态: / > 文档编号: / > 上游 ...)
        # 以及任何含 wikilink / .md 路径的引用行(上游约束链等)——都算元区,不当正文扫标点。
        if stripped.startswith(">"):
            inner = stripped.lstrip(">").strip()
            if ("[[" in inner or "]]" in inner or ".md" in inner or
                re.match(r"^(\*\*)?(状态|文档编号|编号|上游|配套|故事名|作家组合|"
                         r"节奏哲学|注意事项|文档类型|适用阶段|maintainer|版本|"
                         r"最后更新|ACCESS|生效时间|编号块位置)", inner)):
                out.append((i, Z_STATUS, line))
                continue

        out.append((i, Z_BODY, line))
    return out


def find_terms(zoned, terms, label, sev_body, sev_meta):
    """在分区文本里找一组词,按区域给不同严重度。terms: list[str]。"""
    findings = []
    if not terms:
        return findings
    # 用 | 拼一个大正则(转义),一次扫描
    pat = re.compile("|".join(re.escape(t) for t in terms if t))
    for lineno, zone, line in zoned:
        for m in pat.finditer(line):
            sev = sev_meta if zone in META_ZONES else sev_body
            findings.append({
                "check": label,
                "sev": sev,
                "line": lineno,
                "zone": zone,
                "term": m.group(0),
                "snippet": snippet(line, m.start(), m.end()),
            })
    return findings


def check_punct(zoned):
    """标点/格式:仅扫正文。重复终止标点 / 中英标点混用 / 行尾空白。"""
    findings = []
    rep = re.compile(r"([。！？，、；])\1")            # 叠标点
    # 中英混用:ASCII 标点 前接 CJK,且 后侧不是字母/数字(排除 文件名.md / 小数 1.1)
    ascii_in_cjk = re.compile(f"(?<=[{CJK}])[,.!?;](?![A-Za-z0-9])")
    for lineno, zone, line in zoned:
        if zone != Z_BODY:
            continue
        for m in rep.finditer(line):
            findings.append(mk("标点·叠标点", "WARN", lineno, zone, m.group(0), snippet(line, m.start(), m.end())))
        for m in ascii_in_cjk.finditer(line):
            findings.append(mk("标点·中英混用", "WARN", lineno, zone, m.group(0), snippet(line, m.start(), m.end())))
        if line != line.rstrip():
            findings.append(mk("格式·行尾空白", "INFO", lineno, zone, "·", line.rstrip()[-12:] + "␣"))
    return findings


def check_uniformity(zoned):
    """句式均匀度(autonovel 的 sentence-uniformity):统计正文句子的开头字。
    只报 INFO 统计,不判失败 —— 给作者一个"是不是太多句子同一个开头"的体感。"""
    body = "\n".join(l for _, z, l in zoned if z == Z_BODY)
    # 句子切分:。！？ 或换行
    sents = [s.strip() for s in re.split(r"[。！？!?\n]+", body) if s.strip()]
    sents = [s for s in sents if CJK_RE.search(s) and len(s) >= 4]
    if len(sents) < 20:
        return [], None
    openers = Counter()
    for s in sents:
        # 去掉行首引号/破折号/空白,取前 2 个 CJK 字
        s2 = s.lstrip("　 \"'“”‘’—-·>*【「（(")
        head = "".join(re.findall(f"[{CJK}]", s2)[:2])
        if head:
            openers[head] += 1
    findings = []
    total = len(sents)
    top = openers.most_common(5)
    for head, cnt in top:
        ratio = cnt / total
        if cnt >= 8 and ratio >= 0.10:
            findings.append(mk("句式·开头重复", "INFO", 0, Z_BODY, head,
                               f"「{head}…」开头 {cnt} 句 / 共 {total} 句({ratio:.0%})"))
    stat = {"total": total, "top": top}
    return findings, stat


def mk(check, sev, line, zone, term, snip):
    return {"check": check, "sev": sev, "line": line, "zone": zone, "term": term, "snippet": snip}


def snippet(line, start, end, pad=12):
    a = max(0, start - pad)
    b = min(len(line), end + pad)
    pre = "…" if a > 0 else ""
    post = "…" if b < len(line) else ""
    return f"{pre}{line[a:start]}【{line[start:end]}】{line[end:b]}{post}"


SEV_ORDER = {"CRITICAL": 0, "ERROR": 1, "WARN": 2, "INFO": 3}
SEV_EMOJI = {"CRITICAL": "🟥", "ERROR": "🟧", "WARN": "🟨", "INFO": "⬜"}


def load_config(path):
    if not path:
        return {}
    p = pathlib.Path(path)
    if not p.exists():
        sys.exit(f"[qc] 找不到 config: {path}")
    return json.loads(p.read_text(encoding="utf-8"))


def load_slop(slop_path, cfg):
    """返回三档 {1:[...],2:[...],3:[...]}。
    词表文件里用整行 [TIER1] / [TIER2] / [TIER3] 切档;无标记则全归 tier1。
    Tier1=见即杀(任一出现报),Tier2=成簇可疑(同段≥3 次才报),Tier3=废话短语(任一出现报)。"""
    tiers = {1: [], 2: [], 3: []}
    cur = 1
    lines = []
    if slop_path and pathlib.Path(slop_path).exists():
        lines = pathlib.Path(slop_path).read_text(encoding="utf-8").splitlines()
    if not lines:
        tiers[1] = list(DEFAULT_SLOP_FALLBACK)
    else:
        for ln in lines:
            s = ln.strip()
            if not s or s.startswith("#"):
                continue
            m = re.match(r"\[TIER([123])\]", s)
            if m:
                cur = int(m.group(1))
                continue
            tiers[cur].append(s)
    tiers[1] += cfg.get("slop_extra", [])         # 故事级"务必抓"进 tier1
    allow = set(cfg.get("slop_allow", []))
    for k in tiers:
        tiers[k] = [t for t in tiers[k] if t not in allow]
    return tiers


def check_slop(zoned, slop_tiers):
    """三档 slop 检查(只扫正文)。Tier1/3 任一出现即 WARN;Tier2 同一段落≥3 次才 WARN。"""
    findings = []
    body = [(n, z, l) for (n, z, l) in zoned if z == Z_BODY]
    for tier, label in ((1, "AI-slop·见即杀"), (3, "AI-slop·废话")):
        findings += find_terms(body, slop_tiers.get(tier, []), label, "WARN", "WARN")
    t2 = [t for t in slop_tiers.get(2, []) if t]
    if t2:
        pat = re.compile("|".join(re.escape(t) for t in t2))

        def flush(buf):
            hits = []
            for (n, z, l) in buf:
                for m in pat.finditer(l):
                    hits.append((n, z, m.group(0), snippet(l, m.start(), m.end())))
            if len(hits) >= 3:                     # 成簇阈值:同段 ≥3
                for (n, z, term, snip) in hits:
                    findings.append(mk(f"AI-slop·成簇({len(hits)}/段)", "WARN", n, z, term, snip))

        para = []
        for (n, z, l) in body:
            if l.strip() == "":
                flush(para)
                para = []
            else:
                para.append((n, z, l))
        flush(para)
    return findings


def main():
    ap = argparse.ArgumentParser(
        description="机械层 QC · gate2 前置确定性扫描 (PoC)。无 LLM、无 API、纯本地。")
    ap.add_argument("manuscript", help="稿件 .md 路径")
    ap.add_argument("--config", help="本故事 qc-config.json(banned / forbidden / slop_extra / slop_allow)")
    ap.add_argument("--slop", help="slop 词表 .txt(每行一词,# 注释);缺省用内置兜底表")
    ap.add_argument("--banned", nargs="*", default=[], help="临时追加 cascade 残留词(命令行)")
    ap.add_argument("--forbidden", nargs="*", default=[], help="临时追加永不揭项(命令行)")
    ap.add_argument("--out", help="把报告写成 markdown 文件")
    ap.add_argument("--strict", action="store_true", help="WARN 也算失败(退出码 1)")
    ap.add_argument("--no-slop", action="store_true", help="跳过 slop 检查")
    ap.add_argument("--no-punct", action="store_true", help="跳过标点检查")
    a = ap.parse_args()

    src = pathlib.Path(a.manuscript)
    if not src.exists():
        sys.exit(f"[qc] 找不到稿件: {a.manuscript}")
    text = src.read_text(encoding="utf-8")
    zoned = classify_lines(text)

    cfg = load_config(a.config)
    banned = list(cfg.get("banned", [])) + a.banned
    forbidden = list(cfg.get("forbidden", [])) + a.forbidden
    slop_tiers = {1: [], 2: [], 3: []} if a.no_slop else load_slop(a.slop, cfg)
    slop_n = sum(len(v) for v in slop_tiers.values())

    findings = []
    # 永不揭项:正文出现即 CRITICAL,元区出现也算 WARN(连状态行都不该写)
    findings += find_terms(zoned, forbidden, "永不揭·L-014", "CRITICAL", "WARN")
    # cascade 残留:正文 ERROR,元区(changelog/状态行)只 INFO
    findings += find_terms(zoned, banned, "cascade·残留词", "ERROR", "INFO")
    # slop:三档(Tier1/3 见即报,Tier2 成簇才报),只扫正文
    findings += check_slop(zoned, slop_tiers)
    if not a.no_punct:
        findings += check_punct(zoned)
    uni_findings, uni_stat = check_uniformity(zoned)
    findings += uni_findings

    findings.sort(key=lambda f: (SEV_ORDER[f["sev"]], f["line"]))

    counts = Counter(f["sev"] for f in findings)
    report = render_report(src, cfg, counts, findings, uni_stat,
                           {"banned": banned, "forbidden": forbidden, "slop_n": slop_n})

    print(report)
    if a.out:
        pathlib.Path(a.out).write_text(report, encoding="utf-8")
        print(f"\n[qc] 报告已写入: {a.out}")

    fail = counts.get("CRITICAL", 0) + counts.get("ERROR", 0)
    if a.strict:
        fail += counts.get("WARN", 0)
    sys.exit(1 if fail else 0)


def render_report(src, cfg, counts, findings, uni_stat, meta):
    L = []
    L.append(f"# 机械层 QC 报告 · {src.name}")
    L.append("")
    L.append(f"- 故事:{cfg.get('story', '(未在 config 标注)')}")
    L.append(f"- 配置:banned {len(meta['banned'])} 词 · forbidden {len(meta['forbidden'])} 词 · slop {meta['slop_n']} 词")
    verdict = "🟥 不通过(有 CRITICAL/ERROR)" if (counts.get("CRITICAL") or counts.get("ERROR")) else "🟩 机械层通过"
    L.append(f"- **结论:{verdict}**")
    L.append(f"- 计数:🟥 {counts.get('CRITICAL',0)} · 🟧 {counts.get('ERROR',0)} · 🟨 {counts.get('WARN',0)} · ⬜ {counts.get('INFO',0)}")
    L.append("")
    if not findings:
        L.append("> 无任何命中。")
        return "\n".join(L)

    L.append("| 严重度 | 检查项 | 行 | 区域 | 命中 | 上下文 |")
    L.append("|---|---|---|---|---|---|")
    for f in findings:
        ln = "—" if f["line"] == 0 else str(f["line"])
        snip = f["snippet"].replace("|", "\\|")
        term = str(f["term"]).replace("|", "\\|")
        L.append(f"| {SEV_EMOJI[f['sev']]} {f['sev']} | {f['check']} | {ln} | {f['zone']} | {term} | {snip} |")
    L.append("")

    if uni_stat:
        L.append("## 句式开头分布(诊断 · 不计失败)")
        L.append(f"- 正文共 {uni_stat['total']} 句;最高频开头:")
        for head, cnt in uni_stat["top"]:
            L.append(f"  - 「{head}…」 × {cnt}")
        L.append("")

    L.append("## 怎么读这份报告")
    L.append("- 🟥 **CRITICAL**:永不揭项(L-014)正文出现 → 合规红线,必须处理。")
    L.append("- 🟧 **ERROR**:cascade 残留词出现在**正文** → 上游改了、下游没跟,真漏网。")
    L.append("- ⬜ 同一词若标在 **changelog/状态行**(元区)→ 通常是版本说明在提它,无害(对照杯水「傻瓜」)。")
    L.append("- 🟨 **WARN**:slop / 标点,人扫一眼定夺;创作故意用的克制句式记得加进 config 的 `slop_allow`。")
    return "\n".join(L)


if __name__ == "__main__":
    main()
