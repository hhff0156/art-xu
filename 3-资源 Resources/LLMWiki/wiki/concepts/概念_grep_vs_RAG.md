---
type: concept
tags:
  - 概念
  - grep
  - rag
  - 搜索
  - claude-code
  - llm-wiki
  - 反直觉设计
summary: 整个行业推向量数据库时，Anthropic 选择了 grep。51 万行代码、0 个向量数据库的反直觉决策
sources:
  - raw/Claude-Code源码解析.pdf
  - raw/Obsidian-AI第二大脑.pdf
  - raw/Gemma4完全指南.pdf
updated: 2026-05-20
---

# 概念 · grep 打败了 RAG

## 定义

[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 的代码搜索系统**不用向量数据库、不用 Embedding、不用语义搜索**。就是纯文本模式匹配（基于 ripgrep）。

> 整个源码里**最反直觉的发现**：当整个行业都在推向量数据库时，Anthropic 选择了最朴素的方案。

## 你可能以为的方案（业界标准 RAG）

```
1. 把代码库切成小块（chunking）
2. 用 Embedding 模型把每块变成向量
3. 存进向量数据库（Pinecone / Weaviate / Chroma）
4. 查询时把查询变向量，做相似度搜索
5. 把最相关代码块喂给 LLM
```

## Claude Code 实际的方案

```
grep。和 ripgrep。
```

**没有 Embedding，没有向量数据库，没有语义搜索。** 源码里的搜索工具就两个：
- `Grep`（基于 ripgrep 的内容搜索）
- `Glob`（基于文件名模式匹配）

加上 `Read` 直接读文件。**没了。**

## 实证（不是猜测）

> 我在 Claude Code 的全部 **512,920 行**源码中搜索了以下关键词：
> - `embedding` —— 2 处，都是普通英语用法（"embedding a file:// URL"）
> - `vector` —— **0 处匹配**
> - `semantic search` —— **0 处匹配**
> - `pinecone` / `weaviate` / `chroma` / `faiss` —— **0 处匹配**
>
> **51 万行代码。零向量搜索。**

## 为什么这样反而更好

### 1. LLM 已经够聪明了

RAG 解决的核心问题是：**搜索引擎不够聪明，需要语义理解才能找到相关内容**。但当消费搜索结果的是一个世界顶级 LLM 时，情况变了。

> Claude Opus 可以从一堆 grep 结果里理解代码之间的关系、推断调用链、识别设计模式。**它不需要一个很聪明的搜索引擎来预先筛选和排序，它自己就是最强的"理解引擎"。**

### 2. grep 的优势被低估

| | grep | RAG / Embedding |
|---|---|---|
| **匹配** | 精确文本匹配 | 概率性 |
| **准确性** | 100% 准确，无误报 | 可能"语义相关但实际无关" |
| **遗漏** | 几乎不遗漏 | 可能遗漏"写法不同但实际相关" |
| **延迟** | 几乎为零 | 向量计算 + 数据库查询 |
| **维护** | 零维护 | chunk 大小、embedding 模型、索引重建 |

> **类比**：grep 像在图书馆用 ISBN 查书 —— 精确但要求你知道 ISBN。RAG 像让人帮你找"大概讲这个主题的书" —— 灵活但可能找错。当你有一个足够聪明的图书管理员（LLM）知道该查哪些 ISBN 时，前者的精确性反而更有价值。

### 3. 维护成本差距巨大

| | grep | RAG |
|---|---|---|
| 代码变了 | 直接搜到最新内容 | 重新 chunk + embed |
| Embedding 模型升级 | 不影响 | 重建所有向量 |
| 数据库 | 无 | 需要运维 |
| 项目切换 | 即开即用 | **每个新项目要先建索引** |

> Claude Code 要做到"打开任何项目就能用"，**零维护的 grep 是唯一可行的方案**。

### 4. 上下文窗口变大了

RAG 在窗口很小（4K、8K）的时代是必需品，必须精挑细选放什么进 prompt。但 Claude Code 用 1M token 窗口，**暴力搜索就变得可行了**。

## Grep 工具的设计细节

基于 **ripgrep**，不是 GNU grep（快一个数量级，原生支持 .gitignore、Unicode、多线程）。

### 三种 output_mode（信息密度梯度）

| 模式 | 返回 | 适合场景 |
|---|---|---|
| `files_with_matches`（默认） | 匹配的文件路径列表 | **最省 token**，第一轮摸清范围 |
| `content` | 匹配行 + 上下文（-A/-B/-C） | 知道在哪个文件，精确查看 |
| `count` | 每文件匹配次数 | "这个函数被调用了多少次" |

**LLM 可以先用 `files_with_matches` 低成本扫描，锁定目标后用 `content` 精确读取。**

### head_limit 默认 250

> 不限制结果数量的 grep 可能返回几万行，直接吃掉上下文。**250 行是平衡点**：足够初步探索，又不浪费 token。LLM 真需要更多时显式传 `head_limit=0` 或用 `offset` 翻页。

### 为什么不让 AI 直接调 bash grep

- GrepTool 有**权限校验**
- 自动排除 `.git` / `.svn` 等版本控制目录噪音
- 限制每行最大 500 字符（`--max-columns 500`），防止 base64 / minified 代码撑爆结果
- 把绝对路径转成相对路径节省 token

裸 grep 做不到这些。

## Glob 工具：文件发现的第一步

底层也是 ripgrep（`rg --files --glob`）。

### 关键设计：结果按修改时间排序

```bash
--sort=modified  # 升序，最旧在前
```

GrepTool 的 `files_with_matches` 模式在应用层**做了降序**（最近修改的排最前）。

> 修改时间就是一个**极强的相关性信号**，不需要向量数据库来判断相关性。

## Read 工具：最被低估的搜索工具

```typescript
{
  file_path: string,
  offset?: number,    // 从第几行开始读
  limit?: number,     // 读多少行
  pages?: string,     // PDF 页范围（如 "1-5"）
}
```

**LLM 可以先用 Grep 找到 `validateUser` 在第 187 行，然后 `Read(file, offset=180, limit=30)` 只读周围代码。**

### 多模态能力

- 读图片（PNG/JPG，直接"看"截图和设计稿）
- 分页读 PDF
- 解析 Jupyter Notebook（包括输出和可视化）

### FILE_UNCHANGED_STUB 优化

```
File unchanged since last read. The content from the earlier
Read tool_result in this conversation is still current —
refer to that instead of re-reading.
```

LLM 经常在调试中反复读同一文件，这个 stub 避免重复加载。

## 工作流：三件套协作

```
Glob 发现文件 → Grep 定位位置 → Read 精确读取
```

**没有索引，没有预处理，随开随用。**

> 搜索质量的瓶颈不在检索算法，而在**搜索策略**：知道该搜什么、在哪里搜、怎么从初步结果中提炼下一步方向。这些是 LLM 擅长的。**grep 给它精确的原始数据，LLM 负责所有高层智能。分工明确。**

## 核心洞察（给 AI 产品人）

> **"足够好"原则**：先问"如果这个环节用最简单方案，瓶颈在哪？如果 LLM 自身能补偿，那就用简单方案。"
>
> 复杂方案的维护成本可能比它节省的智能要贵得多。

可推广的判断标准：

1. **如果 LLM 是消费者，搜索可以简单**（精确匹配 + LLM 理解 > 模糊匹配 + 预排序）
2. **零维护胜过高精度**（即开即用的产品任何预处理都是障碍）
3. **先做减法，再考虑加法**（想加复杂组件时先问"不加行不行"）

### 边界条件

> 对上百万文档的企业知识库，纯 grep 可能不够。但对于**代码搜索这个特定场景**（项目通常几万到几十万行），grep 速度足够，LLM 理解力足够，简单方案就是最优方案。

## 与 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LLM_Wiki|Karpathy LLM Wiki]] 互为佐证

[[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy|Karpathy]] **2026 年 4 月**的推文（**1600 万浏览**）给出同一观点的**知识管理版本**：

> **AI 不是检索器，是编译器。**

| | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG\|Claude Code 源码]] | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LLM_Wiki\|Karpathy LLM Wiki]] |
|---|---|---|
| 论证什么 | **代码搜索不需要 RAG** | **知识管理不需要 RAG** |
| 证据 | 51 万行代码 / 0 向量数据库 | 个人 wiki 实践 + 1600 万人共鸣 |
| 关键洞察 | LLM 已经够聪明 | **AI 是编译器，不是检索器** |
| 推论 | grep + LLM > RAG | 让 AI 把知识编译成 wiki，下次直接读 |

