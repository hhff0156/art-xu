#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
sign_governance.py — marx 用的治理操作签名 CLI
生成一次性 token 到 ~/.openclaw/governance.token，AI 验完即删。

跨平台（Python 3 标准库）。

用法：
  弱档：python sign_governance.py --op edit --target CLAUDE.md
  强档：python sign_governance.py --op edit --target "2-领域 Areas/IDB-IP/canon/x.md" --strong
  自定义 TTL：--ttl 600
  查看：--status
  撤销当前 token：--revoke
"""
import argparse
import hashlib
import hmac
import json
import os
import secrets
import socket
import sys
import time
from pathlib import Path
from datetime import datetime, timezone

OPENCLAW_DIR = Path.home() / ".openclaw"
TOKEN_FILE = OPENCLAW_DIR / "governance.token"
SECRET_FILE = OPENCLAW_DIR / "governance.secret"
AUDIT_LOG = OPENCLAW_DIR / "governance.log"

DEFAULT_TTL_WEAK = 300   # 5 min
DEFAULT_TTL_STRONG = 180  # 3 min


def whoami() -> str:
    try:
        user = os.environ.get("USER") or os.environ.get("USERNAME") or "unknown"
        host = socket.gethostname()
        return f"{user}@{host}"
    except OSError:
        return "unknown"


def ensure_openclaw_dir() -> None:
    OPENCLAW_DIR.mkdir(parents=True, exist_ok=True)
    # 0700 仅本人可读写（仅 Unix 生效；Windows 静默忽略）
    try:
        os.chmod(OPENCLAW_DIR, 0o700)
    except OSError:
        pass


def load_or_create_secret(interactive: bool = True) -> bytes:
    if SECRET_FILE.exists():
        secret_hex = SECRET_FILE.read_text(encoding="utf-8").strip()
        if len(secret_hex) < 32:
            raise SystemExit(f"[sign] {SECRET_FILE} 损坏（长度不足）；删除后重生成或从备份恢复")
        return bytes.fromhex(secret_hex)

    if interactive:
        print(f"[sign] 首次使用强档，正在生成新 secret 到 {SECRET_FILE}", file=sys.stderr)
        print("[sign] !!! 重要：请立即离线备份此文件（如 1Password / 加密 U 盘）", file=sys.stderr)
        print("[sign] !!! 丢失即所有强档签名失效，须重新生成且过往签名全部作废", file=sys.stderr)

    secret = secrets.token_bytes(32)
    SECRET_FILE.write_text(secret.hex(), encoding="utf-8")
    try:
        os.chmod(SECRET_FILE, 0o600)
    except OSError:
        pass

    if interactive:
        print(f"[sign] secret 已生成。fingerprint(sha256[:8])={hashlib.sha256(secret).hexdigest()[:8]}", file=sys.stderr)
    return secret


def compute_signature(secret: bytes, op: str, target: str, issued_at: int, expires_at: int, nonce: str) -> str:
    msg = f"{op}|{target}|{issued_at}|{expires_at}|{nonce}".encode("utf-8")
    return hmac.new(secret, msg, hashlib.sha256).hexdigest()


def log_audit(payload: dict) -> None:
    try:
        ensure_openclaw_dir()
        with AUDIT_LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload, ensure_ascii=False) + "\n")
    except OSError:
        pass


def cmd_sign(args) -> int:
    ensure_openclaw_dir()

    # 已存在 token：警告
    if TOKEN_FILE.exists():
        try:
            existing = json.loads(TOKEN_FILE.read_text(encoding="utf-8"))
            remain = existing.get("expires_at", 0) - int(time.time())
            print(f"[sign] 警告：当前已有未消耗 token（op={existing.get('op')}, target={existing.get('target')}, 剩余 {remain}s）", file=sys.stderr)
            ans = input("覆盖吗？[y/N] ").strip().lower()
            if ans != "y":
                print("[sign] 取消。", file=sys.stderr)
                return 1
        except (OSError, json.JSONDecodeError):
            pass

    op = args.op
    target = args.target
    strong = args.strong
    issued_at = int(time.time())
    ttl = args.ttl or (DEFAULT_TTL_STRONG if strong else DEFAULT_TTL_WEAK)
    expires_at = issued_at + ttl
    nonce = secrets.token_hex(16 if not strong else 32)

    signature = None
    if strong:
        secret = load_or_create_secret(interactive=True)
        signature = compute_signature(secret, op, target, issued_at, expires_at, nonce)

    token = {
        "op": op,
        "target": target,
        "issued_at": issued_at,
        "expires_at": expires_at,
        "nonce": nonce,
        "strong": strong,
        "signature": signature,
        "signed_by": whoami(),
    }
    TOKEN_FILE.write_text(json.dumps(token, ensure_ascii=False, indent=2), encoding="utf-8")
    try:
        os.chmod(TOKEN_FILE, 0o600)
    except OSError:
        pass

    log_audit({
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "event": "sign",
        "op": op,
        "target": target,
        "strong": strong,
        "nonce": nonce,
        "signed_by": token["signed_by"],
    })

    print(f"[sign] ✓ token 已生成：{TOKEN_FILE}", file=sys.stderr)
    print(f"[sign]   op={op}  target={target}", file=sys.stderr)
    print(f"[sign]   strong={strong}  TTL={ttl}s  expires_at={datetime.fromtimestamp(expires_at).strftime('%H:%M:%S')}", file=sys.stderr)
    print(f"[sign]   nonce={nonce}", file=sys.stderr)
    print("[sign] 现在去让 Claude 执行对应改动。token 用完会自动删。", file=sys.stderr)
    return 0


def cmd_status(args) -> int:
    if not TOKEN_FILE.exists():
        print("[sign] 当前无 token。")
        return 0
    try:
        token = json.loads(TOKEN_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"[sign] token 损坏：{e}", file=sys.stderr)
        return 1
    now = int(time.time())
    remain = token.get("expires_at", 0) - now
    print(f"op:        {token.get('op')}")
    print(f"target:    {token.get('target')}")
    print(f"strong:    {token.get('strong')}")
    print(f"signed_by: {token.get('signed_by')}")
    print(f"issued:    {datetime.fromtimestamp(token.get('issued_at', 0)).strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"expires:   {datetime.fromtimestamp(token.get('expires_at', 0)).strftime('%Y-%m-%d %H:%M:%S')} ({'已过期' if remain <= 0 else f'剩余 {remain}s'})")
    print(f"nonce:     {token.get('nonce')}")
    return 0


def cmd_revoke(args) -> int:
    if not TOKEN_FILE.exists():
        print("[sign] 无 token 可撤销。", file=sys.stderr)
        return 0
    try:
        token = json.loads(TOKEN_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        token = {}
    TOKEN_FILE.unlink()
    log_audit({
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "event": "revoke",
        "nonce": token.get("nonce", "unknown"),
        "by": whoami(),
    })
    print(f"[sign] ✓ token 已撤销（nonce={token.get('nonce', '?')[:8]}...）", file=sys.stderr)
    return 0


def cmd_rotate_secret(args) -> int:
    if SECRET_FILE.exists():
        ans = input(f"[sign] 警告：将覆盖现有 secret，所有过往强档签名作废。继续？[y/N] ").strip().lower()
        if ans != "y":
            print("[sign] 取消。", file=sys.stderr)
            return 1
        backup = SECRET_FILE.with_suffix(f".bak-{int(time.time())}")
        SECRET_FILE.rename(backup)
        print(f"[sign] 旧 secret 备份至 {backup}（可后续手动删）", file=sys.stderr)
    load_or_create_secret(interactive=True)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="治理操作实名签名 CLI")
    parser.add_argument("--op", help="操作类型：edit / write / commit / push / delete / move")
    parser.add_argument("--target", help="目标文件（vault 相对路径）或操作目标字符串")
    # 2026-05-30 marx 决策：签名只对 canon 一档强制，全部走强档 HMAC。
    # --strong 默认 True，保留 flag 是为脚本兼容（未来想加弱档时少改）。
    parser.add_argument("--strong", action="store_true", default=True, help="强档：HMAC 签名（默认 True；canon 类必备）")
    parser.add_argument("--weak", dest="strong", action="store_false", help="弱档（不推荐；目前未对接任何路径，hook 不验弱档）")
    parser.add_argument("--ttl", type=int, help=f"TTL 秒数（默认弱档 {DEFAULT_TTL_WEAK}s / 强档 {DEFAULT_TTL_STRONG}s）")
    parser.add_argument("--status", action="store_true", help="查看当前 token")
    parser.add_argument("--revoke", action="store_true", help="撤销当前 token")
    parser.add_argument("--rotate-secret", action="store_true", help="轮换 secret（所有过往强档签名作废）")
    args = parser.parse_args()

    if args.status:
        return cmd_status(args)
    if args.revoke:
        return cmd_revoke(args)
    if args.rotate_secret:
        return cmd_rotate_secret(args)
    if not args.op or not args.target:
        parser.error("--op 与 --target 必填（或用 --status / --revoke / --rotate-secret）")
    return cmd_sign(args)


if __name__ == "__main__":
    sys.exit(main())
