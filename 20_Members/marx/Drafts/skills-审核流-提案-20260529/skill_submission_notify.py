#!/usr/bin/env python3
"""PR 触碰 10_Submissions/skills-待审核/ 时，给 marx 发飞书提醒。

纯 Python 3 标准库，仅在 GitHub Actions ubuntu runner 上跑（不需团队成员本机执行）。
读取的环境变量：BASE_REF / PR_NUMBER / PR_TITLE / PR_USER / PR_URL / FEISHU_WEBHOOK
未配置 FEISHU_WEBHOOK 时静默跳过，且任何推送失败都不让 PR 失败。

部署位置：.github/scripts/skill_submission_notify.py
"""
import os
import re
import sys
import json
import subprocess
import urllib.request

SUB_DIR = "10_Submissions/skills-待审核/"


def changed_manifests():
    """列出本次 PR 里新增/改动的 提交说明.md。"""
    base = os.environ.get("BASE_REF", "main")
    try:
        out = subprocess.check_output(
            ["git", "diff", "--name-only", f"origin/{base}...HEAD"],
            text=True,
        )
    except subprocess.CalledProcessError:
        out = ""
    files = []
    for line in out.splitlines():
        line = line.strip()
        if line.startswith(SUB_DIR) and line.endswith("提交说明.md"):
            files.append(line)
    return files


def parse_frontmatter(path):
    """极简 frontmatter 解析（不引 PyYAML，只取 key: value 行）。"""
    fm = {}
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return fm
    m = re.search(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return fm
    for line in m.group(1).splitlines():
        mm = re.match(r"^(\w+):\s*(.+?)\s*$", line)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip().strip('"')
    return fm


def build_text(manifests):
    pr_num = os.environ.get("PR_NUMBER", "")
    pr_title = os.environ.get("PR_TITLE", "")
    pr_user = os.environ.get("PR_USER", "")
    pr_url = os.environ.get("PR_URL", "")

    # 注意：含「待审核」三字，方便飞书机器人用「自定义关键词=待审核」过安全校验
    lines = ["🆕 有新 skill 待审核"]
    lines.append(f"PR #{pr_num}: {pr_title}")
    lines.append(f"开 PR 的人: {pr_user}")

    if manifests:
        for p in manifests:
            fm = parse_frontmatter(p)
            skill = fm.get("skill") or os.path.dirname(p).split("/")[-1]
            lines.append("────────────")
            lines.append(f"Skill: {skill}")
            lines.append(f"提交人: {fm.get('submitter', '?')}")
            lines.append(f"功能: {fm.get('function', '?')}")
            lines.append(f"触发词: {fm.get('triggers', '?')}")
            lines.append(
                f"License: {fm.get('license', '?')}  平台: {fm.get('platform', '?')}"
            )
    else:
        lines.append("（本次 PR 改动了待审核区，但未解析到 提交说明.md，请去 PR 里看）")

    lines.append("────────────")
    lines.append(f"去 review: {pr_url}")
    lines.append("看板: 10_Submissions/skills-待审核/_待审核看板.md")
    return "\n".join(lines)


def main():
    webhook = os.environ.get("FEISHU_WEBHOOK", "").strip()
    if not webhook:
        print("FEISHU_WEBHOOK 未配置，跳过飞书提醒。")
        return 0

    text = build_text(changed_manifests())
    payload = json.dumps(
        {"msg_type": "text", "content": {"text": text}}
    ).encode("utf-8")
    req = urllib.request.Request(
        webhook,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        resp = urllib.request.urlopen(req, timeout=15).read().decode("utf-8")
        print("飞书返回:", resp)
    except Exception as e:  # 提醒失败不阻塞 PR
        print("飞书推送失败:", e, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
