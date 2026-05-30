---
name: claudian-bridge
description: >-
  Drive the Claudian AI panel inside Obsidian (plugin id "realclaudian") from an
  OUTSIDE agent — a Feishu/Lark bridge, or any headless `claude` CLI — by
  automating the macOS GUI: type a message into Claudian's chat box, send it, and
  AUTOMATICALLY read its reply back without being asked again. Use this skill
  WHENEVER the user (often via a Feishu/Lark chat) wants you to relay a prompt
  into Obsidian's Claudian panel, "type this into Claudian", generate an image or
  video through Claudian's media tools, ask Claudian something, or fetch what
  Claudian replied. It encodes the non-obvious gotchas that otherwise waste a lot
  of turns: Obsidian is Electron so its chat box is invisible to Accessibility
  (you drive it BLIND via keyboard + clipboard, you cannot click it or
  screenshot it), a CJK input method silently eats your keystrokes, the terminal
  needs Accessibility permission, and Claudian's focus-key has a quirk. Replies
  are read from the Claude Code transcript JSONL. 触发关键词:"把这段发给 Claudian / 让 Claudian 生成图或视频 / 问一下 Claudian / 飞书转发到 Obsidian Claudian" 或 "relay to Claudian / type into Claudian / drive Claudian". macOS only.
allowed-tools: Bash, Read
platform: macOS only
risk: H
writes_paths: []
writes_external:
  - macOS clipboard (pbcopy/pbpaste)
  - Obsidian GUI window state (keyboard events → Claudian chat)
  - reads from ~/.claude/projects/**/transcript.jsonl
needs_user_confirmation: true   # 写盘前/首次触发前必须人工同意
can_touch_canon: false
rollback: "kill 当前对话 Obsidian Reload + 清剪贴板"
audit_status: pending-review    # an 批次,marx 决议 6 待审核
---

# Bridge an outside agent into Obsidian's Claudian chat

You are running as a headless agent (e.g. behind a Feishu/Lark bridge) on the
user's Mac. The user wants you to operate the **Claudian** panel inside their
**Obsidian** — send it a prompt and relay its answer back into the chat. Claudian
is itself a Claude Code agent living in the vault; you are not replacing it, you
are *teleoperating its chat box*.

> Sibling skill: **claudian-setup** installs/configures Claudian. THIS skill
> assumes Claudian already works and drives it from the outside.

The bundled script `scripts/claudian_bridge.py` does all the fiddly parts. The
normal flow is one command:

```bash
python3 <skill>/scripts/claudian_bridge.py preflight        # once per session
printf '%s' "你的中文请求……" > /tmp/msg.txt
python3 <skill>/scripts/claudian_bridge.py send-and-read --file /tmp/msg.txt
```

`send-and-read` sends the message **and prints Claudian's reply** — so you relay
that reply to the user automatically, every time, without them asking. That is a
hard requirement of this workflow.

---

## Key facts (read first — these are the traps)

- **Obsidian is Electron; its web UI is INVISIBLE to macOS Accessibility.** The
  window's AX tree has ~12 chrome-only elements — the chat input, buttons and
  messages are not exposed. So you **cannot find or click the input box**, and
  `screencapture` fails / needs a separate Screen-Recording permission. ⇒ You
  drive Claudian **blind**: keyboard + clipboard only, and you **verify by
  reading files**, never by looking.
- **A CJK input method eats Latin keystrokes.** If the active input source is
  Pinyin/etc. (`com.apple.inputmethod.SCIM.ITABC`…), typing `Open chat view` or
  the focus key gets swallowed into IME composition and silently fails (you'll
  see a candidate popup like `iv啊操`). ⇒ Switch to **ABC** first, restore after.
  The script does this; it also only restores if the original was a CJK source.
- **The controlling terminal needs Accessibility permission.** Whatever app
  launched the bridge (usually **Terminal**, because the user double-clicked a
  `.command`) must be enabled in *System Settings → Privacy & Security →
  Accessibility*. Without it every keystroke call errors with **-1728**
  ("osascript is not allowed assistive access"). This can only be granted by the
  human, once.
- **Claudian's focus-input key (default `i`) is positional.** It focuses the box
  only when the *messages area* is focused; if the box is already focused it just
  types a literal `i`. ⇒ press **Escape** first (blurs input→messages), then the
  focus key. The script also normalizes a stray leading char safely.
- **Never blindly `Cmd+A` then Delete/type.** If focus somehow landed on a note,
  `Cmd+A`+type would overwrite the whole note. The script only does a
  replace-paste *after* it has confirmed (by copy-readback) that the focused
  field actually contains your text. `Cmd+A`+`Cmd+C` (copy) alone is safe
  everywhere and is the verification primitive.
- **Replies live in the Claude Code transcript, not the DOM.** Claudian embeds
  Claude Code; the conversation is a JSONL at
  `~/.claude/projects/<encoded-vault-path>/<sessionId>.jsonl`. The active
  conversation's `sessionId` is in the newest
  `<vault>/.claudian/sessions/*.meta.json`. The script finds the transcript by
  globbing for `<sessionId>.jsonl` (so it never has to guess the path encoding).
