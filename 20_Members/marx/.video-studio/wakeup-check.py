#!/usr/bin/env python3
"""
wakeup-check.py — 82 分钟后被 nohup sleep 触发,检查 3 个 Claude Code session 是否
因 token / rate-limit 卡住,卡住的话:
  1) 弹 macOS notification
  2) 写诊断日志到 /tmp/video-studio-wakeup-{ts}.log
  3) 用 claude -p --resume <id> 喂一句"继续刚才的任务"把它叫醒

约定:本脚本是 mac-only(用 osascript),只跑在 marx 自己机器上,**不进 git**,
落在 20_Members/marx/.video-studio/(已被 vault 根 .gitignore 排除)。

不要 import 任何第三方库 — 只用 Python 标准库,保证 brew / asdf python 都能跑。
"""
import datetime
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

# ── 配置 ──────────────────────────────────────────────────────────────────────
TARGETS = [
    "96f331a7-5d36-465a-9b7a-4574b8843e84",
    "99fe5865-ddf7-4b0d-ab9b-276032a2d02d",
    "6fbbab92-b267-4971-8c2e-e8f89d5f163b",
]
PROJECT_DIR = pathlib.Path(
    "/Users/marx13738460375/.claude/projects/-Users-marx13738460375-Documents-Obsidian-Vault"
)
VAULT_ROOT = pathlib.Path("/Users/marx13738460375/Documents/Obsidian Vault")
LOG_DIR = pathlib.Path("/tmp")
CLAUDE_BIN_CANDIDATES = [
    "/Users/marx13738460375/.local/bin/claude",
    "/Users/marx13738460375/.npm-global/bin/claude",
    shutil.which("claude") or "",
]
# 静止时长阈值:用户最后发了消息但 N 分钟没有新的 assistant 回应 → 视为卡
IDLE_STUCK_MIN = 20
# 整个 JSONL 没人动了多久才算"完全静止"
SILENT_STUCK_MIN = 25
# rate-limit 模式匹配关键字(case-insensitive)
RATE_LIMIT_HINTS = [
    "rate_limit",
    "rate limit",
    "usage limit",
    "5h limit",
    "weekly limit",
    "token limit",
    "context window full",
    "max tokens",
    "quota exceeded",
    "limit exhausted",
]


def first_existing(paths):
    for p in paths:
        if p and pathlib.Path(p).exists():
            return p
    return None


CLAUDE_BIN = first_existing(CLAUDE_BIN_CANDIDATES)


def notify(title, msg):
    """macOS notification. Silently no-op if osascript missing (e.g. on Linux test)."""
    try:
        # Escape double quotes for AppleScript
        safe_title = title.replace('"', "''")[:120]
        safe_msg = msg.replace('"', "''")[:240]
        subprocess.run(
            [
                "osascript",
                "-e",
                f'display notification "{safe_msg}" with title "{safe_title}"',
            ],
            check=False,
            timeout=5,
        )
    except Exception:
        pass


def tail_lines(path: pathlib.Path, n: int = 150):
    """Return last n lines of a possibly large jsonl file without loading all of it."""
    if not path.exists():
        return []
    size = path.stat().st_size
    chunk = min(size, 256 * 1024)  # 256 KiB tail is plenty for 150 jsonl lines
    with path.open("rb") as f:
        f.seek(max(0, size - chunk))
        data = f.read()
    text = data.decode("utf-8", errors="replace")
    lines = text.splitlines()
    return lines[-n:]


def detect_stuck(sid: str):
    """Inspect a session JSONL; return a dict describing stuckness."""
    p = PROJECT_DIR / f"{sid}.jsonl"
    info = {"session": sid, "exists": p.exists()}
    if not p.exists():
        return info
    mtime = p.stat().st_mtime
    now = time.time()
    minutes_idle = (now - mtime) / 60.0
    info["minutes_idle"] = round(minutes_idle, 1)

    lines = tail_lines(p, n=200)
    last_user_idx = -1
    last_assistant_idx = -1
    last_result_idx = -1
    rate_limit_hit = None

    for i, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        t = obj.get("type", "")
        if t == "user":
            last_user_idx = i
        elif t == "assistant":
            last_assistant_idx = i
        elif t == "result":
            last_result_idx = i
        # rate-limit keyword scan across the raw line text
        lower = line.lower()
        for hint in RATE_LIMIT_HINTS:
            if hint in lower:
                rate_limit_hit = hint
                break

    info["last_user_idx"] = last_user_idx
    info["last_assistant_idx"] = last_assistant_idx
    info["last_result_idx"] = last_result_idx
    info["rate_limit_hit"] = rate_limit_hit

    # 判定逻辑(任一命中即视为"卡"):
    reasons = []
    if rate_limit_hit:
        reasons.append(f"transcript tail mentions '{rate_limit_hit}'")
    if last_user_idx > max(last_assistant_idx, last_result_idx) and minutes_idle > IDLE_STUCK_MIN:
        reasons.append(
            f"user-tail wait {minutes_idle:.0f}min > {IDLE_STUCK_MIN}min,no assistant/result follow-up"
        )
    if minutes_idle > SILENT_STUCK_MIN:
        # 已经静默 25 分钟以上,可能本来就完工了,但作为兜底还是 nudge 一下
        reasons.append(f"complete silence for {minutes_idle:.0f}min > {SILENT_STUCK_MIN}min")

    info["stuck"] = bool(reasons)
    info["reasons"] = reasons
    return info


def resume_session(sid: str, log_path: pathlib.Path):
    """spawn `claude -p --resume <sid>` 发一条简短续工指令。fire-and-forget。"""
    if not CLAUDE_BIN:
        return {"ok": False, "error": "claude CLI not found on common paths"}
    nudge = (
        "如果你刚才被 rate limit 中断了,token 应该已经恢复。请继续刚才未完成的任务,"
        "把上次中止的那一步做完。如果不确定要做什么,先复述你理解的下一步给我确认。"
    )
    try:
        with log_path.open("w") as out:
            proc = subprocess.Popen(
                [
                    CLAUDE_BIN,
                    "-p",
                    "--resume",
                    sid,
                    "--permission-mode",
                    "bypassPermissions",
                    nudge,
                ],
                stdout=out,
                stderr=subprocess.STDOUT,
                cwd=str(VAULT_ROOT),
                start_new_session=True,
            )
        return {"ok": True, "pid": proc.pid, "log": str(log_path)}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def main():
    started_at = datetime.datetime.now()
    ts = started_at.strftime("%Y%m%d-%H%M%S")
    diag_path = LOG_DIR / f"video-studio-wakeup-{ts}.json"

    results = []
    for sid in TARGETS:
        results.append(detect_stuck(sid))

    stuck = [r for r in results if r.get("stuck")]
    report = {
        "started_at": started_at.isoformat(),
        "claude_bin": CLAUDE_BIN,
        "results": results,
        "stuck_count": len(stuck),
        "resumed": [],
    }

    if stuck:
        short_ids = ", ".join(s["session"][:8] for s in stuck)
        notify(
            f"⚠️ {len(stuck)}/3 sessions 似乎卡住",
            f"正在尝试 resume: {short_ids}。详见 {diag_path.name}",
        )
        for s in stuck:
            sid = s["session"]
            resume_log = LOG_DIR / f"video-studio-resume-{sid[:8]}.log"
            r = resume_session(sid, resume_log)
            r["session"] = sid
            report["resumed"].append(r)
    else:
        notify(
            "✓ 3 sessions check-up",
            "全部正常,没有 rate-limit / idle 卡住的迹象。",
        )

    diag_path.write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
