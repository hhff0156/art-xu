---
date: 2026-05-24
type: ai-content-item
source_type: blog
people: []
companies:
  - 公司_Anthropic
  - 公司_Harvey
  - 公司_Netflix
products:
  - 产品_Claude_Managed_Agents
models:
  - 模型_Claude_Haiku
  - 模型_Claude_Opus
concepts: []
tags:
  - ai-content-item
  - ai-source/blog
generated_at: 2026-05-23T23:08:22.909Z
placeholder_links: true
---
# [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]], Claude Blog

**New in Claude Managed Agents: dreaming, outcomes, and multiagent orchestration** (published May 06, 2026)

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] shipped three updates to [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]]. The headline release is **dreaming**, a research preview where a scheduled process reviews past sessions and memory stores, extracts patterns, and curates memory so agents self-improve between runs, surfacing recurring mistakes, converged workflows, and team-wide preferences that a single agent can't see on its own. Second is **outcomes**: you write a rubric describing what success looks like, and a separate grader (with its own context window so it isn't tainted by the agent's reasoning) evaluates each output and pinpoints what to change. In internal benchmarks, outcomes improved task success by up to 10 points over a standard prompting loop, with +8.4% on docx and +10.1% on pptx generation. Third is **multiagent orchestration**: a lead agent breaks a job into pieces and fans subagents out across a shared filesystem, checking back mid-workflow because every event and agent memory is persistent, with full traces visible in the Claude Console. Early users include [[公司_Harvey]] (~6x completion rates with dreaming on long-form legal drafting), [[公司_Netflix]]'s platform team (parallel build-log analysis across thousands of apps), Spiral by Every (lead agent on [[模型_Claude_Haiku]] delegating drafts to subagents on [[模型_Claude_Opus]], gated by outcomes against their editorial rubric), and Wisedocs (50% faster document reviews with outcomes-graded QA).

> [!quote] Anthropic
> Together, memory and dreaming form a robust memory system for self-improving agents. Memory lets each agent capture what it learns as it works. Dreaming refines that memory between sessions, pulling shared learnings across agents and keeping it up-to-date.

https://claude.com/blog/new-in-claude-managed-agents

**Claude Managed Agents 上新:dreaming、outcomes、multiagent orchestration**(发布于 2026 年 5 月 6 日)

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 一次性给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 发了三个更新。最受关注的是 **dreaming** research preview:一个定时任务会回顾过去的 session 和 memory store,提取模式并整理记忆,让 agent 在两次运行之间自我改进,从而暴露单个 agent 自己看不到的反复犯错、共识工作流以及团队层面的偏好。第二个是 **outcomes**:你写一份描述 "什么算成功" 的 rubric,由一个独立的 grader(拥有自己的 context window,不会被 agent 自己的推理污染)来打分并指出该改什么。Anthropic 内部 benchmark 显示,outcomes 让任务成功率最多提升 10 个百分点,其中 docx 生成 +8.4%、pptx +10.1%。第三个是 **multiagent orchestration**:lead agent 把任务拆给若干 subagent,大家共享同一个文件系统并行执行,因为所有 event 和 agent 记忆都持久化,lead 可以在工作流中途回头查看进度,Claude Console 里能看到完整 trace。早期用户包括 [[公司_Harvey]](dreaming 让长篇法律起草任务的完成率提升约 6 倍)、[[公司_Netflix]] 平台团队(跨数千应用并行分析构建日志)、Spiral by Every(lead 跑在 [[模型_Claude_Haiku]] 上,把起草任务分发给跑 [[模型_Claude_Opus]] 的 subagent,再用 outcomes 按编辑 rubric 把关)、以及 Wisedocs(outcomes 评分让文档 review 速度提升 50%)。

> [!quote] Anthropic
> Memory 和 dreaming 一起构成了一套面向自我改进 agent 的记忆系统。Memory 让每个 agent 在工作中沉淀所学,dreaming 则在 session 之间打磨这份记忆,把多个 agent 的共同 learning 汇总并持续更新。

https://claude.com/blog/new-in-claude-managed-agents

#ai/agents #ai/anthropic #ai/products

---

## 来源

- 收录于今日 digest: [[2026-05-24 AI Builders Digest]]
