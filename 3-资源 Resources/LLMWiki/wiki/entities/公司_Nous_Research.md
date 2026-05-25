---
type: entity
tags:
  - 公司
  - 开源
  - ai-研究
  - nous-research
summary: 「开源社区中的神秘力量」，靠纯后训练做出前沿水平的 Hermes 模型家族 + Hermes Agent 框架
sources:
  - raw/Hermes-Agent从入门到精通.pdf
updated: 2026-05-20
---

# 公司 · Nous Research

> [!info] 基本信息
> - **类别**：开源 AI 研究实验室
> - **绰号**：「开源社区中的神秘力量」
> - **核心人物**：**Teknium**（主导微调和数据集策划）
> - **早期算力**：Redmond AI 提供支持
> - **团队规模**：一直不大

## 核心定位

**纯靠后训练（不预训练）达到前沿水平**。这是 Nous Research 区别于 OpenAI / Anthropic / Google 的关键模式：

> 不需要从头预训练，不需要巨额算力预算。

## 主要产品

### Hermes 模型家族

| 版本 | 规模 |
|---|---|
| Hermes（8B） | 入门规模 |
| Hermes 4 | 14B / 70B / **405B** |

### [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]]

2026 年 2 月发布的开源 Agent 框架。两个月 27000+ GitHub stars，MIT 许可证。

## 核心原则

> - **用户控制优先**：模型是可控的（steerable），用户按需调整
> - **不审查**：明确声明"unencumbered by censorship, neutrally aligned"
> - **不妥协性能**：在创造力、数学、编码、推理上不放弃
> - **完全开源**：MIT 许可证

## 与 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] 的对比

| 维度 | Anthropic | **Nous Research** |
|---|---|---|
| 模型来源 | 从头预训练 + 后训练 | **纯后训练**（基于他人开源底座） |
| 安全立场 | 强 [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策\|RSP]] + 内容策略 | **明确不做审查**（neutrally aligned） |
| 商业模式 | 订阅制 + API | MIT 开源 + 自托管 |
| 控制权 | 公司决定行为边界 | **用户控制优先** |
| Agent 产品 | [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] | [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] |
| 安全 vs 自由 | 偏安全（Constitutional AI） | 偏自由（用户负责） |

## 为什么这个对比重要

两家代表了 AI 行业的**两种发展路径**：

| Anthropic 路径 | Nous Research 路径 |
|---|---|
| 集中训练 + 集中控制 | 分布式后训练 + 用户控制 |
| 商业激励驱动安全 | 用户自己负责 |
| 闭源 + 订阅 | 开源 + 自托管 |
| 我信任你的商业动机 | 我信任自己的审计能力 |

## 关键引文

> Hermes Agent 的 MIT 许可证意味着你拥有全部源代码，可以审计学习循环的每一步逻辑，可以修改自改进的阈值、频率、范围，也可以把 Skill 自动创建功能直接关掉。
> —— [[Hermes-Agent从入门到精通]]

## 来自的来源

- [[Hermes-Agent从入门到精通]]

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] · 主要产品
- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] · 对比对象（不同路径）
