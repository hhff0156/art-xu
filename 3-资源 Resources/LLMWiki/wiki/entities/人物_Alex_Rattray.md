---
type: entity
tags:
  - 人物
  - stainless
  - ceo
  - mcp
  - ai-tools
status: active
created: 2026-05-22
updated: 2026-05-22
sources:
  - "[[2026-05-22 AI Builders Digest]]"
summary: Stainless CEO · 2026-05 公司被 Anthropic 3 亿美元收购 · MCP server 设计与"公司大脑"工作流的智识原创
---

# 人物 · Alex Rattray

> [!info] 基本信息
> - **角色**:[[3-资源 Resources/LLMWiki/wiki/entities/公司_Stainless]] CEO
> - **公司归属**:2026-05 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] 据报道以 **3 亿美元** 收购 Stainless
> - **核心贡献**:实操总结了一套**面向 AI agent 的 MCP server 设计原则 + 公司大脑模式**(下文 5 条)

## 智识原创(2026-10 月在 AI and I 节目)

被 [[3-资源 Resources/LLMWiki/wiki/entities/人物_Dan_Shipper]] 邀请上 [[3-资源 Resources/LLMWiki/wiki/entities/产品_AI_and_I]] 节目,完整分享他在 Stainless 实操出来的 5 条经验。Stainless 业务是"自动生成 API SDK",所以他对"API → tool 形状"这件事有别人没有的实战密度:

### 1. MCP server 要"瘦"

> 工具数量少 · 名字精确 · 输入输出最小,经常还要再套一层 JSON 过滤

→ 反对把 OpenAPI spec 1:1 翻成 MCP tool 的偷懒做法

### 2. 大型 API 用 Dynamic Mode

> 模型只看到三个工具:list endpoints / learn about one / execute it

→ 让模型自己探索 API,不预先列举几百个工具

### 3. 接 Notion / HubSpot 当 Business Copilot

> 把 MCP server 接到现有业务系统,AI 直接在里面动手

→ 不是"AI 帮我写邮件",是"AI 在我的业务系统里干活"

### 4. 公司大脑(Company Brain)

> Claude Code 一直挂着,客户反馈 + SQL 查询存进共用 Git repo

→ Git repo 而非 Notion / Confluence,因为版本化 + 文本化 + AI 友好

### 5. 押注 MCP 的未来是 2 个工具

> `exec_code` + `search_docs`,而不是几百个 bespoke endpoint

→ **这条隐含解释了 Anthropic 为什么收购 Stainless** —— Anthropic 押 1.5 的方向,Stainless 现有 SDK 业务是过渡现金流

## 公司:Stainless

[[3-资源 Resources/LLMWiki/wiki/entities/公司_Stainless]] 主营:**给任意 API 自动生成 SDK**(把 OpenAPI spec → 高质量 Python / TS / Go / Ruby SDK)。这套技术栈被 Anthropic 收购后大概率会:
- 短期:服务于 Claude API 的开发者体验
- 长期:被改造成"MCP server 自动生成器",降低 lean MCP 的写作门槛

## 完整方法论

→ [[MCP-server设计与公司大脑工作流]]

## 关联

- 公司:[[3-资源 Resources/LLMWiki/wiki/entities/公司_Stainless]] · 现归属 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]]
- 采访者:[[3-资源 Resources/LLMWiki/wiki/entities/人物_Dan_Shipper]]
- 平台:[[3-资源 Resources/LLMWiki/wiki/entities/产品_AI_and_I]]
- 衍生方法论:[[MCP-server设计与公司大脑工作流]]
- 关联协议:[[3-资源 Resources/AI Digest wiki/概念/概念_MCP]]
- 来源 digest:[[2026-05-22 AI Builders Digest]]
