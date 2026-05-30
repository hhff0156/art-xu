---
date: 2026-05-22
type: ai-content-item
source_type: podcast
people:
  - 人物_Alex_Rattray
companies:
  - 公司_Stainless
  - 公司_OpenAI
  - 公司_Anthropic
  - 公司_Google
products:
  - 产品_AI_and_I
  - 产品_Cursor
  - 产品_Claude_Code
models: []
concepts:
  - 概念_MCP
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-22T02:57:27.819Z
placeholder_links: true
---
# [[3-资源 Resources/AI Digest wiki/人物/人物_Alex_Rattray]] on [[3-资源 Resources/AI Digest wiki/产品/产品_AI_and_I]]: Inside [[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]] ([原节目](https://www.youtube.com/playlist?list=PLuMcoKK9mKgHtW_o9h5sGO2vXrffKHwJL))

> [!tldr] The Takeaway
> The software companies that figure out how to expose their APIs ergonomically to an LLM, not just to a Python developer, will own the next decade of the internet.

[[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]] founder and CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Alex_Rattray]] runs the company that builds API and SDK infrastructure for [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]], [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]], [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] and most of the names you would recognize. [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] just acquired [[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]] for a reported $300M, which is why his views on [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] design have suddenly become load-bearing for the rest of the industry.

His core claim: we spent twenty years learning how to make a good Python SDK for a Python developer, and we are back at the starting line for LLMs. "We haven't figured out how to expose an API ergonomically to an LLM in the same way that we've figured out how to expose it ergonomically to a Python developer. And that's kind of like a new research problem." A naive one-to-one port of the Stripe OpenAPI spec into [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] tools would consume the entire context budget and still confuse the model.

His fix is counterintuitive. Instead of giving the model "a bajillion tools," give it two: a code-execution sandbox that knows the API's TypeScript SDK, plus a doc-search tool. The model writes code like `stripe.refunds.create` directly, runs it, and reads the docs when it gets stuck. This collapses the [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] design problem into something LLMs are already excellent at (writing code) and pushes the messy product-management work, like handcrafting bespoke endpoints and maintaining an eval matrix across [[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]], [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]], and every underlying model, off the critical path.

He also shared a personal pattern: keep [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] running on his machine and ask it to dump useful customer quotes, SQL queries, and one-off support fixes into a private Git repo. Over time the repo becomes a "company brain" his team can re-query. It is deliberately unstructured because, in his words, "Cloud Code can handle unstructured stuff really well. So you don't have to think about it too hard in advance."

The deeper bet: the future of AI is "cyborgs," meaning agents are half LLM neural net, half traditional CPU software. The model decides; deterministic code executes. The companies that build the bridge between those halves (the API, the SDK, the [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] layer) are the ones [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] just spent $300M to lock down.

> [!tldr] 核心要点
> 真正能搞清楚怎么把 API "面向 LLM" 而不只是"面向 Python 开发者"做得好用的软件公司,会拿下下一个十年的互联网。

[[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]] 创始人兼 CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Alex_Rattray]] 的公司在给 [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]]、[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]、[[3-资源 Resources/AI Digest wiki/公司/公司_Google]] 等绝大多数你能叫得出名字的公司做 API 和 SDK 基础设施。[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 刚刚以传闻 3 亿美元的价格收购了 [[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]],这也是他对 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] 设计的看法突然变成行业必读的原因。

他的核心论断是:我们花了二十年学会怎么给 Python 开发者做一个好用的 Python SDK,而面向 LLM,我们又回到了起跑线。"我们还没搞清楚怎么把一个 API 用 LLM 喜欢的方式暴露出来,就像我们已经搞清楚怎么把 API 用 Python 开发者喜欢的方式暴露出来一样。这是一个新的研究问题。" 把 Stripe OpenAPI 直接一对一映射成 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] 工具会塞满整个 context window,而且会让模型迷失。

他给出的解法很反直觉:与其给模型几百个工具,不如只给两个,一个能调用 API TypeScript SDK 的代码执行沙盒,加一个文档检索工具。模型直接写 `stripe.refunds.create` 这样的代码,跑一下,卡住的时候去查文档。这相当于把 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] 的设计问题塌缩到 LLM 本来就最擅长的事情(写代码)上,把那些繁琐的产品工程工作(手工打造端点、在 [[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]]、[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 以及每个底层模型之间维护 eval 矩阵)从关键路径上挪开。

他还顺手分享了自己的一个习惯:让 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 一直挂在机器上,把有用的客户原话、SQL 查询、临时修 bug 的过程,都塞进一个私有 Git 仓库。久而久之,这个仓库就变成团队可以反复查询的"公司大脑"。他刻意没有给它做结构化,因为"Claude Code 处理乱糟糟的非结构化内容真的很在行,所以你不需要提前想太多"。

更大的赌注是:AI 的未来是"赛博格",一半 LLM 神经网络,一半传统 CPU 软件。模型负责决策,确定性的代码负责执行。能把这两半之间的桥(API、SDK、[[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] 那一层)做得最好的公司,就是 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 这次花 3 亿美元锁定的目标。

#ai/mcp #ai/agents #ai/infrastructure

---

## 来源

- 收录于今日 digest: [[2026-05-22 AI Builders Digest]]
