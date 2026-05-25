---
type: source
tags:
  - claude-code
  - 源码解析
  - harness-engineering
  - ai-编程
summary: 花叔基于 2026 年 3 月 Claude Code v2.1.88 源码泄露事件撰写的设计决策拆解，73 页 12 章
sources:
  - raw/Claude-Code源码解析.pdf
updated: 2026-05-20
---

# Claude Code 源码解析

> [!info] 来源信息
> - **书名**：Claude Code 源码解析 — 从 51 万行泄露代码中，拆解 Anthropic 的 AI 工程决策
> - **英文副标题**：Inside Claude Code — Engineering Decisions Behind the World's Best AI Coding Tool
> - **作者**：[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]
> - **出版**：2026 年 4 月 · 橙皮书系列
> - **定位**：给 AI 产品人看的架构课
> - **前置阅读**：建议先看 [[Claude-Code从入门到精通]]
> - **基于版本**：[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] v2.1.88（2026 年 3 月源码泄露）
> - **总页数**：73 页 · 12 章

## 与第一本的关系

| 维度 | 第一本（入门到精通） | 本书（源码解析） |
|---|---|---|
| 角度 | 怎么开这辆车 | 看发动机 |
| 来源 | 文档 + 公开分享 | 2026 年 3 月 v2.1.88 源码泄露 |
| 重点 | 操作与心法 | **设计决策的 Why** |
| 受众 | 工程师 / 产品经理 / 创业者 | **AI 产品架构师** |

## 核心要点 —— 10 条 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering|Harness Engineering]] 设计原则

1. **简单组件 + 智能大脑 > 全链路复杂**（[[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG|grep 打败 RAG]] 是典型）
2. **安全是信任的基础**，不是功能的限制（[[3-资源 Resources/AI Digest wiki/概念/概念_权限系统]] 四层审查 + 熔断）
3. **记住偏好，忘记事实**（[[3-资源 Resources/AI Digest wiki/概念/概念_记忆系统]] 只记变化慢的东西）
4. **压缩是有损的，要设计损失什么**（[[3-资源 Resources/AI Digest wiki/概念/概念_上下文管理]] 9 段式结构化提取）
5. **工具是能力的边界**（[[3-资源 Resources/AI Digest wiki/概念/概念_工具系统]] 所有操作经工具间接执行）
6. **多 Agent 需要组织设计**（[[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]] Team/Leader/Teammate）
7. **Feature Flags 管演进**（44 个，可秒级回退）
8. **内部和外部应该是同一个产品**
9. **缓存策略直接影响成本**
10. **60/40 法则**：60% 模型能力 + 40% Harness 工程

## 章节速览

| 章节 | 核心产出 |
|---|---|
| Part I · 全景 | |
| 01 一个价值数十亿美元的设计蓝图 | 源码泄露背景、Harness Engineering 学科 |
| 02 架构全景 | 技术栈（Bun + React + Ink + Zod）+ [[3-资源 Resources/AI Digest wiki/概念/概念_TAOR_Loop\|TAOR 循环]] |
| Part II · 核心系统 | |
| 03 System Prompt 工程 | （本次未读，留待补 ingest） |
| 04 工具系统：4 个原语，59 个工具 | [[3-资源 Resources/AI Digest wiki/概念/概念_工具系统]] |
| 05 权限系统：信任是设计出来的 | [[3-资源 Resources/AI Digest wiki/概念/概念_权限系统]] |
| 06 记忆系统：只记偏好，不记代码 | [[3-资源 Resources/AI Digest wiki/概念/概念_记忆系统]] |
| 07 上下文管理：长对话的生存术 | [[3-资源 Resources/AI Digest wiki/概念/概念_上下文管理]] |
| 08 搜索：为什么 grep 打败了 RAG | [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]] |
| Part III · 高级架构 | |
| 09 多 Agent 架构：像公司一样运转 | [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]] 扩展 |
| 10 Feature Flags 里的未来 | （本次未读） |
| 11 两个 Claude Code · Internal vs External | （本次未读） |
| Part IV · 方法论 | |
| 12 Harness Engineering 方法论 | [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]] |

## 关键数据

- **TypeScript 源文件**：约 1,900 个，全部严格模式
- **代码总行数**：约 510,000 行（不含依赖）
- **内置工具**：59 个
- **Feature Flags**：44 个
- **权限分类器**：2 阶段，64 → 4096 token 预算
- **记忆类型**：4 种（user / feedback / project / reference）
- **压缩结构**：9 段
- **向量数据库**：**0 个**（最反直觉的发现）

## 关键引文

> 51 万行代码不是设计来被阅读的。代码告诉你 what 和 how，但不告诉你 why。

> Claude Code 好用，**60% 靠模型能力，40% 靠 harness 工程**。这本书讲的就是那 40%。

> Boris Cherny 对漏源事件的回应：「This was human error. No one was fired — this was an honest mistake. As a team, it's important to recognize that this is never an individual's fault — it's a process, culture, or infrastructure issue.」

## 源码泄露事件

- **日期**：2026 年 3 月 31 日
- **直接原因**：npm 构建流水线没排除 `.map` 文件，完整 TypeScript 源码被打包发布
- **发现者**：安全研究员 Chaofan Shou（发现 v2.1.88 包体积异常 59.8MB）
- **规模**：约 1,900 个 TS 文件，51 万行代码
- **下架时间**：数小时内
- **次级事件**：
  - DMCA 通知误伤 8,100+ 仓库（GitHub fork 链式效应）
  - npm 同期出现恶意 axios 版本（1.14.1 / 0.30.4）含 RAT
  - 可能根因：[Bun bug oven-sh/bun#28001](https://github.com/oven-sh/bun/issues/28001)，source map 在生产模式下仍被服务
- **讽刺**：源码里有完整的 Undercover Mode 防泄露系统；2025 年 2 月已发生过一模一样的事故

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]（作者）
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]（被解析对象）
- [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]
- [[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny]]

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_TAOR_Loop]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_工具系统]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_权限系统]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_记忆系统]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_上下文管理]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Harness]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md]]

## 关联其它来源

- [[Claude-Code从入门到精通]] · 前置阅读
