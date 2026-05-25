---
type: concept
tags:
  - 概念
  - mcp
  - model-context-protocol
  - 协议
  - claude-code
  - hermes
  - openclaw
summary: Model Context Protocol，Anthropic 推出的开放标准，让 AI 工具连接外部数据源和服务
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# 概念 · MCP（Model Context Protocol）

## 定义

**MCP（Model Context Protocol）** 是 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 推出的**开放标准**，让 AI 工具能**连接外部数据源和服务**。

> 把它想象成 Claude Code 的 USB 接口：插上不同的 MCP 服务器，Claude 就获得了对应的能力。

## 与 Skills/Hooks 的定位差异

| 机制 | 解决的问题 |
|---|---|
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] | **教 Claude 知识**（怎么做事） |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]] | **保证执行确定性**（什么时候必须做） |
| **MCP** | **把外面的世界接进来**（数据库、API、第三方服务） |

## 添加 MCP 服务器

```bash
# 添加一个 MCP 服务器
claude mcp add slack -- npx -y @modelcontextprotocol/server-slack

# 查看已安装的 MCP
claude mcp list
```

添加后，MCP 服务器的能力会以「工具」的形式暴露给 Claude。

## 实用 MCP 推荐

| MCP | 能力 | 场景 |
|---|---|---|
| **Slack MCP** | 搜索/发送消息 | 自动同步进度、回复问题 |
| **数据库 MCP** | 直接查询数据库 | 不用手动复制 SQL 结果 |
| **Figma MCP** | 读取设计稿 | 设计直接转代码 |
| **Sentry MCP** | 获取错误日志 | 自动定位线上 bug |
| **GitHub MCP** | 操作仓库/Issue/PR | 自动化项目管理 |

## Boris 的经典用法

[[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny]] 给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 接 Slack MCP：当有人在 Slack 报告 bug 时，Claude 自动读 bug 描述、找代码、修复、提 PR、回复「已修复，PR 在这」。**整个过程无人介入。**

## 配置文件

MCP 配置存在项目根目录的 `.mcp.json`，可跟代码一起提交到 git，**团队成员 clone 后就自动获得相同的 MCP 配置**。

```json
{
  "mcpServers": {
    "slack": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-slack"],
      "env": { "SLACK_TOKEN": "${SLACK_TOKEN}" }
    },
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres", "${DATABASE_URL}"]
    }
  }
}
```

## 安全注意

> MCP 服务器会获得对外部服务的访问权限。添加新的 MCP 前，确认你理解它会访问哪些数据。敏感 token **不要硬编码**在 `.mcp.json` 里，用环境变量引用。

## 在本知识库中的应用

- 由 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 推出，已成为行业事实标准
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 的核心扩展机制之一
- 与 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]]、[[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]] 共同构成 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]]

## MCP 在不同 Agent 框架中的使用

### [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent|Hermes Agent]]

- 支持 **stdio** 或 **HTTP** 两种方式连接任意 MCP Server
- 接入 6000+ 应用

**per-server 工具过滤**（Hermes 独有的精细控制）：

> 一个 MCP Server 可能暴露了 20 个工具，但你可能只想让 Agent 用其中 3 个。**工具过滤让你精确控制暴露给 Agent 的能力范围**。

```yaml
# Hermes config.yaml 接入 GitHub MCP
mcp_servers:
  - name: github
    transport: stdio
    command: npx @modelcontextprotocol/server-github
    env:
      GITHUB_TOKEN: ${GITHUB_TOKEN}
```

### 跨框架共用

MCP 是 Anthropic 推出的开放协议，**[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]、[[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]]、[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 都支持**。

> 这意味着同一个 MCP Server（如 GitHub MCP、Slack MCP）**可以在三个框架间复用**。

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]] · MCP 是工具层标准，agentskills.io 是 Skill 层标准

## [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger|Peter Steinberger]] 的反 MCP 立场

[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 是行业内**唯一明确反对 MCP** 的主流 Agent 框架。Peter 的原话：

> **"我的前提是 MCP 是垃圾，不能 scale。你知道什么能 scale？CLI。Unix。"**

### OpenClaw 的替代方案

1. Agent 通过 **Bash 工具直接调用 CLI 程序**，不需要中间协议层
2. 对于必须 MCP 的场景，用内置 **mcporter** 技能桥接
3. **强制 Agent 自己扩展能力**，而非消费预构建的 MCP 工具集

### 代价

> 不依赖外部预构建工具是有代价的：**Agent 需要更强的模型能力**来"从零写工具"。
> 这也是为什么 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw|OpenClaw]] 推荐使用 Claude Opus 等高能力模型。

## MCP 与 Skills 的关系（互补）

> **MCP 解决"Agent 怎么连工具"**
> **[[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills|Skills]] 解决"Agent 怎么用好工具"**
>
> Skills 本质上是结构化指令文件（SKILL.md），**注入 Agent 的上下文窗口**，提供特定领域的程序化知识。**它坐在 MCP 之上。**
> —— [[3-资源 Resources/AI Digest wiki/产品/产品_Skills_sh]] 核心理念

### 行业现状（截至 2026-03）

- **MCP 已捐赠给 Linux 基金会**，成为 Agent 工具连接的事实标准
- **mcp.so** 收录 18,420+ MCP Servers
- **Smithery** 托管 3,300-7,300+ MCP Server
- 已出现 **skill-to-mcp 桥接工具**，两套生态正在融合

## 三家 MCP 立场对比

| 框架 | MCP 立场 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | **MCP 的主要推动者**（[[公司_Anthropic|Anthropic]] 出品） |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] | 内建支持 + per-server 工具过滤 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | **明确反对**（仅通过 mcporter 桥接） |

## [[3-资源 Resources/AI Digest wiki/人物/人物_Dan_Shipper|Dan Shipper]] 的 5 条设计原则(2026-10)

来自 Dan Shipper(Every CEO)2026-10 月采访 [[3-资源 Resources/AI Digest wiki/人物/人物_Alex_Rattray]](Stainless CEO)的播客 takeaway,2026-05 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 收购 [[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]] 后他重新翻出整理:

1. **MCP server 要"瘦"** — 工具数量少 · 名字精确 · 输入输出最小 · 经常再套一层 JSON 过滤
2. **大型 API 用 Dynamic Mode** — 只暴露 3 个工具:`list_endpoints` / `learn_endpoint` / `execute_endpoint`,模型自己探索
3. **接进 Notion / HubSpot 当 business copilot** — 不是"AI 帮我写邮件",是"AI 在我的业务系统里直接动手"
4. **公司大脑(Company Brain)** — Claude Code 一直挂着,客户反馈 + SQL 查询存进共用 Git repo
5. **押注 MCP 的未来是 2 个工具** — `exec_code` + `search_docs`,不是几百个 bespoke endpoint

→ 完整方法论 + 对 @marx 电影公司的翻译:[[MCP-server设计与公司大脑工作流]]

## 关联来源

- [[Claude-Code从入门到精通]] · §07
- [[Hermes-Agent从入门到精通]] · §06(Hermes 视角 + per-server 过滤)
- [[OpenClaw完全指南]] · §09 / §20(反 MCP 立场 + MCP/Skills 互补关系)
- [[2026-05-22 AI Builders Digest]] · Dan Shipper / Alex Rattray on MCP design

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_MCP|AI Digest · 概念_MCP]](从 AI Digest items 自动提取的反链)
