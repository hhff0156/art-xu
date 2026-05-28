#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scan_vault.py · 全库逐故事机械层扫描 (PoC v0.1)
================================================

把 qc.py 的检查批量跑遍一个 IP 目录下的所有故事稿,出一张全库体检表。
用途:一眼看出「哪些故事正文还有 cascade 残留 / slop / 标点问题」。

config 解析:对故事「化妆镜」,优先找
  1) {故事目录}/qc-config.json
  2) {本脚本目录}/samples/{故事}-qc-config.json
没有就只跑 slop+标点(banned/forbidden 为空)。

跨平台:Python 3 标准库;复用同目录 qc.py(import)。
入口:  python scan_vault.py "<IP目录>" [--config-dir samples] [--slop slop-default.txt] [--out 表.md]
"""

import argparse
import pathlib
import sys
from collections import Counter

import qc  # 同目录


MANUSCRIPT_GLOBS = ["*小说.md", "*叙事稿.md"]
SKIP_DIR_MARK = "_backup"


def find_manuscripts(root):
    found = []
    for pat in MANUSCRIPT_GLOBS:
        for p in root.rglob(pat):
            if SKIP_DIR_MARK in str(p):       # 跳过 _vX_backup 历史版本
                continue
            found.append(p)
    # 每个故事目录优先保留「小说」,没有再用「叙事稿」
    by_story = {}
    for p in found:
        story = p.parent.name
        prefer = p.name.endswith("小说.md")
        if story not in by_story or (prefer and not by_story[story].name.endswith("小说.md")):
            by_story[story] = p
    return dict(sorted(by_story.items()))


def locate_config(story, story_dir, config_dir):
    c1 = story_dir / "qc-config.json"
    if c1.exists():
        return c1
    c2 = config_dir / f"{story}-qc-config.json"
    if c2.exists():
        return c2
    return None


def run_one(path, cfg, slop_path):
    text = path.read_text(encoding="utf-8")
    zoned = qc.classify_lines(text)
    banned = list(cfg.get("banned", []))
    forbidden = list(cfg.get("forbidden", []))
    slop_tiers = qc.load_slop(slop_path, cfg)   # 每篇按自己的 slop_allow/extra 解析三档

    findings = []
    findings += qc.find_terms(zoned, forbidden, "永不揭·L-014", "CRITICAL", "WARN")
    findings += qc.find_terms(zoned, banned, "cascade·残留词", "ERROR", "INFO")
    findings += qc.check_slop(zoned, slop_tiers)
    findings += qc.check_punct(zoned)
    counts = Counter(f["sev"] for f in findings)
    return counts, findings


def main():
    ap = argparse.ArgumentParser(description="全库逐故事机械层扫描")
    ap.add_argument("root", help="要扫的 IP 目录,如 '1-项目 Projects/IDB'")
    ap.add_argument("--config-dir", default="samples", help="放 {故事}-qc-config.json 的目录(默认 samples)")
    ap.add_argument("--slop", help="slop 词表;缺省用 qc 内置兜底")
    ap.add_argument("--out", help="把全库表写成 md")
    a = ap.parse_args()

    root = pathlib.Path(a.root)
    if not root.exists():
        sys.exit(f"[scan_vault] 找不到目录: {a.root}")
    config_dir = pathlib.Path(a.config_dir)

    manuscripts = find_manuscripts(root)
    if not manuscripts:
        sys.exit(f"[scan_vault] {a.root} 下没找到 *小说.md / *叙事稿.md")

    rows = []
    detail = []
    n_banned_stories = 0
    for story, path in manuscripts.items():
        cfg_path = locate_config(story, path.parent, config_dir)
        cfg = qc.load_config(str(cfg_path)) if cfg_path else {}
        if cfg.get("banned"):
            n_banned_stories += 1
        counts, findings = run_one(path, cfg, a.slop)
        verdict = "🟥" if (counts.get("CRITICAL") or counts.get("ERROR")) else "🟩"
        rows.append((story, path.name, "有" if cfg_path else "—",
                     counts.get("CRITICAL", 0), counts.get("ERROR", 0),
                     counts.get("WARN", 0), verdict))
        # 收正文里的 ERROR/CRITICAL 明细
        for f in findings:
            if f["sev"] in ("CRITICAL", "ERROR"):
                detail.append((story, f))

    L = []
    L.append("# 全库机械层扫描 · " + root.name)
    L.append("")
    L.append("| 故事 | 稿件 | 有config | 🟥CRIT | 🟧ERR | 🟨WARN | 判 |")
    L.append("|---|---|---|---|---|---|---|")
    for r in rows:
        L.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} |")
    L.append("")
    n_red = sum(1 for r in rows if r[6] == "🟥")
    n_cfg = sum(1 for r in rows if r[2] == "有")
    L.append(f"- 共 {len(rows)} 篇;有 config {n_cfg} 篇;🟥 不通过 {n_red} 篇。")
    if n_banned_stories is not None:
        empty = n_cfg - n_banned_stories
        L.append(f"- 残留检测覆盖:{n_banned_stories} 篇有非空 banned 词表(真能查 cascade 残留);"
                 f"{empty} 篇 banned 为空(其 cascade 多为风格/场次级,无离散旧词 → 暂只跑 slop+标点)。")
    L.append("- 注:banned 为空的篇,残留检不出来;有离散旧词(改名/删道具/删元素)时补进该篇 config 即可。")
    if detail:
        L.append("")
        L.append("## 正文 CRITICAL/ERROR 明细")
        L.append("| 故事 | 严重度 | 检查 | 行 | 命中 | 上下文 |")
        L.append("|---|---|---|---|---|---|")
        for story, f in detail:
            snip = f["snippet"].replace("|", "\\|")
            L.append(f"| {story} | {f['sev']} | {f['check']} | {f['line']} | {f['term']} | {snip} |")

    out = "\n".join(L)
    print(out)
    if a.out:
        pathlib.Path(a.out).write_text(out, encoding="utf-8")
        print(f"\n[scan_vault] 已写入 {a.out}")


if __name__ == "__main__":
    main()
