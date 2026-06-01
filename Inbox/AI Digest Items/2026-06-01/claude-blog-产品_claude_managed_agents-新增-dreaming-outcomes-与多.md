---
date: 2026-06-01
type: ai-content-item
source_type: blog
people: []
companies:
  - 公司_Anthropic
  - 公司_Harvey
  - 公司_Netflix
  - 公司_Every
  - 公司_Wisedocs
products:
  - 产品_Claude_Managed_Agents
  - 产品_Spiral
models:
  - 模型_Claude_Haiku
  - 模型_Claude_Opus
concepts: []
url: https://claude.com/blog/new-in-claude-managed-agents
tags:
  - ai-content-item
  - ai-source/blog
generated_at: 2026-05-31T23:12:25.548Z
---
# Claude Blog:[[产品_Claude_Managed_Agents]] 新增 dreaming、outcomes 与多 agent 编排 #ai/agents

[[公司_Anthropic]] (Claude Blog) shipped three upgrades to [[产品_Claude_Managed_Agents]] aimed at letting agents handle complex work with far less steering. The headline is **dreaming**, a research preview: a scheduled process reviews an agent's past sessions and memory stores, extracts patterns (recurring mistakes, workflows agents converge on, preferences shared across a team), and curates memory so agents improve between sessions. **Outcomes** lets you write a rubric of what "good" looks like; a separate grader runs in its own context window, so it is not swayed by the agent's reasoning, scores the output, and sends it back for another pass until it clears the bar. The numbers: outcomes lifted task success by up to 10 points over a standard prompting loop, with +8.4% on docx and +10.1% on pptx generation in internal benchmarks. **Multiagent orchestration** lets a lead agent split a job and delegate to specialists, each with its own model, prompt, and tools, working in parallel on a shared filesystem. Early adopters: [[公司_Harvey]] saw completion rates rise about 6x with dreaming; [[公司_Netflix]]'s platform team uses orchestration to surface issues recurring across thousands of apps; [[产品_Spiral]] by [[公司_Every]] runs a lead agent on [[模型_Claude_Haiku]] that delegates drafting to [[模型_Claude_Opus]] subagents with outcomes enforcing quality; and [[公司_Wisedocs]] cut review time by 50%.

> [!quote] When there is too much work for a single agent to do well, multiagent orchestration lets a lead agent break the job into pieces and delegate each one to a specialist with its own model, prompt, and tools.

🔗 [原文 / Article](https://claude.com/blog/new-in-claude-managed-agents)

[[公司_Anthropic]](Claude Blog)为 [[产品_Claude_Managed_Agents]] 带来了三项升级,目标是让 agent 在几乎不需要人工引导的情况下处理复杂任务。头条是 **dreaming(做梦)**,目前是 research preview:一个定时进程会回顾 agent 过去的会话和记忆库,提炼其中的模式(反复犯的错、agent 们趋同的工作流、团队共享的偏好),并整理记忆,让 agent 在不同会话之间持续自我改进。**outcomes** 则让你写一份「什么叫好」的评分标准(rubric);一个独立的 grader 在自己的 context window 里运行,因此不会被 agent 的推理带偏,它给输出打分并退回重做,直到达标为止。数据上:outcomes 相比标准 prompting 循环把任务成功率最多提升了 10 个百分点,内部 benchmark 中 docx 生成 +8.4%、pptx +10.1%。**多 agent 编排** 让一个 lead agent 拆分任务,分派给各有自己模型、prompt 和工具的专才 agent,在共享文件系统上并行工作。早期用户:[[公司_Harvey]] 用 dreaming 后完成率提升约 6 倍;[[公司_Netflix]] 平台团队用编排找出在数千个应用中反复出现的问题;[[公司_Every]] 旗下的 [[产品_Spiral]] 用跑在 [[模型_Claude_Haiku]] 上的 lead agent 把起草工作分派给 [[模型_Claude_Opus]] 子 agent,并用 outcomes 保证质量;[[公司_Wisedocs]] 则把审阅时间缩短了 50%。

> [!quote] 当一个 agent 的活儿多到一个人干不好时,多 agent 编排让 lead agent 把任务拆块,分派给各有自己模型、prompt 和工具的专才。

🔗 [原文 / Article](https://claude.com/blog/new-in-claude-managed-agents)

---

## 来源

- 原文链接: https://claude.com/blog/new-in-claude-managed-agents
- 收录于今日 digest: [[2026-06-01 AI Builders Digest]]
