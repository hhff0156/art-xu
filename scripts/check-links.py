#!/usr/bin/env python3
"""
company-brain vault 链接完整性巡检
检查所有 markdown 文件中的 [[wikilink]] 是否能解析到实际存在的笔记。

用法:
    python3 scripts/check-links.py            # 扫描整个 vault
    python3 scripts/check-links.py --json     # 输出 JSON,供 CI 用
    python3 scripts/check-links.py --strict   # 有 dangling link 时退出码 1

匹配规则(尽量贴近 Obsidian 行为):
- [[note]]                  → 找 note.md(忽略大小写,vault 内任意位置)
- [[folder/note]]           → 优先 folder/note.md
- [[note#heading]]          → 仅检查 note 存在(heading 不深查,代价大)
- [[note#^block]]           → 同上
- [[note|alias]]            → 检查 note,alias 仅显示
- ![[note]]、![[image.png]] → 嵌入,同样检查存在
- 反引号 ` 代码块内的 [[...]] → 跳过(避免误报)
- 三引号 ``` 代码块内的 [[...]] → 跳过

输出:
- 默认:human-readable 报告
- --json:{"summary": {...}, "dangling": [{file, line, link, target}]}
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

VAULT_ROOT = Path(__file__).parent.parent.resolve()

# 这些目录跳过(配置 / 缓存 / 归档大量旧引用)
SKIP_DIRS = {
    ".obsidian",
    ".claude",
    ".claudian",
    ".git",
    ".github",
    "node_modules",
    "attachments",  # 媒体目录,不会包含 wikilink
    "4-归档 Archives",  # 归档默认不查(可命令行覆盖)
}

# 匹配 wikilink:[[target]] 或 ![[target]]
# 提取 target(可能含 # / | / 子路径)
WIKILINK_RE = re.compile(r"!?\[\[([^\]\n]+?)\]\]")

# 代码块识别
FENCE_RE = re.compile(r"^(?:```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


def collect_all_notes() -> Tuple[Set[str], Dict[str, List[Path]]]:
    """
    扫描 vault,返回:
    - all_basenames: 所有笔记 basename(无 .md 扩展名),小写
    - by_basename: basename(小写)→ [完整 Path] 列表(可能多个同名)
    """
    all_basenames: Set[str] = set()
    by_basename: Dict[str, List[Path]] = {}

    for path in VAULT_ROOT.rglob("*"):
        # 跳过特定目录
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        # 收录 .md 笔记 + 常见 attachment
        suffix = path.suffix.lower()
        if suffix not in {".md", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf", ".mp4", ".mp3", ".canvas", ".base"}:
            continue
        basename = path.stem if suffix == ".md" else path.name  # 非 md 保留扩展
        key = basename.lower()
        all_basenames.add(key)
        by_basename.setdefault(key, []).append(path)

    return all_basenames, by_basename


def extract_wikilinks(content: str) -> List[Tuple[int, str]]:
    """从 markdown 内容里提取 wikilink,跳过代码块。返回 [(line_no, target), ...]"""
    results = []
    in_fenced = False
    for i, line in enumerate(content.splitlines(), start=1):
        if FENCE_RE.match(line.strip()):
            in_fenced = not in_fenced
            continue
        if in_fenced:
            continue
        # 去掉 inline 代码段
        cleaned = INLINE_CODE_RE.sub("", line)
        for m in WIKILINK_RE.finditer(cleaned):
            target = m.group(1).strip()
            # 去掉 | alias 部分
            if "|" in target:
                target = target.split("|", 1)[0].strip()
            # 去掉 # heading / ^block 部分(只查文件存在)
            if "#" in target:
                target = target.split("#", 1)[0].strip()
            # 空 target(纯 #heading 形式)跳过
            if not target:
                continue
            results.append((i, target))
    return results


def resolve_wikilink(target: str, all_basenames: Set[str], by_basename: Dict[str, List[Path]]) -> bool:
    """判断 wikilink 能否解析到实际文件"""
    # 允许 target 含路径,如 "folder/note" 或 "folder/note.md"
    target_clean = target.strip()
    if target_clean.endswith(".md"):
        target_clean = target_clean[:-3]
    # basename(取最后一段)
    basename = target_clean.split("/")[-1].lower()
    # 主路径(整体)
    full_path = target_clean.lower()

    # 1. basename 匹配(Obsidian 默认行为:全 vault 找同名)
    if basename in all_basenames:
        return True
    # 2. 带扩展名的 attachment 直接 basename 匹配
    if full_path.split("/")[-1] in all_basenames:
        return True
    # 3. 完整 path 匹配
    for paths in by_basename.values():
        for p in paths:
            rel = p.relative_to(VAULT_ROOT).as_posix().lower()
            if rel == full_path or rel == full_path + ".md":
                return True
            if rel.endswith("/" + full_path) or rel.endswith("/" + full_path + ".md"):
                return True
    return False


def scan() -> Tuple[List[Dict], Dict]:
    all_basenames, by_basename = collect_all_notes()

    dangling: List[Dict] = []
    md_files_checked = 0
    total_wikilinks = 0

    for md in VAULT_ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in md.parts):
            continue
        md_files_checked += 1
        try:
            content = md.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for line_no, target in extract_wikilinks(content):
            total_wikilinks += 1
            if not resolve_wikilink(target, all_basenames, by_basename):
                dangling.append({
                    "file": md.relative_to(VAULT_ROOT).as_posix(),
                    "line": line_no,
                    "target": target,
                })

    summary = {
        "vault_root": str(VAULT_ROOT),
        "notes_indexed": len(all_basenames),
        "md_files_checked": md_files_checked,
        "total_wikilinks": total_wikilinks,
        "dangling_count": len(dangling),
        "health_pct": round(100.0 * (total_wikilinks - len(dangling)) / total_wikilinks, 2) if total_wikilinks else 100.0,
    }
    return dangling, summary


def print_human(dangling: List[Dict], summary: Dict) -> None:
    print(f"📊 vault 链接巡检报告")
    print(f"=" * 60)
    print(f"vault root:        {summary['vault_root']}")
    print(f"已索引笔记:        {summary['notes_indexed']}")
    print(f"扫描 md 文件:      {summary['md_files_checked']}")
    print(f"总 wikilink 数:    {summary['total_wikilinks']}")
    print(f"dangling 数量:     {summary['dangling_count']}")
    print(f"健康度:            {summary['health_pct']}%")
    print()
    if dangling:
        print(f"⚠️  dangling links({len(dangling)} 条):")
        print(f"-" * 60)
        # 按 file 分组显示
        by_file: Dict[str, List[Dict]] = {}
        for d in dangling:
            by_file.setdefault(d["file"], []).append(d)
        for f in sorted(by_file.keys()):
            print(f"📄 {f}")
            for d in by_file[f]:
                print(f"   L{d['line']:4d}  [[{d['target']}]]")
            print()
    else:
        print("✅ 所有 wikilink 都能解析到实际文件。")


def main():
    parser = argparse.ArgumentParser(description="vault 链接完整性巡检")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    parser.add_argument("--strict", action="store_true", help="有 dangling link 时退出码 1")
    args = parser.parse_args()

    dangling, summary = scan()

    if args.json:
        print(json.dumps({"summary": summary, "dangling": dangling}, ensure_ascii=False, indent=2))
    else:
        print_human(dangling, summary)

    if args.strict and dangling:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
