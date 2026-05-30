#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
governance_signature_verify.py — Claude Code PreToolUse hook
治理类写盘强制验签。跨平台（Python 3 标准库）。

行为：
  - 非治理路径：放行（exit 0，不输出）
  - 治理路径但无 token：拦截（exit 2）
  - 治理路径且 token 有效：放行 + 删 token + audit
  - 高危路径但非强档 token：拦截

ENV：
  GOVERNANCE_SIGNATURE_BYPASS=1   跳过验签（留 audit）
  GOVERNANCE_SIG_VERBOSE=1        打印验签详情
"""
import hashlib
import hmac
import json
import os
import re
import socket
import sys
import time
from pathlib import Path
from datetime import datetime, timezone

OPENCLAW_DIR = Path.home() / ".openclaw"
TOKEN_FILE = OPENCLAW_DIR / "governance.token"
SECRET_FILE = OPENCLAW_DIR / "governance.secret"
AUDIT_LOG = OPENCLAW_DIR / "governance.log"
NONCE_HISTORY = OPENCLAW_DIR / "governance-nonces.log"  # 防重放

VAULT_ROOT = Path(__file__).resolve().parent.parent.parent
if os.environ.get("VAULT_ROOT"):
    VAULT_ROOT = Path(os.environ["VAULT_ROOT"]).resolve()

# 2026-05-30 marx 决策：签名只对 canon 一档强制。
# 普通治理（CLAUDE.md / SOUL.md / .claude/ / .obsidian/ / 团队共享配置）继续靠
# honor-system + P1 副审 hook，不在 P2 签名拦截范围。
# 减小日常摩擦，把签名机制专心防最致命的污染：canon 类。
GOVERNANCE_PATTERNS = [
    r".*/canon/.*",
    r".*/超canon/.*",
    r".*/_canon-[^/]+/.*",
    r".*/方法论银行/.*",
]

# canon 路径**全部**视为高危，必须强档 HMAC（不再有弱档/强档区分）
HIGH_RISK_PATTERNS = GOVERNANCE_PATTERNS


def whoami() -> str:
    try:
        user = os.environ.get("USER") or os.environ.get("USERNAME") or "unknown"
        host = socket.gethostname()
        return f"{user}@{host}"
    except OSError:
        return "unknown"


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log_audit(payload: dict) -> None:
    try:
        OPENCLAW_DIR.mkdir(parents=True, exist_ok=True)
        with AUDIT_LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload, ensure_ascii=False) + "\n")
    except OSError:
        pass


def vault_relative(file_path: str) -> str:
    p = Path(file_path)
    try:
        if p.is_absolute():
            return str(p.resolve().relative_to(VAULT_ROOT))
        # 已经是相对路径
        return str(p)
    except ValueError:
        return file_path


def is_governance_path(rel_path: str) -> bool:
    return any(re.match(p, rel_path) for p in GOVERNANCE_PATTERNS)


def is_high_risk_path(rel_path: str) -> bool:
    return any(re.match(p, rel_path) for p in HIGH_RISK_PATTERNS)


def nonce_seen(nonce: str) -> bool:
    if not NONCE_HISTORY.exists():
        return False
    try:
        for line in NONCE_HISTORY.read_text(encoding="utf-8").splitlines():
            if line.strip() == nonce:
                return True
    except OSError:
        pass
    return False


def nonce_record(nonce: str) -> None:
    try:
        OPENCLAW_DIR.mkdir(parents=True, exist_ok=True)
        with NONCE_HISTORY.open("a", encoding="utf-8") as f:
            f.write(nonce + "\n")
    except OSError:
        pass


def verify_strong_signature(token: dict) -> bool:
    if not SECRET_FILE.exists():
        return False
    try:
        secret = bytes.fromhex(SECRET_FILE.read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return False
    msg = f"{token['op']}|{token['target']}|{token['issued_at']}|{token['expires_at']}|{token['nonce']}".encode("utf-8")
    expected = hmac.new(secret, msg, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, token.get("signature", "") or "")


def consume_token() -> None:
    try:
        TOKEN_FILE.unlink()
    except OSError:
        pass


def vprint(msg: str) -> None:
    if os.environ.get("GOVERNANCE_SIG_VERBOSE") == "1":
        print(f"[sig-verify] {msg}", file=sys.stderr)


def main() -> int:
    raw = sys.stdin.read()
    try:
        event = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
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
        return 0

    # bypass
    if os.environ.get("GOVERNANCE_SIGNATURE_BYPASS") == "1":
        log_audit({
            "ts": now_iso(),
            "event": "verify",
            "verdict": "bypass",
            "tool": tool_name,
            "file": vault_rel,
            "by": whoami(),
            "warn": "GOVERNANCE_SIGNATURE_BYPASS=1 设置中，未验签",
        })
        print(f"[sig-verify] BYPASS：{vault_rel}（GOVERNANCE_SIGNATURE_BYPASS=1，已留 audit）", file=sys.stderr)
        return 0

    # 无 token
    if not TOKEN_FILE.exists():
        log_audit({
            "ts": now_iso(),
            "event": "verify",
            "verdict": "no_token",
            "tool": tool_name,
            "file": vault_rel,
        })
        print(
            f"[sig-verify] BLOCK：治理类改动需先签名。\n"
            f"  目标：{vault_rel}\n"
            f"  跑：python ~/.openclaw/scripts/sign_governance.py --op edit --target \"{vault_rel}\""
            + ("  --strong" if is_high_risk_path(vault_rel) else ""),
            file=sys.stderr,
        )
        return 2

    # 读 token
    try:
        token = json.loads(TOKEN_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        log_audit({
            "ts": now_iso(),
            "event": "verify",
            "verdict": "token_corrupt",
            "tool": tool_name,
            "file": vault_rel,
            "error": str(e),
        })
        print(f"[sig-verify] BLOCK：token 损坏（{e}），跑 sign_governance.py --revoke 后重签", file=sys.stderr)
        return 2

    # 验时间
    now = int(time.time())
    if now > token.get("expires_at", 0):
        consume_token()
        log_audit({"ts": now_iso(), "event": "verify", "verdict": "expired", "tool": tool_name, "file": vault_rel, "nonce": token.get("nonce")})
        print(f"[sig-verify] BLOCK：token 已过期（{now - token.get('expires_at', 0)}s 前）。已删，请重签。", file=sys.stderr)
        return 2

    if now < token.get("issued_at", 0):
        print(f"[sig-verify] BLOCK：token issued_at 在未来（系统时钟问题？）", file=sys.stderr)
        return 2

    # 验 nonce 不重放
    nonce = token.get("nonce", "")
    if not nonce or nonce_seen(nonce):
        consume_token()
        log_audit({"ts": now_iso(), "event": "verify", "verdict": "replay", "tool": tool_name, "file": vault_rel, "nonce": nonce})
        print(f"[sig-verify] BLOCK：nonce 重放（token 已被用过）。已删。", file=sys.stderr)
        return 2

    # 验 op
    expected_op = "write" if tool_name == "Write" else "edit"
    if token.get("op") not in {expected_op, "edit", "write"}:
        # 允许 op=edit 通配 Edit/Write/NotebookEdit
        print(f"[sig-verify] BLOCK：op 不匹配（token={token.get('op')} tool={tool_name}）", file=sys.stderr)
        return 2

    # 验 target
    if token.get("target") != vault_rel:
        print(
            f"[sig-verify] BLOCK：target 不匹配\n"
            f"  token target: {token.get('target')}\n"
            f"  实际改动:     {vault_rel}\n"
            f"  如确实要改这个文件，重签。",
            file=sys.stderr,
        )
        return 2

    # 高危必须强档
    if is_high_risk_path(vault_rel):
        if not token.get("strong"):
            print(
                f"[sig-verify] BLOCK：{vault_rel} 是高危路径（canon / 方法论银行），必须强档签名。\n"
                f"  重签：python ~/.openclaw/scripts/sign_governance.py --op edit --target \"{vault_rel}\" --strong",
                file=sys.stderr,
            )
            return 2
        if not verify_strong_signature(token):
            print(f"[sig-verify] BLOCK：HMAC 签名校验失败（secret 不匹配或 token 被篡改）", file=sys.stderr)
            consume_token()
            return 2
        vprint("HMAC 校验通过")

    # 全部通过
    vprint(f"OK：{vault_rel} (strong={token.get('strong')})")
    log_audit({
        "ts": now_iso(),
        "event": "verify",
        "verdict": "ok",
        "tool": tool_name,
        "file": vault_rel,
        "strong": token.get("strong"),
        "nonce": nonce,
        "signed_by": token.get("signed_by"),
    })
    nonce_record(nonce)
    consume_token()
    print(f"[sig-verify] ✓ {vault_rel}（{'强档' if token.get('strong') else '弱档'}，token 已消耗）", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
