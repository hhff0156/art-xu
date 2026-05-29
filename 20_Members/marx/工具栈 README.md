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
updated: 2026-05-29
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
| ✅ 已装(本机 launchd · 2026-05-26) | **OpenClaw**(`ai.openclaw.gateway`) | 让 AI 出现在飞书 IM(已收紧到只 marx 触发) | 标准化员工,管"生活" |
| ✅ 已装(本机 launchd · 2026-05-26) | **Hermes** 🌙(`ai.hermes.gateway`) | 24/7 后台守夜,cron 调度,跨会话记忆 | 夜班团队 |

> 三者关系详见 [[Claude-Code_vs_OpenClaw_vs_Hermes]] 与 [[20_Members/marx/attachments/三工具协作-20260525.excalidraw|三工具协作图]]。

## 决策矩阵 —— 对照我真做的事

| 场景 | 工具 | 原因 |
|---|---|---|
| 写剧本(IDB / 银河遗纪) | Claude Code | 需要实时反馈、留白判断、人在场 |
| 角色档案锁定(L-014 七维) | Claude Code | 强依赖"很喜欢/不喜欢"反馈 |
| 把桌面/Downloads 文件归入 vault | Claude Code | 多文件 + PARA 判断,要看我点头 |
| 笔记 → reveal.js 演示 | Claude Code | 已有 obsidian-md-to-revealjs skill |
| 概念关系图解释(MCP/API/CLI) | Claude Code | 解释 + 画图,实时迭代 |
| 临时在飞书叫一下 AI 查个东西 | **OpenClaw** ✅ | 不想打开终端,IM 即时 |
| 让 AI 在飞书帮我整理消息 / 待办 | **OpenClaw** ✅ | 渠道原生,SOUL.md 可审计 |
| 凌晨 4 点跑代码审查 / 追新闻 | **Hermes** ✅ | 24/7 + 跨会话记忆,我不在场(已设 daily-memory-distill cron) |
| 让 AI 持续跟踪 follow builders | **Hermes** ✅(可设 blogwatcher skill + cron) | 长期积累 + 跨会话记忆 |
| 跨 IP 方法论沉淀(每周一次) | **Hermes + Claude Code** | Hermes 持续读 + 提炼,Claude Code 写终稿 |

## Skill 是马鞍(三工具共用)

通过 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io|agentskills.io]] 标准,Skill 跨工具可移植。
- 我的 Skill 候选清单:[[20_Members/marx/Drafts/Skill 候选清单-20260525]]
- Skill 仓库位置:
  - Claude Code:`~/.claude/skills/<name>/SKILL.md`
  - OpenClaw:`~/.openclaw/skills/<name>/SKILL.md`(或 vault 内 `<workspace>/skills/`)
  - Hermes:`~/.hermes/skills/<name>.md`(Agent 也会自创)

## 部署里程碑

### 阶段 0 · 沉淀 Skill(✅ 走通)
- [x] 选出 2-3 个高频 Skill,按 agentskills.io 标准写到 `~/.claude/skills/`(已有 24 个)
- [x] 参考:[[20_Members/marx/Drafts/Skill 候选清单-20260525]] 第一批已迁(mermaid / canvas / excalidraw / md-to-html / md-to-revealjs)

### 阶段 1 · 装 OpenClaw + IM channel(✅ 完工 · 2026-05-26)
- [x] 走 [[20_Members/marx/Drafts/OpenClaw 部署 checklist-20260525]]
- [x] 写第一份 SOUL.md(明确"vault 只读")—— [[20_Members/marx/openclaw-workspace/SOUL.md|OpenClaw SOUL v1.0]]
- [x] ~~接 Telegram~~ → **改接飞书** + `allowFrom` 收紧到只 marx 一人(`ou_4e1a...471d`)
- [x] 用 apiyi 中转替代 maxCostPerDay + Fallback(一把 key 通 347 模型,不用单独配 fallback 链)
- 终稿:[[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]]

