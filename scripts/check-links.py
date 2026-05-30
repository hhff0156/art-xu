#!/usr/bin/env python3
r"""
company-brain vault 链接完整性巡检 v1.3.1

检查所有 markdown 文件中的 [[wikilink]] 是否能解析到实际存在的笔记。

用法:
    python3 scripts/check-links.py            # 扫描整个 vault
    python3 scripts/check-links.py --json     # 输出 JSON,供 CI 用
    python3 scripts/check-links.py --strict   # 有 dangling link 时退出码 1
    python3 scripts/check-links.py --show-exempted  # 也列出豁免的链接

匹配规则(尽量贴近 Obsidian 行为):
- [[note]]                  → 找 note.md(忽略大小写,vault 内任意位置)
- [[folder/note]]           → 优先 folder/note.md
- [[note#heading]]          → 仅检查 note 存在(heading 不深查,代价大)
- [[note#^block]]           → 同上
- [[note §2]]               → 仅检查 note 存在(§ 当 anchor,v1.2)
- [[note|alias]]            → 检查 note,alias 仅显示
- ![[note]]、![[image.png]] → 嵌入,同样检查存在
- 反引号 ` 代码块内的 [[...]] → 跳过(避免误报)
- 三引号 ``` 代码块内的 [[...]] → 跳过
- [[xxx\]] (转义 ]) → 跳过(v1.2 修 FP)

归档目录处理(v1.2):
- 归档文件**作为目标**可被解析(避免引用归档报 dangling)
- 但**作为源**不扫描其内部 wikilink(归档本身不维护)

豁免机制(v1.3):
1. 文件级:frontmatter 加 `placeholder_links: true` → 整文件所有 link 不计入 dangling
2. 模式级:target 匹配以下模式之一即豁免:
   - 单字符占位:^[XYZ]$
   - lesson 编号占位:^L-\d{3}$
   - 文档编号 XXX 占位:.*-XXX$, ^LES-XXX$
3. 行内级(v1.3 新增):同行含 `<!-- placeholder: ... -->` HTML 注释 → 该行所有 link 豁免
   兑现 LINKS v1.2 文档 §3.2 承诺。

输出:
- 默认:human-readable 报告
- --json:{"summary": {...}, "dangling": [...], "exempted": [...]}
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

VAULT_ROOT = Path(__file__).parent.parent.resolve()

# v1.2:拆分 INDEX_SKIP / SCAN_SKIP
# INDEX_SKIP:这些目录的文件不出现在 basename 索引里(无法被引用)
# SCAN_SKIP:这些目录的 .md 不扫描其 wikilink(不作为源)
#
# v1.3.1 (2026-05-30):移除 "attachments" 从 INDEX_SKIP_DIRS。
# 原假设:attachments 里只有图片,索引/不索引都不影响。实际:
#   1. attachments 里的图片是 ![[image.png]] 嵌入的合法目标,不索引→误报
#   2. marx 在 20_Members/marx/attachments/ 放了真实的 .md 日志(图片URL.md /
#      concept-designer-log.md),作为目标被引用,不索引→误报
# 经实测,移除该 skip 让 170 → 83 dangling(-87 误报)。
INDEX_SKIP_DIRS = {
    ".obsidian", ".claude", ".claudian", ".git", ".github",
    "node_modules",
    # 注意:不再 skip "4-归档 Archives"(归档可作为引用目标)
    # 注意:不再 skip "attachments"(v1.3.1,图片+log.md 都是合法目标)
}
# scan-skip 仍包含 attachments(里面通常没有 wikilink 源,且 marx 的 log.md
# 已被 placeholder_links 豁免兜底)
SCAN_SKIP_DIRS = INDEX_SKIP_DIRS | {
    "4-归档 Archives",  # 归档作为「源」时不扫,但作为「目标」可被找到
    "attachments",      # attachments 作为「源」不扫(里面通常无 wikilink)
}

# 匹配 wikilink:[[target]] 或 ![[target]]
WIKILINK_RE = re.compile(r"!?\[\[([^\]\n]+?)\]\]")

# 代码块识别
FENCE_RE = re.compile(r"^(?:```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")

# v1.3:行内豁免注释——同行含 <!-- placeholder: ... --> 则该行 wikilink 全部豁免
INLINE_PLACEHOLDER_RE = re.compile(r"<!--\s*placeholder:")

# v1.2:豁免 target 模式
EXEMPT_TARGET_PATTERNS = [
    re.compile(r"^[XYZ]$"),
    re.compile(r"^L-\d{3}$"),
    re.compile(r".*-XXX$"),
    re.compile(r"^LES-XXX$"),
]

# 简易 frontmatter 解析:抓 placeholder_links 字段
FM_PLACEHOLDER_RE = re.compile(r"^placeholder_links\s*:\s*(true|True|yes|Yes)\s*$", re.MULTILINE)


def has_placeholder_links_exemption(content: str) -> bool:
    """文件级豁免:frontmatter 含 placeholder_links: true"""
    if not content.startswith("---"):
        return False
    # 找第二个 --- 终止 frontmatter
    parts = content.split("---", 2)
    if len(parts) < 3:
        return False
    fm = parts[1]
    return bool(FM_PLACEHOLDER_RE.search(fm))


def is_pattern_exempt(target: str) -> bool:
    """模式级豁免:占位类 target"""
    for pat in EXEMPT_TARGET_PATTERNS:
        if pat.match(target):
            return True
    return False


def collect_all_notes() -> Tuple[Set[str], Dict[str, List[Path]]]:
    """
    扫描 vault(含归档),返回:
    - all_basenames: 所有笔记 basename(无 .md 扩展名),小写
    - by_basename: basename(小写)→ [完整 Path] 列表(可能多个同名)
    """
    all_basenames: Set[str] = set()
    by_basename: Dict[str, List[Path]] = {}

    for path in VAULT_ROOT.rglob("*"):
        # v1.2:只 skip INDEX_SKIP_DIRS(归档不在 index skip 里 → 可作为目标)
        if any(part in INDEX_SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix not in {".md", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf", ".mp4", ".mp3", ".canvas", ".base"}:
            continue
        basename = path.stem if suffix == ".md" else path.name
        key = basename.lower()
        all_basenames.add(key)
        by_basename.setdefault(key, []).append(path)

    return all_basenames, by_basename


def extract_wikilinks(content: str) -> List[Tuple[int, str, bool]]:
    """从 markdown 内容里提取 wikilink,跳过代码块。返回 [(line_no, target, inline_exempt), ...]
    inline_exempt: 该行是否含 <!-- placeholder: ... --> 注释(v1.3)
    """
    results = []
    in_fenced = False
    for i, line in enumerate(content.splitlines(), start=1):
        if FENCE_RE.match(line.strip()):
            in_fenced = not in_fenced
            continue
        if in_fenced:
            continue
        # v1.3:行内豁免标记(在去 inline code 之前判断,允许豁免标记在反引号内或外)
        inline_exempt = bool(INLINE_PLACEHOLDER_RE.search(line))
        cleaned = INLINE_CODE_RE.sub("", line)
        for m in WIKILINK_RE.finditer(cleaned):
            target = m.group(1).strip()
            # v1.2 P0.1:还原表格内 \| 转义
            # Obsidian 在 markdown 表格里需要把 | 转义为 \|,所以 [[note\|alias]] 是表格安全的 [[note|alias]]
            # 不还原会导致捕获 `note\` 末尾带反斜杠,被误报为 dangling
            target = target.replace("\\|", "|")
            # 仍要兜底:target 末尾若是孤立 \ (其他罕见转义场景),也跳过
            if target.endswith("\\"):
                continue
            # 去掉 | alias 部分
            if "|" in target:
                target = target.split("|", 1)[0].strip()
            # 去掉 # heading / ^block 部分
            if "#" in target:
                target = target.split("#", 1)[0].strip()
            # v1.2 P0.2:去掉 " §section" 部分(§ 当 anchor 处理)
            if " §" in target:
                target = target.split(" §", 1)[0].strip()
            if not target:
                continue
            results.append((i, target, inline_exempt))
    return results


def resolve_wikilink(target: str, all_basenames: Set[str], by_basename: Dict[str, List[Path]]) -> bool:
    """判断 wikilink 能否解析到实际文件"""
    target_clean = target.strip()
    if target_clean.endswith(".md"):
        target_clean = target_clean[:-3]
    basename = target_clean.split("/")[-1].lower()
    full_path = target_clean.lower()

    if basename in all_basenames:
        return True
    if full_path.split("/")[-1] in all_basenames:
        return True
    for paths in by_basename.values():
        for p in paths:
            rel = p.relative_to(VAULT_ROOT).as_posix().lower()
            if rel == full_path or rel == full_path + ".md":
                return True
            if rel.endswith("/" + full_path) or rel.endswith("/" + full_path + ".md"):
                return True
    return False


def scan() -> Tuple[List[Dict], List[Dict], Dict]:
    all_basenames, by_basename = collect_all_notes()

    dangling: List[Dict] = []
    exempted: List[Dict] = []
    md_files_checked = 0
    total_wikilinks = 0
    exempt_files_count = 0

    for md in VAULT_ROOT.rglob("*.md"):
        # v1.2:SCAN_SKIP_DIRS 包含归档(归档作为源不扫)
        if any(part in SCAN_SKIP_DIRS for part in md.parts):
            continue
        md_files_checked += 1
        try:
            content = md.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        # v1.2:文件级豁免检测
        file_exempt = has_placeholder_links_exemption(content)
        if file_exempt:
            exempt_files_count += 1

        for line_no, target, inline_exempt in extract_wikilinks(content):
            total_wikilinks += 1
            if resolve_wikilink(target, all_basenames, by_basename):
                continue
            # 解析失败 → 判定:豁免 vs 真 dangling
            rel_file = md.relative_to(VAULT_ROOT).as_posix()
            entry = {"file": rel_file, "line": line_no, "target": target}
            if file_exempt:
                entry["reason"] = "file_frontmatter_placeholder_links"
                exempted.append(entry)
            elif inline_exempt:
                # v1.3:行内豁免(同行 <!-- placeholder: ... -->)
                entry["reason"] = "inline_placeholder_comment"
                exempted.append(entry)
            elif is_pattern_exempt(target):
                entry["reason"] = "pattern_placeholder"
                exempted.append(entry)
            else:
                dangling.append(entry)

    summary = {
        "vault_root": str(VAULT_ROOT),
        "notes_indexed": len(all_basenames),
        "md_files_checked": md_files_checked,
        "total_wikilinks": total_wikilinks,
        "dangling_count": len(dangling),
        "exempted_count": len(exempted),
        "exempt_files_count": exempt_files_count,
        "health_pct": round(100.0 * (total_wikilinks - len(dangling)) / total_wikilinks, 2) if total_wikilinks else 100.0,
    }
    return dangling, exempted, summary


def print_human(dangling: List[Dict], exempted: List[Dict], summary: Dict, show_exempted: bool) -> None:
    print(f"📊 vault 链接巡检报告 (v1.3.1)")
    print(f"=" * 60)
    print(f"vault root:        {summary['vault_root']}")
    print(f"已索引笔记:        {summary['notes_indexed']}")
    print(f"扫描 md 文件:      {summary['md_files_checked']}")
    print(f"  └─ 文件级豁免:   {summary['exempt_files_count']}")
    print(f"总 wikilink 数:    {summary['total_wikilinks']}")
    print(f"dangling 数量:     {summary['dangling_count']}")
    print(f"豁免数量:          {summary['exempted_count']}(--show-exempted 查看明细)")
    print(f"健康度:            {summary['health_pct']}%")
    print()
    if dangling:
        print(f"⚠️  dangling links({len(dangling)} 条):")
        print(f"-" * 60)
        by_file: Dict[str, List[Dict]] = {}
        for d in dangling:
            by_file.setdefault(d["file"], []).append(d)
        for f in sorted(by_file.keys()):
            print(f"📄 {f}")
            for d in by_file[f]:
                print(f"   L{d['line']:4d}  [[{d['target']}]]")
            print()
    else:
        print("✅ 所有 wikilink 都能解析或被豁免。")

    if show_exempted and exempted:
        print()
        print(f"💤 豁免明细({len(exempted)} 条):")
        print(f"-" * 60)
        by_file: Dict[str, List[Dict]] = {}
        for d in exempted:
            by_file.setdefault(d["file"], []).append(d)
        for f in sorted(by_file.keys()):
            print(f"📄 {f}")
            for d in by_file[f]:
                print(f"   L{d['line']:4d}  [[{d['target']}]]  ({d['reason']})")
            print()


def main():
    parser = argparse.ArgumentParser(description="vault 链接完整性巡检")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    parser.add_argument("--strict", action="store_true", help="有 dangling link(不含豁免)时退出码 1")
    parser.add_argument("--show-exempted", action="store_true", help="同时列出豁免明细")
    args = parser.parse_args()

    dangling, exempted, summary = scan()

    if args.json:
        print(json.dumps({
            "summary": summary,
            "dangling": dangling,
            "exempted": exempted,
        }, ensure_ascii=False, indent=2))
    else:
        print_human(dangling, exempted, summary, args.show_exempted)

    if args.strict and dangling:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
