---
type: entity
tags:
  - 人物
  - kepano
  - obsidian
  - ceo
summary: Steph Ango，Obsidian CEO，亲自做 obsidian-skills 项目（20K+ stars）将 Claude Code 引入官方
sources:
  - raw/Obsidian-AI第二大脑.pdf
updated: 2026-05-20
---

# 人物 · kepano（Steph Ango）

> [!info] 基本信息
> - **本名**：Steph Ango
> - **网名**：kepano
> - **身份**：[[3-资源 Resources/LLMWiki/wiki/entities/产品_Obsidian]] CEO
> - **社区角色**：Obsidian 社区里**非常活跃**，对产品方向有强个人影响力

## 关键贡献：obsidian-skills

**2026-01**，kepano 在 GitHub 发布 **obsidian-skills** 仓库：

> **这不是一个社区爱好者的项目。这是 Obsidian 的 CEO 亲自做的**，教 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] 如何正确处理 Obsidian 专有格式的官方 Skills。

| 指标 | 数据 |
|---|---|
| GitHub stars（截至本书） | **20,000+** |
| 状态 | 持续维护 |

## obsidian-skills 内容

| Skill | 教 Claude Code 怎么 |
|---|---|
| `obsidian-markdown` | 处理 `.md` 文件（`[[wikilinks]]` / callouts / frontmatter 等 Obsidian 独有语法） |
| `obsidian-bases` | 处理 `.base` 文件（Obsidian 的数据库功能） |
| `json-canvas` | 处理 `.canvas` 文件（Obsidian 的空间笔记地图） |
| `defuddle` | 网页内容清洗工具（去广告、导航栏，节省 token） |

## kepano 的原话

> **"I'm starting a set of Claude Skills for Obsidian... so far they're centered around helping Claude Code edit `.md`, `.base`, and `.canvas` files."**

## 信号意义

> 这个信号很明确：**Obsidian 官方认为 AI Agent 操作 vault 是一个核心使用场景，并且亲自下场提供支持。**

作为对比：
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Notion]] 的 AI 是**内置封闭系统**，你只能用 Notion 自己的 AI
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_LogSeq]] 虽然也是本地 Markdown，但 **AI 插件生态和社区规模远不如 Obsidian**

## 与 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic|Anthropic]] 的关系

obsidian-skills 直接基于 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic|Anthropic]] 的 [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] 机制：

| | obsidian-skills | Anthropic 官方 |
|---|---|---|
| 出品方 | Obsidian CEO 个人 | Anthropic 公司 |
| 性质 | **第三方官方** Skill 集 | Skills 系统的提供方 |
| 关系 | 使用 Anthropic 的 Skills 机制 | 提供机制 |

**Obsidian 是首批从产品 CEO 层面正式支持 Claude Code Skills 的非 Anthropic 公司之一。**

## 在本知识库中的角色

kepano 是 **AI Agent ↔ 知识管理工具** 这条线的**关键人物**：
- 通过 obsidian-skills 让 Claude Code 能正确操作 Obsidian
- 通过 Obsidian 让普通用户接触到 [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki|LLM Wiki]] 范式
- 通过开放的 vault 架构让 AI Agent 操作有了**最佳容器**

## 来自的来源

- [[Obsidian-AI第二大脑]] · §02 + §04

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Obsidian]] · CEO
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] · 被 obsidian-skills 适配
- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] · Skills 机制提供方

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] · obsidian-skills 是其代表案例
- [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]] · Obsidian 是其最佳容器
