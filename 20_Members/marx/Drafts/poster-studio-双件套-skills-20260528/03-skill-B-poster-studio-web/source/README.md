---
placeholder_links: true
---

# Poster Studio Web

A local Next.js web app for generating cinematic movie / TV / story posters via the team's `vault-media` MCP (GPT-image-2 + Seedance 2.0). Built on top of the [Ideogram-derived 7-block prompt schema](https://docs.ideogram.ai/using-ideogram/prompting-guide) with a bilingual genre × director-anchor enum covering 古装 / 民国 / 港风 / 仙侠 / 现代都市 + 王家卫 / 张艺谋 / 徐克 / 毕赣 / 是枝裕和 / 伯格曼 / Nolan / Villeneuve etc.

## Quick start (1-2 min)

```bash
cd ~/work/poster-studio       # wherever setup.sh dropped it
cp .env.local.example .env.local
# edit .env.local — set VAULT_ROOT and STUDIO_USER
npm install
npm run dev                   # → http://localhost:3000
```

## How it works

```
Browser ──fetch──▶  Next.js API route  ──HTTP MCP──▶  vault-media
   ▲                      │                              │
   └──── poll ────────────┘                              ▼
        every 2s                                  GPT-image-2 / Seedance
                                                       ▼
                                                  COS public URL
```

- Browser posts a brief → `/api/generate` immediately returns `task_id`
- Server fires off MCP call in the background (vault-media blocks for 15-180s)
- Browser polls `/api/tasks/[id]` every 2s; UI shows skeleton + "已等 N 秒"
- On completion, app appends to `20_Members/{STUDIO_USER}/.poster-studio/gallery.jsonl`
- User can "📌 钉到登记表" → server appends a row to `20_Members/{STUDIO_USER}/attachments/图片URL.md`

## Features

- **三个 tab**:单稿 · 一稿四出 · 运动海报
- **类型 × 导演锚 picker** —— 双语,40+ tuple,联动建议
- **7 段式 prompt 实时预览** —— 出图前可校对
- **画廊** —— 落盘到 vault,跨重启保留
- **钉到登记表** —— 一键写 `图片URL.md` / `视频URL.md`,符合 CLAUDE.md §媒体工作流

## Env vars

| Var | Required | Notes |
|---|---|---|
| `VAULT_ROOT` | ✅ | absolute path to Obsidian vault |
| `STUDIO_USER` | ✅ | your folder name under `20_Members/` |
| `MCP_URL` | — | override (default: parse `$VAULT_ROOT/.claude/mcp.json`) |
| `MCP_AUTH` | — | override (default: parse `$VAULT_ROOT/.claude/mcp.json`) |
| `NEXT_PUBLIC_TITLE` | — | browser tab title + page header |
