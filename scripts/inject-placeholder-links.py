#!/usr/bin/env python3
"""inject-placeholder-links.py · 给指定区域所有 .md 文件 frontmatter 加 placeholder_links: true

跨平台 Python 3 标准库(符合 CLAUDE.md §5.x 跨平台脚本基线)。

用法:
    python3 scripts/inject-placeholder-links.py <dir1> [<dir2> ...]
    python3 scripts/inject-placeholder-links.py --dry-run <dir1> ...

行为:
对每个 .md 文件:
1. 若 frontmatter 已含 placeholder_links: true → 跳过
2. 若有 frontmatter 但无 placeholder_links → 在 frontmatter 末尾追加一行
3. 若无 frontmatter → 在文件顶部插入最小 frontmatter
4. 输出 summary: 改了 N 个 / 已有 M 个 / 失败 K 个

设计目标(决议 5 落地 + LINKS v1.3.1):AI Digest / ai-course / marx Drafts
等"知识图谱原始笔记"区是 dangling 高产区,frontmatter 豁免比逐条修更可
持续。本脚本批量注入,后续 check-links 会自动把这些区的 dangling 转
为 file_frontmatter_placeholder_links 豁免类。

不写 git,不 commit。marx 看完 dry-run 再去掉 flag 真跑;之后人工 commit。
"""

import argparse
import pathlib
import re
import sys

VAULT_ROOT = pathlib.Path(__file__).parent.parent.resolve()

# 检测 frontmatter 中已有 placeholder_links 字段(任何值)
FM_HAS_PLACEHOLDER_RE = re.compile(r"^placeholder_links\s*:", re.MULTILINE)


def process_file(p: pathlib.Path, dry_run: bool = False) -> str:
    try:
        content = p.read_text(encoding="utf-8")
    except Exception as e:
        return f"failed: {e}"

    has_fm = content.startswith("---\n") or content.startswith("---\r\n")
    if has_fm:
        # 找第二个 ---
        # 兼容 \r\n / \n
        parts = content.split("---", 2)
        if len(parts) < 3:
            # 不完整 frontmatter,按无 frontmatter 处理
            has_fm = False
        else:
            fm = parts[1]
            if FM_HAS_PLACEHOLDER_RE.search(fm):
                return "already-has"
            # 在 frontmatter 末尾追加
            if dry_run:
                return "would-add-to-fm"
            new_fm = fm.rstrip("\n") + "\nplaceholder_links: true\n"
            new_content = "---" + new_fm + "---" + parts[2]
            p.write_text(new_content, encoding="utf-8")
            return "added-to-fm"

    if not has_fm:
        if dry_run:
            return "would-prepend-fm"
        new_content = (
            "---\nplaceholder_links: true\n---\n\n" + content
        )
        p.write_text(new_content, encoding="utf-8")
        return "prepended-fm"


def main():
    parser = argparse.ArgumentParser(
        description="给指定区域 .md 加 placeholder_links: true(决议 5 落地)"
    )
    parser.add_argument("dirs", nargs="+", help="目标目录(相对 vault root)")
    parser.add_argument("--dry-run", action="store_true", help="只报会改什么,不真改")
    args = parser.parse_args()

    summary = {
        "added-to-fm": 0,
        "prepended-fm": 0,
        "would-add-to-fm": 0,
        "would-prepend-fm": 0,
        "already-has": 0,
        "failed": 0,
    }
    failures = []

    for d in args.dirs:
        root = (VAULT_ROOT / d).resolve()
        if not root.is_dir():
            print(f"❌ 跳过非目录: {d}", file=sys.stderr)
            continue
        for p in root.rglob("*.md"):
            r = process_file(p, dry_run=args.dry_run)
            if r.startswith("failed"):
                summary["failed"] += 1
                failures.append(f"{p.relative_to(VAULT_ROOT)}: {r}")
            else:
                summary[r] = summary.get(r, 0) + 1

    print()
    for k in ("added-to-fm", "prepended-fm", "would-add-to-fm",
              "would-prepend-fm", "already-has", "failed"):
        if summary.get(k):
            print(f"[{k}] {summary[k]}")
    if failures:
        print("\nFailures:")
        for f in failures[:20]:
            print(f"  - {f}")
        if len(failures) > 20:
            print(f"  ... and {len(failures) - 20} more")
    print()
    if args.dry_run:
        print("(--dry-run: 未实际写盘;去掉 --dry-run 再跑)")


if __name__ == "__main__":
    main()