- **Image vs video are different upstreams.** Claudian's media MCP routes image
  generation (GPT-image via apiyi) and video (Seedance via Volcano Ark) through
  **separate quota buckets** — images can be rate-limited ("Rate limited by
  upstream API") for a long time while videos still succeed. Don't burst-retry a
  rate-limited image (it can extend the cooldown); wait minutes and try once.

## Portability (this is the whole point)

Nothing is hardcoded — carry the skill to any Mac running the Feishu bridge:

- The vault is **auto-discovered** from `~/Library/Application Support/obsidian/obsidian.json`
  (the vault with `"open": true`, else the most recent). Override with `--vault`.
- Send-key (Enter vs ⌘Enter) and focus-key are read from that vault's
  `.claudian/claudian-settings.json` (`requireCommandOrControlEnterToSend`,
  `keyboardNavigation.focusInputKey`).
- Transcript located by `sessionId` glob under `~/.claude/projects/`.
- Pure Python 3 stdlib; uses only `osascript`, `pbcopy`/`pbpaste`, `defaults`,
  `open` — all built into macOS.
- The only **per-machine human step** is granting Accessibility once (and the
  bridge must be a p2p/desktop session, not headless-SSH, since synthetic events
  need a real login GUI session). macOS only — Linux/Windows Obsidian differ.

---

## 1. Preflight (once per session)

```bash
python3 <skill>/scripts/claudian_bridge.py preflight
```

It prints JSON: the discovered `vault`, whether `accessibility` is granted, the
IME state (and switches to ABC), `focus_key`, `require_cmd_enter`, `media_folder`,
the active `session_id`, and the `transcript` path.

- If `accessibility` is **false** with detail `no-accessibility`: it has already
  opened the Accessibility settings pane. Tell the user (in the Feishu chat) to
  enable their terminal app (**Terminal**, or whichever launched the bridge) there,
  then continue. ⚠️ Do **not** make them quit the terminal — that kills the bridge
  and your session.
- If detail is `obsidian-not-running`: ask the user to open Obsidian (and the
  right vault) first.

## 2. Send a message (and auto-read the reply)

Write the message to a temp file (avoids shell-quoting issues with Chinese), then:

```bash
printf '%s' "在 Claudian 里要做的事……" > /tmp/claudian_msg.txt
python3 <skill>/scripts/claudian_bridge.py send-and-read --file /tmp/claudian_msg.txt
```

`send-and-read` will:
1. switch IME→ABC, set the clipboard, run **Cmd+P → "Open chat view" → Enter** to
   open/focus the Claudian panel;
2. **Escape → focus-key → paste**, then *verify by copy-readback* that the box now
   contains exactly your message (cleaning a stray focus-key char only if the box
   is confirmed focused);
3. if the box isn't focusable yet (Claudian still streaming a previous turn) it
   **waits and retries** — it never types into the wrong place;
4. press the send key (Enter or ⌘Enter per settings) and confirm the box cleared;
5. **poll the transcript until the turn finishes and print Claudian's reply.**

**Always relay that printed reply back to the user** — that is the auto-return
behavior the user asked for. Don't wait to be asked "what did it say".

Use `send` instead of `send-and-read` only if you explicitly don't want to wait.
Use `read --wait` to (re)fetch the latest reply later (e.g. for slow video jobs):

```bash
python3 <skill>/scripts/claudian_bridge.py read --wait --timeout 240
```

Video generation is async (~1–3 min); `--timeout` defaults to 240s.

## 3. Restore the input source (when done)

```bash
python3 <skill>/scripts/claudian_bridge.py restore-ime
```

Switches back to the CJK input source if preflight switched away from one.

---

## Verifying without eyes (how the script knows it worked)

| Question | Blind check it uses |
|---|---|
| Is a text field focused / what's in it? | set clipboard to a sentinel → `Cmd+A`,`Cmd+C`,→ → read clipboard. Equals your message ⇒ box is focused & correct. Still the sentinel ⇒ nothing focused. (copy is non-destructive everywhere) |
| Did the message send? | after Enter, the box is empty ⇒ Claudian consumed/sent it. |
| Did it touch a note by mistake? | if the vault is a git repo, `git status` shows no tracked file changed. The script avoids destructive ops unless the box is confirmed focused. |
| What did Claudian answer? | parse the tail of the session transcript JSONL after the last real user message. Turn is "done" when the last record is an assistant *text* block and the file has been stable for a few seconds. |

## Troubleshooting cheat-sheet

| Symptom | Cause → fix |
|---|---|
| osascript error **-1728** / "not allowed assistive access" | terminal lacks Accessibility → System Settings → Privacy & Security → Accessibility → enable Terminal; don't quit the terminal |
| keystrokes produce garbage / a `iv啊操` popup | a CJK IME is active → `preflight` (switches to ABC); never type Latin while a compose IME is on |
| `readback` keeps returning the sentinel | the box isn't focusable — Claudian is mid-stream on a previous turn → the script waits & retries; or the Claudian panel isn't open in this vault |
| reply shows the wrong/old turn | wrong active session — check `preflight`'s `session_id`/`transcript`; the newest `.meta.json` by `lastResponseAt` is the active one |
| "Rate limited by upstream API" (images) | upstream image quota exhausted → wait 10–15 min, retry **once** (don't burst); videos use a different bucket and may still work |
| video didn't appear yet | it's async → `read --wait --timeout 240`; the mp4 lands in the vault's media folder |
| nothing focuses even when idle | the right-sidebar panel may be closed → the script's "Open chat view" reopens it; confirm Claudian is enabled in this vault (see claudian-setup) |

## Safety & boundaries

- This skill synthesizes keystrokes into the user's GUI. It only ever drives the
  **Obsidian** process, pastes the user-provided message, and reads transcripts —
  it does not click arbitrary UI or run destructive editor commands.
- It needs a real interactive login session (a p2p desktop session), not a
  detached/SSH context — synthetic events have nowhere to go otherwise.
- The clipboard is used as a transport; it briefly holds your message and a
  sentinel. Don't put secrets through it casually.
- Whatever Claudian then does runs under Claudian's own permission mode in that
  vault — review that mode (esp. `yolo`) before relaying high-impact requests.
