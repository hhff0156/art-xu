---
date: 2026-05-20
type: ai-content-item
source_type: blog
people: []
companies: []
products: []
models: []
concepts: []
url: https://claude.com/blog/claude-managed-agents-updates
tags:
  - ai-content-item
  - ai-source/blog
generated_at: 2026-05-20T12:59:39.856Z
---
# Claude Blog — New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels

Published May 19, 2026 · [原文 / Article](https://claude.com/blog/claude-managed-agents-updates)

Anthropic announced two things on the product side of Managed Agents. First, self-hosted sandboxes (public beta): the agent loop stays on Anthropic's infrastructure, but tool execution moves into your own infra or a managed provider — Cloudflare, Daytona, Modal, or Vercel — so sensitive files, packages, and services never leave your perimeter, and you set the CPU/memory/runtime image. Second, MCP tunnels (research preview): a lightweight gateway you deploy makes a single outbound connection, letting agents reach internal databases, private APIs, knowledge bases, and ticketing systems with no inbound firewall rules and no public endpoints. Customer call-outs include Amplitude's Design Agent on Cloudflare, Clay's Sculptor on Daytona, and Rogo's finance analyst agent on Vercel.

Anthropic 在 Managed Agents 的产品侧宣布了两件事。第一,self-hosted sandboxes 进入 public beta:agent loop 仍然跑在 Anthropic 这边,但工具执行被搬到客户自己的基础设施,或者 Cloudflare、Daytona、Modal、Vercel 这些托管 sandbox 提供商上 —— 也就是说敏感文件、依赖、服务都不会离开企业内网,而且 CPU、内存、运行时镜像也都由企业自己控制。第二,MCP tunnels 进入 research preview:客户部署一个轻量级网关,它只发起一条 outbound 连接,agent 就可以访问内部数据库、私有 API、知识库、工单系统,无需开放 inbound 防火墙规则,也无需暴露任何公网端点。文章里点名的客户案例包括 Amplitude 的 Design Agent(基于 Cloudflare)、Clay 的 Sculptor(基于 Daytona)、Rogo 的金融分析师 agent(基于 Vercel)。

#ai/anthropic #ai/enterprise

---

## 来源

- 原文链接: https://claude.com/blog/claude-managed-agents-updates
- 收录于今日 digest: [[2026-05-20 AI Builders Digest]]
