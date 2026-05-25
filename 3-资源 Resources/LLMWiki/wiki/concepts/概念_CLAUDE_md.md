---
type: concept
tags:
  - 概念
  - claude-md
  - 项目记忆
  - claude-code
summary: Claude Code 项目级的持久记忆文件，每次启动自动读取，相当于 AI 的「宪法」
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Claude-Code源码解析.pdf
  - raw/OpenClaw完全指南.pdf
  - raw/Obsidian-AI第二大脑.pdf
updated: 2026-05-20
---

# 概念 · CLAUDE.md

## 定义

**CLAUDE.md** 是 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] **每次启动新会话第一件读取的文件**。它记录项目结构、代码风格、测试命令、常见陷阱，让 AI 在新会话开始时就知道"项目里的规矩"。

> [!quote] Shrivu Shankar（Abnormal AI · AI 战略 VP）
> 在有效使用 Claude Code 时，代码库中最重要的文件就是根目录的 CLAUDE.md。这个文件是 agent 的「宪法」，是它了解你的特定代码库如何工作的主要真相来源。

## 核心心法：护栏，不是手册（Guardrails, Not Manuals）

- ❌ **错误做法**：试图写一本百科全书。塞进每个函数、每个文件、每个 API 的细节 —— 文件几千行，Claude 光读它就吃掉上下文，干活空间被挤小。
- ✅ **正确做法**：**从空文件开始**，每次 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code|Claude]] 犯错就加一条规则。每条都对应一次真实踩过的坑。

[[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny|Boris]] 团队管理 Claude Code 产品本身的 CLAUDE.md，仅 **2500 tokens、约 100 行**。

## 该写 vs 不该写

| 该写 | 不该写 |
|---|---|
| Claude 猜不到的 Bash 命令（如自定义构建脚本） | Claude 读代码就能知道的事（如「这是一个 React 项目」） |
| 与默认不同的代码风格偏好 | 标准语言规范 |
| 测试命令和偏好的测试框架 | 详细 API 文档（给链接即可） |
| 项目架构决策和背景 | 频繁变化的信息 |
| 开发环境的坑（特殊环境变量等） | 文件逐一描述（Claude 会自己看） |
| 常见陷阱和修复方式 | 「写整洁代码」「遵循最佳实践」这类废话 |

## 反模式

1. **不要用 `@` 引用大文档**：被 `@` 的长文件会每次完整嵌入上下文。正确做法是**提到路径**：「遇到 FooBarError 时，参阅 `docs/troubleshooting.md`」。
2. **不要只写「永远不要做 X」**：要提供替代方案。「不要用 `--foo-bar`，改用 `--baz`」。
3. **把 CLAUDE.md 当作简化代码库的强制函数**：如果某个命令复杂到需要几段话解释，说明该命令本身需要简化。

## 层级结构（Hierarchy）

[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 会自动按顺序读取多个位置的 CLAUDE.md：

```
~/.claude/CLAUDE.md       ← 全局级：所有项目共用的偏好
./CLAUDE.md               ← 项目级：检入 git，与团队共享
./src/CLAUDE.md           ← 子目录级：monorepo 特定模块的规则
./src/api/CLAUDE.md       ← 更深层
```

## 分层叠加机制与场景图

> **核心机制**:Claude 移动到子目录时,**自动叠加沿途所有 CLAUDE.md 的上下文**。
> 你不用手动 `@` 引用,也不用 prompt 提醒它"还有一个 src/CLAUDE.md" —— **它会沿目录树向上查找,把所有 CLAUDE.md 按"从根到当前"的顺序拼进上下文**。

### 项目目录结构(示例)

```
项目根/
├── CLAUDE.md              ← 全局架构 + 陷阱
├── src/
│   ├── CLAUDE.md          ← src 约定
│   ├── api/
│   │   └── CLAUDE.md      ← API 规范
│   └── payments/
│       └── CLAUDE.md      ← 支付规则
└── tests/
    └── CLAUDE.md          ← 测试命令
```

### Claude 上下文叠加过程(4 个场景)

| 场景 | Claude 工作目录 | 自动读取的 CLAUDE.md | 上下文层数 | Claude 同时掌握 |
|---|---|---|---|---|
| **A** · 根目录启动 | `项目根/` | 根目录 CLAUDE.md | **1 层** | 全局架构 + 陷阱 |
| **B** · 移动到 src/ | `项目根/src/` | 根 + src/CLAUDE.md | **2 层叠加** | 全局架构 + **src 约定** |
| **C** · 移动到 src/api/ | `项目根/src/api/` | 根 + src/ + api/ 三个 CLAUDE.md | **3 层叠加** | 全局架构 + 源码约定 + **API 规范** |
| **D** · 移动到 src/payments/ | `项目根/src/payments/` | 根 + src/ + payments/ 三个 CLAUDE.md | **3 层叠加** | 全局架构 + 源码约定 + **支付规则**;[[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills\|Skills]] 可**绑定到此路径**,仅在此处加载 |

> 注:场景 D 的最后一句是关键 —— [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills|Skills]] 可以通过路径触发,**只在 `src/payments/` 工作时挂载**,不污染其他目录的上下文。配合分层 CLAUDE.md,你能做到**"按目录定制 Claude 的行为"**。

