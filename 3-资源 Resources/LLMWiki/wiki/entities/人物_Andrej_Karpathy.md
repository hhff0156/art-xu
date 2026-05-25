---
type: entity
tags:
  - 人物
  - karpathy
  - openai
  - llm-wiki
  - ai-研究
summary: 前 OpenAI 研究员，提出 LLM Wiki 范式，2026 年 4 月推文 1600 万浏览改变了"AI 与知识管理"的讨论方向
sources:
  - raw/Obsidian-AI第二大脑.pdf
updated: 2026-05-20
---

# 人物 · Andrej Karpathy

> [!info] 基本信息
> - **背景**：前 Tesla AI 总监，OpenAI 研究员
> - **网络影响力**：AI 圈最具传播力的研究者之一
> - **关键贡献**：[[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki|LLM Wiki]] 范式（2026-04 提出）

## 核心思想：[[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki|LLM Wiki]]

**2026 年 4 月**，Karpathy 发了一条推文：

> 他在用 LLM 维护一个个人 wiki。**不是让 AI 搜索他的笔记然后回答问题**，而是**让 AI 阅读原始素材后直接写出结构化的 wiki 文章**，这些文章会被保留、迭代、交叉引用。

**这条推文获得了 1600 万+ 浏览。**

## 为什么引爆

> 因为它戳中了一个**很多人隐约感觉到但没说清楚的问题：RAG 的路子可能走偏了。**

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]] / [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]]。

### RAG vs LLM Wiki

| | RAG | LLM Wiki |
|---|---|---|
| AI 的角色 | **检索器** | **编译器** |
| 每次提问 | 从零搜索 + 拼接 | 直接读已编译的 wiki |
| 知识积累 | **回答用完即弃** | **越用越厚** |
| 类比 | 每天早上失忆的实习生 | 把报告存下来的实习生 |

## 在本知识库中的角色

> **本 LLMWiki 子项目（`wiki/`）就是 Karpathy LLM Wiki 范式的具体实践。**
>
> [[../TheSchema|TheSchema]] 定义的三层结构（raw/wiki/output）和五种页面类型（sources/entities/concepts/comparisons/overview）**完全对应 Karpathy 的方案**。

详见 [[主题_AI驱动的个人知识管理]]。

## 经典个人 Wiki 实践

Karpathy 在访谈中提到：

> 他维护一个个人 wiki，**每个概念一个页面，像 Wikipedia 一样组织知识**。

这启发了 [[Obsidian-AI第二大脑]] §05 的「模板 C：Karpathy Wiki 型」：

```
my-vault/
├── raw/        # 原始输入（文章摘录、会议记录、灵感）
├── wiki/       # 经过整理的知识条目（一个概念一个文件）
├── output/     # 基于知识库产出的内容
├── SCHEMA.md   # 知识条目的格式规范
└── CLAUDE.md   # AI 的操作手册
```

## 与 [[3-资源 Resources/LLMWiki/wiki/entities/人物_花叔|花叔]] 的独立演化

> 当我第一次看到 Karpathy 那条推文时，我的反应是：**等等，这不就是我一直在做的事吗？**
>
> 我的 `_knowledge_base/` 目录里有五十多个文件，按主题分类，有 INDEX.md 索引。**结构上和 wiki/ 几乎一样。**
>
> ——[[3-资源 Resources/LLMWiki/wiki/entities/人物_花叔]]

**两个独立演化出几乎一样的结构**——说明这是一种很自然的 AI 时代知识组织方式。

## 一句话定位

> **AI 不是你的搜索引擎，是你的知识编译器。**
>
> 这是 Karpathy LLM Wiki 范式对 2026 年个人知识管理最重要的判断。

## 在本知识库中的多处引用

- [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]] · 范式提出者
- [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]] · "不需要向量数据库"的代言人
- [[Obsidian-AI第二大脑]] · §05 Karpathy Wiki 型模板
- [[主题_AI驱动的个人知识管理]] · 整体框架的灵感来源

## 来自的来源

- [[Obsidian-AI第二大脑]] · 自序 + §05 + §06

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_第二大脑]]
