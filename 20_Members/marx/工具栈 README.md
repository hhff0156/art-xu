---
type: personal-reference
tags:
  - 工具栈
  - ai-agent
  - claude-code
  - openclaw
  - hermes
  - 决策锚点
created: 2026-05-25
updated: 2026-05-25
aliases:
  - AI 工具栈 README
  - 工具栈
  - 我的 AI 工具栈
---

# 我的 AI 工具栈(决策锚点)

> 写给以后的我 —— 遇到"这事用哪个工具?"的问题时,从本页查表。
> 知识根基:[[Hermes-Agent从入门到精通]] · [[OpenClaw完全指南]] · [[Claude-Code_vs_OpenClaw_vs_Hermes]]

## 一句话定位

| 我的位置 | 工具 | 我的角色 | 类比 |
|---|---|---|---|
| ✅ 已有(每天用) | **Claude Code**(Claudian 在 Obsidian 里跑) | 结对编程 / 改 vault / 实时对话 | 白天结对工程师 |
| ⏳ 待补 | **OpenClaw** | 让 AI 出现在 IM(微信 / 飞书 / Telegram) | 标准化员工,管"生活" |
| ⏳ 待补 | **Hermes** | 24/7 后台跑,跨会话记忆,自改进 | 夜班团队 |

> 三者关系详见 [[Claude-Code_vs_OpenClaw_vs_Hermes]] 与 [[20_Members/marx/attachments/三工具协作-20260525.excalidraw|三工具协作图]]。

## 决策矩阵 —— 对照我真做的事

| 场景 | 工具 | 原因 |
|---|---|---|
| 写剧本(IDB / 银河遗纪) | Claude Code | 需要实时反馈、留白判断、人在场 |
| 角色档案锁定(L-014 七维) | Claude Code | 强依赖"很喜欢/不喜欢"反馈 |
| 把桌面/Downloads 文件归入 vault | Claude Code | 多文件 + PARA 判断,要看我点头 |
| 笔记 → reveal.js 演示 | Claude Code | 已有 obsidian-md-to-revealjs skill |
| 概念关系图解释(MCP/API/CLI) | Claude Code | 解释 + 画图,实时迭代 |
| 临时在飞书叫一下 AI 查个东西 | **OpenClaw**(未来) | 不想打开终端,IM 即时 |
| 让 AI 在飞书帮我整理消息 / 待办 | **OpenClaw**(未来) | 渠道原生,SOUL.md 可审计 |
| 凌晨 4 点跑代码审查 / 追新闻 | **Hermes**(未来) | 24/7 + 自改进,我不在场 |
| 让 AI 持续跟踪 follow builders | **Hermes**(未来) | 长期积累 + 跨会话记忆 |
| 跨 IP 方法论沉淀(每周一次) | **Hermes + Claude Code** | Hermes 持续读 + 提炼,Claude Code 写终稿 |

## Skill 是马鞍(三工具共用)

通过 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io|agentskills.io]] 标准,Skill 跨工具可移植。
- 我的 Skill 候选清单:[[20_Members/marx/Drafts/Skill 候选清单-20260525]]
- Skill 仓库位置:
  - Claude Code:`~/.claude/skills/<name>/SKILL.md`
  - OpenClaw:`~/.openclaw/skills/<name>/SKILL.md`(或 vault 内 `<workspace>/skills/`)
  - Hermes:`~/.hermes/skills/<name>.md`(Agent 也会自创)

## 部署里程碑

### 阶段 0(本周,已开始) · 沉淀 Skill
- [ ] 选出 2-3 个高频 Skill,按 agentskills.io 标准写到 `~/.claude/skills/`
- [ ] 参考:[[20_Members/marx/Drafts/Skill 候选清单-20260525]] 推荐"第一批"

### 阶段 1(下周) · 装 OpenClaw,接 Telegram
- [ ] 走 [[20_Members/marx/Drafts/OpenClaw 部署 checklist-20260525]]
- [ ] 写第一份 SOUL.md(明确"vault 只读")
- [ ] 接 Telegram + 开 `allowFrom` 白名单
- [ ] 设 `maxCostPerDay: 5.00` + Fallback 链

### 阶段 2(两周后) · 部署 Hermes 到 VPS
- [ ] 走 [[Hermes-Agent从入门到精通]] Part 3
- [ ] 同样接 Telegram(复用渠道经验)
- [ ] 用最小 toolset 启动:web + terminal + file + skills
- [ ] 观察 3-5 天后的"飞轮转动"

### 阶段 3(一个月后) · 三者协作
- [ ] 通过 openclaw-claude-code-skill 桥接
- [ ] 飞书发 "重构 X" → OpenClaw → Claude Code → 回执
- [ ] Hermes 跑后台长期任务(follow builders / 跨 IP 方法论)

## 关键避坑(我事后会反复忘)

> [!warning] 安全
> - 永远不要把 OpenClaw 暴露 `0.0.0.0` 公网。**Loopback-First + Tailscale**。
> - 任何 IM Bot 必须开白名单(`allowFrom`),只放自己的 ID。
> - OpenClaw 5 个月内 9+ 起安全事件,详见 [[OpenClaw完全指南]] §29。

> [!warning] 成本
> - 必设 `maxCostPerDay`,防 "$1,100 账单"事故。
> - **Fallback 链**:Sonnet → Haiku → DeepSeek(三级可压到 5-20% 成本)。
> - 详见 [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] 成本对比表。

> [!warning] vault 数据保护(我的核心资产)
> - OpenClaw / Hermes 的 SOUL.md **必须**写"涉及 vault 只读"。
> - 写操作只走 Claudian(已知边界、可审计、按 [[CLAUDE.md]] 规则)。
> - 任何 AI 想动 `1-项目 Projects/{IP}/task/lessons/` / canon → 走人工 review。

## 我现在最该决定的事

| 决定 | 当前状态 | 下一步 |
|---|---|---|
| 要不要装 OpenClaw | ⏳ 想装 | 走 checklist,本机 Docker |
| VPS 选哪家(为 Hermes) | ❓ 待定 | 阶段 2 再决定,候选 Vultr / Hetzner |
| OpenClaw 第一个渠道 | ❓ Telegram vs 飞书 | **先 Telegram**(门槛低,白名单简单) |
| 三个工具的 SOUL.md 怎么写 | ❓ 待规划 | 装 OpenClaw 当天起草 |
| 本机能不能跑 Ollama 给 Hermes 兜底 | ❓ 待测(M 系列 Mac) | 装 Hermes 时实测 Gemma 4 8B |

## 关联资料(vault 内)

### 直接相关
- [[Hermes-Agent从入门到精通]]
- [[OpenClaw完全指南]]
- [[Claude-Code_vs_OpenClaw_vs_Hermes]]

### 关键概念
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_三层记忆]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness_Engineering]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SOUL_md]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_本地AI部署]]

### 个人配套笔记
- [[20_Members/marx/Drafts/Skill 候选清单-20260525]]
- [[20_Members/marx/Drafts/OpenClaw 部署 checklist-20260525]]
- [[20_Members/marx/Drafts/MCP-API-Hooks-CLI 概念关系图解]]

## 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-25 | 初稿:决策矩阵 + 部署里程碑 + 避坑清单(基于和 Claudian 的全局梳理对话) |
