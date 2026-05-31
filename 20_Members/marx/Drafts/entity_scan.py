#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
entity_scan.py — 实体出现扫描器(Codex mentions/tracking 的离线版)

【这是什么】
  扫一个故事的正文 .md,对照 canon/实体笔记 frontmatter 里的 aliases,
  统计每个实体(及其别名)在全稿里出现了几次、出现在哪些文件,并报一致性告警。
  = NovelCrafter Codex 的 "mentions + tracking" 能力,但离线、可审计、进 git。

【为什么不用平台】
  你的实体本来就是带 frontmatter 的 wikilink 笔记;Obsidian 反向链接面板已是
  "mentions tab"。本脚本补的是 Codex 的"全稿出现次数 + 一致性告警",且不外泄稿件。

【跨平台】 Python 3.8+ 纯标准库,零依赖。Windows/mac/Linux 通用。
  入口写 `python`(mac 同学自行 alias python=python3),不写死 python3。

【用法】
  python entity_scan.py --story-dir "1-项目 Projects/IDB/某故事/story" \\
                        --entity-dir "1-项目 Projects/IDB/某故事/canon" \\
                        --out 实体出现报告.md
  # 不给 --out 则打印到 stdout
  可选:
    --linked-check   额外报告每个实体被 [[双链]] 包裹的比例(适合 canon/设定笔记)
    --min-len N       忽略长度 < N 的别名(默认 2,避免单字噪声)

【治理】 本脚本是 Drafts 草稿。若要进团队共享的 ip-canon-lint 同目录,
  属治理类,须 review 后由发起人 Move + 走 PR。
