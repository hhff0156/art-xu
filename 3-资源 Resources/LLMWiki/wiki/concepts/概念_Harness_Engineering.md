---
type: concept
tags:
  - 概念
  - harness-engineering
  - 方法论
  - ai-工程
summary: 围绕 LLM 构建运行环境的工程学科，包含工具、权限、记忆、上下文、多 Agent 等多层，Prompt Engineering 是其子集
sources:
  - raw/Claude-Code源码解析.pdf
  - raw/Hermes-Agent从入门到精通.pdf
updated: 2026-05-20
---

# 概念 · Harness Engineering

## 定义

**Harness Engineering** 是 2026 年正在成形的一门工程学科。它关注的不是 LLM 本身，而是**围绕 LLM 构建的整个运行环境**：工具调用、权限控制、记忆管理、上下文压缩、安全护栏、多 Agent 协调 —— 让 AI 从"能力强但不可预测"变成"稳定可靠能交付"的所有工程组件。

> [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 的源码，是目前为止最完整的一份 **Harness Engineering 教材**。
> —— [[Claude-Code源码解析]]

## 60 / 40 法则

> Claude Code 好用，**60% 靠模型能力，40% 靠 harness 工程**。

| | 含义 |
|---|---|
| **60% 模型** | 选对底层模型比什么都重要 |
| **40% Harness** | 同样的模型套上不同的 harness 就是完全不同的产品 |

**两者缺一不可。**

> 市面上那么多 AI 编程工具，底层都在调 Claude 或 GPT 的 API，使用体验却天差地别。**差异不在模型，在 harness。**

## Harness 的层级结构

| 层 | 关注点 | 本知识库对应概念 |
|---|---|---|
| **Prompt** | 模型的角色、行为规范、输出格式 | (System Prompt 工程，待补) |
| **Tools** | 模型能做什么操作 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]] |
| **Permissions** | 哪些操作需要审批、怎么分级、怎么熔断 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]] |
| **Memory** | 持久化什么、忘记什么、怎么召回 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_记忆系统]] |
| **Context** | 怎么压缩、保留什么、丢弃什么 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理]] |
| **Multi-Agent** | 组织结构、通信、隔离、冲突解决 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] |

## Prompt Engineering ⊂ Harness Engineering

> 大多数人只关注第一层 Prompt，但 [[Claude-Code源码解析]] 的源码证明，其他五层同样决定产品体验。

### 类比

> **Prompt Engineering 像写菜谱，Harness Engineering 像开餐厅。**
>
> 菜谱决定一道菜好不好吃，但餐厅的体验远不止菜谱：采购、厨房动线、服务流程、卫生管理、成本控制，每个环节都影响最终体验。一个只有好菜谱的餐厅开不下去，一个只有好 prompt 的 AI 产品也一样。

## 十条设计原则

| # | 原则 | 对应 Claude Code 实践 |
|---|---|---|
| 1 | **简单组件 + 智能大脑 > 全链路复杂** | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG\|grep 打败 RAG]]、纯文本记忆 |
| 2 | **安全是信任的基础，不是限制** | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]] 四层审查 + 熔断 |
| 3 | **记住偏好，忘记事实** | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_记忆系统]] 只记偏好 |
| 4 | **压缩是有损的，要设计损失什么** | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理]] 9 段式 |
| 5 | **工具是能力的边界** | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]] 所有操作经工具 |
| 6 | **多 Agent 需要组织设计** | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] Team/Leader/Teammate |
| 7 | **Feature Flags 管演进** | 44 个 flags，可秒级回退 |
| 8 | **内部和外部应该是同一个产品** | Anthropic 内部用 Claude Code |
| 9 | **缓存策略直接影响成本** | System prompt 静/动分界 + Deferred Tools |
| 10 | **60/40 法则** | 模型 60% + Harness 40% |

## 决策检查清单

设计 AI 产品或 Agent 时，在每个设计节点问自己：

