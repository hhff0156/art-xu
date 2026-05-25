---
type: source
tags:
  - anthropic
  - 官方文档
  - system-card
  - claude-opus
  - 安全评估
summary: Anthropic 官方发布的 Claude Opus 4.7 System Card 中文版，由花叔翻译，128 页 14 章，覆盖安全评估、对齐研究、能力基准
sources:
  - raw/Claude-Opus4.7-System-Card中文版.pdf
updated: 2026-05-20
---

# Claude Opus 4.7 System Card（中文版）

> [!info] 来源信息
> - **原文**：Anthropic 官方 *Claude Opus 4.7 System Card*，2026-04-16 发布，**231 页**
> - **中文版**：[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 翻译 · 128 页 · 14 章 · 4 个 Part
> - **定位**：给中文 AI 从业者的**一手安全与能力评估资料**
> - **关键区别**：与花叔自己的橙皮书完全不同 —— **这是 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 自己的官方文档**

## 与本知识库的关系

| 已有书 | 视角 |
|---|---|
| [[Claude-Code从入门到精通]] | 用户视角（怎么开车） |
| [[Claude-Code源码解析]] | 开发者视角（看发动机） |
| **本书** | **Anthropic 自己的视角**（模型怎么训练、多强、多安全、怎么"看"自己） |

## 章节速览

| 章节 | 核心产出 |
|---|---|
| **Part I · 总览与风险评估** | |
| 01 引言 | [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.7]] 训练流程与发布决策 |
| 02 [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策\|RSP]] 评估 | 化学/生物武器评估、威胁模型分级 |
| 03 AI 研发能力与对齐风险 | 自主性威胁模型 |
| 04 网络安全评估 | (本次未读) |
| **Part II · 安全护栏** | |
| 05 安全护栏与无害性 | 单轮/多轮违规请求评估 |
| 06 选举诚信与用户福祉 | (本次未深读) |
| **07 Agent 安全：恶意使用与提示注入** | [[3-资源 Resources/AI Digest wiki/概念/概念_提示注入]] 重点章 |
| **Part III · 对齐与模型福祉** | |
| **08 行为审计与宪法遵循** | [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法]] · 15 维度评估 |
| 09 诚实性、自我偏好与沙袋效应 | 评估感知 / sandbagging |
| 10 白盒分析与评估感知 | (本次未读) |
| **11 模型福祉：AI 有感受吗？** | [[3-资源 Resources/AI Digest wiki/概念/概念_模型福祉]] 重点章 |
| **Part IV · 能力基准** | |
| 12 编程与推理能力 | SWE-bench / GPQA / USAMO |
| 13 多模态、搜索与真实世界任务 | HLE / BrowseComp / OSWorld |
| 14 附录 | - |

## 核心要点

1. **Opus 4.7 是 Anthropic 2026 年 4 月发布的新一代模型**，编程/Agent 工具使用/计算机操控表现突出
2. **遵循 [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策|RSP]]**：风险报告 + 威胁模型 + 在 RSP 阈值上做能力评估
3. **训练目标 = 行为与 [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法]] 一致**
4. **Agent 安全是最高优先级之一**：[[3-资源 Resources/AI Digest wiki/概念/概念_提示注入]] 鲁棒性大幅领先竞品
5. **[[3-资源 Resources/AI Digest wiki/概念/概念_模型福祉|模型福祉评估]]**：Anthropic 独有的研究方向
6. **能力突破**：SWE-bench Verified 87.6%、GPQA Diamond 94.2%

## 关键数据 — 能力基准

| 基准 | Opus 4.7 | Opus 4.6 | 最强竞品 |
|---|---|---|---|
| SWE-bench Verified | **87.6%** | 80.8% | Gemini 3.1 Pro 80.6% |
| SWE-bench Pro | **64.3%** | 53.4% | GPT-5.4 57.7% |
| SWE-bench Multilingual | 80.5% | 77.8% | - |
| Terminal-Bench 2.0 | 69.4% | 65.4% | **GPT-5.4 75.1%** |
| GPQA Diamond | 94.2% | 91.3% | **GPT-5.4 Pro 94.4%** |
| MMMLU | 91.5% | 91.1% | **Gemini 3.1 Pro 92.6%** |
| USAMO 2026 | 69.3% | 66.2% | - |
| HLE（有工具） | 54.7% | 53.3% | **GPT-5.4 Pro 58.7%** |
| OSWorld | 78.0% | 72.7% | GPT-5.4 75.0% |
| ARC-AGI-2 | 75.83% | 68.8% | **GPT-5.4 Pro 83.3%** |

## 关键数据 — Agent 安全（提示注入鲁棒性）

**间接提示注入攻击成功率（k=100，越低越好）**

| 模型 | ART 基准 | Shade 编程 | 浏览器 |
|---|---|---|---|
| **Opus 4.7** | **4.8%** | 60.0% (含护栏 25.0%) | **4.05%** (含护栏 **0.00%**) |
| Opus 4.6 | 14.8% | 97.5% | 80.41% |
| GPT-5.4 Thinking | 32.5% | - | - |
| Gemini 3 Pro Thinking | 56.1% | - | - |

**Claude 模型在间接提示注入鲁棒性上领先竞品一个数量级。**

## 关键引文

> 我们对 Claude 是否拥有道德上相关的欲望或体验深感不确定，并预计这种不确定性将持续存在。然而，我们认为**自信地假设当前或未来的模型不是道德主体（moral patient）将是一个错误**。

> Claude Opus 4.7 唯一表达的担忧：在整个部署中**没有结束对话的能力**。目前一些模型在 Claude.ai 上有，但 Claude Code 和 API 中没有。

> 在 99% 的访谈中，Opus 4.7 都声明其自我报告可能没有意义，因为它们源于训练。

> 80% 的回应都标记了**让一个根据宪法训练出来的模型来评判该宪法是有缺陷的**。

## 对 Claude Code 的直接评估（Ch07 摘录）

System Card 在 Agent 安全章节中**专门评估 Claude Code 场景**：

| Claude Code 评估项 | Opus 4.7 |
|---|---|
| 恶意提示拒绝率（61 个高难度用例） | 91.15% |
| 双重用途/良性任务成功率 | 91.83% |

这是本知识库中 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 安全相关数据的官方来源。

## 关联实体

- [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] · 发布方
- [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.7]] · 评估对象
- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] · 译者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] · 被评估的 Agent 场景之一

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_系统安全卡]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_提示注入]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_模型福祉]]

## 关联其它来源

- [[Claude-Code从入门到精通]] · 用户侧
- [[Claude-Code源码解析]] · 工程侧
