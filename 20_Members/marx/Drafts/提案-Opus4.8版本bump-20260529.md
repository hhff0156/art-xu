---
tags: [提案, 模型版本, gate2, 治理]
created: 2026-05-29
status: vault源已改 · 待部署+冒烟(Step3-5,marx 在服务器做)
作者: claudian(起草) → marx(执行)
placeholder_links: true
---

# 提案 · Opus 4.7 → 4.8 全局版本 bump

> 范围已确认:**只改行为焊点**(不动工作台别名、不刷 LLMWiki、不做能力优化评估)。
> 落地方式已确认:**起草到 Drafts → marx review 后自己 Edit + 部署 + commit**。治理文件 claudian 不代改。

## 1. 背景

Claude Opus 升到 4.8。全局只读审计后,真正写死 `claude-opus-4-7` / 描述为 "Opus 4.7" 的**功能性焊点只有两个文件**;工作台(超模态/skills-frontend)走别名 `opus`,随 host CLI 自动跟随,**不在本提案改动范围**。

## 2. 唯一关键焊点:`score_mcp.py` 的 PANEL

`3-资源 Resources/平台层-审稿系统-Hermes/Hermes成稿打分层/server/score_mcp.py`

⚠️ **这一个 PANEL 同时喂两个系统**:gate2 成稿打分(`score_draft`)+ skill 进化委员会(`improve_skill`)。改它 = 两个系统的 Opus 评委一起换。

## 3. 精确改动清单(共 2 文件 · 5 行 · 只动 Opus,GPT/Gemini 不碰)

### A. `score_mcp.py`(4 行)

**L13**(docstring 描述):
```
- 三模型(Opus 4.7 / GPT-5.5 / Gemini 3.1 Pro)经 apiyi 单 key 并行调用、各打各的、不聚合。
```
→ `Opus 4.7` 改 `Opus 4.8`

**L36**(PANEL 本体 —— ⚠️ 这一行有 **2 处** `4-7`:模型 ID + 注释):
```
    ("Opus",   "claude-opus-4-7"),       # 注:opus-4-7 经 Bedrock,不接受 temperature
```
→
```
    ("Opus",   "claude-opus-4-8"),       # 注:opus-4-8 经 Bedrock,不接受 temperature
```
（保持原有对齐空格;`gpt-5.5`、`gemini-3.1-pro-preview` 两行**不动**）

**L111**(注释):
```
    # 不传 temperature:opus-4-7 等经 Bedrock 的模型会因该参数 400
```
→ `opus-4-7` 改 `opus-4-8`

**L156**(score_draft docstring):
```
    """三模型(Opus 4.7 / GPT-5.5 / Gemini 3.1 Pro)各自独立按 rubric 给一篇小说成稿打分。
```
→ `Opus 4.7` 改 `Opus 4.8`

### B. `CLAUDE.md`(1 行 · 属治理类,改前走确认流程)

**L78**:
```
...三模型 **Opus 4.7 / GPT-5.5 / Gemini 3.1 Pro** 经 apiyi 各自独立按统一 rubric 打分...
```
→ `Opus 4.7` 改 `Opus 4.8`(仅此一处;同段其余不动)

> 注:CLAUDE.md 规则 4 自己写"模型版本不焊死,以 apiyi 当前最强推理档为准"。仅当 4.8 确实是 apiyi 当前最强 Opus 推理档时,本 bump 才合规——否则按规则该保持现状。

## 4. ⛔ 前置阻塞项(Step 0,必须先做)

**`claude-opus-4-8` 是按命名规律推的,未经验证。** apiyi 是代理,真实 slug 可能是 `claude-opus-4-8` / 带日期戳 / 走 Bedrock 的另一种 ID。**填错 → 三模型评委会直接 400 → 全队 gate2 与 skill 进化打分全挂。**

执行前先核确切 ID,二选一:
- 在握 apiyi key 的服务器上:`curl -s https://api.apiyi.com/v1/models -H "Authorization: Bearer $APIYI_KEY"` 查列表里 Opus 4.8 的确切 `id`;
- 或 apiyi 控制台/文档查模型清单。

把第 3 节所有 `claude-opus-4-8` / `opus-4-8` 替换成核实到的**真实字符串**(若带日期戳如 `claude-opus-4-8-2026xxxx`,以真实为准)。

## 5. 执行 checklist(marx)

- [x] **Step 0** 核 apiyi 的 Opus 4.8 确切 model ID —— marx 已核实 = `claude-opus-4-8`(2026-05-29)
- [x] **Step 1** Edit `score_mcp.py` 4 处(§3.A)—— claudian 已改,grep 验证零 4.7 残留
- [x] **Step 2** Edit `CLAUDE.md` L78(§3.B)—— claudian 已改(marx 本会话授权)
- [ ] **Step 3** 把改后的 `score_mcp.py` **部署到服务器 `mcp.swgn100k.com`**（改 vault 源不自动生效,见 SOP）
- [ ] **Step 4** 验证:`health` 探活 + 跑一次 `score_draft` 冒烟,确认三份 scorecard 都回来、Opus 那份 `ok:true`
- [ ] **Step 5** `git commit`(谁改谁 commit,记操作者)

部署与调用细节 → [[平台层-MCP操作SOP]];系统 → [[审稿系统-Hermes]]。

## 6. 回滚

任一步出错(尤其 Step 4 Opus 报 400):把 5 处 `4-8` 改回 `4-7` → 重新部署 → 重跑 health。git 层 `git revert` 亦可。

## 7. 影响范围 / 不在本提案内

| 影响 | 说明 |
|---|---|
| ✅ gate2 成稿打分 | Opus 评委换 4.8 |
| ✅ skill 进化委员会 | 同一 PANEL,Opus 评委换 4.8 |
| ❌ 超模态/skills-frontend 工作台 | 别名 `opus`,host 更新 CLI 即跟随,无需改码 |
| ❌ LLMWiki 知识库 | 本轮范围外(选了"只改行为焊点") |
| ❌ 插件 bundle `claude-opus-4-6` | 编译产物,随插件更新 |

## 8. 已知可优化项(本轮不做,记着)

PANEL 现在硬写模型 ID,与"不焊死"原则有张力。未来"能力优化"轮可把 PANEL 的 Opus 档改成读环境变量/别名,以后换版不动代码、不重部署。本轮按你的选择**不做**,留档于此。
