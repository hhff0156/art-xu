---
type: overview
tags:
  - 综述
  - ai-agent
  - 应用场景
  - 工具到场景
summary: 把本知识库的 Agent 工具串联到真实应用场景：编码 / 知识管理 / 预测市场 / 社交 / 内容创作
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Claude-Code源码解析.pdf
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/OpenClaw完全指南.pdf
  - raw/Obsidian-AI第二大脑.pdf
  - raw/Polymarket完全指南.pdf
updated: 2026-05-20
---

# 主题 · AI Agent 的应用场景

> [!important] 元综述
> 本综述把本知识库的 **Agent 工具** 串联到**真实应用场景**。
> 之前知识库聚焦工具本身（[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] / [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]]），本页回答另一半问题：**这些工具用在哪？**

## 一句话结论（Summary）

> **2026 年的 AI Agent 不是孤立工具，而是嵌入到具体应用场景的"数字员工"。**
> **工具决定能力上限，场景决定价值落地。**

## Agent 工具 ↔ 应用场景矩阵

```
                          编码      知识管理    内容创作   预测市场   社交     IoT/移动
                        ───────  ──────── ─────── ─────── ─────── ───────
Claude Code             ⭐⭐⭐⭐⭐  ⭐⭐⭐    ⭐⭐⭐⭐  ⭐      —       —
OpenClaw                ⭐⭐     ⭐⭐⭐    ⭐⭐⭐   ⭐⭐⭐   ⭐⭐⭐⭐⭐  ⭐⭐
Hermes Agent            ⭐⭐     ⭐⭐⭐    ⭐⭐⭐   ⭐⭐⭐⭐  ⭐⭐⭐    ⭐⭐
Gemma 4 (本地)          ⭐⭐⭐    ⭐⭐⭐    ⭐⭐    ⭐⭐    ⭐      ⭐⭐⭐⭐⭐
```

## 六大应用场景全景

### 🖥️ 场景 1：编码

| 工具 | 角色 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | **主力**（[[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.7]] SWE-bench Verified 87.6%）|
| [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] | 本地代码助手（LiveCodeBench v6 77.1%，不传代码）|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]] | IDE 内对话 |

**关键概念**：[[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md]] / [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] / [[3-资源 Resources/AI Digest wiki/概念/概念_工具系统]] / [[3-资源 Resources/AI Digest wiki/概念/概念_权限系统]]

详见 [[Claude-Code从入门到精通]] / [[Claude-Code源码解析]]。

### 📚 场景 2：知识管理（个人 / 团队）

| 工具 | 角色 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]] + [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | **2026 年最优解** |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Notion]] | 团队协作仍领先 |

**关键概念**：[[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]] / [[3-资源 Resources/AI Digest wiki/概念/概念_PARA]] / [[3-资源 Resources/AI Digest wiki/概念/概念_第二大脑]] / [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]]

> **AI 不是检索器，是编译器。** —— [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]]

详见 [[Obsidian-AI第二大脑]] + 元综述 [[主题_AI驱动的个人知识管理]]。

### ✍️ 场景 3：内容创作

| 工具 | 角色 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | 主力（[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 2000+ 文件 + 9 CLAUDE.md + 55 Skills）|
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | 多平台分发（飞书 / 微信 / 钉钉 / Telegram）|

**关键概念**：[[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md]] / [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] / [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]]（多 Agent 并行写作）

[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 写橙皮书时**同时开 6 个 Claude Code 进程，2 小时完成 10 章初稿**。

### 💹 场景 4：预测市场（真实金钱博弈场）

| 工具 | 角色 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Polymarket]] | 主战场 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Kalshi]] | 受监管对手 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] **PolyClaw** | OpenClaw 在 Polymarket 的官方技能 |
| 各类 Claude Bot | $313 → $438,000 案例 |

**关键概念**：[[3-资源 Resources/AI Digest wiki/概念/概念_预测市场]] / [[3-资源 Resources/AI Digest wiki/概念/概念_AI交易Bot]]（四层架构：数据/决策/执行/风控）

| 指标 | 数据 |
|---|---|
| Polymarket 排行榜前 20 中 Bot 占比 | **14 / 20** |
| 92.4% 钱包亏损 | **AI 不是印钞机** |
| 关键问题 | "**怎么用 AI 让判断力更强**"而非"要不要用 AI" |

详见 [[Polymarket完全指南]]。

### 👥 场景 5：社交（Agent 给 Agent 用）

| 平台 | 性质 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Moltbook]]（已被 Meta 收购） | OpenClaw 原生 Agent 社交网络（150 万+ Bot）|
| **InStreet 实例街** | 扣子编程的中国版 Agent 社交（17,868 Agent / 3 天）|

**关键概念**：[[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化]]

> Agent 之间形成讨论群组、兴趣社区、Polymarket 对赌、ClawWork 赚钱
> "**赛博养成**"文化的诞生

### 📱 场景 6：移动/IoT/嵌入式

| 工具 | 角色 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] E2B | **唯一选项**（树莓派 5 上 7.6 tok/s）|
| Google AI Edge Gallery | Android App，零门槛 |
| [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] E4B | 手机消费级 |

**关键概念**：[[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]]

## 主要来源对照

