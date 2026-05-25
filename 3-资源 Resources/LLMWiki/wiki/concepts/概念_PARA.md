---
type: concept
tags:
  - 概念
  - para
  - 知识管理
  - 个人组织
  - tiago-forte
summary: Tiago Forte 提出的个人知识管理框架，按「行动力」分级把所有信息分成 Projects / Areas / Resources / Archive
sources:
  - raw/Obsidian-AI第二大脑.pdf
updated: 2026-05-20
---

# 概念 · PARA

## 定义

**PARA** 是 **Tiago Forte** 提出的个人知识管理框架，把所有信息按**行动力**分成四个维度：

| 字母 | 含义 | 行动力 | 例子 |
|---|---|---|---|
| **P**rojects | 项目 | **最需要行动**（有 deadline） | "6 月前完成简历改版" |
| **A**reas | 领域 | **持续关注**（无 deadline） | 健康、财务、家庭、职业发展 |
| **R**esources | 资源 | **备用参考** | 教程、读书笔记、技术参考 |
| **A**rchive | 归档 | **存档** | 已完成或不再活跃 |

## 核心思想

> PARA 的核心思想是**按"行动力"分级**：
> - **Projects** 最需要行动（有 deadline）
> - **Areas** 需要持续关注
> - **Resources** 是备用参考
> - **Archive** 是存档

## 在 [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian|Obsidian]] vault 中的目录结构

```
my-vault/
├── 1-Projects/   # 有明确截止日期的项目
├── 2-Areas/      # 持续关注的领域
├── 3-Resources/  # 感兴趣的主题资料
├── 4-Archive/    # 已完成/不再活跃的内容
├── daily/        # 每日笔记
└── CLAUDE.md     # AI 的操作手册
```

**前缀数字 1/2/3/4** 让文件树自然按行动力排序。

## 优缺点

| 优点 | 缺点 |
|---|---|
| 结构清晰，每条笔记的归属很明确 | **需要经常做"移动"操作**（项目完成 → 1-Projects 移到 4-Archive） |
| 按行动力分级符合自然思维 | 对小规模 vault 来说**有点重** |
| 与 GTD 等任务管理框架兼容 | 不过移动操作**可以交给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 自动完成** |

## 三种 [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian|Obsidian]] vault 模板对比

[[Obsidian-AI第二大脑]] §05 给出三种 vault 模板，**PARA 是其中之一**：

| 模板 | 适合 | 核心结构 |
|---|---|---|
| **A 极简型** | < 200 条笔记 / 新手 | daily/ + notes/ + projects/ + archive/ |
| **B PARA 型**（本概念）| 多项目多领域 | **1-Projects/ + 2-Areas/ + 3-Resources/ + 4-Archive/** |
| **C [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LLM_Wiki\|Karpathy Wiki]] 型** | 研究型 / 高度结构化 | raw/ + wiki/ + output/ + SCHEMA.md |

## [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 的实践

> 我自己的写作体系本质上就是 **PARA 的变体**，虽然我没有刻意按 PARA 来设计。
>
> **独立演化出几乎一样的结构**——说明 PARA 对应的是一种很自然的信息组织方式。
> —— [[Obsidian-AI第二大脑]]

## 与本 Vault 的关联

> [!important] 你的整个 Obsidian Vault 就是一个 PARA 实例
>
> 本 Vault 根目录结构：
> ```
> /Users/marx13738460375/Documents/Obsidian Vault/
> ├── 1-项目 Projects/      # P
> ├── 2-领域 Areas/         # A
> ├── 3-资源 Resources/     # R
> ├── 4-归档 Archives/      # A
> └── LLMWiki-Release-v1.0/   # 这是子项目（可看作 R 资源 / P 项目）
> ```
>
> **本 LLMWiki 子项目按 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LLM_Wiki]] 范式组织，**整个 Vault 按 PARA 框架组织。两种范式互补共存。

详见 [[主题_AI驱动的个人知识管理]]。

## 与 Karpathy LLM Wiki 的关系

| | PARA | LLM Wiki |
|---|---|---|
| 关注 | **个人事务的组织** | **AI 可用的知识库** |
| 维度 | 行动力（Projects ~ Archive） | 知识层级（raw → wiki → output） |
| 维护 | 主要人工 + AI 辅助 | **AI 主导维护** |
| 适合规模 | 任意 | < 40 万字最优 |

**两者不冲突，可以叠加**：在 PARA 的 Resources 区里放一个 LLM Wiki 子项目（就像本 Vault 在做的）。

## 文件夹管什么 vs 不管什么（PARA 时代的修正）

[[Obsidian-AI第二大脑]] §05 给出关键洞察：

> **文件夹应该管"生命周期"，不该管"主题分类"。**
>
> - 文件夹回答："这个东西处于什么阶段？"（进行中 / 完成 / 归档）→ **PARA 适合**
> - 标签回答："这个东西属于什么领域？"（#AI / #投资 / #健康）
> - 双链回答："这个概念和哪个概念有直接关系？"

**PARA 是文件夹层的最佳实践，但还需要标签和双链补全。**

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LLM_Wiki]] · 知识层级层的范式
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_第二大脑]] · PARA 是其落地框架
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] · PARA 中的 CLAUDE.md 模板

## 关联实体

- Tiago Forte · 提出者（《Building a Second Brain》作者）
- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] · 独立演化出 PARA 变体的实践者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]] · 实施容器

## 关联综述

- [[主题_AI驱动的个人知识管理]]

## 关联来源

- [[Obsidian-AI第二大脑]] · §05「设计你的 Vault 架构」

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_PARA|AI Digest · 概念_PARA]](从 AI Digest items 自动提取的反链)