**两个独立来源的结论一致**：**当 LLM 足够强时，简单工具链 + 强模型 > 复杂检索 + 任何模型。**

## 知识库规模阈值（来自 [[Obsidian-AI第二大脑]]）

> 根据实测和社区反馈，**40 万字规模以内，完全不需要向量数据库**。Claude Code 直接读取 Markdown 文件就够了。

| 知识库规模 | 推荐方案 | 是否需要向量数据库 |
|---|---|---|
| **10 万字以内** | wiki/ + INDEX.md + Claude Code 直读 | **不需要** |
| 10-40 万字 | 同上，wiki 目录按主题细分 | 不需要 |
| **40-100 万字** | 加 Smart Connections 语义搜索辅助 | 可选 |
| 100 万字以上 | 必须配合 RAG 做语义检索 | 需要 |

> 200K token 标准窗口 ≈ 50-80 万字 Markdown
> 1M token 扩展窗口 ≈ 200-300 万字

**当前 LLMWiki 远低于 10 万字，纯 grep + INDEX.md 完全够用。**

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]] · Grep/Glob/Read 是 Read 原语的核心
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness_Engineering]] · 体现"简单组件 + 智能大脑 > 全链路复杂"原则
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_TAOR_Loop]] · 搜索是 Act 阶段的常见动作
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LLM_Wiki]] · 同一原理在知识管理领域的体现

