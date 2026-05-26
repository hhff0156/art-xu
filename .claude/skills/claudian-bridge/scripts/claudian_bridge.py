#!/usr/bin/env python3
"""
claudian_bridge.py — drive the Claudian AI panel inside Obsidian from an outside
agent (a Feishu/Lark bridge, or any headless `claude` CLI) by automating the
macOS GUI, and read its replies back automatically.

WHY THIS EXISTS / the non-obvious facts it encodes:
  * Obsidian is Electron. Its web content is NOT exposed to macOS Accessibility
    (the AX tree of the window has ~12 chrome-only elements). So you CANNOT find
    or click the chat input, and `screencapture` needs a separate Screen-Recording
    permission. => You must drive it BLIND, via keyboard + clipboard, and verify
    state by reading files, never by looking.
  * A CJK input method (e.g. Pinyin "SCIM.ITABC") swallows Latin keystrokes into
    composition, so typing the command name or the focus key silently fails.
    => switch the input source to ABC first, restore afterwards.
  * The controlling terminal app needs Accessibility permission (System Settings →
    Privacy & Security → Accessibility), else osascript errors with -1728.
  * Claudian's focus-input key (default "i") only focuses the box when the messages
    area is focused; if the box is already focused it types a literal "i".
    => press Escape first (blurs input→messages), then the focus key.
  * Claudian embeds Claude Code; the conversation transcript is a JSONL at
    ~/.claude/projects/<encoded-vault-path>/<sessionId>.jsonl. The active
    conversation's sessionId lives in <vault>/.claudian/sessions/*.meta.json.
    => read replies from there (find the transcript by globbing for <sessionId>).

macOS only. Python 3 stdlib only (no third-party deps).

Subcommands:
  preflight       check Accessibility, switch IME→ABC (saving the old one),
                  locate the active vault + Claudian settings + transcript.
  send            send a message into the active Claudian chat (text via --file
                  or stdin). Verifies it landed before pressing Enter.
  read            print Claudian's latest reply; --wait polls until the turn ends.
  send-and-read   send, then wait and print the reply (the default UX).
  restore-ime     switch the input source back to what preflight saved.
"""
import argparse
import glob
import json
import subprocess
import sys
import time
from pathlib import Path

HOME = Path.home()
OBSIDIAN_JSON = HOME / "Library/Application Support/obsidian/obsidian.json"
PROJECTS_DIR = HOME / ".claude/projects"
IME_STATE = HOME / ".claude/.claudian_bridge_ime.json"
SENTINEL = "__CLAUDIAN_BRIDGE_SENTINEL__"

PROC = "Obsidian"


# ----------------------------- low-level helpers -----------------------------
def osa(script: str):
    """Run an AppleScript; return (rc, stdout, stderr)."""
    r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    return r.returncode, (r.stdout or "").strip(), (r.stderr or "").strip()


def clip_set(s: str):
    subprocess.run(["pbcopy"], input=s.encode("utf-8"))


def clip_get() -> str:
    return subprocess.run(["pbpaste"], capture_output=True).stdout.decode("utf-8", "replace")


def err(msg):
    print(msg, file=sys.stderr)


# ----------------------------- accessibility ---------------------------------
def check_accessibility():
    """Return (ok, detail). Tries a harmless System Events query against Obsidian."""
    rc, out, e = osa(f'tell application "System Events" to tell process "{PROC}" to get name of windows')
    if rc == 0:
        return True, out
    if "-1728" in e or "not allowed" in e or "辅助访问" in e or "assistive" in e.lower():
        return False, "no-accessibility"
    if "-600" in e or "isn't running" in e or "not running" in e:
        return False, "obsidian-not-running"
    return False, e


# ------------------------------- input source --------------------------------
def ime_read():
    """Return (has_input_mode, layout_name). has_input_mode=True ~ a CJK/compose IME."""
    r = subprocess.run(
        ["defaults", "read", "com.apple.HIToolbox", "AppleSelectedInputSources"],
        capture_output=True, text=True)
    txt = r.stdout
    has_mode = "Input Mode" in txt
    layout = ""
    for line in txt.splitlines():
        if "KeyboardLayout Name" in line:
            layout = line.split("=", 1)[1].strip().strip('";, ')
            break
    return has_mode, layout


def ime_is_latin():
    has_mode, layout = ime_read()
    return (not has_mode) and (layout in ("ABC", "U.S.", "US", "ABC - Extended", "British") or "ABC" in layout)


