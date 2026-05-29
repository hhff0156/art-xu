#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
push-feishu.py — 把【通过自检的】AI Builders Digest 推送到飞书(OpenClaw feishu channel)

仅由 run-digest.sh 在 verify-digest.py 判 PASS 后调用(审核通过才推,坏稿绝不推)。
做三件事:
  1. 把 Obsidian 版 digest 清洗成飞书可读文本:
       - 去 YAML frontmatter
       - wikilink 语法转可读文字: [[公司_Anthropic]] → Anthropic;[[概念_Agent|agent]] → agent
       - 去 callout 标记 "> [!note] 标题" 与普通 quote 前缀 ">"
  2. 过长时按 ## / ### 段落切成多条(飞书单条过长会被截断/卡片渲染差)
  3. 用 `openclaw message send --channel feishu --target <open_id>` 逐条发送

target open_id 默认从 ~/.openclaw/openclaw.json 的 channels.feishu.allowFrom[0] 自动读取
(= owner 本人),可用 --target 覆盖。--preview 只打印清洗结果不发送;--dry-run 走 openclaw 的 dry-run。
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

HOME = Path.home()
OPENCLAW_JSON = HOME / ".openclaw" / "openclaw.json"
PREFIX_RE = re.compile(r"^(人物|公司|产品|模型|概念)_")
WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")


def resolve_target(cli_target):
    if cli_target:
        return cli_target
    try:
        d = json.loads(OPENCLAW_JSON.read_text(encoding="utf-8"))
        allow = d["channels"]["feishu"].get("allowFrom") or []
        if allow:
            return allow[0]
    except Exception:
        pass
    return None


def strip_frontmatter(text):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1:]).lstrip("\n")
    return text


def _clean_wikilink(m):
    inner = m.group(1)
    if "|" in inner:                       # [[A|显示文本]] → 显示文本
        return inner.split("|", 1)[1]
    inner = PREFIX_RE.sub("", inner)       # 去 人物_/公司_/产品_/模型_/概念_ 前缀
    return inner.replace("_", " ")         # 下划线 → 空格


def clean_for_feishu(text):
    text = strip_frontmatter(text)
    text = WIKILINK_RE.sub(_clean_wikilink, text)
    out = []
    for ln in text.splitlines():
        m = re.match(r"^>\s*\[!\w+\]\s*(.*)$", ln)   # callout 头 → 仅留标题
        if m:
            out.append(m.group(1))
        elif ln.startswith(">"):                      # 普通 quote 行去 "> "
            out.append(re.sub(r"^>\s?", "", ln))
        else:
            out.append(ln)
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text


def chunk(text, cap):
    if len(text) <= cap:
        return [text]
    blocks, cur = [], ""
    for part in re.split(r"(?=\n#{2,3}\s)", text):     # 在 ## / ### 边界切段
        if len(cur) + len(part) <= cap:
            cur += part
            continue
        if cur.strip():
            blocks.append(cur.strip())
        if len(part) <= cap:
            cur = part
        else:                                           # 单段超长 → 按空行硬切
            cur = ""
            for para in re.split(r"(?<=\n\n)", part):
                if len(cur) + len(para) <= cap:
                    cur += para
                else:
                    if cur.strip():
                        blocks.append(cur.strip())
                    cur = para if len(para) <= cap else para[:cap]
    if cur.strip():
        blocks.append(cur.strip())
    return blocks


def send(target, channel, message, dry=False):
    cmd = ["openclaw", "message", "send", "--channel", channel,
           "--target", target, "--message", message]
    if dry:
        cmd.append("--dry-run")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    blob = (r.stdout or "") + (r.stderr or "")
    ok = (r.returncode == 0) and ("Sent via" in blob or dry)
    return ok, blob.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--digest", required=True)
    ap.add_argument("--target", default=None)
    ap.add_argument("--channel", default="feishu")
    ap.add_argument("--cap", type=int, default=4000)
    ap.add_argument("--dry-run", action="store_true", help="走 openclaw dry-run,不真发")
    ap.add_argument("--preview", action="store_true", help="只打印清洗后的分条,不调用 openclaw")
    a = ap.parse_args()

    p = Path(a.digest)
    if not p.is_file():
        print(f"[push-feishu] digest 不存在: {p}")
        return 2
    raw = p.read_text(encoding="utf-8", errors="replace")
    mdate = re.search(r"^date:\s*(\S+)", raw, re.M)
    date_str = mdate.group(1) if mdate else ""
    header = (f"📰 AI Builders Digest · {date_str}").rstrip()

    body = clean_for_feishu(raw)
    chunks = chunk(body, a.cap)
    n = len(chunks)

    if a.preview:
        print(f"[preview] target={resolve_target(a.target)}  共 {n} 条  (cap={a.cap})")
        for i, c in enumerate(chunks, 1):
            pfx = header if n == 1 else f"{header}（{i}/{n}）"
            print(f"\n---------- part {i}/{n} ({len(pfx)+2+len(c)} chars) ----------")
            print(pfx + "\n\n" + c)
        return 0

    target = resolve_target(a.target)
    if not target:
        print("[push-feishu] 找不到 target open_id(openclaw.json allowFrom 为空且未传 --target)")
        return 2

    failures = 0
    for i, c in enumerate(chunks, 1):
        pfx = header if n == 1 else f"{header}（{i}/{n}）"
        msg = pfx + "\n\n" + c
        ok, out = send(target, a.channel, msg, dry=a.dry_run)
        print(f"[push-feishu] part {i}/{n} {'OK' if ok else 'FAIL'} ({len(msg)} chars) :: {out[:100]}")
        if not ok:
            failures += 1
        if i < n:
            time.sleep(1.2)     # 轻微间隔,避免限流/乱序
    if failures:
        print(f"[push-feishu] {failures}/{n} 条发送失败")
        return 1
    print(f"[push-feishu] 全部 {n} 条已推送 (target={target})")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"[push-feishu] 异常: {e}")
        sys.exit(1)