## 关联综述

- [[主题_AI驱动的个人知识管理]]

## [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4|Gemma 4]] 的 256K 本地上下文 —— 进一步弱化 RAG

[[Gemma4完全指南]] §07 给出了**本地模型场景下进一步弱化 RAG 的论据**：

> [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4|Gemma 4]] 在本地知识问答场景有一个很大的优势：**256K 上下文窗口**。
>
> 这意味着你**甚至可以跳过 RAG 的复杂管线**，直接把一份很长的文档整个塞进上下文里让它回答问题。
> 一本 10 万字的技术手册，大概占 6-8 万 token，**塞得进去**。

### 实操建议

实际操作中建议控制在 **8K-32K**，既能覆盖多数文档片段，又不至于卡死机器。

### 这与 Karpathy / Claude Code 视角的统一

| 来源 | 主张 |
|---|---|
| [[Claude-Code源码解析]] | 代码搜索用 grep，**51 万行代码 / 0 向量数据库** |
| [[Obsidian-AI第二大脑]] | 个人 wiki 用 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LLM_Wiki]]，**40 万字内不需要 RAG** |
| **[[Gemma4完全指南]]** | **本地 256K 上下文直接塞文档** |

**三个独立来源殊途同归**：当模型足够强（推理 + 大上下文），**简单方案就是最有效的**。

## 关联来源

- [[Claude-Code源码解析]] · Ch08（代码搜索视角）
- [[Obsidian-AI第二大脑]] · §06（知识管理视角 + 规模阈值）
- [[Gemma4完全指南]] · §07（本地模型 + 256K 视角）

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG|AI Digest · 概念_grep_vs_RAG]](从 AI Digest items 自动提取的反链)