def ime_cycle_prev():
    # Ctrl+Space = "Select the previous input source" (key code 49 = Space)
    osa('tell application "System Events" to key code 49 using control down')
    time.sleep(0.5)


def ime_to_abc(save=True):
    """Switch to an ABC/Latin layout; remember the original so it can be restored.
    Only capture the original when we're actually on a CJK/compose IME, so that
    re-running while already on ABC does not clobber a previously-saved original."""
    has_mode, layout = ime_read()
    if save and has_mode:
        try:
            IME_STATE.write_text(json.dumps({"had_input_mode": True, "layout": layout}))
        except Exception:
            pass
    for _ in range(6):
        if ime_is_latin():
            return True
        ime_cycle_prev()
    return ime_is_latin()


def ime_restore():
    """Best-effort: if we switched away from a CJK source, cycle back to it."""
    if not IME_STATE.exists():
        return False
    try:
        st = json.loads(IME_STATE.read_text())
    except Exception:
        return False
    if not st.get("had_input_mode"):
        return True  # original was already Latin, nothing to restore
    for _ in range(6):
        has_mode, _ = ime_read()
        if has_mode:
            return True
        ime_cycle_prev()
    return ime_read()[0]


# ------------------------------- vault lookup --------------------------------
def find_vault(override: str = "") -> Path:
    if override:
        return Path(override).expanduser()
    if OBSIDIAN_JSON.exists():
        data = json.loads(OBSIDIAN_JSON.read_text())
        vaults = data.get("vaults", {})
        # prefer the one currently open
        for v in vaults.values():
            if v.get("open") and Path(v["path"]).exists():
                return Path(v["path"])
        # else the most recently touched
        best = None
        for v in vaults.values():
            if Path(v.get("path", "")).exists():
                if best is None or v.get("ts", 0) > best.get("ts", 0):
                    best = v
        if best:
            return Path(best["path"])
    raise SystemExit("找不到 Obsidian vault（obsidian.json 不存在或为空，可用 --vault 指定）")


def vault_settings(vault: Path) -> dict:
    p = vault / ".claudian/claudian-settings.json"
    if p.exists():
        try:
            return json.loads(p.read_text())
        except Exception:
            pass
    return {}


def focus_key(vault: Path) -> str:
    s = vault_settings(vault)
    return (s.get("keyboardNavigation", {}) or {}).get("focusInputKey", "i") or "i"


def require_cmd_enter(vault: Path) -> bool:
    return bool(vault_settings(vault).get("requireCommandOrControlEnterToSend", False))


