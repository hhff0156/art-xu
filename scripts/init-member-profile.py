#!/usr/bin/env python3
"""init-member-profile.py · 按花名册批量建空 member profile

跨平台 Python 3 标准库(符合 CLAUDE.md §5.x 跨平台脚本基线)。

用法:
    python3 scripts/init-member-profile.py <handle1> <handle2> ...
    python3 scripts/init-member-profile.py --dry-run <handle1> <handle2> ...

行为:
1. 对每个 handle:若 20_Members/{handle}/ 已存在则跳过(不覆盖)
2. 否则按 _templates/member-profile.md.template 渲染 README.md
3. 创建 Drafts/Lessons/Memory 三子目录 + 各自占位 README.md
4. 输出:新建 N 个,跳过 M 个,失败 K 个

不写 git,不 commit,只创建文件 + 打印 summary。marx 看完后人工 git add 决定纳入哪些。

设计理由(决议 3 落地):团队花名册 22 人中 12 人无 20_Members/ 文件夹;
本脚本为这 12 人(或未来新成员)批量建占位 profile,字段全部 pending-confirmation,
等本人首次进 vault 后自己改成 active。
"""

import argparse
import pathlib
import sys

VAULT_ROOT = pathlib.Path(__file__).parent.parent.resolve()
TEMPLATE = VAULT_ROOT / "_templates" / "member-profile.md.template"
MEMBERS_DIR = VAULT_ROOT / "20_Members"

SUB_README = {
    "Drafts": (
        "# Drafts\n\n"
        "AI 默认把生成内容放这里;治理类提案先放这,review 后 Move 到目标位置。\n"
    ),
    "Lessons": (
        "# Lessons\n\n"
        "个人 lesson 收集。可推团队评审(走 vault CLAUDE.md \"推进评审队列\"指令)。\n"
    ),
    "Memory": (
        "# Memory\n\n"
        "个人创作直觉 / 灵感卡片。默认不入 git(`.gitignore` 已豁免)。\n"
    ),
}


def render_template(handle: str) -> str:
    """按 handle 渲染模板。所有 {{xxx}} 占位符保留(留给本人填),仅替换 handle 相关字段。"""
    tpl = TEMPLATE.read_text(encoding="utf-8")
    # 只替换 GitHub handle 占位符(必填、可立即确定);其他保留
    tpl = tpl.replace("{{GitHub handle}}", handle)
    tpl = tpl.replace("{{中文名 or GitHub handle}}", handle)
    return tpl


def init_one(handle: str, dry_run: bool = False) -> str:
    target = MEMBERS_DIR / handle
    if target.exists():
        return "skipped (exists)"
    if dry_run:
        return "would-create"
    target.mkdir(parents=True)
    # README.md
    (target / "README.md").write_text(render_template(handle), encoding="utf-8")
    # sub-dirs
    for sub, content in SUB_README.items():
        (target / sub).mkdir()
        (target / sub / "README.md").write_text(content, encoding="utf-8")
    return "created"


def main():
    parser = argparse.ArgumentParser(
        description="按花名册批量建空 member profile(决议 3 落地工具)"
    )
    parser.add_argument("handles", nargs="*", help="GitHub handle 列表")
    parser.add_argument("--dry-run", action="store_true", help="只报会建什么,不真建")
    args = parser.parse_args()

    if not args.handles:
        parser.print_help()
        sys.exit(1)

    if not TEMPLATE.exists():
        print(f"❌ 模板不存在: {TEMPLATE.relative_to(VAULT_ROOT)}", file=sys.stderr)
        sys.exit(2)
    if not MEMBERS_DIR.exists():
        print(f"❌ 成员目录不存在: {MEMBERS_DIR.relative_to(VAULT_ROOT)}", file=sys.stderr)
        sys.exit(2)

    summary = {"created": [], "would-create": [], "skipped (exists)": [], "failed": []}
    for h in args.handles:
        try:
            r = init_one(h, dry_run=args.dry_run)
            summary[r].append(h)
        except Exception as e:
            summary["failed"].append(f"{h}: {e}")

    print()
    for k in ("created", "would-create", "skipped (exists)", "failed"):
        v = summary[k]
        if not v:
            continue
        print(f"[{k}] {len(v)}")
        for h in v:
            print(f"  - {h}")
    print()
    if args.dry_run:
        print("(--dry-run: 未实际写盘;去掉 --dry-run 再跑)")
    else:
        print(f"完成。建议人工 review {MEMBERS_DIR.relative_to(VAULT_ROOT)} 后按需 git add。")


if __name__ == "__main__":
    main()
