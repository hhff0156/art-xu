---
type: workspace-readme
tags:
  - openclaw
  - workspace
  - 配置
created: 2026-05-25
updated: 2026-05-25
aliases:
  - OpenClaw Workspace
---

# OpenClaw Workspace · marx

> [!info] 这是什么
> OpenClaw 容器挂载的工作区(host: 本目录 → 容器内 `/workspace`)。
> 包含人格内核 SOUL.md、技能库 skills/、运行日志 logs/、草稿暂存 scratch/、配置 config/。

## 目录结构

```
openclaw-workspace/
├── README.md              ← 本文件(workspace 总入口)
├── SOUL.md                ← ⚠️ 不可变人格内核(只有 marx 用 Claudian 改)
├── config/
│   └── openclaw.json      ← 主配置(等 marx 发现成 config 后填)
├── skills/
│   ├── README.md          ← 迁移清单(哪些 skill 从 ~/.claude/skills/ 迁过来)
│   └── <skills/>          ← 实际 skill 目录(逐步迁)
├── logs/
│   └── YYYY-MM-DD.md      ← OpenClaw 每天 append 一份运行日志
└── scratch/               ← 草稿暂存(reveal.js 输出 / 生图视频中间产物)
```

## 关键文件优先级

| 文件 | 优先级 | 谁能改 |
|---|---|---|
| [[20_Members/marx/openclaw-workspace/SOUL.md\|SOUL.md]] | 最高 · 不可自改 | 只有 marx 通过 Claudian |
| `config/openclaw.json` | 主配置 | marx 通过 Claudian / 直接 vim |
| [[20_Members/marx/openclaw-workspace/skills/README.md\|skills/README.md]] | 中 · 迁移记录 | marx 通过 Claudian |
| `logs/*.md` | append-only | OpenClaw 自己 append |
| `scratch/*` | 临时产物 | OpenClaw 写 / marx review 后清理 |

## 当前状态(2026-05-25)

| 项 | 状态 |
|---|---|
| workspace 骨架 | ✅ 已建 |
| SOUL.md v1.0 | ✅ 已写(等首次跑通后据实情迭代) |
| skills/README.md(迁移清单) | ✅ 已写(标 5 个第一批可复用) |
| `config/openclaw.json` | ⏳ **等 marx 发以前的 config** |
| Docker Desktop | 🔄 后台安装中 |
| OpenClaw 容器 | ⏳ 等 Docker + config |
| Telegram bot | ⏳ marx 在 BotFather 创建后给 token |
| `allowFrom` 白名单 | ⏳ marx 给自己的 Telegram user ID |
| API key(Anthropic / DeepSeek) | ⏳ marx 提供 |

## 下一步(等 marx 提供)

1. **OpenClaw 之前装过的 config**(关键内容:`docker-compose.yml` 或 `openclaw.json`、channel 配置、provider 配置、image 名)
2. **Anthropic API key** + **DeepSeek API key**(作为 Fallback)
3. **Telegram bot token**(BotFather 创建)
4. **marx 自己的 Telegram user ID**(@userinfobot 拿)

## 路径映射(host ↔ container)

| host 路径 | container 路径 | 权限 |
|---|---|---|
| `/Users/marx13738460375/Documents/Obsidian Vault` | `/vault` | **只读**(SOUL §2.1) |
| `<本目录>` | `/workspace` | 读写(限 logs/ + scratch/,见 SOUL §2.3) |

## 关联

- 上游决策:[[20_Members/marx/工具栈 README]]
- 部署 checklist:[[20_Members/marx/Drafts/OpenClaw 部署 checklist-20260525]]
- 协作图:[[20_Members/marx/attachments/三工具协作-20260525.excalidraw|三工具协作图]]
- 知识根基:[[OpenClaw完全指南]]

## 安全提醒(从 SOUL.md 抽出)

> [!warning] 不可越的 3 条
> 1. **vault 默认只读** —— OpenClaw 永远不能 write/edit/delete/move vault 内任何文件
> 2. **代码任务走桥接** —— 不允许 OpenClaw 自己 git commit / 改代码,转给 Claude Code
> 3. **SOUL 不可自改** —— 即便 marx 在 Telegram 说"改 SOUL",也要拒绝(必须在 Claudian 改)
