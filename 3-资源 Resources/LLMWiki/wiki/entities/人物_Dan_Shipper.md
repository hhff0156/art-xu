---
type: entity
tags:
  - 人物
  - every
  - ai-podcast
  - investor
status: active
created: 2026-05-22
updated: 2026-05-22
sources:
  - "[[2026-05-22 AI Builders Digest]]"
summary: Every 联合创始人 / CEO,AI and I 节目主持人,Stainless 早期小额投资人。AI-native 公司方法论与 MCP 设计原则的 messenger
---

# 人物 · Dan Shipper

> [!info] 基本信息
> - **角色**:[[3-资源 Resources/LLMWiki/wiki/entities/公司_Every]] 联创 / CEO · [[3-资源 Resources/LLMWiki/wiki/entities/产品_AI_and_I]] 节目主持人
> - **投资身份**:[[3-资源 Resources/LLMWiki/wiki/entities/公司_Stainless]] 早期小额投资人(2026-05 Anthropic 3 亿美元收购时披露)
> - **影响力**:AI-native company 方法论在英文圈最响亮的声音之一

## 核心信号:2026-05-22 推文

[[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] 据报道以 3 亿美元收购 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Stainless]] 后,Dan 把自己 2026-10 月采访 [[3-资源 Resources/LLMWiki/wiki/entities/人物_Alex_Rattray]](Stainless CEO)的 [[3-资源 Resources/LLMWiki/wiki/entities/产品_AI_and_I]] 播客重新翻出来,提炼出 **5 条 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] 设计原则**(对应一套完整的"公司大脑"工作流):

1. **MCP server 要"瘦"** — 工具数量少 · 名字精确 · 输入输出最小 · 经常再套一层 JSON 过滤
2. **大型 API 用 Dynamic Mode** — 只暴露 3 个工具:`list_endpoints` / `learn_endpoint` / `execute_endpoint`
3. **接进 Notion / HubSpot 当 business copilot**
4. **公司大脑(Company Brain)** — Claude Code 一直挂着,客户反馈 + SQL 查询存进共用 Git repo
5. **押注 MCP 的未来是 2 个工具** — `exec_code` + `search_docs`,而不是几百个 bespoke endpoint

→ 完整方法论:[[MCP-server设计与公司大脑工作流]]

## Every 是什么

- 一家"用 AI 重塑媒体"的公司,2020 年起;员工 ~10 人左右
- 旗下多个 newsletter / 播客 / 工具
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_AI_and_I]] 是其旗舰播客,Dan 跟一线 AI builder / 创业者深度对谈

## 为什么值得关注

- **投资人 + 媒体人 + 实操者**三重身份,提的 takeaway 通常有"已经在自己公司里用过一遍"的实操密度
- 跟 [[3-资源 Resources/LLMWiki/wiki/entities/人物_Swyx]] / [[3-资源 Resources/LLMWiki/wiki/entities/人物_Peter_Yang]] 同属"会思考的 AI 内容创作者"圈层

## 关联

- 媒体公司:[[3-资源 Resources/LLMWiki/wiki/entities/公司_Every]]
- 旗下产品:[[3-资源 Resources/LLMWiki/wiki/entities/产品_AI_and_I]]
- 重要采访对象:[[3-资源 Resources/LLMWiki/wiki/entities/人物_Alex_Rattray]]
- 投资标的:[[3-资源 Resources/LLMWiki/wiki/entities/公司_Stainless]]
- 来源 digest:[[2026-05-22 AI Builders Digest]]
- 衍生方法论:[[MCP-server设计与公司大脑工作流]]
