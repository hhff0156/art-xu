---
type: entity
tags:
  - 产品
  - obsidian
  - 笔记软件
  - 知识管理
  - markdown
summary: 本地 Markdown 笔记软件，CEO kepano 官方认可 Claude Code 操作，是 LLM Wiki 范式的最佳容器
sources:
  - raw/Obsidian-AI第二大脑.pdf
updated: 2026-05-20
---

# 产品 · Obsidian

> [!info] 基本信息
> - **类别**：本地 Markdown 笔记软件
> - **CEO**：[[3-资源 Resources/LLMWiki/wiki/entities/人物_kepano]]（Steph Ango）
> - **核心设计**：**vault = 文件夹**，里面全是 `.md` 文件
> - **License**：免费但闭源
> - **社区**：Reddit 10 万+ / 插件 1000+

## 核心定位

> **Obsidian 的 vault 是什么？一个文件夹。**
>
> 不是数据库，不是云端服务，不是私有格式。就是你电脑上的一个文件夹，里面全是 `.md` 文件。

这个看起来平淡的设计决策，**在 AI 时代变成了 Obsidian 最大的竞争优势**：[[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] 可以直接 `cd` 进 vault 目录，**零配置、零延迟、完整权限**地读写所有笔记。

## 为什么是 AI 时代的最优解

### 1. Markdown 是 LLM 的母语

| 特性 | 影响 |
|---|---|
| **Token 效率** | 比 JSON/XML 少 30-50% token |
| **结构清晰** | `##` `>` ``` 是天然结构分隔符 |
| **AI 默认输出格式** | LLM 写 Markdown 最自然 |

Claude 1M token 窗口 ≈ **200-300 万字 Markdown**，足够覆盖大多数人的整个知识库。

### 2. 本地文件 = AI 直接读写

| | Obsidian（本地 Markdown） | [[3-资源 Resources/LLMWiki/wiki/entities/产品_Notion]]（云端私有格式） |
|---|---|---|
| AI 访问方式 | **直接读写文件系统** | 通过 API（受限） |
| 配置 | 零 | 需要授权 |
| 延迟 | 接近零 | 网络往返 |
| 权限 | 完整 | 受限 |

> **这个差异不是"体验好一点 vs 差一点"，是"能做 vs 不能做"的区别。**

### 3. 数据持久性

> Obsidian 如果明天倒闭了（虽然不太可能），**你的笔记一个字都不会丢**，它们就是你硬盘上的文件。
>
> Notion 如果关停服务，你需要导出数据，**导出过程中格式和结构一定会有损失**。

## 三个十亿级项目殊途同归

[[3-资源 Resources/LLMWiki/wiki/entities/人物_花叔|花叔]] 在本书中观察到：

> 三个完全独立的十亿级项目，**在没有互相参考的情况下**，做出了同一个架构决策：**用 Markdown 文件作为 AI Agent 的记忆层**。

| 项目 | Markdown 文件 |
|---|---|
| **Manus** | task_plan.md / notes.md（被 Meta 20 亿美元收购） |
| **[[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]]** | MEMORY.md / [[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md\|SOUL.md]] |
| **[[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]]** | [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md\|CLAUDE.md]] / `memory/` |

**而 Obsidian vault 恰好就是一堆 Markdown 文件。**

## Obsidian 比纯文件夹多的功能

| 功能 | 价值 |
|---|---|
| **`[[双向链接]]`** | 输入 `[[` 自动建链接，被链接的笔记自动显示 "谁链接了我" |
| **图谱视图** | 整个 vault 的知识网络可视化 |
| **快速搜索** | `Cmd+O` 模糊跳转 / `Cmd+Shift+F` 全文搜索 |
| **社区插件** | 1000+ 插件（Smart Connections / Templater / Dataview / Daily Notes 等） |

这些功能**对 AI 也极有价值**：Claude Code 可以**沿着双向链接遍历关联知识**，而不是孤立处理单个文件。

## 官方对 AI 的认可

[[3-资源 Resources/LLMWiki/wiki/entities/人物_kepano|kepano]] 在 GitHub 上发布 **obsidian-skills** 仓库（20K+ stars）：

| Skill | 教 Claude Code 怎么 |
|---|---|
| `obsidian-markdown` | 处理 `.md` 文件（wikilinks/callouts/frontmatter） |
| `obsidian-bases` | 处理 `.base` 文件（数据库功能） |
| `json-canvas` | 处理 `.canvas` 文件（空间笔记地图） |
| `defuddle` | 网页内容清洗（去广告/导航） |

> kepano 在 X 上说："I'm starting a set of Claude Skills for Obsidian..."
>
> **这是 Obsidian 官方对 "AI Agent 操作 vault" 的明确认可。**

## 与 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Notion]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_LogSeq]] 对比

| 维度 | Obsidian | Notion | LogSeq |
|---|---|---|---|
| 数据存储 | **本地 Markdown** | 云端私有格式 | 本地 Markdown / EDN |
| AI Agent 可达性 | **极高** | 低（需 API） | 高（本地） |
| AI 集成方式 | **开放：任选模型和工具** | 封闭：内置 Notion AI | 社区插件 |
| 数据所有权 | **完全属于你** | Notion 服务器上 | 完全属于你 |
| 社区规模 | **最大**（Reddit 10 万+） | 大 | 小 |
| 插件生态 | **1000+** | 集成市场 | 200+ |
| 开源 | 否（闭源） | 否 | **是** |

**结论**：
- **团队协作** → Notion
- **个人知识管理 + AI** → **Obsidian**
- **必须开源** → LogSeq

## 在本知识库中的角色

**Obsidian vault 是 [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki|LLM Wiki]] 范式的最佳容器**：
- 你的整个 Obsidian Vault 就是一个 LLM Wiki 实例
- 本 **LLMWiki** 子项目（`wiki/`）就是 [[3-资源 Resources/LLMWiki/wiki/entities/人物_Andrej_Karpathy|Karpathy]] LLM Wiki 三层架构的实践

详见 [[主题_AI驱动的个人知识管理]]。

## 来自的来源

- [[Obsidian-AI第二大脑]] · 完整 9 章

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/人物_kepano]] · CEO，obsidian-skills 作者
- [[3-资源 Resources/LLMWiki/wiki/entities/人物_Andrej_Karpathy]] · LLM Wiki 范式提出者
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Notion]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_LogSeq]] · 对比对象
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] · 最佳搭档

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_PARA]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_第二大脑]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] · obsidian-skills 是其代表
