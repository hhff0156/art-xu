---
type: source
tags:
  - obsidian
  - 知识管理
  - llm-wiki
  - 第二大脑
  - claude-code
summary: 花叔撰写的 Obsidian + Claude Code 个人知识管理实战手册，58 页 9 章，提出 LLM Wiki 三层架构作为 RAG 的替代
sources:
  - raw/Obsidian-AI第二大脑.pdf
updated: 2026-05-20
---

# Obsidian + Claude Code · 用 AI 重建你的第二大脑

> [!info] 来源信息
> - **书名**：Obsidian + Claude Code — 用 AI 重建你的第二大脑
> - **副标题**：从零搭建 AI 驱动的个人知识管理系统
> - **作者**：[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]
> - **版本**：v1.0.0
> - **发布**：2026-04-11
> - **总页数**：58 页 · 9 章 · 4 个 Part
> - **资料来源**：Obsidian 官方文档 · [[3-资源 Resources/AI Digest wiki/人物/人物_kepano]]/obsidian-skills · [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] LLM Wiki · 实践验证

## 🌟 与本知识库的"超级共振"

> [!important] 这本 PDF 是 [[../TheSchema|TheSchema]] 的理论基础
>
> 本书描述的 **[[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy|Karpathy]] LLM Wiki 三层架构**（`raw/` → `wiki/` → `output/`），**正是 LLMWiki 当前在用的架构**。
>
> [[../TheSchema|TheSchema]] 定义的 sources/entities/concepts/comparisons/overview 分组，就是 `wiki/concepts/`、`wiki/entities/` 的细化版。

详见 [[主题_AI驱动的个人知识管理]]。

## 核心论点

1. **Markdown 是 LLM 的母语** —— Token 效率高、结构清晰、AI 默认输出格式
2. **本地文件 = AI 可直接读写** —— 零配置、零延迟、完整权限
3. **三个独立的十亿级项目殊途同归** —— Manus / [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 都选 **Markdown 文件作为 AI 记忆层**
4. **[[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki|Karpathy LLM Wiki]]** —— "AI 不是检索器，是编译器"（2026-04 推文 1600 万浏览）
5. **[[3-资源 Resources/AI Digest wiki/人物/人物_kepano|kepano]] 官方认可** —— Obsidian CEO 亲自做 `obsidian-skills` 项目（20K+ stars）
6. **三层架构**：raw / wiki / output
7. **Vault 设计六原则**：Markdown 唯一 / 用词一致 / 扁平 / summary 字段 / frontmatter 五字段 / 区分人 vs AI 产出
8. **三种 vault 模板**：极简型 / **PARA 型** / Karpathy Wiki 型
9. **用 AI 改变知识管理的根本假设**：不再是"整理是你的事"，**你写，AI 织网**

## 章节速览

| 章节 | 核心产出 |
|---|---|
| 自序 | 9 个 CLAUDE.md + 55 个 Skills，但拼接方案有天花板 |
| §01 信息坟场 | 笔记软件的"三个做不到"（持续整理 / 全局关联 / 高效检索） |
| §02 为什么 Obsidian | [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]] vs [[3-资源 Resources/AI Digest wiki/产品/产品_Notion]] vs [[3-资源 Resources/AI Digest wiki/产品/产品_LogSeq]] + 三个十亿项目殊途同归 |
| §03 30 分钟上手 | 基础教程 |
| §04 Claude Code 进场 | obsidian-skills 接入 |
| §05 设计 Vault 架构 | **六条设计原则 + 三种模板** |
| §06 让 AI 维护知识库 | **Karpathy [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki\|LLM Wiki]] + SCHEMA.md** |
| §07 7 个真实工作流 | 日记/读书/调研/写作/项目/邮件/弹幕 |
| §08 插件和工具生态 | Smart Connections / Templater / Dataview 等 |
| §09 进阶 | Git 版本控制 / 自定义 Skills / 本地 AI / 多 Vault / 迁移实操 |

## 关键引文

> **「AI 不是你的搜索引擎，是你的知识编译器。」**

> **「过去几十年，我们用的所有知识工具都有一个共同假设：整理是你的事。AI 改变的是这个假设。你写，它织网。」**

