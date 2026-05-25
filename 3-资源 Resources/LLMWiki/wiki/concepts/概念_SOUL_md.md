---
type: concept
tags:
  - 概念
  - soul-md
  - openclaw
  - 配置文件
summary: OpenClaw 的人格内核配置文件，定义 Agent「是谁」，不可变。与 CLAUDE.md/AGENTS.md/SKILL.md 系列形成对比
sources:
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# 概念 · SOUL.md

## 定义

**SOUL.md** 是 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] **不可变的人格内核**。它定义 Agent **「是谁」**，**创建后不应被修改**。

## 在 OpenClaw 四层记忆中的位置

```
SOUL ───────►  TOOLS ─────────►  USER ─────────►  Session
不可变内核        动态工具             语义长期记忆          实时情景
SOUL.md         Skills + Ext     MEMORY.md + 向量      sessions.json
                                                     + 内存
永久不可变        按需加载             持久化              会话级
```

## 与同类配置文件的系列对比

不同 Agent 框架都用 Markdown 文件做配置载体，但**职责划分不同**：

| 文件 | 框架 | 含义 | 性质 |
|---|---|---|---|
| **SOUL.md** | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | **人格内核**（Agent 是谁） | **不可变** |
| AGENTS.md | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | Agent 身份定义 + 行为边界 + 回复风格 | 可改（类似 system prompt 的文件化） |
| USER.md | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | 关于用户的结构化信息 | 可改 |
| MEMORY.md | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | 长期记忆（决策、偏好、事实） | Agent 主动写入 |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md\|CLAUDE.md]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | 项目规范 + 护栏 | 用户手写 + 团队共享 |
| Skills/SKILL.md | 所有框架 | 程序性记忆（怎么做事） | 详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] |

## SOUL.md 的设计意图

> SOUL.md 是 **Agent 的"身份证"**。
>
> [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md|CLAUDE.md]] 告诉 Agent "**这个项目应该怎么写代码**"
> SOUL.md 告诉 Agent "**你是谁，你的价值观是什么**"

**一句话区分**：CLAUDE.md 关注**行为约束**，SOUL.md 关注**人格定义**。

## 与 [[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny]] 的 CLAUDE.md 哲学的对比

| | CLAUDE.md（Boris 团队）| SOUL.md（OpenClaw）|
|---|---|---|
| 文件大小 | 约 **2500 tokens / 100 行**（极简） | 通常更长（人格描述） |
| 变化模式 | **活的，每周有人贡献** | **不可变** |
| 内容焦点 | 护栏 + 项目规范 | **人格、价值观、核心身份** |
| 哲学 | "从护栏开始，别写手册" | "灵魂不可变" |

**两种思路是互补的，不是替代的。**

## 为什么"不可变"

OpenClaw 的设计意图：

> 如果连"我是谁"都能被对话改变，那 Agent 就失去了**稳定的人格基线**。
>
> 用户偏好（USER.md）、历史记忆（MEMORY.md）、当前任务（Session）都可以演化，**但人格内核必须稳定**。

## SOUL.md 的典型内容

虽然本书未提供完整范例，但可推断包含：
- Agent 的名字、性格
- 核心价值观（如"诚实"、"乐于助人"）
- 表达风格（如"简洁"、"幽默"）
- 不容妥协的原则（如"绝不生成有害内容"）

> 这与 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Claude宪法]] 在 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic|Anthropic]] 训练中的角色非常相似：定义"模型应该是什么"，而不是"模型应该做什么"。

## 在养虾文化中的角色

> OpenClaw 的 SOUL.md 让人**第一次体验到什么叫"我的 AI"**。
> —— [[Hermes-Agent从入门到精通]]

用户通过定义不同的 SOUL.md，让 Agent 拥有**完全不同的个性**：
- 严肃的工作助手
- 幽默的聊天伙伴
- 内向的哲学讨论者
- 等等

这是 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_养虾文化]] 中"养"的核心 —— **你养出来的 Agent 反映你写的 SOUL.md**。

## 与 [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] 的对比

| | OpenClaw（SOUL.md）| [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent\|Hermes]] |
|---|---|---|
| 人格定义 | **用户手写 SOUL.md** | **Honcho 自动辩证建模** |
| 控制权 | 用户完全掌控 | Agent 自己推断 + 人工干预 |
| 透明度 | **完全透明**（一眼看清）| 半透明（Honcho 推断不可见） |
| 哲学 | **配置即行为** | **自改进** |

详见 [[Claude-Code_vs_OpenClaw_vs_Hermes]]。

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] · 不同框架的对照
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Claude宪法]] · 训练侧的"人格定义"
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_三层记忆]] · Hermes 没有显式 SOUL，靠 Honcho 推断

## 关联来源

- [[OpenClaw完全指南]] · §06 / §07

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md|AI Digest · 概念_SOUL_md]](从 AI Digest items 自动提取的反链)
