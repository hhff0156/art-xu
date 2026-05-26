---
name: feishu-cc-bridge-deploy
description: Deploy the Feishu/Lark ↔ Claude Code bridge (npm package `lark-channel-bridge`, repo zarazhangrui/feishu-claude-code-bridge) on a macOS machine as an always-on launchd background service, with an HTTP proxy injected so the bridge's spawned `claude` CLI can reach api.anthropic.com from mainland China. Use when the user asks to set up / install / deploy the feishu-claude-code-bridge, lark-channel-bridge, or "飞书连接 / 遥控 Claude Code" on a Mac (e.g. a Mac mini).
---

# Deploy: Feishu ↔ Claude Code bridge (macOS, always-on)

You are deploying `lark-channel-bridge` on **this macOS machine** so the user can drive
the *local* `claude` (Claude Code) CLI from Feishu/Lark chat. The end state is a
**launchd background service that auto-starts on login, restarts on crash, and has the
proxy baked in** so `claude` can reach Anthropic.

## What you can automate vs. what the human MUST do

| Step | Who |
|---|---|
| Preflight checks, install, daemon setup, proxy injection, verification | **You (the agent)** |
| Scan QR / authorize the Feishu app (one-time) | **Human** — you present the link, they tap |
| Lock down access via `/config` in chat + send a test message | **Human** — in the Feishu app |

Do **not** try to fake the QR/authorize step or the `/config` step — stop and hand off
clearly when you reach them, then resume.

## Assumptions (confirm, don't reinstall blindly)
- The human says **Feishu app and Claude Code are their job** — but still *verify* claude
  is installed AND authenticated AND can reach Anthropic *through the proxy* before doing
  anything else. A broken `claude` is the #1 cause of a silently useless bridge.
- Target OS is macOS (uses **launchd**). If it's Linux/Windows, stop and tell the user this
  skill is macOS-only (the package supports systemd/Windows but the steps below differ).

---

## Phase 0 — Preflight

Run and read the output before continuing:

```bash
sw_vers                 # confirm macOS
node -v                 # must be >= 20
npm -v
command -v claude && claude --version   # claude must exist
command -v lark-channel-bridge && lark-channel-bridge --version 2>/dev/null || echo "bridge not installed yet"
```

If `node` < 20 or `claude` is missing → stop and ask the human to fix (they own claude install).

## Phase 1 — Determine the proxy, then prove `claude` works through it

⚠️ **Critical insight**: Node and the `claude` CLI ignore the macOS *system* proxy. They
only honor the `HTTP_PROXY` / `HTTPS_PROXY` env vars. The whole point of this deployment is
to make sure the background `claude` gets those vars.

Detect the proxy URL, in this order:

```bash
# 1) already in this shell?
env | grep -iE '^https?_proxy=' || echo "no proxy env in this shell"
# 2) macOS system proxy setting (read host:port if enabled)
scutil --proxy | grep -iE 'HTTPEnable|HTTPProxy|HTTPPort|HTTPSProxy|HTTPSPort'
# 3) scan common local proxy ports (Clash/Mihomo/V2Ray etc.)
for p in 7897 7890 7891 1080 8888 8889; do nc -z -G1 127.0.0.1 $p 2>/dev/null && echo "127.0.0.1:$p OPEN"; done
```

From that, settle on a proxy URL like `http://127.0.0.1:7897`. **If you cannot confidently
determine it, ASK the human for their proxy URL.** Store it as `$PROXY` for the rest of the
deploy.

**Now prove claude works through it** (macOS has no `timeout`; the call returns quickly):

```bash
HTTP_PROXY="$PROXY" HTTPS_PROXY="$PROXY" NO_PROXY="localhost,127.0.0.1,::1,.local" \
  claude -p "reply with exactly: OK"
```

If this does not print `OK`, **stop**. The bridge cannot work until this does. Likely causes:
wrong proxy URL/port, claude not logged in (`claude` then `/login`), or the proxy isn't running.

## Phase 2 — Install the bridge

```bash
npm i -g lark-channel-bridge
lark-channel-bridge --version
```

(Latest published version is in the 0.1.3x range; just take whatever `npm` gives. The repo's
`main` branch may show a higher number that isn't published yet — that's fine.)

## Phase 3 — First-run wizard (creates the Feishu app) — HUMAN AUTHORIZES

The wizard prints a QR code **and** a `https://open.feishu.cn/page/launcher?...` URL, then —
once authorized — auto-creates a *PersonalAgent* app, installs `lark-cli`, and connects. No
Anthropic call happens here, but run it WITH the proxy exported anyway (consistent env, and
some networks need it for the Feishu connection too).

Preferred (agent-driven) flow:

