---
type: personal-reference
tags:
  - 协作分工
  - ai-agent
  - claude-code
  - claudian
  - codex
  - 决策锚点
  - 治理
created: 2026-05-29
updated: 2026-05-29
aliases:
  - AI 协作分工
  - 协作分工
  - 多 agent 协作分工
  - 第三方接入分工
---

# AI 协作分工(多 agent 接入同一 vault)

> 写给以后的我和队友 —— 当"再接一个 AI 进 vault"时,先读本页定角色、定写盘权、定意见回流路径。
> 配套:[[20_Members/marx/工具栈 README|工具栈 README(决策锚点)]](讲"哪件事用哪个工具") · 本页讲"多个 AI 同时在场时谁能动手、意见怎么流"。

## 一句话结论

**codex / GPT 出意见 → marx 拍板 → 代码归 Claude Code、内容归 Claudian、Claudian 兼当汇聚路由。**
铁律:**vault 写盘只走 Claude 系(Claudian + Claude Code);codex / GPT 及一切第三方 AI 默认不写盘,只出意见。**

## 0. 先澄清术语(否则会跟工具栈 README 打架)

| 名字 | 是什么 | 入口 | 擅长 |
|---|---|---|---|
| **Claudian** | Obsidian 插件(id `realclaudian`)内驱动的 Claude | Obsidian 面板(实时对话) | 功能层:笔记内容、媒体生成、调 skill、PARA 判断、人在场的留白决策 |
| **Claude Code** | 同一个 Claude 的 CLI 入口 | 终端 | 代码层:多文件编辑、git、跑测试、脚本/skill 开发、终端命令 |

> [!important] 二者同源,是"一个 Claude 两入口"
> 共享同一份 [[CLAUDE.md]] + 同一套 `.claude/skills/` + 同样的治理规则。所以写盘边界、canon 保护、跨平台基线天然一致。
> [[20_Members/marx/工具栈 README|工具栈 README]] 里写的"Claude Code(Claudian 在 Obsidian 里跑)""**写操作只走 Claudian**",精神在本页升级为:**写盘只走 Claude 系**——无论从 CLI 入口还是 Obsidian 入口,都是同一个已知边界、可审计的 Claude;其余 AI(codex / GPT / OpenClaw / Hermes)一律不直接写盘。

## 1. 三方角色

| 角色 | 定位 | 能动手写 vault? | 干什么 | 不干什么 |
|---|---|---|---|---|
| **Claude Code**(CLI) | 代码层主力 | ✅(按 CLAUDE.md 治理) | 写/改 skills、agent、脚本、配置、git、跑测试、vault 工具开发 | 不替 marx 拍板治理类改动(仍走起草-review) |
| **Claudian**(Obsidian) | 功能层主力 + 汇聚路由中枢 | ✅(按 CLAUDE.md 治理) | 用 skills、生成内容/媒体、管理笔记、调 MCP;**汇聚各方意见、转述给 marx、按拍板结果分发** | 不亲自落代码层改动(转给 Claude Code) |
| **codex / GPT** | 副审(第二意见) | ❌ **永不写盘** | 代码 review、抓 bug、独立视角、给出建议 diff / 代码块 | 不动手执行、不直接改任何 vault 文件 |

> [!danger] codex / GPT 红线:对本 vault 只读 + 只建议,绝不动手
> **只允许两件事**:
> 1. **读** —— 读取 / 分析任意 vault 文件(用于理解上下文、做 review)。
> 2. **建议** —— 给出意见、建议 diff、代码块、review 结论,以文本形式交回。
>
> **一律禁止(无例外)**:
> - 对 vault 做任何 create / write / edit / rename / move / delete;
> - 调用任何写盘工具、MCP 写操作、文件系统写;
> - `git add` / `commit` / `push` / 改 git 状态;
> - 以任何间接方式(脚本、自动化、代他人执行)改动 vault。
>
> 它的输出永远是**"草稿和意见",不是"改动本身"**。任何落地都必须:**经 marx 拍板 → 由 Claude 系(Claudian / Claude Code)执行**。这条不因"它是开发工具""它很确定""只是小改"而松动。第三方 AI 与 vault 之间,**只有一条单向的只读 + 文本输出通道**。

> 旁路渠道 **OpenClaw / Hermes** 不在本页重点(它们是 IM / 后台 cron 通道,SOUL.md 已规定 **vault 只读**),写盘同样只走 Claude 系。详见 [[20_Members/marx/工具栈 README|工具栈 README]]。

## 2. 两条核心原则

1. **用 / 造 分离**:用 skills、产内容 = 功能层(Claudian);造 skills、改 vault 本身 = 代码层(Claude Code)。
2. **写盘单一可信入口**:只有 Claude 系能写 vault。第三方 AI 价值在"它不是 Claude"——拿来交叉验证、独立 review;一旦让它直接写盘,就既绕过代码主力把关,又脱离 CLAUDE.md 治理上下文,质量与安全都失控。