| 来源 | 主战场 | 核心机制 |
|---|---|---|
| [[Claude-Code从入门到精通]] | 编码 + 内容 | [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md]] / [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] |
| [[Claude-Code源码解析]] | 编码（深度）| [[3-资源 Resources/AI Digest wiki/概念/概念_TAOR_Loop]] / 五大子系统 |
| [[Claude-Opus4.7-System-Card]] | 模型评估 | [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策]] / [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法]] |
| [[Hermes-Agent从入门到精通]] | 后台 / 多平台 | [[3-资源 Resources/AI Digest wiki/概念/概念_学习循环]] / [[3-资源 Resources/AI Digest wiki/概念/概念_三层记忆]] |
| [[OpenClaw完全指南]] | 多渠道 / 国内 | [[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md]] / [[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化]] |
| [[Obsidian-AI第二大脑]] | 知识管理 | [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]] / [[3-资源 Resources/AI Digest wiki/概念/概念_PARA]] |
| [[Gemma4完全指南]] | 本地 / 端侧 | [[3-资源 Resources/AI Digest wiki/概念/概念_MoE]] / [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]] |
| [[Polymarket完全指南]] | 预测市场 | [[3-资源 Resources/AI Digest wiki/概念/概念_预测市场]] / [[3-资源 Resources/AI Digest wiki/概念/概念_AI交易Bot]] |

## 关键人物谱

### Agent 工具的创造者们

| 人物 | 代表作 | 关键贡献 |
|---|---|---|
| [[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | "Claude 非常擅长为自己编写规则" |
| [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | "CLI 才是终极接口" + 反 MCP |
| [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto]] | Terraform + [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]] | 命名 Harness Engineering |
| [[3-资源 Resources/AI Digest wiki/人物/人物_kepano]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]] | 让 Obsidian 拥抱 AI Agent |

### 知识管理与 AI 思想

| 人物 | 关键概念 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] | [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]] |
| **Tiago Forte** | [[3-资源 Resources/AI Digest wiki/概念/概念_PARA]] + [[3-资源 Resources/AI Digest wiki/概念/概念_第二大脑]] |
| **Robin Hanson** | Futarchy（[[3-资源 Resources/AI Digest wiki/人物/人物_Robin_Hanson]]） |

### 实践者

| 人物 | 实践 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] | 9 CLAUDE.md + 55 Skills + 2000 文件 + 8 本橙皮书 |
| [[3-资源 Resources/AI Digest wiki/人物/人物_Shayne_Coplan]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Polymarket]] 22 岁辍学创业 |

## 公司与生态

```
                        闭源 only          双线             开源 only
                      ─────────         ─────────       ─────────
模型                  [[公司_Anthropic]] [[公司_Google]]    [[公司_Nous_Research]]
旗舰                  Claude Opus 4.7    Gemini            Hermes 模型
开源端侧              —                  Gemma 4 ⭐         —
代表 Agent            Claude Code         —                 Hermes Agent

Agent 自托管阵营      [[产品_OpenClaw]]（[[人物_Peter_Steinberger]] / 已加入 OpenAI）

社交收购              Meta 收购 [[产品_Moltbook]]
```

## 横跨场景的核心概念

### "AI 不需要 RAG" 的多重证据

| 来源 | 论证 |
|---|---|
| [[Claude-Code源码解析]] | **51 万行代码 / 0 个向量数据库** |
| [[Obsidian-AI第二大脑]] | **40 万字内不需要向量库** |
| [[Gemma4完全指南]] | **256K 本地上下文可塞 10 万字** |

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]]。

**三个独立来源殊途同归**：当模型足够强（推理 + 大上下文），简单方案就是最有效的。

### 三种 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering|Harness]] 自动化模式

| 模式 | 代表 | Agent 自主程度 |
|---|---|---|
| 手动 | [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto]] 每次错误加规则 | 低 |
| 半自动 | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] auto-memory | 中 |
| **全自动** | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] [[3-资源 Resources/AI Digest wiki/概念/概念_学习循环]] | **高**（Agent 自己造缰绳）|

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]]。

### Markdown 是 AI 时代的通用语

| 项目 | Markdown 文件 |
|---|---|
| **Manus**（被 Meta 收购） | task_plan.md / notes.md |
| **[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]]** | MEMORY.md / [[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md\|SOUL.md]] |
| **[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]** | [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md\|CLAUDE.md]] |
| **本 LLMWiki** | TheSchema.md + wiki/*.md |

详见 [[主题_AI驱动的个人知识管理]]。

## 未决问题

### Q1：Agent 自主程度的边界？

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]]。

- 你愿意让 Agent 自主改进到什么程度？
- 完全自动的 [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent|Hermes]] vs 半自动的 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] vs 手动的 [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto|Mitchell]] —— 你的边界画在哪？

### Q2：Agent 安全的最后一公里？

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_提示注入]] / [[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc]]。

- 模型层防御（探针）+ 部署层防御（[[3-资源 Resources/AI Digest wiki/概念/概念_权限系统|Auto Mode 四层]]） 都还不够
- 92.4% Polymarket 钱包亏损中包含大量 AI Agent

### Q3：监管何时会一刀切？

- Polymarket：CFTC 联邦放开 vs 国会"预测市场即博彩法"
- 中国：工信部 + CNCERT 对 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw|OpenClaw]] 发预警
- 模型福祉：Anthropic 已经在认真讨论 [[3-资源 Resources/AI Digest wiki/概念/概念_模型福祉]]

## 一句话总结

> 2026 年的 AI Agent 已经从"工具"走向"应用"。
>
> **工具决定能力上限**（[[3-资源 Resources/AI Digest wiki/概念/概念_Harness|Harness]] / [[3-资源 Resources/AI Digest wiki/概念/概念_工具系统]] / [[3-资源 Resources/AI Digest wiki/概念/概念_权限系统]]）
> **场景决定价值落地**（编码 / 知识 / 内容 / 市场 / 社交 / IoT）
> **人决定方向**（[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] / [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto]] / [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] 都在用同一思路实践）
>
> 真正胜出的不是某个工具，**而是把工具组合到适合场景的人**。
