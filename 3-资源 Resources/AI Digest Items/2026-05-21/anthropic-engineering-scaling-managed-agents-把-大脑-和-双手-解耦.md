---
date: 2026-05-21
type: ai-content-item
source_type: blog
people: []
companies:
  - 公司_Anthropic
products:
  - 产品_Claude_Managed_Agents
models:
  - 模型_Claude_Sonnet_4.5
  - 模型_Claude_Opus_4.5
concepts: []
url: https://www.anthropic.com/engineering/managed-agents
tags:
  - ai-content-item
  - ai-source/blog
generated_at: 2026-05-20T23:10:55.643Z
---
# Anthropic Engineering:Scaling Managed Agents — 把"大脑"和"双手"解耦

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] Engineering 发了一篇关于 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 架构演进的长文,核心观点是把 agent 拆成三个互相独立的接口:**session**(append-only 的事件日志)、**harness**(调用 Claude、把工具调用路由到对应基础设施的循环)、**sandbox**(Claude 跑代码、改文件的执行环境)。一开始他们把三者塞在同一个容器里,结果出现了经典的"pets vs cattle"问题——容器变成需要手工照料的"宠物":挂了 session 就丢了、卡了只能 SSH 进去 debug,但容器里又混着用户数据,实际无从调试。

> [!quote]
> "harnesses encode assumptions about what Claude can't do on its own. However, those assumptions need to be frequently questioned because they can go stale as models improve."

他们举了一个具体例子:之前为了应对 [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Sonnet_4.5]] 的*"context anxiety"*(快碰到 context 上限时会草草收尾),在 harness 里加了 context reset,但同样的 harness 跑 [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.5]] 时这个问题已经不存在,reset 变成了 dead weight。重构后,harness 把容器当成普通工具调,挂了就当 tool error 抛给 Claude;harness 自己也无状态,挂掉重启用 `wake(sessionId)` + `getSession(id)` 接回事件流。安全侧的核心动作是把 credentials 从 sandbox 里挪出去:git 用 repo 的 access token 在初始化时 clone,然后把 token 从环境里清掉;自定义工具走 MCP 加保险库存储 OAuth token,让 Claude 永远碰不到原始凭证。来源:[Anthropic Engineering](https://www.anthropic.com/engineering/managed-agents)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] Engineering published a deep dive on the [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] architecture, arguing that an agent should be virtualized into three interfaces: **session** (the append-only log of events), **harness** (the loop that calls Claude and routes tool calls), and **sandbox** (where Claude runs code and edits files). Their first design put all three in one container — which became a classic "pets vs cattle" problem: a crashed container lost the session, a stuck container had to be hand-nursed, and because user data lived alongside the harness they essentially couldn't debug it.

> [!quote]
> "harnesses encode assumptions about what Claude can't do on its own. However, those assumptions need to be frequently questioned because they can go stale as models improve."

They give a concrete example: a context-reset they had added to handle [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Sonnet_4.5]]'s *"context anxiety"* (wrapping up prematurely as context filled) became dead weight on [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.5]] where the behavior had vanished. The refactor: the harness now calls the container like any other tool (`execute(name, input) → string`); a dead container is caught as a tool-call error and handed back to Claude; the harness itself is cattle too — on crash, `wake(sessionId)` + `getSession(id)` resumes from the event log. On security, credentials were moved out of the sandbox: Git access tokens are used at init to clone, then removed; custom tools use MCP with OAuth tokens in a vault, so Claude never holds raw credentials. Source: [Anthropic Engineering](https://www.anthropic.com/engineering/managed-agents). #ai/agents #ai/infra

---

## 来源

- 原文链接: https://www.anthropic.com/engineering/managed-agents
- 收录于今日 digest: [[2026-05-21 AI Builders Digest]]