1. Start the wizard **in the background** with the proxy exported, capturing its output, e.g.:
   ```bash
   export HTTP_PROXY="$PROXY" HTTPS_PROXY="$PROXY" NO_PROXY="localhost,127.0.0.1,::1,.local"
   export PATH="$(dirname "$(command -v lark-channel-bridge)"):$PATH"
   lark-channel-bridge run        # run in background; keep reading its stdout
   ```
2. Watch the captured output for a line containing `open.feishu.cn/page/launcher` (Lark intl:
   `open.larksuite.com`). **Extract that URL and present it to the human**, e.g.:
   > 请在飞书里打开这个链接并授权创建应用(也可以扫终端里的二维码):
   > `https://open.feishu.cn/page/launcher?user_code=...`
3. Poll until the app is created and connected:
   ```bash
   # config.json appears the moment the app is created:
   test -f ~/.lark-channel/config.json && echo "config saved"
   # and the structured log shows the websocket connect:
   grep '"event":"connected"' ~/.lark-channel/logs/$(date +%F).log | tail -1
   ```
   You'll also see `✓ 已连接 ... 正在监听消息` in the wizard output.

If the background approach stalls or the wizard shows an interactive prompt you can't answer,
**fall back to manual**: ask the human to open **Terminal** themselves and run
`lark-channel-bridge run`, scan/authorize, wait for `已连接`, then tell you it's done.