## 3. 执行回路(副审意见怎么落地)

```
codex / GPT 提意见
        │
        ▼
  Claudian 汇聚 + 转述给 marx   ← 路由中枢(单一对话入口)
        │
        ▼
     marx 拍板                  ← 决策权永远在人手里
        │
   ┌────┴─────────────┐
   ▼                  ▼
代码类             内容类
→ Claude Code 执行  → Claudian 执行
(测试/git/跨平台基线把关) (笔记/媒体/prompt)
```

**关键:副审意见"对象是什么,就流向谁",不统一灌给某一个执行者。**

| codex / GPT 意见的对象 | 谁执行 | 为什么 |
|---|---|---|
| 代码(skills / 脚本 / 配置 / vault 工具) | **Claude Code** | 代码主力,有 git / 测试 / 跨平台基线把关;且 Claudian 在 `.claude/skills/` 上是治理类默认禁止写,硬执行会撞规则墙 |
| 内容(笔记结构 / prompt / 文案 / 媒体) | **Claudian** | 功能层主力,有 vault 上下文 |
| 治理类(CLAUDE.md / SOUL.md / canon / 团队共享配置) | **谁都不自动执行** | 只能起草 → marx 拍板 → 由对应 Claude 入口执行(见 [[CLAUDE.md]] §治理三权分离) |

## 4. 边界协调(多 agent 同场的真实风险)

| 风险 | 防范 |
|---|---|
| **写冲突 / auto-commit 打包**(Obsidian Git 每 30min auto-commit 会把未提交改动打成无语义 backup) | **物理分区**:Claudian 主要动 `20_Members/`、`1-项目 Projects/`、笔记内容;Claude Code 主要动 `.claude/skills/`、脚本、配置。各管一摊,少踩同一批文件 |
| **治理流程被"开发工具"身份绕过** | 治理类改动对所有 agent 一视同仁——改 `.claude/skills/` 不论谁都走"起草 → review → Move",不因"是代码工具"就直接写 |
| **上下文割裂**(codex 读 `AGENTS.md`,不读 [[CLAUDE.md]];GPT-API 无 vault 上下文) | 真要让 codex 长期在场,需单独维护一份 `AGENTS.md`,把写盘边界 / canon 保护 / 跨平台基线 / 治理流程同步过去——这是持续成本,接入前先掂量 |
| **副审意见质量参差** | 意见一律先经 marx 拍板,再经 Claude 系把关落地,不"AI 说改就改" |

## 5. 第三方接入 checklist(以后再接任何 AI 照此走)

接入前逐条确认:

- [ ] **定角色**:主力执行 / 副审?**默认副审**(只出意见,不给写盘权)。
- [ ] **写盘权**:默认 ❌。要写,必须经 Claude 系(Claudian / Claude Code)落地,不开第二个直接写盘入口。
- [ ] **上下文同步**:把 [[CLAUDE.md]] 关键规则(写盘边界 / canon 保护 / 跨平台脚本基线 / 治理三权分离)翻译进该工具自己的配置文件(如 codex 的 `AGENTS.md`、OpenClaw/Hermes 的 `SOUL.md`)。
- [ ] **物理分区**:写明它能碰哪些目录(默认全 vault 只读)。
- [ ] **意见回流路径**:意见 → Claudian 汇聚 → marx 拍板 → Claude 系执行。
- [ ] **可审计**:它的产出要能追溯(git 记录 / 落 `20_Members/{用户}/` 留痕),不留黑箱写盘。
- [ ] **canon / lessons / 方法论银行**:任何第三方 AI 一律 ❌ 碰不得,见 [[CLAUDE.md]]。

## 6. 关联资料

- [[20_Members/marx/工具栈 README|工具栈 README(哪件事用哪个工具)]]
- [[CLAUDE.md|CLAUDE.md(写盘边界 / 治理三权分离 / 跨平台基线)]]
- [[20_Members/marx/attachments/三工具协作-20260525.excalidraw|三工具协作图(Claude Code / OpenClaw / Hermes)]]
- [[20_Members/marx/openclaw-workspace/SOUL.md|OpenClaw SOUL(vault 只读)]] · [[20_Members/marx/hermes-workspace/SOUL.md|Hermes SOUL(vault 只读)]]

## 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-29 | 初稿:与 Claudian 三轮敲定"用/造分离 + 写盘只走 Claude 系 + codex/GPT 只副审不动手"。固化执行回路(意见→拍板→分流执行)、边界协调、第三方接入 checklist。术语层与 [[20_Members/marx/工具栈 README\|工具栈 README]] 对齐(Claudian/Claude Code = 一个 Claude 两入口) · 加 `[!danger]` 红线 callout 钉死 codex/GPT 只读 + 只建议 |
