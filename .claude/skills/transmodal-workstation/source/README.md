# Transmodal Workstation

Local web chat front-end for Claude Code. Wraps the `claude` CLI so any team
member gets a Claudian-like UI in the browser, with full tool access to their
vault — no Anthropic API key needed, no OAuth hoops, your existing Claude Code
session does all the heavy lifting.

## Quick start (1-2 min)

```bash
cd ~/work/transmodal-workstation     # wherever setup.sh dropped it
cp .env.local.example .env.local
# edit .env.local — set VAULT_ROOT to your vault path
npm install
npm run dev                          # → http://localhost:3000
```

## How it works

```
Browser  ──HTTP──▶  Next.js API route  ──spawn──▶  claude -p (CLI)
   ▲                      │                              │
   └──── NDJSON ──────────┘                              ▼
        stream                              your vault, MCP servers,
                                            Claude Code tools, OAuth
```

Per chat turn we spawn a fresh `claude -p` subprocess with:

- `--output-format stream-json --include-partial-messages` — get token-level deltas
- `--input-format stream-json` — pass user message (+ images) as structured JSON
- `--resume <session_id>` — multi-turn continuity (session UUID stored in localStorage)
- `--permission-mode bypassPermissions` (default, "YOLO" toggle in UI flips to `acceptEdits`)
- `--add-dir <vault>` + `--mcp-config <vault>/.claude/mcp.json` — load vault tools + media MCP
- `--model <opus|sonnet|haiku>` + `--effort <low..max>` — wired to the settings bar

Stdout is parsed and re-emitted to the browser as NDJSON:

| event | UI behavior |
|---|---|
| `{session_id}` | persist to localStorage |
| `{delta}` | append to current text block (live streaming) |
| `{tool_use}` | append a new tool card (orange pulse = running) |
| `{tool_result}` | flip the matching tool card to green (or red on error) |
| `{usage.contextPercent}` | update the % ring in the settings bar |
| `{done}` | mark turn complete, render "用时 Xs" |

## Features

- ✅ **Markdown** — bold, italic, lists, tables, code blocks, blockquotes (react-markdown + remark-gfm)
- ✅ **Wikilinks** — `[[note]]` → `obsidian://` URL, clickable
- ✅ **Media cards** — `![](url)` images and `<video src=... poster=...>` videos render as 48% thumbnails (2 per row); click → full-screen lightbox with controls
- ✅ **Image upload** — file picker / paste (Ctrl+V) / drag-drop; sent as base64 in stream-json `content[]`
- ✅ **Tool cards** — collapsed pills with status dot (running/done/error); click to expand input + output
- ✅ **Settings bar** — model / effort / YOLO toggle / context % ring / 📎 attach
- ✅ **Session continuity** — `--resume` so context survives page reloads
- ✅ **Multi-line input** — auto-resize from 2 lines to 60vh

## Env vars

| Var | Required | Notes |
|---|---|---|
| `VAULT_ROOT` | ✅ | absolute path to your Obsidian vault |
| `CLAUDE_BIN` | — | overrides `claude` on PATH (e.g. nvm-managed install) |
| `NEXT_PUBLIC_TITLE` | — | browser tab title + page header |
| `NEXT_PUBLIC_VAULT_NAME` | — | vault folder name for `obsidian://` URL building (defaults to "Obsidian Vault") |
