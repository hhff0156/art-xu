---
type: local-env-notes
tags:
  - hermes
  - tools
  - 本地环境
created: 2026-05-26
---

# TOOLS.md — Hermes 的本地环境笔记

> 这份是 marx 本机的 environment-specific 笔记,给 Hermes 启动时参考。
> Skill 定义了**怎么用**工具(在 `~/.hermes/skills/<name>/SKILL.md`),本文件记录**用什么**(marx 的具体设备/服务/偏好)。
>
> Hermes 可以读但**不能改**本文件(改要 marx 在 Claudian 里改)。

---

## 机器

- **Host:** marx 的 Mac(Apple Silicon · macOS)
- **用户目录:** `/Users/marx13738460375`
- **vault:** `~/Documents/Obsidian Vault`
- **CLI 工具偏好:** zsh / oh-my-zsh / brew(`/opt/homebrew/`)

## 三工具栈服务

| 服务 | 类型 | 状态 |
|---|---|---|
| `ai.openclaw.gateway` | launchd LaunchAgent | ✅ 跑着(端口 18789) |
| `ai.hermes.gateway` | launchd LaunchAgent | ⏳ 部署中(本 workspace 在做) |
| Claudian | Obsidian 插件 | ✅ Obsidian 桌面端运行 |

## API providers

(具体 key 在 host 的 600 文件里,vault 内**不写 key**。这里只列**用什么**。)

- **主 LLM provider:** apiyi(`https://api.apiyi.com/v1`)—— 一把 key 通 347 个模型
- **主模型:** `claude-sonnet-4-6`(Hermes 和 OpenClaw 都默认)
- **备选:** `claude-opus-4-7`(长文)/ `gpt-5.1-codex`(写代码)/ `gemini-3-pro-preview`(视觉)/ `deepseek-v4-pro`(便宜兜底)
- **不用:** OpenRouter / Nous Portal(已经有 apiyi)

## CLI 工具(host 上装的,Hermes 可以 Bash 调用)

| 工具 | 用途 | 装在哪 |
|---|---|---|
| `openclaw` | OpenClaw CLI | `/opt/homebrew/bin/openclaw` |
| `claude` | Claude Code CLI | `/opt/homebrew/bin/claude` |
| `hermes` | Hermes 本体(就是你)| `~/.local/bin/hermes` |
| `python3` | Python 3 | `/opt/homebrew/bin/python3` |
| `uv` | Python 包管理(Hermes 装机用过) | `/opt/homebrew/bin/uv` |
| `node` / `npm` | Node | `/opt/homebrew/bin/node` |
| `jq` | JSON 处理 | `/opt/homebrew/bin/jq` |
| `git` | 版本控制 | `/usr/bin/git` |
| `sips` | macOS 自带图片处理(CLAUDE.md 图生视频用) | `/usr/bin/sips` |
| `curl` | HTTP | `/usr/bin/curl` |
| `trash` | 比 rm 更安全的删除(SOUL §2.3 偏好) | **可能未装**,需要时 `brew install trash` |

未装可选:
- `ripgrep`(rg)—— 比 grep 快
- `fd` —— 比 find 快
- `bat` —— 比 cat 漂亮
- `docker`—— OpenClaw 沙箱用,日前未装(CLAUDE.md 提及)

## 媒体 / 生图

- **vault-media MCP** 走 Claudian / OpenClaw / Hermes 共享(在 `~/.claude/mcp.json` 配置)
- 输出落盘:
  - Claudian → `20_Members/marx/attachments/`
  - OpenClaw → `20_Members/marx/openclaw-workspace/scratch/`
  - **Hermes → `20_Members/marx/hermes-workspace/scratch/`**(本目录)

## IM(你不接,但留个参考)

| 平台 | 谁接 | 备注 |
|---|---|---|
| 飞书 | OpenClaw | `cli_aa9ec7fe2b38dbb3` · 已 allowlist 收紧到 marx 一人 |
| Telegram | ⏳ 未接 | 想接的话 OpenClaw 那边加 channel |
| Discord | — | 暂不需要 |
| Slack | — | 暂不需要 |
| WhatsApp | — | 暂不需要 |

> 关键:**Hermes 不接任何 IM**。要用 `hermes send` 对外发也要 marx 明确点头(SOUL §2.4)。

## TTS / 语音

(未配)—— 如果以后要,marx 会在本文件里追加 voice 偏好。

## SSH / 远程

(未配)—— marx 目前都在本机干活,没有常用 SSH 目标。

## 摄像头 / 智能家居

(无)—— Hermes 默认 AGENTS.md 模板里这部分对 marx 不适用。

---

## Hermes 内置 skills 涉及外部服务的(供查阅)

Hermes 90 个内置 skill 里,有些会调外部服务。**marx 的常用清单**见 [[20_Members/marx/hermes-workspace/skills/README.md]]。

未在那份清单里的 skill,**默认禁用**(避免误调外部服务花钱)。

---

## 关联

- 边界:[[20_Members/marx/hermes-workspace/SOUL.md]]
- 守则:[[20_Members/marx/hermes-workspace/AGENTS.md]]
- skill 清单:[[20_Members/marx/hermes-workspace/skills/README.md]]
- OpenClaw 对应文件:[[20_Members/marx/openclaw-workspace/TOOLS.md]]
