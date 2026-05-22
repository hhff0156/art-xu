---
date: 2026-05-20
type: ai-content-item
source_type: blog
people: []
companies: []
products: []
models: []
concepts: []
url: https://www.anthropic.com/engineering/managed-agents
tags:
  - ai-content-item
  - ai-source/blog
generated_at: 2026-05-20T12:59:39.856Z
---
# Anthropic Engineering — Scaling Managed Agents: Decoupling the brain from the hands

By Lance Martin, Gabe Cemaj, Michael Cohen · [原文 / Article](https://www.anthropic.com/engineering/managed-agents)

Anthropic's engineering team explains the architectural rewrite behind Claude Managed Agents: they moved from a single container that held the "brain" (Claude + harness), the "hands" (sandbox), and the "session" (event log) together — to three decoupled interfaces. The harness now calls the sandbox like any other tool (`execute(name, input) → string`), session state lives in a durable log outside the harness (`getSession(id)`, `emitEvent(id, event)`), and credentials are kept in a vault that Claude's generated code can never reach. Concrete payoff: p50 time-to-first-token dropped ~60% and p95 dropped over 90%, because sessions no longer wait for a container to be provisioned before inference starts. The piece frames the design as an OS-style virtualization play — "designing a system for programs as yet unthought of" — so future harnesses, sandboxes, and even Pokémon emulators can be swapped in without redesigning the whole stack.

> [!quote] Anthropic Engineering
> "The harness doesn't know whether the sandbox is a container, a phone, or a Pokémon emulator."

Anthropic 工程团队详细解释了 Claude Managed Agents 背后的架构重写:他们把原本耦合在一个 container 里的"大脑"(Claude + harness)、"手"(sandbox)、"会话"(事件日志)拆成了三个独立接口。现在 harness 像调用普通工具一样调用 sandbox(`execute(name, input) → string`),会话日志存在 harness 之外的持久存储里(`getSession(id)`、`emitEvent(id, event)`),凭据则被放进一个 Claude 生成代码永远访问不到的 vault。直接的收益是:p50 的 time-to-first-token 降了大约 60%,p95 降了超过 90%,因为 session 不再需要等待 container 起好才能开始 inference。文章把这套设计类比成操作系统级别的虚拟化 —— "为还未出现的程序设计系统" —— 这样未来不管是新的 harness、新的 sandbox,甚至是 Pokémon 模拟器都能挂上去,不用动整条 stack。

> [!quote] Anthropic Engineering
> "harness 并不在意 sandbox 是一个 container、一台手机,还是一个 Pokémon 模拟器。"

#ai/anthropic #ai/agents

---

## 来源

- 原文链接: https://www.anthropic.com/engineering/managed-agents
- 收录于今日 digest: [[2026-05-20 AI Builders Digest]]
