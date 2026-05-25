---
title: MCP · API · Hooks · CLI 概念关系图解
created: 2026-05-25
tags: [concepts, developer-glossary, ai-tooling]
---

# MCP · API · Hooks · CLI

> 四个常被混用的词，到底各自是什么？类似词又有哪些？

![[20_Members/marx/attachments/concept-cover-20260525.png]]

## 一句话定位

它们都是 **"让两个东西对话"** 的方式。

区别只在 —— **对话双方是谁、谁主动**。

> [!tip] 看图记忆
> 把四个词想象成 **餐厅的四种点餐方式**：菜单、服务员、国际通用手势、叫号铃。

## 四者定位速查表

| 名称 | 全称 | 本质 | 谁调用谁 | 典型例子 |
|---|---|---|---|---|
| **API** | Application Programming Interface | 接口规范 | 程序 → 程序 | REST 端点、函数签名 |
| **CLI** | Command Line Interface | 人机接口 | 人 → 程序 | `git commit`、`npm install` |
| **MCP** | Model Context Protocol | AI 专用协议 | LLM ↔ 工具 | Claude 调 `vault-media` |
| **Hooks** | (无固定全称) | 事件回调钩子 | 框架 → 你的代码 | Git `pre-commit`、React `useEffect` |

## API · 程序的菜单

![[20_Members/marx/attachments/api-foundation-20260525.png]]

- **本质**：一组**约定好的函数 / 端点**
- **谁用**：另一段程序（不是人，也不是 AI）
- **比喻**：**菜单** —— 上面写着"有什么、怎么点"
- **例子**：REST API、Python 函数签名、SQL 接口

> [!note] 关键
> API 是所有其他形式的**地基**，CLI / MCP / Hook 本质上都在调 API。

## CLI · 人类的服务员

![[20_Members/marx/attachments/cli-terminal-20260525.png]]

- **本质**：让**人**通过终端命令调用程序
- **谁用**：开发者本人
- **比喻**：**服务员** —— 你跟他说话，他帮你去厨房（API）拿菜
- **例子**：`git push`、`npm install`、`ls -la`

> [!info] CLI 是 API 的"人类前端"
> `git push` 背后是 git 一堆内部 API 函数的组合。

## MCP · 给 AI 的国际通用手势

![[20_Members/marx/attachments/mcp-protocol-20260525.png]]

- **本质**：让 **LLM** 调用外部工具 / 数据的**标准协议**
- **谁用**：Claude、Cursor、各类 AI Agent
- **比喻**：**国际通用点餐手势** —— 任何外国人在任何餐厅都能点
- **例子**：Claude 调 `vault-media` 生图、IDE 让 LLM 读文件

> [!important] MCP = AI 版的 API + 标准化
> 底层就是 JSON-RPC。让 **"任何 LLM 调任何工具"** 变成可能。

## Hooks · 餐厅的叫号铃

![[20_Members/marx/attachments/hooks-bell-20260525.png]]

- **本质**：**事件发生时**自动触发你写的代码
- **谁用**：框架 / 平台（不是你主动调）
- **比喻**：**叫号铃** —— 菜上桌时它叫你，而不是你一直问
- **例子**：Git `pre-commit`、React `useEffect`、Webhook

> [!warning] 方向反了
> Hook 是 API 的**反向调用** —— 不是你调它，是它在某个时刻调你。

## 四者层级关系总图

```mermaid
flowchart TD
    人["👤 人"] -->|敲命令| CLI
    LLM["🤖 LLM"] -->|JSON-RPC| MCP
    CLI -->|内部调| API[("API · 地基")]
    MCP -->|内部调| API
    API -.->|事件触发| Hooks[("Hooks · 反向回调")]
    Hooks -.->|执行你的代码| 你的代码["你写的回调"]

    classDef base fill:#d4a52a,stroke:#1a3a5c,color:#1a3a5c
    classDef ai fill:#7a9176,stroke:#1a3a5c,color:#fff
    classDef hook fill:#c97b5e,stroke:#1a3a5c,color:#fff
    class API base
    class MCP,LLM ai
    class Hooks hook
```

**速记**：API 是地基，CLI / MCP 是不同用户群的外壳，Hook 是控制权反向。

## 主动 vs 被动 · 自己写 vs 别人写

![[20_Members/marx/attachments/matrix-2x2-20260525.png]]

| | **我主动调** | **它主动调我** |
|---|---|---|
| **别人写的代码** | API · CLI · MCP · SDK | Hook · Webhook · Callback · Trigger |
| **我自己写的代码** | (普通函数) | Hook 里挂的回调函数 |

> [!tip] 一眼分类法
> 想知道某个词属于哪类？只问两件事：**谁的代码、谁先开口**。

## 类似词 A · 程序间通信

```mermaid
mindmap
  root((API 同类))
    SDK
      封装库
      工具集
      比 API 大一圈
    RPC
      gRPC
      JSON-RPC
      MCP 底层
    Webhook
      HTTP 版 Hook
      事件→POST URL
    HTTP API 风格
      REST
      GraphQL
      SOAP
    IPC
      本机进程间
      管道 / Socket
```

## 类似词 B · 人机接口

```mermaid
mindmap
  root((CLI 同类))
    GUI
      图形界面
      鼠标驱动
    TUI
      终端图形
      vim / htop
    REPL
      交互式 shell
      Python / Node
    Voice UI
      语音交互
      Siri / Alexa
```

## 类似词 C · 扩展机制

```mermaid
mindmap
  root((Hooks 同类))
    Callback
      回调函数
      最通用叫法
    Event Listener
      事件监听
      前端常用
    Trigger
      数据库触发器
      自动化平台
    Middleware
      中间件
      请求处理链
    Plugin / Extension
      插件
      比 Hook 更成体系
```

## 类似词 D · 服务 / 通信架构

```mermaid
mindmap
  root((更上层))
    Service
      Microservice
      被调用的功能单元
    Daemon
      后台常驻服务
    Message Queue
      Kafka
      RabbitMQ
      消息总线
    Protocol
      HTTP / WebSocket
      MCP 本身就是协议
```

## 一句话总结

> [!quote] 全部浓缩
> **API** 是地基；**CLI / MCP** 是同一套能力面向不同"用户群体"（人 / AI）的外壳；**Hooks** 是把控制权反过来的特殊调用方式。其余词都是这四者的**变种或组合**。

```mermaid
flowchart LR
    A["API · 地基"] --> B["CLI · 给人"]
    A --> C["MCP · 给 AI"]
    A -.反向.-> D["Hooks · 事件回调"]
    B --> E(("其余词都是变种"))
    C --> E
    D --> E

    classDef base fill:#d4a52a,stroke:#1a3a5c,color:#1a3a5c
    class A base
```