### 关键设计原则

> 1️⃣ **根目录只放最重要的指针和陷阱,保持精炼**
> —— 根目录 CLAUDE.md 会**每次会话加载**,塞太多会挤压干活空间(参见 [[#核心心法:护栏,不是手册(Guardrails, Not Manuals)]]、Boris 团队的 2500 token 上限)。
>
> 2️⃣ **子目录版本地化,Claude 会自动向上查找**
> —— `src/api/CLAUDE.md` 只写 API 规范,不重复 src 约定;**Claude 自己会把上层 CLAUDE.md 一起拼进来**,无需冗余。

### 这等价于一种"作用域系统"

把整个分层机制类比成编程语言的作用域,会更直观:

| 编程语言 | CLAUDE.md 体系 |
|---|---|
| 全局变量 | `~/.claude/CLAUDE.md`(用户级) |
| 模块作用域 | 项目根 `./CLAUDE.md` |
| 函数作用域 | `src/CLAUDE.md`、`tests/CLAUDE.md` |
| 块作用域 | `src/api/CLAUDE.md`、`src/payments/CLAUDE.md` |
| 变量查找 | **沿目录树向上查找,内层覆盖/补充外层** |

> 写 CLAUDE.md 时心里有这个心智模型,**自然就知道每条规则该放哪一层** —— 全局陷阱写根目录,模块规范写中层,接口契约写最深层。

### 与 [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 的 9 个 CLAUDE.md 路由系统的呼应

下文 [[#人物_花叔 的 9 个 CLAUDE.md 路由系统]] 章节展示了**极致实践**:

- 根目录 CLAUDE.md 是**路由系统**(按关键词分发任务)
- 每个子目录的 CLAUDE.md 定义具体规则
- Claude 进入任何目录,**沿用本节图示的"自动向上查找+叠加"机制**,瞬间知道该怎么干活

**本节讲的是"机制",花叔展示的是"机制 + 半年迭代后能长成什么样"。**

## 与 Auto Memory 的区别

| 手写 CLAUDE.md | Auto Memory（`~/.claude/projects/<项目>/memory/`） |
|---|---|
| 适合团队共享的规则 | 适合个人偏好 |
| 检入 git | 存在本地 |
| 你主动维护 | Claude 自动维护 |
| 结构化、有组织 | 零散、按时间累积 |

## 迭代飞轮

```
Claude 犯错 → 记录到 CLAUDE.md → 下次不再犯 → 错误率持续降低
```

[[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny|Boris]] 会在同事 PR 上 `@.claude`，让它自动把规则加进去。团队共享、check in git、每周都有人贡献。**「Claude 非常擅长为自己编写规则。」**

### [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto|Mitchell Hashimoto]] 的同样实践

[[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto|Mitchell]] 给 Ghostty 搭建 AI 工作流时，**配置文件里的每一行都对应 agent 过去犯过的一次错**。具体规则如：

- 「不要在这个项目里用 any 类型。」
- 「测试文件放在 `__tests__` 目录下，不要放在 src 里。」
- 「commit message 用英文，动词开头。」

一条一条加，几周下来，CLAUDE.md 变成了一份非常详细的项目规范。**Agent 从一个什么都不知道的新人，变成了解项目所有暗规则的老手。**

### 从手动飞轮到自动飞轮

| 维度 | Mitchell 的方式（手动） | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent\|Hermes]] 的方式（自动） |
|---|---|---|
| 规则来源 | 人观察到问题后手写 | **Agent 自己从反馈中提炼** |
| 存储位置 | CLAUDE.md（单个文件） | 多个 Skill 文件 + 记忆数据库 |
| 触发改进 | 人记得要加规则才会加 | **每次使用后自动评估** |
| 改进速度 | 取决于人的勤快程度 | 持续自动，**不会懒** |

详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环]]。

## 与 Hooks 的对比

| | CLAUDE.md | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]] |
|---|---|---|
| 性质 | **建议**（advisory） | **强制**（enforce） |
| 实现层 | 自然语言指令 | Claude Code 平台层 Shell 钩子 |
| 是否可被忽略 | 长对话压缩后可能被遗忘 | Claude 无法跳过 |

**结论**：常规规则放 CLAUDE.md，必须 100% 执行的事放 Hooks。

## 在本知识库中的应用

本 Vault 根目录就有一份 `CLAUDE.md`（Obsidian Vault 的工作约定），同样体现"护栏式"思想。

## 源码视角的补充（来自 [[Claude-Code源码解析]]）

### CLAUDE.md 永远不会被压缩

CLAUDE.md 在 system prompt 中，[[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理|上下文压缩]] 不会触碰它。**这让它成为"必须遵守的约束"的最佳载体**：
- 对话中说的会被压缩
- CLAUDE.md 里写的永远在

### CLAUDE.md 也被注入到权限分类器

不只是主 AI 看 CLAUDE.md，[[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统|YOLO 分类器]] 的上下文中也会被注入。

