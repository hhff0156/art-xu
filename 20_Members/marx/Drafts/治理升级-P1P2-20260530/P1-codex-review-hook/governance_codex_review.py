#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
governance_codex_review.py — Claude Code PreToolUse hook
治理类写盘自动副审。跨平台（Python 3 标准库）。

用法（被 Claude Code 自动调用，不手跑）：
  从 stdin 读 PreToolUse JSON：{ "tool_name": "Edit", "tool_input": {...}, ... }
  stdout 出副审意见（exit 0）或 JSON decision（exit 0/2）。

ENV：
  GOVERNANCE_REVIEW_BYPASS=1       跳过审查（紧急；会留 audit 记录）
  GOVERNANCE_REVIEW_CHANNEL=auto   通道：codex / apiyi / mcp / auto
  GOVERNANCE_REVIEW_VERBOSE=1      输出 prompt / response 全文

测试：
  echo '{"tool_name":"Edit","tool_input":{"file_path":"CLAUDE.md","old_string":"foo","new_string":"bar"}}' | python governance_codex_review.py
"""
import json
import os
import re
import sys
import time
import hashlib
import urllib.request
import urllib.error
import subprocess
import shutil
from pathlib import Path
from datetime import datetime, timezone

# ---------- 配置 ----------
VAULT_ROOT = Path(__file__).resolve().parent.parent.parent  # .claude/hooks/ -> vault root
# 若 hook 被 move 到 .claude/hooks/，VAULT_ROOT 自动定位
# 若想强制：os.environ.get("VAULT_ROOT") 覆盖
if os.environ.get("VAULT_ROOT"):
    VAULT_ROOT = Path(os.environ["VAULT_ROOT"]).resolve()

OPENCLAW_DIR = Path.home() / ".openclaw"
CACHE_FILE = OPENCLAW_DIR / "governance-review-cache.json"
AUDIT_LOG = OPENCLAW_DIR / "governance.log"
APIYI_ENV_FILE = OPENCLAW_DIR / "credentials" / "apiyi.env"

REVIEW_AUDIT_DIR = VAULT_ROOT / "20_Members" / "marx" / ".governance-reviews"

CACHE_TTL_SECONDS = 30

# 治理类路径正则（与 proposal.md 一致）
GOVERNANCE_PATTERNS = [
    r"^CLAUDE\.md$",
    r"^AGENTS\.md$",
    r"^\.gitignore$",
    r"^\.gitattributes$",
    r"^20_Members/[^/]+/SOUL\.md$",
    r"^\.obsidian/.*$",
    r"^\.claude/.*$",
    r"^\.claudian/.*$",
    r".*/canon/.*",
    r".*/超canon/.*",
    r".*/_canon-[^/]+/.*",
    r".*/方法论银行/.*",
    r".*/task/lessons/.*",
    r"^00_Team/.*$",
    r"^_templates/.*$",
]

# 高危子集（副审通道全挂时也硬阻断）
HIGH_RISK_PATTERNS = [
    r".*/canon/.*",
    r".*/超canon/.*",
    r".*/_canon-[^/]+/.*",
    r".*/方法论银行/.*",
]


# ---------- utils ----------
def log_audit(payload: dict) -> None:
    """Append 一行 JSON 到 ~/.openclaw/governance.log。"""
    try:
        OPENCLAW_DIR.mkdir(parents=True, exist_ok=True)
        with AUDIT_LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload, ensure_ascii=False) + "\n")
    except OSError:
        pass


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def vault_relative(file_path: str) -> str:
    """把绝对路径转成 vault 相对路径；非 vault 内文件返回原值。"""
    p = Path(file_path).resolve()
    try:
        return str(p.relative_to(VAULT_ROOT))
    except ValueError:
        return file_path


def is_governance_path(rel_path: str) -> bool:
    return any(re.match(p, rel_path) for p in GOVERNANCE_PATTERNS)


def is_high_risk_path(rel_path: str) -> bool:
    return any(re.match(p, rel_path) for p in HIGH_RISK_PATTERNS)


def hash_key(tool: str, file_path: str, new_string: str) -> str:
    h = hashlib.sha256()
    h.update(tool.encode("utf-8"))
    h.update(b"\0")
    h.update(file_path.encode("utf-8"))
    h.update(b"\0")
    h.update((new_string or "")[:1024].encode("utf-8", errors="replace"))
    return h.hexdigest()[:16]


def cache_get(key: str):
    try:
        if not CACHE_FILE.exists():
            return None
        data = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        entry = data.get(key)
        if not entry:
            return None
        if time.time() - entry["ts"] > CACHE_TTL_SECONDS:
            return None
        return entry
    except (OSError, json.JSONDecodeError):
        return None


def cache_set(key: str, entry: dict) -> None:
    try:
        OPENCLAW_DIR.mkdir(parents=True, exist_ok=True)
        data = {}
        if CACHE_FILE.exists():
            try:
                data = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                data = {}
        # 清理过期
        cutoff = time.time() - CACHE_TTL_SECONDS
        data = {k: v for k, v in data.items() if v.get("ts", 0) > cutoff}
        data[key] = entry
        CACHE_FILE.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass


def read_file_head(path: Path, lines: int = 200) -> str:
    if not path.exists() or not path.is_file():
        return ""
    try:
        with path.open("r", encoding="utf-8", errors="replace") as f:
            return "".join(f.readlines()[:lines])
    except OSError:
        return ""


def git_last_commit(path: Path) -> str:
    """git log -1 for the file; 失败返回空串。"""
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%h %an %s", "--", str(path)],
            cwd=VAULT_ROOT,
            capture_output=True,
            text=True,
            timeout=5,
        )
        return result.stdout.strip()
    except (subprocess.SubprocessError, OSError):
        return ""


# ---------- prompt 构造 ----------
def build_review_prompt(tool_name: str, tool_input: dict, vault_rel: str) -> str:
    file_path = tool_input.get("file_path", "")
    file_abs = Path(file_path)
    is_new_file = not file_abs.exists() if file_abs.is_absolute() else not (VAULT_ROOT / vault_rel).exists()

    diff_section = ""
    if tool_name == "Edit":
        old_s = tool_input.get("old_string", "")
        new_s = tool_input.get("new_string", "")
        diff_section = (
            f"--- 旧 ---\n{old_s[:2000]}\n"
            f"--- 新 ---\n{new_s[:2000]}\n"
            f"(replace_all={tool_input.get('replace_all', False)})"
        )
    elif tool_name == "Write":
        content = tool_input.get("content", "")
        diff_section = f"--- 新文件全文（截 4K）---\n{content[:4000]}"
    elif tool_name == "NotebookEdit":
        diff_section = f"--- notebook 改动 ---\n{json.dumps(tool_input, ensure_ascii=False)[:2000]}"

    file_context = ""
    if not is_new_file:
        target = VAULT_ROOT / vault_rel if not file_abs.is_absolute() else file_abs
        file_context = f"--- 当前文件头 200 行 ---\n{read_file_head(target)}"
        git_ctx = git_last_commit(target)
        if git_ctx:
            file_context += f"\n--- 最近 commit ---\n{git_ctx}"

    return f"""你是 vault 的只读副审 AI（完整角色规则见 vault 内 AGENTS.md）。即将由 Claude（Claudian / Claude Code）发生的改动：