# --------------------------- transcript / replies ----------------------------
def active_session_id(vault: Path) -> str:
    sess = vault / ".claudian/sessions"
    metas = sorted(sess.glob("*.meta.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    best, best_ts = None, -1
    for m in metas:
        try:
            d = json.loads(m.read_text())
        except Exception:
            continue
        ts = d.get("lastResponseAt") or d.get("updatedAt") or 0
        if ts > best_ts:
            best_ts, best = ts, d
    if best:
        return best.get("sessionId") or best.get("providerState", {}).get("providerSessionId", "")
    return ""


def transcript_path(vault: Path, session_id: str) -> Path:
    if not session_id:
        return None
    # find <sessionId>.jsonl under any project dir (avoids guessing the path encoding)
    hits = list(PROJECTS_DIR.glob(f"*/{session_id}.jsonl"))
    if hits:
        return max(hits, key=lambda p: p.stat().st_mtime)
    return None


def _blocks_to_text(content):
    if isinstance(content, str):
        return content
    out = []
    if isinstance(content, list):
        for b in content:
            if not isinstance(b, dict):
                continue
            t = b.get("type")
            if t == "text":
                out.append(b.get("text", ""))
            elif t == "thinking":
                out.append("〔thinking 略〕")
            elif t == "tool_use":
                inp = json.dumps(b.get("input", {}), ensure_ascii=False)
                if len(inp) > 300:
                    inp = inp[:300] + "…"
                out.append(f"🔧 调用 {b.get('name')}: {inp}")
            elif t == "tool_result":
                rc = b.get("content")
                if isinstance(rc, list):
                    rc = " ".join(
                        (x.get("text", "") if isinstance(x, dict) else str(x)) for x in rc)
                rc = str(rc)
                if len(rc) > 600:
                    rc = rc[:600] + "…"
                out.append(f"📥 工具结果: {rc}")
    return "\n".join(s for s in out if s)


def _rows(path: Path):
    rows = []
    for ln in path.read_text(errors="ignore").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        try:
            rows.append(json.loads(ln))
        except Exception:
            pass
    return rows


def _role(r):
    m = r.get("message", r)
    return m.get("role", r.get("type", "?"))


def _last_assistant_is_final(rows):
    """True if the last meaningful record is an assistant message ending in text
    (i.e. the turn produced a final answer, not a pending tool call)."""
    for r in reversed(rows):
        role = _role(r)
        if role not in ("assistant", "user"):
            continue
        if role == "user":
            return False
        content = r.get("message", r).get("content", "")
        if isinstance(content, list):
            types = [b.get("type") for b in content if isinstance(b, dict)]
            if types and types[-1] == "tool_use":
                return False
            if "text" in types:
                return True
            return False
        return bool(content)
    return False


def latest_turn_text(path: Path) -> str:
    rows = _rows(path)
    # start after the last *plain* user message (a real user prompt, not a tool_result)
    start = 0
    for i, r in enumerate(rows):
        if _role(r) != "user":
            continue
        content = r.get("message", r).get("content", "")
        is_tool_result = isinstance(content, list) and any(
            isinstance(b, dict) and b.get("type") == "tool_result" for b in content)
        if not is_tool_result:
            start = i
    chunks = []
    for r in rows[start:]:
        txt = _blocks_to_text(r.get("message", r).get("content", ""))
        if txt.strip():
            chunks.append(f"[{_role(r)}]\n{txt}")
    return "\n\n".join(chunks)


def read_reply(vault: Path, wait: bool, timeout: int, stable: float) -> str:
    sid = active_session_id(vault)
    path = transcript_path(vault, sid)
    if not path:
        return f"(找不到会话 transcript；sessionId={sid or '空'})"
    if not wait:
        return latest_turn_text(path)
    deadline = time.time() + timeout
    last_size, last_change = -1, time.time()
    while time.time() < deadline:
        try:
            size = path.stat().st_size
        except FileNotFoundError:
            time.sleep(1); continue
        if size != last_size:
            last_size, last_change = size, time.time()
        rows = _rows(path)
        done = _last_assistant_is_final(rows) and (time.time() - last_change) >= stable
        if done:
            return latest_turn_text(path)
        time.sleep(2)
    return latest_turn_text(path) + "\n\n⏳ （已达等待上限，可能仍在生成；可再次 read 查看）"


# --------------------------------- send --------------------------------------
def _seq(body: str):
    return osa(f'tell application "System Events"\n  tell process "{PROC}"\n{body}\n  end tell\nend tell')


def open_view():
    osa(f'tell application "{PROC}" to activate')
    time.sleep(0.4)
    _seq(
        '    key code 35 using {command down}\n'   # Cmd+P  (command palette)
        '    delay 0.5\n'
        '    keystroke "Open chat view"\n'           # Claudian: Open chat view
        '    delay 0.6\n'
        '    key code 36\n'                          # Enter -> run command
        '    delay 1.0')


def focus_and_paste(fkey: str):
    _seq(
        '    key code 53\n'                          # Escape (blur input -> messages area)
        '    delay 0.3\n'
        f'    keystroke "{fkey}"\n'                   # focus-input key (default i)
        '    delay 0.4\n'
        '    keystroke "v" using {command down}\n'    # paste
        '    delay 0.5')


def select_all_paste():
    _seq(
        '    keystroke "a" using {command down}\n'
        '    delay 0.3\n'
        '    keystroke "v" using {command down}\n'
        '    delay 0.4')


def readback() -> str:
    """Non-destructive: select-all + copy + collapse-to-end; returns input content."""
    clip_set(SENTINEL)
    _seq(
        '    keystroke "a" using {command down}\n'
        '    delay 0.3\n'
        '    keystroke "c" using {command down}\n'
        '    delay 0.3\n'
        '    key code 124')                          # Right arrow -> deselect (cursor to end)
    time.sleep(0.15)
    return clip_get()


def press_send(cmd_enter: bool):
    mod = ' using {command down}' if cmd_enter else ''
    osa(f'tell application "System Events" to tell process "{PROC}" to key code 36{mod}')


def send_message(vault: Path, message: str, max_tries: int = 5) -> dict:
    fkey = focus_key(vault)
    cmd_enter = require_cmd_enter(vault)
    for attempt in range(1, max_tries + 1):
        clip_set(message)
        open_view()
        focus_and_paste(fkey)
        got = readback()
        if got == message:
            placed = True
        elif got == fkey + message:
            # stray leading focus-key char: input IS confirmed focused -> safe to clean
            clip_set(message)
            select_all_paste()
            got = readback()
            placed = (got == message)
        elif got == SENTINEL or got.strip() == "":
            placed = False  # nothing focused (Claudian busy / not idle) -> retry
        else:
            # unexpected: do NOT run destructive ops; report and retry
            placed = False
        if placed:
            press_send(cmd_enter)
            time.sleep(1.0)
            after = readback()
            if after == SENTINEL or after.strip() == "":
                return {"ok": True, "attempt": attempt}
            return {"ok": True, "attempt": attempt, "warn": "回车后输入框未清空，可能未发送"}
        time.sleep(3)  # wait for Claudian to become idle, then retry
    return {"ok": False, "reason": "输入框未能聚焦/确认（Claudian 可能在忙，或无辅助功能权限）"}


# --------------------------------- commands ----------------------------------
def cmd_preflight(args):
    vault = find_vault(args.vault)
    ok, detail = check_accessibility()
    report = {"vault": str(vault), "accessibility": ok}
    if not ok:
        report["accessibility_detail"] = detail
        if detail == "no-accessibility":
            subprocess.run(["open",
                "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"])
    # IME
    report["ime_was_latin"] = ime_is_latin()
    report["ime_switched_to_abc"] = ime_to_abc()
    # settings
    report["focus_key"] = focus_key(vault)
    report["require_cmd_enter"] = require_cmd_enter(vault)
    report["media_folder"] = vault_settings(vault).get("mediaFolder", "")
    sid = active_session_id(vault)
    report["session_id"] = sid
    tp = transcript_path(vault, sid)
    report["transcript"] = str(tp) if tp else ""
    print(json.dumps(report, ensure_ascii=False, indent=2))


def _read_message(args) -> str:
    if args.text is not None:
        return args.text
    if args.file and args.file != "-":
        return Path(args.file).read_text(encoding="utf-8")
    return sys.stdin.read()


def cmd_send(args):
    vault = find_vault(args.vault)
    ime_to_abc()
    msg = _read_message(args).rstrip("\n")
    if not msg:
        raise SystemExit("空消息")
    res = send_message(vault, msg)
    print(json.dumps(res, ensure_ascii=False))
    if not res.get("ok"):
        sys.exit(2)


def cmd_read(args):
    vault = find_vault(args.vault)
    print(read_reply(vault, wait=args.wait, timeout=args.timeout, stable=args.stable))


def cmd_send_and_read(args):
    vault = find_vault(args.vault)
    ime_to_abc()
    msg = _read_message(args).rstrip("\n")
    if not msg:
        raise SystemExit("空消息")
    res = send_message(vault, msg)
    if not res.get("ok"):
        print(json.dumps(res, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)
    err(f"[claudian-bridge] 已发送（attempt {res.get('attempt')}），等待回复…")
    print(read_reply(vault, wait=True, timeout=args.timeout, stable=args.stable))


def cmd_restore_ime(args):
    print("restored" if ime_restore() else "no-op")


def build_parser():
    p = argparse.ArgumentParser(description="Drive the Obsidian Claudian chat from outside.")
    p.add_argument("--vault", default="", help="vault 路径（默认自动发现当前打开的库）")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("preflight"); sp.set_defaults(func=cmd_preflight)

    for name, fn in (("send", cmd_send), ("send-and-read", cmd_send_and_read)):
        s = sub.add_parser(name)
        s.add_argument("--file", default="-", help="消息文件路径，'-' 表示 stdin（默认）")
        s.add_argument("--text", default=None, help="直接给消息文本（CJK 建议用 --file 避免转义）")
        s.add_argument("--timeout", type=int, default=240, help="等待回复上限秒（视频默认 240）")
        s.add_argument("--stable", type=float, default=6.0, help="transcript 静默多少秒判定回合结束")
        s.set_defaults(func=fn)

    s = sub.add_parser("read")
    s.add_argument("--wait", action="store_true", help="轮询直到本回合结束")
    s.add_argument("--timeout", type=int, default=240)
    s.add_argument("--stable", type=float, default=6.0)
    s.set_defaults(func=cmd_read)

    s = sub.add_parser("restore-ime"); s.set_defaults(func=cmd_restore_ime)
    return p


if __name__ == "__main__":
    args = build_parser().parse_args()
    args.func(args)