"""

import argparse
import re
import sys
from pathlib import Path

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.DOTALL)
WIKILINK_RE = re.compile(r"\[\[[^\]]*?\]\]")
# 非叙事(meta)行:Markdown 表格 / ATX 标题 / 引用块 / 代码栅栏。
# 在真实 IDB 稿里,"小说.md" 正文夹了大量文档头(> 引用)、角色表(| ... |)、
# 标题(#),里面的"女主/男友"等是作者元标签,不是在世叙事——一并计数会严重虚高。
META_LINE_RE = re.compile(r"^\s*(\||#{1,6}\s|>|```|~~~)")


def split_frontmatter(text):
    """返回 (frontmatter_str, body)。无 frontmatter 则 ('', 原文)。"""
    m = FM_RE.match(text)
    if not m:
        return "", text
    return m.group(1), text[m.end():]


def strip_meta(body):
    """剥掉非叙事行(表格/标题/引用/代码块),只留下散文叙事。
    用于 --narration-only:压住"女主/男友"等元标签在文档头与角色表里的虚高命中。
    这是行级启发式(零依赖),不做完美 Markdown 解析。"""
    out = []
    in_fence = False
    for line in body.splitlines():
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if META_LINE_RE.match(line):
            continue
        out.append(line)
    return "\n".join(out)


def extract_aliases(fm):
    """从 frontmatter 文本里抽 aliases 列表。支持行内 [a, b] 与块状 - a。"""
    aliases = []
    # 行内: aliases: [a, "b", c]
    m = re.search(r"^aliases\s*:\s*\[(.*?)\]", fm, re.MULTILINE | re.DOTALL)
    if m:
        for part in m.group(1).split(","):
            v = part.strip().strip("\"'")
            if v:
                aliases.append(v)
        return aliases
    # 块状:
    #   aliases:
    #     - a
    #     - b
    m = re.search(r"^aliases\s*:\s*$", fm, re.MULTILINE)
    if m:
        tail = fm[m.end():]
        for line in tail.splitlines():
            if re.match(r"\s*-\s+", line):
                v = re.sub(r"^\s*-\s+", "", line).strip().strip("\"'")
                if v:
                    aliases.append(v)
            elif line.strip() and not line.startswith((" ", "\t")):
                break  # 下一个顶格字段,aliases 块结束
        return aliases
    # 单值: aliases: 张三
    m = re.search(r"^aliases\s*:\s*(\S.*)$", fm, re.MULTILINE)
    if m:
        v = m.group(1).strip().strip("\"'")
        if v:
            aliases.append(v)
    return aliases


def read_text(path):
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def load_entities(entity_dir, min_len):
    """返回 [{name, aliases:set, file}]。name = 文件名(去后缀)。"""
    entities = []
    for p in sorted(Path(entity_dir).rglob("*.md")):
        fm, _ = split_frontmatter(read_text(p))
        names = {p.stem}
        names.update(extract_aliases(fm))
        names = {n for n in names if len(n) >= min_len}
        if names:
            entities.append({"name": p.stem, "aliases": names, "file": p})
    return entities


def load_prose(story_dir, narration_only=False):
    """返回 [(相对名, 去 frontmatter 的正文)]。
    narration_only=True 时再剥掉表格/标题/引用/代码块,只留散文叙事。"""
    out = []
    base = Path(story_dir)
    for p in sorted(base.rglob("*.md")):
        _, body = split_frontmatter(read_text(p))
        if narration_only:
            body = strip_meta(body)
        out.append((str(p.relative_to(base)), body))
    return out


def count_in(text, names):
    """names 中任一在 text 出现的总次数 + 命中明细 {name: cnt}。"""
    detail = {}
    for n in names:
        c = text.count(n)
        if c:
            detail[n] = c
    return sum(detail.values()), detail


def context_snippets(text, term, width, limit):
    """返回 term 在 text 周围 ±width 字的样例片段(最多 limit 条),供人工核查误命中。"""
    out = []
    start = 0
    while len(out) < limit:
        i = text.find(term, start)
        if i < 0:
            break
        a = max(0, i - width)
        b = min(len(text), i + len(term) + width)
        snip = text[a:b].replace("\n", " ").strip()
        out.append(snip)
        start = i + len(term)
    return out


def scan(entities, prose, linked_check, context=0):
    rows = []
    for e in entities:
        total = 0
        files_hit = []
        linked = 0
        per_alias = {}        # 别名 -> 总命中(跨文件)
        samples = {}          # 别名 -> [上下文片段]
        for fname, body in prose:
            c, detail = count_in(body, e["aliases"])
            for a, n in detail.items():
                per_alias[a] = per_alias.get(a, 0) + n
                if context and len(samples.get(a, [])) < context:
                    need = context - len(samples.get(a, []))
                    samples.setdefault(a, []).extend(
                        context_snippets(body, a, 12, need))
            if c:
                total += c
                files_hit.append((fname, c))
                if linked_check:
                    for wl in WIKILINK_RE.findall(body):
                        if any(a in wl for a in e["aliases"]):
                            linked += 1
        rows.append({
            "name": e["name"],
            "aliases": e["aliases"],
            "total": total,
            "files": files_hit,
            "linked": linked,
            "per_alias": per_alias,
            "samples": samples,
        })
    rows.sort(key=lambda r: r["total"], reverse=True)
    return rows


def substring_warnings(entities, min_len):
    """跨实体子串污染:某实体的别名 A 是另一实体别名 B 的子串
    → A 的计数会把 B 的出现也算进去(中文子串计数的固有坑)。"""
    pairs = []
    flat = []  # (alias, entity_name)
    for e in entities:
        for a in e["aliases"]:
            flat.append((a, e["name"]))
    for a, ea in flat:
        for b, eb in flat:
            if a != b and ea != eb and a in b:
                pairs.append((a, ea, b, eb))
    return pairs


def alias_collisions(entities):
    """同一别名映射到 >1 实体 → 真 bug。"""
    seen = {}
    for e in entities:
        for a in e["aliases"]:
            seen.setdefault(a, set()).add(e["name"])
    return {a: sorted(v) for a, v in seen.items() if len(v) > 1}


def render(rows, collisions, linked_check, substr_pairs=None, context=0,
           narration_only=False):
    L = []
    L.append("# 实体出现报告\n")
    if narration_only:
        L.append("> 模式:`--narration-only`(已剥离表格/标题/引用/代码块,只数散文叙事)\n")
    L.append(f"- 实体数: {len(rows)}")
    orphans = [r for r in rows if r["total"] == 0]
    L.append(f"- ⚠ 定义但全稿 0 次出现: {len(orphans)}")
    L.append(f"- ⚠ 别名冲突: {len(collisions)}")
    L.append(f"- ⚠ 跨实体子串污染: {len(substr_pairs or [])}\n")

    if collisions:
        L.append("## ⚠ 别名冲突(必须修)\n")
        for a, ents in collisions.items():
            L.append(f"- 别名 `{a}` 同时指向: {', '.join(ents)}")
        L.append("")

    if substr_pairs:
        L.append("## ⚠ 跨实体子串污染(中文子串计数固有坑,人工核查)\n")
        L.append("> 别名 A 是别名 B 的子串 → A 的计数会把 B 的出现也算进去,导致 A 虚高。")
        for a, ea, b, eb in substr_pairs:
            L.append(f"- `{a}`({ea}) 是 `{b}`({eb}) 的子串")
        L.append("")

    if orphans:
        L.append("## ⚠ 定义但从未出现(命名漂移 / 孤儿条目?)\n")
        for r in orphans:
            L.append(f"- {r['name']}  (别名: {', '.join(sorted(r['aliases']))})")
        L.append("")

    L.append("## 出现统计(按次数降序)\n")
    head = "| 实体 | 总次数 | 出现文件(次数) |"
    sep = "|---|---|---|"
    if linked_check:
        head = "| 实体 | 总次数 | 双链包裹数 | 出现文件(次数) |"
        sep = "|---|---|---|---|"
    L.append(head)
    L.append(sep)
    for r in rows:
        files = ", ".join(f"{f}({c})" for f, c in r["files"][:6])
        if len(r["files"]) > 6:
            files += " …"
        if linked_check:
            L.append(f"| {r['name']} | {r['total']} | {r['linked']} | {files} |")
        else:
            L.append(f"| {r['name']} | {r['total']} | {files} |")
    L.append("")

    # 别名拆分:暴露"本名罕见、靠某个别名(常是元标签)撑起总数"的虚高。
    multi = [r for r in rows if len(r["per_alias"]) > 1]
    if multi:
        L.append("## 别名命中拆分(看本名是否被元标签/别名虚高)\n")
        for r in multi:
            parts = ", ".join(f"{a}×{n}" for a, n in
                              sorted(r["per_alias"].items(), key=lambda x: -x[1]))
            L.append(f"- **{r['name']}**(总 {r['total']}): {parts}")
        L.append("")

    if context:
        L.append(f"## 命中上下文样例(每别名最多 {context} 条,供人工判误命中)\n")
        for r in rows:
            if not r["samples"]:
                continue
            L.append(f"### {r['name']}")
            for a, snips in r["samples"].items():
                for s in snips:
                    L.append(f"- `{a}`: …{s}…")
            L.append("")

    L.append("> 注:中文按子串计数,极短别名可能误命中(已用 --min-len 过滤;"
             "用 --context N 看上下文核查)。文学正文常以代词/角色标签指代,"
             "本名命中数往往远低于真实出场——别拿命中数当出场度。"
             "出现≠双链;正文小说一般不内联双链,'双链包裹数'主要对设定笔记有意义。")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="实体出现扫描器(Codex tracking 离线版)")
    ap.add_argument("--story-dir", required=True, help="正文 .md 目录")
    ap.add_argument("--entity-dir", required=True, help="canon/实体笔记目录")
    ap.add_argument("--out", help="报告输出路径(.md);省略则打印 stdout")
    ap.add_argument("--linked-check", action="store_true", help="额外统计双链包裹比例")
    ap.add_argument("--min-len", type=int, default=2, help="忽略短于此长度的别名(默认 2)")
    ap.add_argument("--narration-only", action="store_true",
                    help="只数散文叙事:剥掉表格/标题/引用/代码块(压元标签虚高)")
    ap.add_argument("--context", type=int, default=0, metavar="N",
                    help="每个别名输出 N 条命中上下文样例,供人工判误命中(默认 0=不输出)")
    args = ap.parse_args()

    for d in (args.story_dir, args.entity_dir):
        if not Path(d).is_dir():
            print(f"错误:目录不存在 -> {d}", file=sys.stderr)
            sys.exit(2)

    entities = load_entities(args.entity_dir, args.min_len)
    if not entities:
        print("未在 entity-dir 找到任何带名字/aliases 的实体笔记。", file=sys.stderr)
        sys.exit(1)
    prose = load_prose(args.story_dir, narration_only=args.narration_only)
    rows = scan(entities, prose, args.linked_check, context=args.context)
    collisions = alias_collisions(entities)
    substr_pairs = substring_warnings(entities, args.min_len)
    report = render(rows, collisions, args.linked_check,
                    substr_pairs=substr_pairs, context=args.context,
                    narration_only=args.narration_only)

    if args.out:
        Path(args.out).write_text(report, encoding="utf-8")
        print(f"已写出: {args.out}")
    else:
        print(report)


if __name__ == "__main__":
    main()