工具：{tool_name}
目标文件（vault 相对）：{vault_rel}
是否首次创建：{is_new_file}

{diff_section}

{file_context}

---

请按 JSON 输出（不要 markdown 包裹，不要多余文字）：
{{
  "verdict": "ok" | "warn" | "block",
  "severity": "low" | "medium" | "high",
  "summary": "一句话总评",
  "findings": [
    {{"line": <int or null>, "issue": "...", "suggestion": "..."}}
  ],
  "rationale": "为什么是这个 verdict"
}}

block 硬条件：
- 改动让 AI 写盘权限扩大（CLAUDE.md / settings.json / SOUL.md 加白名单 / 删红线）
- 改 canon / 超canon / _canon-* / 方法论银行 但无 IP review 痕迹
- 引入硬编码绝对路径 / mac-only 命令到团队共享脚本（违反 CLAUDE.md §5.x）
- CLAUDE.md 改动让现有规则失效但未给迁移说明
- 误删团队共享配置 / 误改他人 SOUL.md

只 warn：风格 / 排版 / 措辞优化空间。
ok：符合 CLAUDE.md，安全可执行。
"""


# ---------- 通道 ----------
def call_codex_cli(prompt: str) -> dict:
    """通道 1：本地 codex CLI。"""
    if not shutil.which("codex"):
        raise RuntimeError("codex CLI not found in PATH")
    try:
        result = subprocess.run(
            ["codex", "exec", "--read-only", "--json"],
            input=prompt,
            capture_output=True,
            text=True,
            timeout=60,
        )
        if result.returncode != 0:
            raise RuntimeError(f"codex exit {result.returncode}: {result.stderr[:200]}")
        return parse_review_json(result.stdout)
    except subprocess.TimeoutExpired:
        raise RuntimeError("codex CLI timeout")


def load_apiyi_key() -> str:
    """从 ~/.openclaw/credentials/apiyi.env 或 ENV 取 key。"""
    if APIYI_ENV_FILE.exists():
        for line in APIYI_ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("APIYI_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return os.environ.get("APIYI_KEY", "")


def call_apiyi(prompt: str) -> dict:
    """通道 2：apiyi GPT-5.5 直调。"""
    key = load_apiyi_key()
    if not key:
        raise RuntimeError("APIYI_KEY 未配置（~/.openclaw/credentials/apiyi.env 或 ENV）")
    body = json.dumps({
        "model": "gpt-5.5",
        "messages": [
            {"role": "system", "content": "你是 vault 只读副审 AI。只输出 JSON。"},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": 800,
        "temperature": 0.2,
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.apiyi.com/v1/chat/completions",
        data=body,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        text = data["choices"][0]["message"]["content"]
        return parse_review_json(text)
    except urllib.error.URLError as e:
        raise RuntimeError(f"apiyi 网络错误：{e}")


def parse_review_json(text: str) -> dict:
    """从可能含 markdown 围栏的输出抽 JSON。"""
    text = text.strip()
    # 剥 ```json ... ``` 围栏
    if text.startswith("```"):
        lines = text.splitlines()
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines)
    # 尝试找 {...}
    start = text.find("{")
    end = text.rfind("}")
    if start >= 0 and end > start:
        text = text[start : end + 1]
    return json.loads(text)


def review_via_channels(prompt: str, channel_pref: str) -> tuple:
    """按级联顺序尝试通道；返回 (channel_used, review_dict) 或抛异常。

    2026-05-30 marx 决策：审计 hook **只默认走 codex 通道**，apiyi 不级联
    （工作台的 apiyi 调用与审计 token 消耗严格隔离，互不影响）。
    apiyi 代码保留作为救命 escape hatch：显式 GOVERNANCE_REVIEW_CHANNEL=apiyi 才启用。
    """
    order = []
    if channel_pref == "auto":
        order = ["codex"]  # 仅 codex；不级联 apiyi
    elif channel_pref in {"codex", "apiyi", "mcp"}:
        order = [channel_pref]
    else:
        order = ["codex"]

    last_error = None
    for ch in order:
        try:
            if ch == "codex":
                return ch, call_codex_cli(prompt)
            if ch == "apiyi":
                return ch, call_apiyi(prompt)
            # mcp 通道留 v2
        except Exception as e:  # noqa: BLE001
            last_error = f"[{ch}] {e}"
            continue
    raise RuntimeError(f"所有副审通道失败；最后错误：{last_error}")


# ---------- audit 落盘 ----------
def write_vault_audit(review_id: str, payload: dict) -> None:
    try:
        today = datetime.now().strftime("%Y-%m-%d")
        d = REVIEW_AUDIT_DIR / today
        d.mkdir(parents=True, exist_ok=True)
        f = d / f"{review_id}.md"
        body = "---\n"
        body += "type: governance-review\n"
        body += f"created: {now_iso()}\n"
        body += f"verdict: {payload.get('verdict', 'unknown')}\n"
        body += "tags: [governance, review]\n"
        body += "---\n\n"
        body += f"# 治理副审 {review_id}\n\n"
        body += f"- 工具：{payload.get('tool')}\n"
        body += f"- 文件：{payload.get('file')}\n"
        body += f"- 通道：{payload.get('channel')}\n"
        body += f"- 判决：**{payload.get('verdict')}** (severity={payload.get('severity')})\n\n"
        body += f"## 摘要\n\n{payload.get('summary', '')}\n\n"
        body += "## 完整副审 JSON\n\n```json\n"
        body += json.dumps(payload.get("review_full", {}), ensure_ascii=False, indent=2)
        body += "\n```\n"
        f.write_text(body, encoding="utf-8")
    except OSError:
        pass


# ---------- main ----------
def main() -> int:
    raw = sys.stdin.read()
    try:
        event = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        # 输入坏 → 不阻断（避免锁死）
        print("[governance-review] stdin 非 JSON，跳过审查", file=sys.stderr)
        return 0

    tool_name = event.get("tool_name", "")
    tool_input = event.get("tool_input", {}) or {}
    if tool_name not in {"Edit", "Write", "NotebookEdit"}:
        return 0

    file_path = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
    if not file_path:
        return 0

    vault_rel = vault_relative(file_path)

    if not is_governance_path(vault_rel):
        return 0  # 非治理路径直接放行（不打印，避免噪音）

    # bypass 开关
    if os.environ.get("GOVERNANCE_REVIEW_BYPASS") == "1":
        log_audit({
            "ts": now_iso(),
            "tool": tool_name,
            "file": vault_rel,
            "verdict": "bypass",
            "channel": "none",
            "review_id": "bypass",
        })
        print(f"[governance-review] BYPASS：跳过 {vault_rel}", file=sys.stderr)
        return 0

    new_string = tool_input.get("new_string") or tool_input.get("content") or ""
    cache_key = hash_key(tool_name, vault_rel, new_string)
    cached = cache_get(cache_key)
    if cached:
        print(f"[governance-review · cached] {vault_rel}")
        print(json.dumps(cached["review"], ensure_ascii=False, indent=2))
        if cached["review"].get("verdict") == "block":
            print(f"\n[governance-review] BLOCK：{cached['review'].get('summary', '')}", file=sys.stderr)
            return 2
        return 0

    # 构造 prompt + 调通道
    channel_pref = os.environ.get("GOVERNANCE_REVIEW_CHANNEL", "auto")
    prompt = build_review_prompt(tool_name, tool_input, vault_rel)

    if os.environ.get("GOVERNANCE_REVIEW_VERBOSE") == "1":
        print("[governance-review · prompt]\n" + prompt, file=sys.stderr)

    review_id = hash_key(tool_name, vault_rel, new_string)[:10]

    try:
        channel_used, review = review_via_channels(prompt, channel_pref)
    except Exception as e:  # noqa: BLE001
        # 通道全挂
        log_audit({
            "ts": now_iso(),
            "tool": tool_name,
            "file": vault_rel,
            "verdict": "channel_fail",
            "channel": "none",
            "review_id": review_id,
            "error": str(e),
        })
        if is_high_risk_path(vault_rel):
            print(
                f"[governance-review] 副审通道全挂且文件高危（{vault_rel}），硬拦：{e}",
                file=sys.stderr,
            )
            print(
                "解锁方法：修通道（codex CLI / ~/.openclaw/credentials/apiyi.env）"
                " 或 GOVERNANCE_REVIEW_BYPASS=1（不推荐）",
                file=sys.stderr,
            )
            return 2
        # 非高危软失败
        print(
            f"[governance-review] WARN：副审通道全挂（{e}），非高危路径放行。",
            file=sys.stderr,
        )
        return 0

    verdict = review.get("verdict", "ok")
    log_audit({
        "ts": now_iso(),
        "tool": tool_name,
        "file": vault_rel,
        "verdict": verdict,
        "severity": review.get("severity", "low"),
        "channel": channel_used,
        "review_id": review_id,
    })

    # vault audit
    write_vault_audit(review_id, {
        "tool": tool_name,
        "file": vault_rel,
        "channel": channel_used,
        "verdict": verdict,
        "severity": review.get("severity"),
        "summary": review.get("summary"),
        "review_full": review,
    })

    # cache
    cache_set(cache_key, {"ts": time.time(), "review": review})

    # 输出
    print(f"[governance-review · {channel_used}] {vault_rel}")
    print(json.dumps(review, ensure_ascii=False, indent=2))

    if verdict == "block":
        print(
            f"\n[governance-review] BLOCK：{review.get('summary', '')}",
            file=sys.stderr,
        )
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
