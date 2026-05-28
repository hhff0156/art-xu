---
date: 2026-05-21
type: ai-content-item
source_type: blog
people: []
companies:
  - 公司_Anthropic
  - 公司_Cloudflare
  - 公司_Daytona
  - 公司_Modal
  - 公司_Vercel
products:
  - 产品_MCP_Tunnels
  - 产品_Claude_Managed_Agents
  - 产品_Vercel_Sandbox
models: []
concepts: []
url: https://claude.com/blog/claude-managed-agents-updates
tags:
  - ai-content-item
  - ai-source/blog
generated_at: 2026-05-20T23:10:55.643Z
---
# Claude Blog:Managed Agents 新增自托管 sandbox 与 [[3-资源 Resources/AI Digest wiki/产品/产品_MCP_Tunnels]]

配套博客宣布从今天起,[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 可以跑在用户自己掌控的 sandbox 里,并连接到企业私网的 MCP 服务器。orchestration、context 管理、错误恢复留在 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 这边,工具执行下沉到企业自己的边界内——文件、仓库、网络策略都不出网。Sandbox 支持的托管方包括 [[3-资源 Resources/AI Digest wiki/公司/公司_Cloudflare]](microVM + 轻量 isolates,零信任注入 secrets,可控 egress)、[[3-资源 Resources/AI Digest wiki/公司/公司_Daytona]](长时运行、可暂停可恢复的完整可组合计算机)、[[3-资源 Resources/AI Digest wiki/公司/公司_Modal]](亚秒级冷启动、支持百万级并发 sandbox、按需 CPU/GPU)、[[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]]([[3-资源 Resources/AI Digest wiki/产品/产品_Vercel_Sandbox]] 在网络边界注入凭证,从不进入 sandbox)。客户案例点名 Amplitude(Design Agent,基于 Cloudflare)、Clay 的 Sculptor(GTM agent,基于 Daytona)、Rogo(金融分析 agent,基于 Vercel Sandbox)。MCP tunnels 让 agent 通过单一出站连接接到企业内网 MCP server,不开任何入站端口、端到端加密,可在 Managed Agents 和 Messages API 中使用,目前在 research preview 阶段。来源:[Claude Blog](https://claude.com/blog/claude-managed-agents-updates)。

The companion Claude blog announces that starting today, [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] can run in a sandbox the customer controls and connect to private MCP servers. Orchestration, context management, and error recovery stay on [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]'s side; tool execution moves into the customer's perimeter — files, repos, network policies, and audit logging stay in place. Supported sandbox providers include [[3-资源 Resources/AI Digest wiki/公司/公司_Cloudflare]] (microVMs + lighter isolates, zero-trust secret injection, controllable egress), [[3-资源 Resources/AI Digest wiki/公司/公司_Daytona]] (long-running stateful "composable computers," pausable/resumable with full state preserved), [[3-资源 Resources/AI Digest wiki/公司/公司_Modal]] (sub-second startup on any image, scales to hundreds of thousands of concurrent sandboxes, on-demand CPU/GPU), and [[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]] ([[3-资源 Resources/AI Digest wiki/产品/产品_Vercel_Sandbox]] injects credentials at the network boundary so they never enter the sandbox). Named customer builds: Amplitude's Design Agent (Cloudflare), Clay's Sculptor GTM-engineering agent (Daytona), and Rogo's institutional-finance analyst agent (Vercel). [[3-资源 Resources/AI Digest wiki/产品/产品_MCP_Tunnels]] lets agents reach internal MCP servers via a single outbound connection — no inbound firewall rules, no public endpoints, traffic encrypted end to end; available in Managed Agents and the Messages API, currently in research preview. Source: [Claude Blog](https://claude.com/blog/claude-managed-agents-updates). #ai/agents #ai/enterprise

---

## 来源

- 原文链接: https://claude.com/blog/claude-managed-agents-updates
- 收录于今日 digest: [[2026-05-21 AI Builders Digest]]