**Once `~/.lark-channel/config.json` exists and you've seen `已连接`, STOP the foreground/
background wizard process** (it must not keep running alongside the daemon — see gotcha #3):

```bash
lark-channel-bridge ps                 # find the running instance's short id
lark-channel-bridge kill <short-id>    # stop it
lark-channel-bridge ps                 # confirm: 当前没有 bot 在运行
```

## Phase 4 — Capture the admin open_id (needed for lockdown later)

The wizard auto-adds the creator as the only admin. Grab that open_id:

```bash
node -e 'const c=require(require("os").homedir()+"/.lark-channel/config.json");console.log((c.preferences?.access?.admins||[])[0]||"NONE")'
```

Remember this value (looks like `ou_xxxx…`). You'll give it to the human in Phase 7.

## Phase 5 — Install the always-on daemon + inject the proxy

```bash
# 1) create + bootstrap the launchd service
lark-channel-bridge start

# 2) inject proxy + clean PATH into the service and reload it.
#    The helper lives at scripts/setup-launchd-proxy.sh next to this SKILL.md.
#    Resolve its ABSOLUTE path first (do NOT rely on $0 — you're running an
#    inline command, not the script itself), e.g. set SKILL_DIR to the folder
#    containing this SKILL.md, then:
zsh "$SKILL_DIR/scripts/setup-launchd-proxy.sh" "$PROXY"
```

> Before running the above, set `SKILL_DIR` to the directory that contains this
> SKILL.md (the one you're reading). If you're unsure where it is:
> `SKILL_DIR="$(find ~/.claude/skills "$HOME" -name setup-launchd-proxy.sh -path '*feishu-cc-bridge-deploy*' 2>/dev/null | head -1 | xargs dirname | xargs dirname)"`

> The helper script is **idempotent** and uses `/usr/libexec/PlistBuddy` to set
> `EnvironmentVariables` (PATH + HTTP_PROXY + HTTPS_PROXY + NO_PROXY) in
> `~/Library/LaunchAgents/ai.lark-channel-bridge.bot.plist`, then `bootout`+`bootstrap`
> to reload (a plain restart will NOT re-read env vars). It also prints the new daemon
> pid's env so you can confirm the proxy is present.

If you prefer to do it by hand instead of the script, the plist path and label are:
- Label: `ai.lark-channel-bridge.bot`
- Plist: `~/Library/LaunchAgents/ai.lark-channel-bridge.bot.plist`
- Reload: `launchctl bootout gui/$(id -u)/ai.lark-channel-bridge.bot ; launchctl bootstrap gui/$(id -u) <plist>`

## Phase 6 — Verify the daemon is healthy

```bash
lark-channel-bridge status
grep -E 'proxy-detected|"event":"connected"' ~/.lark-channel/logs/$(date +%F).log | tail -3
tail -5 ~/.lark-channel/logs/daemon-stderr.log 2>/dev/null
```

Success looks like: `status` shows it running with a pid; the log shows a recent
`proxy-detected` line with your proxy URL **and** a recent `"event":"connected"`; and
`daemon-stderr.log` is empty / no errors.

## Phase 7 — Hand off: lock down access + final test (HUMAN, in Feishu)

Tell the human to do this in the Feishu chat with their new bot (it's `bypassPermissions`,
so locking access matters):

1. Send `/config`. In the form card, put **their admin open_id** (from Phase 4) into the
   **用户白名单 / allowedUsers** field, leave 群白名单 empty, submit. Now only they can use it.
2. Send a normal test message, e.g. `现在几点` or `列出当前目录的文件`. They should get a
   live-updating card with the result.
3. Optional: `/cd ~/some/project` or `/ws save <name>` to point the default working
   directory at a real project instead of the home dir.

When they confirm a test reply came back → **deployment complete.**

---

## Gotchas / things NOT to do (these caused real failures)

1. **Proxy is per-machine.** Don't hardcode `7897` — detect it (Phase 1). If the user's
   Clash/proxy port differs, everything else still works but you must use the right port.
2. **launchd ≠ shell env.** The daemon will silently fail Anthropic calls unless the proxy is
   in the plist's `EnvironmentVariables` (Phase 5). Verify with `proxy-detected` in the log.
3. **Never run a foreground `run` AND the daemon at the same time** for the same app — Feishu
   randomly routes events to only one of the duplicate websocket connections. Kill the wizard
   process before/after Phase 5.
4. **Never `unregister` then `start`** expecting the proxy to survive — `start` regenerates a
   fresh plist *without* the proxy. After any regeneration, re-run `setup-launchd-proxy.sh`.
5. **Don't hardcode paths/usernames.** Use `$HOME`, `command -v`, `id -u`. The mini's
   username, node location (`/opt/homebrew/bin` on Apple Silicon vs `/usr/local/bin`) and
   home dir will differ from where this skill was authored.

## Daily management (tell the human)

```bash
lark-channel-bridge status      # service status
lark-channel-bridge restart     # restart
lark-channel-bridge stop        # stop (keeps autostart plist)
lark-channel-bridge unregister  # fully remove the service (deletes plist)
```
In-chat slash commands: `/help`, `/config`, `/cd <path>`, `/ws save|use <name>`, `/new`,
`/status`, `/doctor`, `/timeout`.

## If the proxy port later changes
Re-run `scripts/setup-launchd-proxy.sh http://127.0.0.1:<newport>` — it re-patches and reloads.

---

## Companion capability: drive Obsidian's Claudian from Feishu

Once this bridge is up, the agent it spawns (`claude`) can **teleoperate the
Claudian AI panel inside the user's Obsidian** — i.e. relay a Feishu message into
Obsidian's chat box, send it, and auto-return Claudian's reply. This lets the user
generate images/videos or ask Claudian things without leaving Feishu. It is a
**separate installable skill, `claudian-bridge`** (`~/.claude/skills/claudian-bridge/`,
packaged at `~/claudian-bridge.skill`); summarized here so deployers know it exists.

**One-command usage** (sends **and** auto-reads the reply):
```bash
printf '%s' "在 Claudian 里要做的事……" > /tmp/msg.txt
python3 ~/.claude/skills/claudian-bridge/scripts/claudian_bridge.py send-and-read --file /tmp/msg.txt
# run `… preflight` once per session; `… restore-ime` when done
```

**How it works (and why it's fiddly):** Obsidian is Electron, so its chat box is
**invisible to macOS Accessibility** (the window's AX tree is ~12 chrome-only
elements) — you cannot click it or screenshot it. So the skill drives it **blind**:
`Cmd+P → "Open chat view"` to focus the panel, paste from the clipboard, and
**verify by copy-readback** (set a sentinel → `Cmd+A`,`Cmd+C` → read clipboard) that
the text actually landed before pressing Enter. Replies are read from the Claude
Code transcript JSONL (`~/.claude/projects/<vault-enc>/<sessionId>.jsonl`, sessionId
from the newest `<vault>/.claudian/sessions/*.meta.json`), polled until the turn ends.

**Gotchas it handles (these otherwise burn many turns):**
1. **Accessibility permission** — the terminal that launched the bridge (or, under
   launchd, the bridge process) must be enabled in *System Settings → Privacy &
   Security → Accessibility*, else every synthetic keystroke errors with **-1728**.
   Human-granted, once. Synthetic events also need a real **login GUI session** —
   they go nowhere over headless SSH.
2. **CJK input method eats keystrokes** — a Pinyin IME swallows Latin keys into
   composition (you'll see a `iv啊操` candidate popup). The skill switches to **ABC**
   while driving and `restore-ime` switches back.
3. **Focus-key quirk** — Claudian's `i` focuses the box only from the messages area;
   the skill presses Escape first and never runs destructive `Cmd+A`+type unless the
   box is confirmed focused.
4. **Image vs video are different upstream quota buckets** — images can be
   rate-limited for a long time while videos still succeed; don't burst-retry.

**Standing preference:** after sending to Claudian, **always auto-return its reply** —
the user does not want to ask "what did it say" each time (that's what `send-and-read`
is for). Companion setup skill: `claudian-setup` (installs/configures Claudian itself).
