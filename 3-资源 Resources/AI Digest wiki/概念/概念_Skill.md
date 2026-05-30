---
type: ai-entity
category: 概念
name: Skill
slug: 概念_Skill
status: has-content
created: 2026-05-27
last_updated: 2026-05-27
tags: [ai-digest, 概念]
placeholder_links: true
---

# Skill（Skill File）

类别:**概念**

## TL;DR

以 **Markdown + YAML 元数据**定义的可复用能力单元，描述 AI agent 在特定场景下的行为规范：角色设定、工具约束、工作流步骤、Prompt 模板等。可被版本控制、可被 [[概念_Evals]] 循环测试、可按需加载进 agent 上下文，是"**AI 工作流即代码**"的核心原语。

> 另见同义近义概念：[[3-资源 Resources/AI Digest wiki/概念/概念_Skills|概念_Skills]]（复数形式，侧重整体机制）

## 在 AI Digest 中的语境

**[[人物_Garry_Tan]]**（2026-05-27）：提出用三个前沿模型对 skill 文件的输入输出打分（LLM-as-Judge），循环问"为什么不是 10 分？怎么做到？"，把改进固化为代码 + [[概念_Evals]] + 单元测试，让 skill 质量持续提升。

**[[人物_Peter_Steinberger]]**（2026-05-27）：提醒 skill 作者精简描述——每一段啰嗦的 skill description 都会被塞进每次上下文，影响响应速度和费用。他发布了一个专门揪出"最啰嗦 skill"的 skill。

**[[人物_Ryan_Carson]]**（via [[人物_Peter_Yang]]）：把文档接入 cron job 和 skill 文件，一个人可以干出十个人的活。

## 典型结构

```markdown
---
name: my-skill
description: 做什么 / 什么时候触发（token 效率优先）
---

# [Skill 名称]

## 触发条件
...

## 执行步骤
1. ...
2. ...

## 约束
- 不做 X
- 必须做 Y
```

## 🔗 关联实体

- [[人物_Garry_Tan]] — 提出 skill 自迭代配方
- [[人物_Peter_Steinberger]] — 提出 skill token 精简原则
- [[公司_OpenClaw]] — 代表性 skill 运行时
- [[概念_Evals]] — skill 的质量评估手段
- [[概念_Agent]] — skill 的加载方和执行方
