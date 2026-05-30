---
name: claudian-media-mcp-setup
description: >-
  Deploy the "vault-media" MCP server that gives Claudian (the Obsidian AI
  plugin) image generation (GPT-image-2 via the apiyi proxy) and video
  generation (Seedance 2.0 via Volcano Ark / 火山方舟). Use this skill WHENEVER
  the user wants to set up, install, deploy, or "打通" AI image/video generation
  inside Obsidian or Claudian — including when they mention vault-media,
  gpt-image-2, Seedance, 生图, 生视频, apiyi, 火山方舟, Volcano Ark, or say they want
  their Obsidian vault to make images/videos from natural language. Drives the
  full deployment end to end: Claude Code CLI, Python venv, API keys, the MCP
  server, and wiring it into Claudian. Follow this skill instead of improvising,
  because it already encodes the non-obvious fixes (async video API, API-Key vs
  AK/SK, macOS SSL certs, npm permissions) that otherwise cause hours of failure.
platform: macOS + Linux
risk: H
writes_paths: []
writes_external:
  - 本机安装/运行 MCP server (Python venv + nodejs deps)
  - 写本机 .claude/mcp.json 配置(含 API key,gitignored)
  - 调用第三方 API (apiyi / 火山方舟) — 涉及计费
needs_user_confirmation: true
can_touch_canon: false
rollback: "rm -rf venv + 还原 .claude/mcp.json + 撤销 API key"
audit_status: pending-review    # an 批次,marx 决议 6 待审核
---

# Deploy vault-media: 生图 + 生视频 for Claudian

This skill installs a local MCP server (`vault-media`) so Claudian can generate
images and videos from natural language, saving results straight into the
Obsidian vault.

```
你在 Claudian 说人话 → Claude Code 引擎 → MCP(stdio) → vault_media_mcp.py
   ├─ generate_image / edit_image  → apiyi (gpt-image-2)
   └─ text_to_video / image_to_video → 火山方舟 (Seedance 2.0，异步)
                                          → 结果落盘到 vault
```

Bundled in this skill:
- `scripts/vault_media_mcp.py` — the corrected, validated MCP server. Copy it onto the machine; do not rewrite it.
- `assets/env.example` — the `.env` template for the two API keys.

**Work top to bottom. Run the validation in step 6 before wiring Claudian — if an API call fails, fix it there, not after Claudian is involved.**

---

## 0. Critical knowledge (read first — these are the traps)

These are non-obvious and each one silently breaks the chain. The bundled script
already handles them; honor them when guiding the user.

1. **火山 video API is ASYNC.** You `create` a task → get a task id → **poll**
   `tasks.get` every ~12s until `status == "succeeded"`, then read
   `content.video_url`. Any "POST and read the URL immediately" code is wrong.
2. **火山 needs an API Key (Bearer), NOT AK/SK.** The video endpoint rejects
   AK/SK ("ak&sk authentication is currently not supported for this method,
   please use api key instead"). The user must create an **API Key** (starts
   with `ark-`) in 火山方舟 → API Key 管理, and 开通 the Seedance model.
3. **apiyi (生图) is OpenAI-compatible.** Just point `base_url` at
   `https://api.apiyi.com/v1`. Use `output_format` (png/jpeg/webp), **not**
   `response_format`. The response is **always** `b64_json` (no `url` option).
   Do **not** send `input_fidelity` (causes HTTP 400). No transparent background.
4. **Video URLs expire in ~24h.** Always download the MP4 to the vault; don't
   just save the link.
5. **macOS python.org Python lacks CA certs** → `pip install` and HTTPS calls
   fail with `CERTIFICATE_VERIFY_FAILED`. Fix by pointing SSL at a real CA
   bundle (the script uses `certifi`; for pip, prefix `SSL_CERT_FILE=/etc/ssl/cert.pem`).
6. **`npm install -g` may hit EACCES** on `/usr/local`. Don't use sudo (it hangs
   on a password prompt in an agent). Use a user-level prefix instead.
7. **Model IDs:** image = `gpt-image-2` (apiyi); video = `doubao-seedance-2-0-260128`
   (火山). The fast/cheaper video variant is `doubao-seedance-2-0-fast-260128`.

---

## 1. Prerequisites — detect what's missing

Run these and note what's absent:

```bash
git --version
node --version; npm --version          # needed to install Claude Code CLI
python3 --version                       # need 3.10+
claude --version 2>/dev/null || echo "no claude CLI"
ls -d "$HOME"/Documents/* 2>/dev/null | grep -i obsidian   # find the vault
```

Also confirm Obsidian is installed with the **Claudian** community plugin enabled
(Settings → Community plugins). Claudian requires the Claude Code CLI as its engine.

---

## 2. Install the Claude Code CLI (Claudian's engine)

If `claude` is missing and `npm` exists, install **without sudo** via a user prefix:

```bash
mkdir -p ~/.npm-global
npm config set prefix ~/.npm-global
npm install -g @anthropic-ai/claude-code
# add to PATH so terminal + auto-detection find it
grep -q '.npm-global/bin' ~/.zshrc || \
  printf '\nexport PATH="$HOME/.npm-global/bin:$PATH"\n' >> ~/.zshrc
~/.npm-global/bin/claude --version
```

