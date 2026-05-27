#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
collect_report.py · 把一份 field report 入队(员工侧,30 秒)

用法:
  python3 collect_report.py <skill名> <报告.md>     # 入队一个已写好的报告文件
  python3 collect_report.py <skill名> --stdin        # 从标准输入读报告内容
入队位置:平台层-skill进化-Hermes/队列/{skill}/field-reports/{时间戳}.md
会确保 frontmatter 含 skill / status: queued。无密钥、纯本地。
"""
import sys, argparse, datetime, pathlib, re

BASE = pathlib.Path(__file__).resolve().parent.parent   # 平台层-skill进化-Hermes/


def ensure_frontmatter(text, skill):
    if text.lstrip().startswith("---"):
        # 已有 frontmatter:补 skill / status(若缺)
        if "status:" not in text.split("---", 2)[1]:
            text = text.replace("---", f"---\nstatus: queued", 1)
        if "skill:" not in text.split("---", 2)[1]:
            text = text.replace("---", f"---\nskill: \"{skill}\"", 1)
        return text
    fm = (f"---\n文档类型: skill-field-report\nskill: \"{skill}\"\n"
          f"date: \"{datetime.date.today().isoformat()}\"\nstatus: queued\n"
          f"tags: [skill进化, field-report]\n---\n\n")
    return fm + text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill")
    ap.add_argument("report", nargs="?", help="报告 .md 路径")
    ap.add_argument("--stdin", action="store_true", help="从标准输入读报告内容")
    a = ap.parse_args()

    if a.stdin:
        text = sys.stdin.read()
    elif a.report:
        text = pathlib.Path(a.report).read_text(encoding="utf-8")
    else:
        sys.exit("✗ 需要 <报告.md> 或 --stdin")

    text = ensure_frontmatter(text, a.skill)
    qdir = BASE / "队列" / a.skill / "field-reports"
    qdir.mkdir(parents=True, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    out = qdir / f"{ts}.md"
    out.write_text(text, encoding="utf-8")
    n = len(list(qdir.glob("*.md")))
    print(f"✅ 已入队:{out}")
    print(f"   {a.skill} 当前队列:{n} 条。攒够(默认≥3)即可跑:python3 evolve.py {a.skill}")


if __name__ == "__main__":
    main()