> **「你不需要成为一个自律的笔记达人。你只需要做一件事：把你的知识存成 AI 能读懂的格式，然后让 AI 来做剩下的事。」**

> 工具会变。今天是 Obsidian，明天可能是别的。**但你 vault 里的那些 Markdown 文件，它们是你的。**

> ——[[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy|Karpathy]]：让 AI 阅读原始素材后**直接写出结构化的 wiki 文章**，这些文章会被保留、迭代、交叉引用。（2026-04 推文）

## 关键数据

| 指标 | 数据 |
|---|---|
| Karpathy LLM Wiki 推文 | **1600 万+ 浏览** |
| `obsidian-skills` 仓库 stars | **20,000+** |
| Obsidian Reddit 用户 | 10 万+ |
| Obsidian 社区插件 | 1000+ |
| Karpathy 方案承载规模 | **40 万字以内无需向量数据库** |
| Claude 1M token 容量 | 200-300 万字 Markdown |
| 花叔写作文件夹 | **2000+ 个 Markdown 文件** |
| 花叔 CLAUDE.md 数量 | **9 个**（根目录 + 各子目录路由） |
| 花叔 Skills 数量 | **55 个**（Claude Code skills） |

## Karpathy LLM Wiki 三层架构（核心）

```
raw/             第一层：源材料
  ↓              规则：只增不改，是 source of truth
wiki/            第二层：结构化知识（AI 维护）
  ├── concepts/    概念页
  ├── entities/    实体页
  └── topics/      主题页
  ↓              规则：AI 写入和维护，人可以修正
output/          第三层：查询产物
                 规则：基于 wiki 生成的报告/分析
SCHEMA.md        wiki 的"宪法"
CLAUDE.md        AI 的员工手册
```

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]]。

## Vault 设计六原则

1. **Markdown 是唯一格式** —— 不要在 vault 里存 PDF/Docx
2. **保持用词一致** —— vault 根目录放 `glossary.md`
3. **扁平优先** —— 文件夹不超过三层嵌套
4. **每条笔记要有 summary** —— frontmatter 一句话摘要
5. **Frontmatter 五字段** —— title / tags / created / type / summary
6. **区分人的输入和 AI 的产出** —— `notes/` vs `ai-output/`

## 三种 Vault 模板

| 模板 | 适合 | 结构 |
|---|---|---|
| **A 极简型** | 刚开始 / 200 条以内 | daily/ + notes/ + projects/ + archive/ |
| **B PARA 型** | 同时多项目多领域（详见 [[3-资源 Resources/AI Digest wiki/概念/概念_PARA]]） | 1-Projects/ + 2-Areas/ + 3-Resources/ + 4-Archive/ |
| **C Karpathy Wiki 型** | 研究型 / 知识密集型 | **raw/ + wiki/ + output/ + SCHEMA.md** |

> [!tip] 选择建议
> 笔记 < 200 条选 A；多项目并行选 B；研究型选 C。不确定先 A 用两周再决定。

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] · 作者
- [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] · LLM Wiki 概念提出者
- [[3-资源 Resources/AI Digest wiki/人物/人物_kepano]] · Obsidian CEO，obsidian-skills 作者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]] · 主角
- [[3-资源 Resources/AI Digest wiki/产品/产品_Notion]] / [[3-资源 Resources/AI Digest wiki/产品/产品_LogSeq]] · 对比对象
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] · 配合使用的 AI

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_LLM_Wiki]] · 本书最核心的范式
- [[3-资源 Resources/AI Digest wiki/概念/概念_PARA]] · 三种 vault 模板之一
- [[3-资源 Resources/AI Digest wiki/概念/概念_第二大脑]] · Tiago Forte 框架
- [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md]] · 9 个 CLAUDE.md 路由系统
- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] · obsidian-skills 官方 Skill 集
- [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]] · "AI 不是检索器"的另一论证

## 关联综述

- [[主题_AI驱动的个人知识管理]]

## 关联其它来源

- [[Claude-Code从入门到精通]] · CLAUDE.md / Skills 基础
- [[OpenClaw完全指南]] · 三个十亿项目之一，MEMORY.md / SOUL.md
- [[Hermes-Agent从入门到精通]] · Agent 视角的对照
