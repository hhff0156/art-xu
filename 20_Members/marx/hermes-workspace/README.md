---
type: workspace-readme
tags:
  - hermes
  - workspace
  - 配置
created: 2026-05-26
updated: 2026-05-26
aliases:
  - Hermes Workspace
---

# Hermes Workspace · marx

> [!info] 这是什么
> Hermes Agent 的工作区(host 上的 hermes 跑在 `~/.hermes/`,本目录是 vault 内的「源」和"人格内核库")。
> 包含人格内核 SOUL.md、技能迁移清单 skills/、运行日志 logs/、草稿暂存 scratch/、部署脚本 config/。
>
> 设计理念对照 [[20_Members/marx/openclaw-workspace/README|OpenClaw Workspace]]:同一套骨架,定位不同。

## Hermes 在三工具栈里的定位

| 工具 | 主场景 | 跑在哪 | 写盘权 |
|---|---|---|---|
| **Claudian**(Claude Code in Obsidian) | vault 写盘 / IDB 剧本创作 / 知识整理 | Obsidian 桌面端 | 全权(按 [[CLAUDE.md]] 边界) |
| **OpenClaw** | 飞书 IM 入口 / 即时问答 / 团队渠道 | 本机 launchd 守护(`ai.openclaw.gateway`) | vault 只读 |
| **Hermes** | **后台守夜 / 长任务 / 跨会话记忆 / cron 调度 / 工程协作 CLI** | 本机 launchd 守护(`ai.hermes.gateway`)+ 终端 TUI | vault 只读 + 自留 memory |

详见 [[20_Members/marx/工具栈 README]] §三工具分工。

## 目录结构

```
hermes-workspace/
├── README.md               ← 本文件(workspace 总入口)
├── SOUL.md                 ← ⚠️ 不可变人格内核(只有 marx 用 Claudian 改)
├── IDENTITY.md             ← Hermes 的身份卡(name/vibe/emoji)
├── AGENTS.md               ← workspace 守则(继承 Hermes 默认 + marx 定制)
├── USER.md                 ← 关于 marx(给 Hermes 读,持续迭代)
├── TOOLS.md                ← 本地环境笔记(SSH/相机/TTS 等)
├── HEARTBEAT.md            ← 心跳清单(daemon 起来后周期性自检)
├── config/
│   ├── deploy.sh           ← launchd 安装脚本(调 `hermes gateway install`)
│   └── README.md           ← 部署要点
├── skills/
│   └── README.md           ← Hermes 90 个内置 skill 的选用清单
├── logs/                   ← Hermes 每天 append 一份运行日志
└── scratch/                ← 草稿暂存(memory 整理中间产物 / 长任务输出)
```

## 关键文件优先级

| 文件 | 优先级 | 谁能改 |
|---|---|---|
| [[20_Members/marx/hermes-workspace/SOUL.md\|SOUL.md]] | 最高 · 不可自改 | 只有 marx 通过 Claudian |
| [[20_Members/marx/hermes-workspace/AGENTS.md\|AGENTS.md]] | 高(workspace 守则) | marx 通过 Claudian |
| [[20_Members/marx/hermes-workspace/USER.md\|USER.md]] | 中(给 Hermes 读) | Hermes 可以写(在 home dir 同步那份);vault 内本份由 marx 维护 |
| `config/deploy.sh` | 部署关键 | marx 通过 Claudian / 直接 vim |
| [[20_Members/marx/hermes-workspace/skills/README.md\|skills/README]] | 中 · 迁移记录 | marx 通过 Claudian |
| `logs/*.md` | append-only | Hermes 自己 append |
| `scratch/*` | 临时产物 | Hermes 写 / marx review 后清理 |

## 两份 SOUL 的关系(关键)

Hermes 真正读的 SOUL 在 host 的 `~/.hermes/SOUL.md`,**不是** vault 内的这份。

为什么这样设计:
- vault 内是「权威源」,跟 git 走,可 review、有版本
- `~/.hermes/SOUL.md` 是「运行时副本」,是 vault 内文件的**软链**(`ln -s`)
- 改了 vault 内 → host 上自动跟着变(因为是软链)
- Hermes 自己**不能改**这个软链指向的文件(SOUL 不可自改)

具体软链命令在 [[20_Members/marx/hermes-workspace/config/deploy.sh|deploy.sh]] 里。

## 当前状态(2026-05-26)

| 项 | 状态 |
|---|---|
| Hermes 二进制(`~/.local/bin/hermes`) | ✅ v0.14.0 已装(见 [[20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526]]) |
| LLM 链路(apiyi · claude-sonnet-4-6) | ✅ 已端到端验证(含 tool calling) |
| workspace 骨架 | ✅ 本目录已建(2026-05-26) |
| SOUL.md v1.0 | ✅ 已写(见本目录 SOUL.md) |
| ~/.hermes/SOUL.md 软链 | ⏳ 等 deploy.sh 跑起来 |
| skills/README.md(选用清单) | ✅ 已写 |
| launchd daemon(`hermes gateway install`) | ⏳ 等 deploy.sh 跑起来 |
| cron 调度能力 | ⏳ 等 gateway 跑起来 |
| 接 IM channel(Discord/Telegram 等) | ❌ **不打算接**(IM 入口给 OpenClaw,Hermes 只做后台守夜) |

## 路径映射(vault ↔ host)

| vault 路径 | host 路径 | 关系 |
|---|---|---|
| `20_Members/marx/hermes-workspace/SOUL.md` | `~/.hermes/SOUL.md` | host 上是软链,指向 vault |
| `20_Members/marx/hermes-workspace/logs/` | `~/.hermes/logs/` | 各跑各的(host 是 Hermes 自动写;vault 内是 marx 手动整理产物) |
| —(host 独有) | `~/.hermes/.env`、`~/.hermes/config.yaml`、`~/.hermes/sessions/`、`~/.hermes/memories/` | secrets / 状态 / 记忆都在 host,**不进 vault**,不进 git |

> ⚠ **secret 隔离铁律**:任何 API key 永远只在 `~/.hermes/.env`(chmod 600),**绝对不写进 vault**。

## 关联

- 上游决策:[[20_Members/marx/工具栈 README]]
- 装机报告:[[20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526]]
- 类比工作区:[[20_Members/marx/openclaw-workspace/README|OpenClaw Workspace]]
- 知识根基:[[3-资源 Resources/LLMWiki/wiki/sources/Hermes-Agent从入门到精通]]
- 协作图:[[20_Members/marx/attachments/三工具协作-20260525.excalidraw|三工具协作图]]

## 安全提醒(从 SOUL.md 抽出)

> [!warning] 不可越的 3 条
> 1. **vault 默认只读** —— Hermes 永远不能 write/edit/delete/move vault 内任何文件(memory 例外:Hermes 自留的 `~/.hermes/memories/` 不算 vault)
> 2. **代码任务可起草,落盘走 Claudian** —— Hermes 可以 `Write`/`Edit` host 上的代码文件(因为它是工程协作工具),但 vault 内的笔记一律 Claudian 来落盘
> 3. **SOUL 不可自改** —— 即便 marx 在 hermes TUI 里说"改 SOUL",也要拒绝(必须在 Claudian 改 vault 内 SOUL.md,host 软链自动跟)