### 阶段 2 · 部署 Hermes(✅ 完工 · 2026-05-26)
- [x] ~~部署到 VPS~~ → **改本机** launchd(VPS 推迟,本机够用)
- [x] 写 [[20_Members/marx/hermes-workspace/SOUL.md|Hermes SOUL v1.0.1]](定位:后台守夜,显式不接 IM)
- [x] 最小 toolset:核心 4 类 skill(software-development / github / autonomous-ai-agents / research)+ 按需 5 类(详见 [[20_Members/marx/hermes-workspace/skills/README.md|skills 选用清单]])
- [x] 禁用 `note-taking.obsidian` skill(违反 SOUL §2.1)
- [x] launchd 持久化(`ai.hermes.gateway`)
- [x] 设第一个 cron job:`daily-memory-distill`(每天 9 点抽 memory)
- [ ] 观察 3-5 天的"飞轮转动" —— 进行中
- 终稿:[[20_Members/marx/Drafts/睡醒看-Hermes 部署结果-20260526]]

### 阶段 3 · 三者协作(部分进行中)
- [ ] 通过 `openclaw-claude-code-skill` 桥接(OC → CC,未装)
- [ ] 通过 Hermes 自带 `autonomous-ai-agents/claude-code` skill 桥接(Hermes → CC,未启用)
- [ ] 飞书发 "重构 X" → OpenClaw → Claude Code → 回执
- [x] Hermes 跑后台长期任务(daily-memory-distill 已设,blogwatcher / weekly-vault-log 待加)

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
> - **codex / GPT 及一切第三方 AI:对 vault 只读 + 只建议,绝不写盘** —— 意见经我拍板、由 Claude 系(Claudian / Claude Code)落地。分工细则见 [[20_Members/marx/AI 协作分工]]。
> - 任何 AI 想动 `1-项目 Projects/{IP}/task/lessons/` / canon → 走人工 review。

## 我现在最该决定的事

| 决定 | 状态 | 结果 / 下一步 |
|---|---|---|
| 要不要装 OpenClaw | ✅ 已装 | 飞书 channel · launchd · allowlist 收紧 |
| VPS 选哪家(为 Hermes) | ✅ 不要了 | 本机 launchd 够用,VPS 推迟到真有跨机需求时再说 |
| OpenClaw 第一个渠道 | ✅ 飞书 | 选了飞书而不是 Telegram(企业账户 + 自建应用范围有限,反而更安全) |
| 三个工具的 SOUL.md 怎么写 | ✅ 都写了 | Claudian 用 CLAUDE.md / OpenClaw [[20_Members/marx/openclaw-workspace/SOUL.md\|SOUL v1.0]] / Hermes [[20_Members/marx/hermes-workspace/SOUL.md\|SOUL v1.0.1]] |
| 本机能不能跑 Ollama 给 Hermes 兜底 | ❌ 没必要 | apiyi 一把 key 通 347 模型,本地兜底不再是 P0 |
| **新增**:是否装 OC ↔ CC 桥接 skill | ⏳ 未装 | 先观察 1 周再说(阶段 3) |
| **新增**:是否装 Hermes → CC 桥接(autonomous-ai-agents/claude-code) | ⏳ 已有但未启用 | 想让 Hermes 把 vault 写盘任务转给 Claudian 时再启 |

## 关联资料(vault 内)

### 直接相关
- [[20_Members/marx/AI 协作分工|AI 协作分工(多 agent 接入同一 vault · codex/GPT 副审接入)]]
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
- [[20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526]]
- [[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]]
- [[20_Members/marx/Drafts/睡醒看-Hermes 部署结果-20260526]]
- [[20_Members/marx/openclaw-workspace/README]] · [[20_Members/marx/hermes-workspace/README]]
- [[MCP-API-Hooks-CLI 概念关系图解]]

## 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-25 | 初稿:决策矩阵 + 部署里程碑 + 避坑清单(基于和 Claudian 的全局梳理对话) |
| 2026-05-26 | **OpenClaw + Hermes 双双完工**:阶段 1 + 2 勾打上 · 决策表全部落定(飞书替 Telegram,本机替 VPS,apiyi 替 Ollama) · 阶段 3 桥接 skill 留作下周观察后再决定 |
| 2026-05-29 | 新增姊妹页 [[20_Members/marx/AI 协作分工\|AI 协作分工]](codex/GPT 副审接入);"vault 数据保护"补"第三方 AI 只读 + 只建议、绝不写盘"一条 |