| 设计节点 | Claude Code 的选择 | 问自己 |
|---|---|---|
| 搜索/检索 | grep，不用 RAG | LLM 的理解力能否补偿简单检索？ |
| 持久化 | 纯文本文件 | 用最简单的存储方案，瓶颈在哪？ |
| 记忆 | 只记偏好 | 这个信息变化快还是慢？快的不记 |
| 安全 | 四层审查 + 熔断 | 用户需要多少信任才愿意给 AI 这个权限？ |
| 上下文 | 9 段式结构化压缩 | 压缩时哪些信息**绝对不能丢**？ |
| 多 Agent | Team + worktree 隔离 | Agent 之间需要隔离还是共享？冲突怎么解决？ |
| 成本 | prompt 缓存 + 延迟加载 | prompt 的哪些部分跨请求不变？ |
| 演进 | 44 个 feature flags | 新功能出问题，能秒级回退吗？ |

## 案例研究：从零构建 AI 编程工具

| 决策 | 直觉 | Claude Code 的选择 | 思维模型 |
|---|---|---|---|
| **代码检索** | RAG + 向量数据库 | grep | 把复杂度放在模型端，工具尽可能简单 |
| **要不要做权限系统** | 以后再做 | **第一天就做** | 权限不是限制 AI 的枷锁，而是释放 AI 能力的前提 |
| **记忆系统记什么** | 越多越好 | 只记偏好 | 持久化变化慢的，实时获取变化快的 |

**三个反直觉选择，同一个思维模型：简单组件 + 强大模型 > 复杂组件 + 任何模型。**

## 开放问题

| 问题 | 当前观察 |
|---|---|
| Harness 会被模型能力升级淘汰吗？ | **不会**。权限控制是产品需求不是模型缺陷；上下文窗口总有限；多 Agent 是结构问题 |
| 会出现开源 Harness 框架吗？ | **可能但难统一**。Harness 与具体产品形态强耦合，编程工具和客服机器人的 Harness 差异太大 |
| 每个 AI 应用都要做 Harness 吗？ | 涉及工具调用、状态管理、用户交互、长期记忆任一项，**就在做 Harness Engineering，只是可能还没意识到** |

## 命名起源（[[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto]]）

[[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto|Mitchell Hashimoto]]（HashiCorp 联合创始人、Terraform 创造者）是第一个**给这件事命名**的人。

他给 Ghostty（终端模拟器）搭建 AI 工作流时，**配置文件里的每一行都对应 agent 过去犯过的一次错**。文件是活的，一直在长。

> LangChain 团队做过一个实验：用同一个模型（GPT-5.2-Codex），**只调整周围的"缰绳"配置**，成绩从 52.8% 涨到 66.5%，排名从 Top 30 跳到 Top 5。**模型一行没改。**

## 三种实践方式（按自动化程度）

| 模式 | 实现者 | 例子 | 自动化程度 |
|---|---|---|---|
| **手动 Harness** | 人 | [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto\|Mitchell]] 每次 Agent 犯错加一条 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md\|CLAUDE.md]] 规则 | 完全靠人 |
| **半自动 Harness** | 人 + Agent | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 的 auto-memory + CLAUDE.md | 部分自动 |
| **全自动 Harness** | Agent | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] 的[[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环\|学习循环]] —— **Agent 自己造缰绳** | 完全自动 |

详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_In_On_Out_of_the_Loop]]。

## 产品化的趋势

> Hermes 是第一个**出厂就带缰绳**的 Agent。而且**缰绳会自己长大**。

这标志着 Harness Engineering 从**方法论**走向**产品**：

| 阶段 | 代表 |
|---|---|
| 概念提出（2026 初） | Mitchell Hashimoto / LangChain 实验 |
| 方法论沉淀 | [[Claude-Code源码解析]] · Ch12 + 《Harness Engineering》橙皮书 |
| **产品化** | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]]（2026-02 发布） |

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]] · Claude Code 用户侧的 Harness 生态
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环]] · Harness 的自动化版本
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_In_On_Out_of_the_Loop]] · 自动化的边界
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_记忆系统]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_TAOR_Loop]]

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto]] · 命名者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] · 第一个产品化实现

## 关联来源

- [[Claude-Code源码解析]] · Ch12 整章方法论
- [[Hermes-Agent从入门到精通]] · §01 / §03 / §17（产品化视角）

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering|AI Digest · 概念_Harness_Engineering]](从 AI Digest items 自动提取的反链)