> 如果你在 CLAUDE.md 里写了"允许对 `/tmp` 的任何操作"，分类器会把这作为**用户意图**来参考。

**这意味着 CLAUDE.md 不仅影响主 AI 的行为，也影响安全判断。**

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]] · 强制执行版本
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]] · CLAUDE.md 是 Harness 的核心组件之一
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理]] · CLAUDE.md 是反压缩遗忘的最佳载体
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]] · CLAUDE.md 被注入分类器影响安全判断
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_记忆系统]] · 互补关系（CLAUDE.md 手写，Auto Memory 自动）

## 与同类 Markdown 配置文件的系列对比

不同 Agent 框架都用 Markdown 文件做配置载体，但**职责划分不同**：

| 文件 | 框架 | 职责 | 性质 |
|---|---|---|---|
| **CLAUDE.md** | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | 项目规范 + 护栏 | **活的，团队共享** |
| **AGENTS.md** | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | Agent 身份定义 + 行为边界 + 回复风格 | 类似 system prompt 文件化 |
| **[[3-资源 Resources/LLMWiki/wiki/concepts/概念_SOUL_md\|SOUL.md]]** | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | **人格内核**（Agent 是谁） | **不可变** |
| **USER.md** | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | 关于用户的结构化信息 | 可改 |
| **MEMORY.md** | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | 长期记忆（决策 + 偏好 + 事实） | Agent 主动写入 |
| **SKILL.md** | 所有框架 | 程序性记忆（怎么做事） | 详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] |

### CLAUDE.md vs SOUL.md：行为约束 vs 人格定义

| | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md\|CLAUDE.md]]（[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]） | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SOUL_md\|SOUL.md]]（[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]]） |
|---|---|---|
| 关注 | **行为约束**（怎么写代码） | **人格定义**（Agent 是谁） |
| 大小 | 极简（Boris 团队仅 2500 tokens） | 通常更长 |
| 变化 | **活的，每周有人贡献** | **不可变** |
| 哲学 | "从护栏开始，别写手册" | "灵魂不可变" |

**两者互补，不是替代。** OpenClaw 用户实际上同时维护 SOUL.md（不变）和 AGENTS.md（可变）。

## [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 的 9 个 CLAUDE.md 路由系统

[[Obsidian-AI第二大脑]] 自序中展示了 CLAUDE.md 飞轮的**极致实践**：

> [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 的"写作"文件夹有 **2000+ Markdown 文件**，**9 个 CLAUDE.md** 分布在不同的工作区：
>
> - **根目录 CLAUDE.md** 是**路由系统**：根据关键词把任务分发到不同的子目录
> - **每个子目录的 CLAUDE.md** 定义该子目录的具体规则
>
> Claude Code 进入任何目录，都知道该怎么干活。

### 演化过程

> 半年下来，CLAUDE.md 从几行字长成了一个路由系统。
> ——[[Obsidian-AI第二大脑]] 自序

这是 [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto|Mitchell]] "每次错误加一条规则" 在内容创作场景的极致版本。

## Obsidian Vault 中的 CLAUDE.md 典型模板

[[Obsidian-AI第二大脑]] §05 给出的 vault 用 CLAUDE.md 模板：

```markdown
# Vault 操作手册

## 结构说明
- daily/：每日笔记，按 YYYY-MM-DD 命名
- notes/：知识笔记，扁平存放，靠标签和链接分类
- projects/：进行中的项目，一个项目一个子文件夹
- archive/：已完成的项目和过时笔记

## frontmatter 规范
每条笔记必须包含：title, tags, created, type, summary
type 取值：fleeting / literature / permanent

## 术语表
- 统一用「RAG」，不用「检索增强生成」
- 统一用「LLM」，不用「大模型」

## 操作规则
- notes/ 下的文件是我的原始笔记，未经确认不要修改内容
- 可以修改 frontmatter（补充缺失的 tags、summary 等）
- 新建笔记时必须包含完整 frontmatter
- 项目完成后移入 archive/
```

**不长，但信息密度很高。**

## 跨工具的 CLAUDE.md 持久性

> **CLAUDE.md 不是 [[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]] 的概念，是 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 的。**
>
> 无论你用 Cursor、[[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]] 还是纯终端，**Claude Code 都会读它**。花在定义规则上的时间一秒没浪费。
>
> ——[[Obsidian-AI第二大脑]] §09

## 关联综述

- [[主题_AI驱动的个人知识管理]]

## 关联来源

- [[Claude-Code从入门到精通]] · §05 整章 + 附录 G「CLAUDE.md 模板集」
- [[Claude-Code源码解析]] · Ch05 / Ch07 中的补充视角
- [[OpenClaw完全指南]] · §07 Agent 工作区（与 SOUL.md / AGENTS.md 系列对比）
- [[Obsidian-AI第二大脑]] · 自序 + §05 + §09（9 个 CLAUDE.md 路由 + Obsidian vault 模板）

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md|AI Digest · 概念_CLAUDE_md]](从 AI Digest items 自动提取的反链)
