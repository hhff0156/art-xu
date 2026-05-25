---
type: entity
tags:
  - 人物
  - anthropic
  - claude-code
summary: Claude Code 的创建者，在 Anthropic 推动 Agentic Coding 的工程实践，本人用 Opus 4.5 之后不再手写代码
sources:
  - raw/Claude-Code从入门到精通.pdf
updated: 2026-05-20
---

# 人物 · Boris Cherny

> [!info] 基本信息
> - **身份**：[[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] 创建者
> - **公司**：[[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]]
> - **本书引用**：DeepLearning.AI 课程、公开分享、个人使用技巧

## 行为 / 特征

- **自述用 Opus 4.5 之后再没手写过一行代码**
- **使用强度**：47 天里有 46 天都在用 Claude Code，最长单次 session 跑了 **1 天 18 小时 50 分钟**
- **多窗口并行**：本地开 5 个 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] 实例（独立 git checkout），云端再开 5–10 个 claude.ai/code 网页会话，各跑不同任务
- **Skill 化阈值**：每天做超过 1 次的事就应该 Skill 化
- **CLAUDE.md 极简主义者**：自己团队的 [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md|CLAUDE.md]] 仅约 **2500 tokens（约 100 行）**

## 关键观点

> "Claude 非常擅长为自己编写规则。"

> 把并行工作想象成管理一个远程团队。你的工作从写代码变成了做项目管理。

## 工程实践

- **代码审查时 `@.claude`**：在同事 PR 上呼叫，让它自动把规则加到 CLAUDE.md
- **CLAUDE.md 是活的**：团队共享一份，check in git，每周都有人贡献
- **Shell 别名跳转 session**：`za` / `zb` / `zc` 在 tmux 会话之间快速切换
- **手机启动 session**：早上用 iPhone Claude 移动 App 启动会话，桌面继续

## 推广的 Skills

[[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] 内置 `mkdir -p ~/.claude/skills/boris` 安装路径，包含他的 commit 规范、PR 模板、代码审查标准等高频 [[3-资源 Resources/AI Digest wiki/概念/概念_Skills|Skills]]。

## 来自的来源

- [[Claude-Code从入门到精通]]（§01、§05、§07、§08 多次引用）

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]]
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]]
- [[3-资源 Resources/LLMWiki/wiki/entities/人物_花叔]]（中文世界对其方法论的传播者之一）