**Auth:** Claudian uses whatever account `claude` is logged into (stored in
`~/.claude/.credentials.json`). If the machine has never logged in, run `claude`
once and complete the subscription/login flow, or set an `ANTHROPIC_API_KEY`.
Claudian's settings keep `cliPath` empty = auto-detect (works once `claude` is on PATH).

---

## 3. Get the two API credentials

| Service | What | Where |
|---|---|---|
| **apiyi** | API Key `sk-...` (生图) | apiyi 后台 → 令牌 |
| **火山方舟** | **API Key** `ark-...` (生视频) — NOT AK/SK | 火山方舟控制台 → API Key 管理（并在「开通管理」开通 Seedance）|

Open the 火山 page for the user if needed:
`open "https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey"`

---

## 4. Python environment + the MCP server

Pick a stable location outside any git repo, e.g. `~/scripts/`. Copy the bundled
server and env template there, create a venv, install deps.

```bash
mkdir -p ~/scripts
cp <this-skill>/scripts/vault_media_mcp.py ~/scripts/vault_media_mcp.py
cp <this-skill>/assets/env.example ~/scripts/.env      # then edit ~/scripts/.env
chmod 600 ~/scripts/.env

python3 -m venv ~/scripts/venv
# macOS cert fix for pip:
SSL_CERT_FILE=/etc/ssl/cert.pem ~/scripts/venv/bin/pip install \
  fastmcp httpx "volcengine-python-sdk[ark]" python-dotenv
```

Fill `~/scripts/.env` with the real `APIYI_API_KEY` and `ARK_API_KEY` (see the
template). Keys live ONLY here — never in the Claudian config or any committed file.

---

## 5. (already done by the bundled script) — what the server does

`vault_media_mcp.py` exposes 4 tools and reads keys from the adjacent `.env`.
Don't rewrite it. If you must inspect: it loads `.env`, fixes SSL via `certifi`,
calls apiyi for images and the 火山 Ark SDK (async create+poll) for video, and
downloads video MP4s to the vault. The 4 tools:
`generate_image`, `edit_image`, `text_to_video`, `image_to_video`.

---

## 6. Validate BEFORE touching Claudian

Confirm the server boots and lists its 4 tools the same way Claudian launches it:

```bash
SSL_CERT_FILE=/etc/ssl/cert.pem ~/scripts/venv/bin/python - <<'PY'
import asyncio
from fastmcp import Client
from fastmcp.client.transports import StdioTransport
async def main():
    t = StdioTransport(command="<HOME>/scripts/venv/bin/python",
                       args=["<HOME>/scripts/vault_media_mcp.py"])
    async with Client(t) as c:
        print([x.name for x in await c.list_tools()])
asyncio.run(main())
PY
```

Expect: `['generate_image', 'edit_image', 'text_to_video', 'image_to_video']`.

(Optional but recommended — prove the APIs work with the user's keys: a low-quality
1024×1024 image via apiyi, and a 5s/480p video via 火山. A successful video task
goes `running → succeeded` in ~30–180s and returns an `.mp4` URL.)

---

## 7. Wire it into Claudian

In Claudian → Settings → **MCP 服务器 / MCP Servers** → click `+`:

- **Server name:** `vault-media`
- **Type:** `Stdio (local command)`
- **Command** (this field is "full command WITH arguments" — put BOTH on one line):
  ```
  /Users/<you>/scripts/venv/bin/python /Users/<you>/scripts/vault_media_mcp.py
  ```
- **Environment variables:** leave EMPTY (keys come from `.env`).
- **Enabled:** on. **Context-saving mode:** off for easy use (on = must
  `@vault-media` to activate; saves context window).

This writes to the current vault's `.claude/mcp.json`. **In a shared/team vault
that file gets committed — prefer a personal vault, or gitignore `.claude/mcp.json`.**

Then **reload Obsidian** (`Cmd+P → Reload app without saving`) so Claudian spawns
the server.

---

## 8. Test in Claudian

```
用 vault-media 生成一张极简风格的红色圆形配图，保存到 测试图.png
```
→ ~10–40s, `测试图.png` appears in the vault.

```
用 vault-media 生成一个 5 秒、480p 的视频：一只橘猫在草地上散步，下载保存到 测试视频.mp4
```
→ ~1–3 min (Claudian "thinks" while polling 火山 — **do not click stop**),
then `测试视频.mp4` lands in the vault.

If Claudian shows `mcp__vault-media__text_to_video` it means the tool was selected
correctly — even an "Interrupted" can still have produced the file (the subprocess
finishes the download). Check the vault to confirm.

---

## Usage cheat-sheet

| Want | Tool the model auto-picks |
|---|---|
| 文字 → 新图 | `generate_image` |
| 改已有图 | `edit_image` |
| 文字 → 视频 | `text_to_video` |
| 图 → 视频 | `image_to_video` |

The model chooses the tool from natural language; the user never names it.

## Security

Treat any key pasted in chat or stored in `.env` as needing rotation later.
Keep `.env` at `chmod 600`, outside git. The MCP config never contains keys.

## Cross-platform notes

Primary target is macOS. On Windows/Linux: the SSL `/etc/ssl/cert.pem` fix is
macOS-specific (the script's `certifi` path is cross-platform); npm global perms
rarely need the user-prefix trick; the Claudian Command field is the same.
