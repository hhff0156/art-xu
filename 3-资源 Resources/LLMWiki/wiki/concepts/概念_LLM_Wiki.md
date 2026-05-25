---
type: concept
tags:
  - 概念
  - llm-wiki
  - karpathy
  - 知识管理
  - rag-替代
summary: Karpathy 2026 年 4 月提出的 AI 知识管理范式 —— AI 不是检索器，是编译器
sources:
  - raw/Obsidian-AI第二大脑.pdf
updated: 2026-05-20
---

# 概念 · LLM Wiki

## 定义

**LLM Wiki** 是 [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy|Karpathy]] **2026 年 4 月**提出的 AI 知识管理范式：

> **AI 不是检索器，是编译器。**
>
> 让 AI 阅读原始素材后**直接写出结构化的 wiki 文章**，这些文章会被保留、迭代、交叉引用。

**这条推文获得了 1600 万+ 浏览。**

## 与 RAG 的根本区别

| | RAG 的思路 | **LLM Wiki 的思路** |
|---|---|---|
| 每次提问 | 搜索原始素材 → 拼接 → 生成 | **直接读已编译的 wiki** |
| AI 的工作 | **检索 + 拼接**（每次都重做） | **编译**（一次工作，可复用） |
| 知识积累 | **用完即弃** | **越用越厚** |
| 类比 | 每天早上失忆的实习生 | 把报告存下来的实习生 |
| 产出 | 一次性回答 | **可保留、迭代、交叉引用的文章** |

## 为什么 LLM Wiki 比 RAG 好

### 1. RAG 是搜索引擎时代的遗产

> RAG 解决的核心问题是：**搜索引擎不够聪明，需要语义理解才能找到相关内容。**
>
> 但当**消费搜索结果的是一个世界顶级的 LLM** 时，情况变了。

详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]]。

### 2. 每次提问都从零开始

> RAG：每次你问 AI 一个问题，它都在从零开始。下次问一个相关的问题，**同样的流程再走一遍**。AI 没有记忆，没有积累。
>
> LLM Wiki：让 AI 把理解到的知识**写成 wiki 文章**。这些文章被保留、迭代、和其他文章交叉引用。

### 3. 编译比检索更可复用

> 检索器每次都在做**重复劳动**。
> 编译器**做一次工作，产出可复用的成果**。

## 三层架构

Karpathy 的方案落地到 [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian|Obsidian]] vault 里是一个三层结构：

```
vault/
├── raw/        # 第一层：源材料
│              # 你丢进来的一切：文章、论文、会议记录、读书笔记、网页剪藏
│              # 规则：只增不改，是 source of truth
│
├── wiki/       # 第二层：结构化知识
│ ├── concepts/   概念页（如 RAG / 向量数据库 / Agent 记忆）
│ ├── entities/   实体页（如 Karpathy / Obsidian / Claude Code）
│ └── topics/     主题页（如 AI 知识管理工具对比）
│              # 规则：AI 写入和维护，人可以修正
│
├── output/     # 第三层：查询产物
│              # 报告、分析、回答
│              # 好的 output 可以反哺 wiki
│
├── SCHEMA.md   # wiki 的"宪法"
└── CLAUDE.md   # AI 的员工手册
```

**信息只在一个方向流动**：`raw → wiki → output`。

## SCHEMA.md：把通用 AI 变成专业 wiki 管理员

[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 是通用 AI。**SCHEMA.md 定义了 wiki 的命名规范、标签体系、wikilink 规则、文章模板**，让通用 AI 变成严格执行规范的 wiki 管理员。

> 不到 50 行，但**统一了命名、格式、标签、链接四件事**。AI 不会再纠结"这篇文章叫 RAG.md 还是 retrieval-augmented-generation.md"，也不会出现 `#ai` 和 `#AI` 并存的混乱。

## 规模与边界

| 知识库规模 | 推荐方案 | 是否需要向量数据库 |
|---|---|---|
| **10 万字以内** | wiki/ + INDEX.md + Claude Code 直读 | **不需要** |
| 10-40 万字 | 同上，wiki 目录按主题细分 | 不需要 |
| **40-100 万字** | 加 Smart Connections 语义搜索辅助 | 可选（插件内置） |
| 100 万字以上 | 必须配合 RAG 做语义检索 | 需要 |

> 为什么 **40 万字就够了**？因为 Claude 的上下文窗口足够大。
> 200K token 标准窗口 ≈ 50-80 万字 Markdown。
> 1M token 扩展窗口 ≈ 200-300 万字。
>
> AI 不需要一次读完所有 wiki。**先读 INDEX.md，知道有哪些文章，然后根据问题有针对性地读取相关几篇。**

## 在本知识库中的角色

> [!important] LLMWiki = Karpathy LLM Wiki 的具体实践
>
> 本 LLMWiki 子项目（`wiki/`）**就是 Karpathy LLM Wiki 范式的实例**：
> - `raw/` ← 8 份 PDF
> - `wiki/sources/` `entities/` `concepts/` `comparisons/` `overview/` ← AI 编译的结构化知识
> - `wiki/index.md` ← 全局索引
> - `wiki/log.md` ← Ingest 操作日志
> - [[../TheSchema|TheSchema]] ← Karpathy 说的"SCHEMA.md"

详见 [[主题_AI驱动的个人知识管理]]。

## 与三个十亿项目的呼应

| 项目 | 用什么作为 AI 记忆层 |
|---|---|
| **Manus**（Meta 收购） | `task_plan.md` / `notes.md` |
| **[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]]** | `MEMORY.md` / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SOUL_md\|SOUL.md]] |
| **[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]** | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md\|CLAUDE.md]] / `memory/` |

**三个独立团队殊途同归选择 Markdown 文件** —— 这是对 LLM Wiki 范式的工程验证。

## 实操步骤（最简版）

1. 准备 5-10 篇素材丢进 `raw/`
2. 写 SCHEMA.md（可从 Karpathy 模板开始）
3. 让 Claude Code：**"读取 raw/ 下所有文件，按 SCHEMA.md 规范，为涉及的核心概念、人物、主题创建 wiki 文章。每篇都建立交叉引用。完成后更新 INDEX.md"**
4. 打开 Obsidian 图谱视图，**看到知识网络自动生长**
5. 向 AI 提问 → 它读 wiki 而不是 raw 给出高质量回答

## 关键引文

> **AI 不是你的搜索引擎，是你的知识编译器。**
> —— [[Obsidian-AI第二大脑]]

> 你的原始笔记被 AI 编译成 wiki 文章之后，**下次用到这个知识时，直接读 wiki 就行，不需要重新处理原始素材**。

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]] · "不需要向量数据库"的另一论证
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SOUL_md]] · 三个十亿项目用的同类配置文件
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] · obsidian-skills 是 LLM Wiki 工具链一部分
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_第二大脑]] · LLM Wiki 是其 2026 版本

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] · 提出者
- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] · 独立演化出几乎一样结构的实践者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]] · 最佳容器
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] · 最佳编译器

## 关联综述

- [[主题_AI驱动的个人知识管理]]

## 关联来源

- [[Obsidian-AI第二大脑]] · §06 整章

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki|AI Digest · 概念_LLM_Wiki]](从 AI Digest items 自动提取的反链)
