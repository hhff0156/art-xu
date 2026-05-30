#!/usr/bin/env python3
"""
setup.py — cross-platform deploy for video-studio-web.

Python 3 (stdlib only). Equivalent of setup.sh, runs on macOS / Linux / Windows.
This is the *team-shared canonical* installer per vault CLAUDE.md §5.x
(bash setup.sh kept for back-compat with prior docs, but Python is preferred).

Behavior:
  1. Detect vault root (CWD if it has CLAUDE.md, else 1st positional arg)
  2. Verify node ≥ 20 + npm + (optional) ffmpeg
  3. Copy <skill>/source/ → ~/work/video-studio/
  4. Detect team-member name from git config user.name → 20_Members/<name>/
  5. Write .env.local with VAULT_ROOT + STUDIO_USER
  6. Run `npm install`
  7. Print start instructions

Usage:
  python3 setup.py                       # auto-detect from CWD
  python3 setup.py --force               # blow away existing ~/work/video-studio
  python3 setup.py /path/to/vault        # explicit vault root
  python3 setup.py --dest /tmp/test      # alternate deploy target
  python3 setup.py --skip-npm-install    # for CI / faster smoke tests
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


# ── ANSI helpers (degrade gracefully on Windows cmd, look nice in modern terminals) ──

def _supports_ansi() -> bool:
    if os.environ.get("NO_COLOR"):
        return False
    if not sys.stdout.isatty():
        return False
    if sys.platform == "win32":
        # Modern Win10+ terminals support ANSI; conservatively check
        return "WT_SESSION" in os.environ or "TERM" in os.environ
    return True


_USE_ANSI = _supports_ansi()


def _c(code: str, msg: str) -> str:
    return f"\033[{code}m{msg}\033[0m" if _USE_ANSI else msg


def info(msg: str) -> None:
    print(_c("36", f"→ {msg}"))   # cyan arrow


def ok(msg: str) -> None:
    print(_c("32", f"✓ {msg}"))   # green check


def warn(msg: str) -> None:
    print(_c("33", f"⚠ {msg}"))   # yellow warning


def err(msg: str) -> None:
    print(_c("31", f"✗ {msg}"), file=sys.stderr)   # red x


# ── prereq checks ────────────────────────────────────────────────────────────


def check_node() -> str:
    """Return node version string, or raise if missing / too old."""
    try:
        out = subprocess.check_output(["node", "-v"], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        raise SystemExit("node not on PATH. Install Node.js ≥ 20: https://nodejs.org")
    # "v20.10.0" → 20
    m = re.match(r"v?(\d+)\.", out)
    if not m or int(m.group(1)) < 20:
        raise SystemExit(f"node {out} is too old; need ≥ 20")
    return out


def check_npm() -> str:
    try:
        return subprocess.check_output(["npm", "-v"], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        raise SystemExit("npm not on PATH (came with Node.js?)")


def check_ffmpeg() -> Optional[str]:
    """Return ffmpeg version string if available, else None (warn-only)."""
    for cand in ("ffmpeg", "/opt/homebrew/bin/ffmpeg", "/usr/local/bin/ffmpeg",
                 "/usr/bin/ffmpeg", r"C:\ffmpeg\bin\ffmpeg.exe"):
        try:
            out = subprocess.check_output(
                [cand, "-version"], text=True, stderr=subprocess.STDOUT,
                timeout=5,
            )
            m = re.match(r"ffmpeg version (\S+)", out)
            return m.group(1) if m else "unknown"
        except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
            continue
    return None


# ── vault-root + member detection ────────────────────────────────────────────


def resolve_vault_root(arg: Optional[str]) -> Path:
    if arg:
        p = Path(arg).expanduser().resolve()
        if not (p / "CLAUDE.md").is_file():
            raise SystemExit(f"{p} is not a vault (no CLAUDE.md)")
        return p
    cwd = Path.cwd()
    if (cwd / "CLAUDE.md").is_file():
        return cwd
    raise SystemExit(
        "Couldn't detect vault root.\n"
        "  Run from your vault root, or pass it as the first arg:\n"
        f"  python3 {Path(__file__).name} /path/to/your/Obsidian\\ Vault"
    )


def detect_member(vault_root: Path) -> Optional[str]:
    """Best-effort guess of which 20_Members/<x>/ folder is the current user."""
    members_dir = vault_root / "20_Members"
    if not members_dir.is_dir():
        return None
    # Try git config user.name
    try:
        guess = subprocess.check_output(
            ["git", "-C", str(vault_root), "config", "user.name"],
            text=True, stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        guess = ""
    if guess and (members_dir / guess).is_dir():
        return guess
    return None


def list_members(vault_root: Path) -> list[str]:
    d = vault_root / "20_Members"
    if not d.is_dir():
        return []
    return sorted(p.name for p in d.iterdir() if p.is_dir() and not p.name.startswith("_"))


def vault_media_configured(vault_root: Path) -> Optional[bool]:
    """Return True if mcp.json contains 'vault-media', False if file exists but no entry,
    None if mcp.json missing."""
    p = vault_root / ".claude" / "mcp.json"
    if not p.is_file():
        return None
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return bool(data.get("mcpServers", {}).get("vault-media"))
    except Exception:
        return False


# ── deploy ───────────────────────────────────────────────────────────────────


def copy_source(source: Path, dest: Path, force: bool) -> None:
    if dest.exists():
        if not force:
            raise SystemExit(
                f"{dest} already exists.\n"
                f"  Re-run with --force to back up & redeploy.\n"
                f"  (--force never deletes; it renames to a timestamped backup dir.)"
            )
        ts = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
        backup = dest.parent / f"{dest.name}.backup-{ts}"
        info(f"--force: renaming existing {dest} -> {backup}")
        dest.rename(backup)
        env_in_backup = backup / ".env.local"
        if env_in_backup.is_file():
            print(
                f"\n   Your previous .env.local is at {env_in_backup}\n"
                "   — copy STUDIO_USER / MCP_URL / MCP_AUTH / NEXT_PUBLIC_* "
                "values into the new .env.local if you customized them.\n"
            )
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, dest)


def write_env_local(dest: Path, vault_root: Path, member: Optional[str]) -> None:
    lines = [
        f"# Generated by video-studio-web/setup.py on {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        f"VAULT_ROOT={vault_root}",
    ]
    if member:
        lines.append(f"STUDIO_USER={member}")
    else:
        lines.append("# STUDIO_USER=<your-folder-name-under-20_Members>   # enables gallery persistence")
    lines.extend([
        "# MCP_URL=https://mcp.swgn100k.com/mcp",
        "# MCP_AUTH=Bearer vmcp_xxxxx",
        "# NEXT_PUBLIC_TITLE=My Video Studio",
        "",
    ])
    (dest / ".env.local").write_text("\n".join(lines), encoding="utf-8")


def run_npm_install(dest: Path) -> None:
    info("npm install (1-2 min) …")
    cmd = ["npm", "install"]
    # npm cmd vs npm.cmd: shutil.which handles both
    npm = shutil.which("npm") or "npm"
    # On Windows, .cmd shims need shell=True for spawn to find them via PATH
    # but we explicitly resolved the full path so shell=False works everywhere.
    try:
        subprocess.check_call([npm, "install"], cwd=str(dest))
    except subprocess.CalledProcessError as e:
        raise SystemExit(f"npm install failed (exit {e.returncode}); see output above")


# ── main ─────────────────────────────────────────────────────────────────────


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="video-studio-web setup",
        description="Cross-platform deploy. Python 3 (stdlib only).",
    )
    parser.add_argument("vault_root", nargs="?", default=None,
                        help="Path to Obsidian vault (auto-detect from CWD if omitted)")
    parser.add_argument("--force", action="store_true",
                        help="Delete existing destination and redeploy")
    parser.add_argument("--dest", default=None,
                        help="Override deploy destination (default ~/work/video-studio)")
    parser.add_argument("--skip-npm-install", action="store_true",
                        help="Skip the npm install step (CI / faster smoke tests)")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    source = script_dir / "source"
    if not source.is_dir():
        raise SystemExit(f"source/ missing under {script_dir}. Re-pull the vault.")

    vault_root = resolve_vault_root(args.vault_root)
    info(f"vault root: {vault_root}")

    node_v = check_node()
    info(f"node: {node_v}")
    npm_v = check_npm()
    info(f"npm: {npm_v}")

    ff_v = check_ffmpeg()
    if ff_v:
        ok(f"ffmpeg: {ff_v}  (合成拼接可用)")
    else:
        warn("ffmpeg not on PATH — Composer 合成拼接 will need it. "
             "Install via brew/apt/winget. Other 4 tabs still work without it.")

    vm = vault_media_configured(vault_root)
    if vm is True:
        ok("vault-media MCP: configured")
    elif vm is False:
        warn(f"{vault_root}/.claude/mcp.json exists but no vault-media entry. "
             "Run skill: claudian-media-mcp-setup")
    else:
        warn(f"No .claude/mcp.json in {vault_root} — media generation will fail. "
             "Run skill: claudian-media-mcp-setup")

    # Pick destination
    dest_str = args.dest or str(Path.home() / "work" / "video-studio")
    dest = Path(dest_str).expanduser().resolve()

    copy_source(source, dest, args.force)
    info(f"copied source → {dest}")

    member = detect_member(vault_root)
    if member:
        info(f"team member: {member} (auto-detected from git user.name)")
    else:
        ms = list_members(vault_root)
        if ms:
            print()
            print("→ Couldn't auto-detect your team-member folder under 20_Members/.")
            print("  Available members:")
            for m in ms:
                print(f"    {m}")
            print()
            try:
                chosen = input("  Which one is you? (folder name, blank to skip): ").strip()
            except (EOFError, KeyboardInterrupt):
                chosen = ""
            if chosen:
                if not (vault_root / "20_Members" / chosen).is_dir():
                    warn(f"20_Members/{chosen} doesn't exist — writing anyway; "
                         f"fix in .env.local later if wrong.")
                member = chosen
        else:
            warn("No 20_Members/ directory in vault — gallery persistence disabled.")

    write_env_local(dest, vault_root, member)
    info(f"wrote {dest}/.env.local")

    if args.skip_npm_install:
        warn("--skip-npm-install — node_modules NOT installed; "
             "run `npm install` manually before starting.")
    else:
        run_npm_install(dest)

    print()
    ok(f"Video Studio deployed at {dest}")
    print()
    print("To start:")
    print(f"  cd {dest}")
    print("  npm run dev")
    print()
    print("Then open  http://localhost:3020  in your browser.")
    print()
    print("If MCP says \"not connected\", check that")
    print(f"  {vault_root}/.claude/mcp.json")
    print("has a \"vault-media\" entry — run the claudian-media-mcp-setup skill if missing.")


if __name__ == "__main__":
    main()
