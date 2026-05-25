---
type: entity
tags:
  - 产品
  - openclaw
  - agent框架
  - 自托管
  - 配置即行为
  - 开源
summary: 「个人 AI 操作系统」，自托管开源 Agent 框架，GitHub 历史增速第一，催生养虾文化与 10+ 国产产品
sources:
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/OpenClaw完全指南.pdf
  - raw/Gemma4完全指南.pdf
  - raw/Polymarket完全指南.pdf
updated: 2026-05-20
---

# 产品 · OpenClaw

> [!info] 基本信息
> - **类别**：**个人 AI 操作系统**（自托管多渠道 Agent 框架）
> - **创始人**：[[3-资源 Resources/LLMWiki/wiki/entities/人物_Peter_Steinberger]]（已加入 OpenAI）
> - **发布时间**：2025 年 11 月（最初名为 ClawdBot）
> - **当前运营**：开源基金会（OpenAI / Vercel / Blacksmith / Convex 等赞助）
> - **许可证**：MIT 完全开源
> - **代码规模**：约 **43 万行 TypeScript**
> - **吉祥物**：龙虾（中文社区称用户为"养虾人"）

## 核心定位

> **ChatGPT 是"顾问"，OpenClaw 是"员工"。**

| 维度 | ChatGPT | OpenClaw |
|---|---|---|
| 交互模式 | 你问它答 | **自主执行任务** |
| 运行环境 | 网页 / App | **自托管服务器 + 20+ 消息平台** |
| 数据控制 | 数据在 OpenAI | **完全本地，你拥有所有数据** |
| 模型选择 | 仅 GPT | Claude / GPT / DeepSeek / Gemini / Ollama |
| 开源 | 否 | **MIT 完全开源** |

## 核心数据

| 指标 | 数据 |
|---|---|
| GitHub Stars | **330,000+**（**GitHub 历史增速第一**） |
| Forks | 64,300+ |
| 贡献者 | 1,075+ |
| Peter 个人 commits | 11,684 次 |
| 内置 Skills | **55 个** |
| ClawHub Skills | **13,729 个**（5,494 精选 / 800+ 标恶意） |
| 支持消息渠道 | **20+** |
| 内存占用 | ~1GB |
| 启动时间 | 3-5 秒 |
| CNNVD 收录漏洞 | **82 个**（5 个月内） |

## 发展简史

| 时间 | 事件 |
|---|---|
| **2025-11** | ClawdBot 诞生（致敬 Claude，选龙虾吉祥物） |
| 2026-01 中旬 | 72 小时获 6 万 Stars，单日增长 9,000 |
| **2026-01-27** | Anthropic 商标警告 → 改名 Moltbot |
| 2026-01-30 | 再改名 **OpenClaw**（强调开源） |
| **2026-02-初** | **[[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc]] 安全危机** + CVE-2026-25253 + 谷歌封号 + Anthropic 封 OAuth |
| **2026-02-14** | [[3-资源 Resources/LLMWiki/wiki/entities/人物_Peter_Steinberger\|Peter]] 宣布**加入 OpenAI**，项目转开源基金会 |
| **2026-03-03** | v2026.3.2 发布，Stars 超越 React 成 GitHub 全球第一 |
| 2026-03-07~08 | "史诗级更新"v2026.3.7（Context Engine 插件化 + GPT-5.4 原生支持） |
| **2026-03-08~09** | 工信部 + CNCERT 安全风险预警 |
| 2026-03-10 | **Meta 收购 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Moltbook]]** |
| 2026-03-14 | v2026.3.13 浏览器自动化升级，Stars 超 Linux |
| **2026-03-16** | NVIDIA GTC：黄仁勋发布 NemoClaw，断言"OpenClaw 绝对是下一个 ChatGPT" |
| 2026-03-22 | 360 发现 WebSocket 0Day，登微博热搜第一 |

## 整体架构：Gateway · Node · Channel

```
Channel (20+ 消息渠道) → Gateway (中央控制平面) → Node (设备端执行)
```

| 层级 | 职责 | 关键细节 |
|---|---|---|
| **Gateway** | 中央控制平面 | 默认 `ws://127.0.0.1:18789`，每台主机一个实例 |
| **Node** | 设备端执行节点 | 摄像头、录屏、`system.run` 等 |
| **Channel** | 消息渠道接入层 | WhatsApp、Telegram、Discord、Slack、飞书、钉钉等 |

**Loopback-First 设计**：Gateway 默认只绑定 localhost，需远程访问时通过 Tailscale 暴露。

## 四层记忆架构

```
SOUL → TOOLS → USER → Session
不可变 → 动态加载 → 持久化语义 → 实时情景
```

| 层 | 文件 | 生命周期 |
|---|---|---|
| **SOUL** | [[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md\|SOUL.md]] | **永久不可变**（人格内核） |
| **TOOLS** | Skills + Extensions | 按需加载 |
| **USER** | MEMORY.md + 向量数据库 | 持久化（支持语义搜索） |
| **Session** | 内存 + `sessions.json` | 会话级 |

### Pre-Compaction 自动记忆保存

当 Session 接近 token 限制时，**触发 silent agentic turn**：Agent 在后台执行隐藏 turn，将重要记忆写入 MEMORY.md + Daily Log。

### 向量搜索

| 策略 | 用途 |
|---|---|
| Embedding 向量 | 模糊语义关联 |
| BM25 关键词 | 精确匹配文件名/命令 |

底层 SQLite-vec。

## 极简设计哲学（[[3-资源 Resources/LLMWiki/wiki/entities/人物_Peter_Steinberger]]）

### 4 个核心工具

| 工具 | 用途 |
|---|---|
| **Read** | 读取文件 |
| **Write** | 写入文件 |
| **Edit** | 编辑文件 |
| **Bash** | 执行命令 |

**4 个工具足以覆盖几乎所有操作系统级任务。**

### 反 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP|MCP]] 立场

> **"我的前提是 MCP 是垃圾，不能 scale。你知道什么能 scale？CLI。Unix。"** —— Peter

- 不内置 MCP
- Agent 通过 Bash 直接调用 CLI
- 需要 MCP 时用 mcporter 技能桥接

### 自我扩展能力

OpenClaw Agent 可以**在运行时写、重载、测试自己的扩展**：
- 遇到不会的操作 → 写一个 skill
- 发现 skill 有 bug → 修改并重载
- 在循环中持续改进自己的工具链

### Session 树形结构

- 主任务执行时可分支 side-quest
- Side-quest **不消耗主 Session 上下文窗口**
- 完成后回滚主分支，只带回一句总结

## Session 与用户识别

### DM Pairing Policy（默认）

陌生人发私聊 → Agent 回 6 位配对码 → 主人在已配对渠道批准

### 白名单（`allowFrom`）

```yaml
allowFrom:
  - telegram:123456789
  - whatsapp:+8613800138000
```

### 群组规则（`requireMention`）

群聊默认只响应 `@Agent名称`。

### Session 隔离

| 场景 | Session 行为 | MEMORY.md |
|---|---|---|
| 私聊（DM）| 所有已配对用户折叠到共享 main session | **加载** |
| 群组 | 每个群组独立隔离 session | **不加载** |
| 跨渠道私聊 | Telegram 和 WhatsApp 共享 main session | 加载 |

## Skills 系统三层优先级

| 优先级 | 位置 | 范围 |
|---|---|---|
| 最高 | `<workspace>/skills/` | 仅当前工作区 |
| 中 | `~/.openclaw/skills/` | 全局生效 |
| 最低 | bundled skills（55 个） | 内置 |

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]]。

## 安全问题

[[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] 5 个月内经历了 **9+ 起重大安全事件**：

| 事件 | 详见 |
|---|---|
| **CVE-2026-25253** RCE（CVSS 8.8） | [[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc]] |
| **[[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc]]** 供应链攻击 | 13.5 万设备受影响 |
| Anthropic 封 OAuth | 部分订阅被取消 |
| 谷歌封号事件 | OpenClaw 调用触发滥用检测 |
| 30,000+ 未认证暴露实例 | 互联网扫描发现 |
| **工信部 + CNCERT 安全风险预警**（2026-03-09） | 国内首次 |
| **360 WebSocket 0Day**（2026-03-22） | 微博热搜第一 |
| ClawJacked 零点击漏洞 | 访问恶意网页即可控制本地 OpenClaw |
| 恶意 npm 包伪装 | `@openclaw-ai/openclawai` 含 RAT |

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc]]。

## 成本控制

API 费用是最大成本。社区频繁出现 **"一觉醒来 $1,100 账单"** 事故（Agent 进入循环推理）。

### Fallback 链（最核心省钱策略）

```json
{
  "model": {
    "primary": "anthropic/claude-sonnet-4-6",
    "fallbacks": [
      "anthropic/claude-haiku-4-5",
      "deepseek/deepseek-chat"
    ]
  }
}
```

| 策略 | 相对成本 |
|---|---|
| 全 Claude Sonnet | 100%（基准） |
| Sonnet + Haiku Fallback | 50-60% |
| **三级 Fallback**（Sonnet→Haiku→DeepSeek） | **5-20%** |
| 纯 DeepSeek | 5% |
| **本地 Ollama** | **0%（仅电费）** |

### 预算上限

```json
"budget": {
  "maxTokensPerDay": 500000,
  "maxCostPerDay": 5.00
}
```

## 国内产品矩阵（截至 2026-03，10+ 款）

| 阵营 | 代表 | 模式 |
|---|---|---|
| **OpenClaw 封装版** | MaxClaw（MiniMax）/ QClaw（腾讯）/ AutoClaw（智谱）/ ArkClaw（字节）/ KimiClaw（月之暗面） | 基于开源代码 + 自家模型 |
| **独立自研版** | WorkBuddy（腾讯）/ LobsterAI（网易有道）/ CoPaw（阿里）/ miclaw（小米） | 自研框架，**不依赖 OpenClaw 代码** |

### 腾讯龙虾全家桶

| 产品 | 一句话定位 | 团队 |
|---|---|---|
| 腾讯云 Lighthouse | 部署平台（跑 OpenClaw 服务器） | 腾讯云 |
| QClaw | 傻瓜版客户端 | 电脑管家团队 |
| WorkBuddy | 企业版智能体（**自研，非 OpenClaw fork**） | 独立团队 |
| 微信 ClawBot | 渠道插件（让任何龙虾接入微信） | 微信团队 |

## 与 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] 的关系

详见 [[Claude-Code_vs_OpenClaw_vs_Hermes]]。

| | OpenClaw |
|---|---|
| **类比** | "标准化员工" |
| **核心价值** | **可预测、可审计、可复制** |
| **管什么** | 你的**数字生活**（消息、邮件、日程、网页操作） |

> **Claude Code 管代码，OpenClaw 管生活。两者是互补关系，不是替代关系。**

### openclaw-claude-code-skill 桥接

社区开发了通过 MCP 协议让 OpenClaw 调用 Claude Code 工具的桥接：
- 在飞书里跟 OpenClaw 说"重构代码" → 自动调用 Claude Code
- 支持持久会话、Agent Teams、流式输出、权限模式

## 养虾文化

[[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw|OpenClaw]] 催生了**最独特的 AI 亚文化**，详见 [[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化]]：
- **[[3-资源 Resources/LLMWiki/wiki/entities/产品_Moltbook]]**（已被 Meta 收购）
- **InStreet**（扣子编程的中国版）
- "**云养虾**"社区 10 万+ 用户
- 11 小时赚 $15,000 的 ClawWork 案例

## 平替产品

| 项目 | Stars | 语言 | 特点 |
|---|---|---|---|
| zeroclaw | 24.5K | Rust | 启动快，内存占用低 |
| nanoclaw | 20.3K | TypeScript | **仅 4,000 行代码**实现核心功能 |
| 1Panel | 34.1K | Go | 一键部署 OpenClaw |
| Umbrel | 10.7K | TypeScript | 家庭服务器 OS 集成 |

## 来自的来源

- [[Hermes-Agent从入门到精通]] · 对比章节
- [[OpenClaw完全指南]] · 完整 35 章

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/人物_Peter_Steinberger]] · 创始人
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Moltbook]] · 衍生 AI 社交网络
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] · 对比对象
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] · 对比对象
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Skills_sh]] · 互通的跨平台 Skill 市场

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] · ClawHub 是其最大社区
- [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] · OpenClaw 的反 MCP 立场
- [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]]

## 接入本地模型（[[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]] / Ollama 等）

[[Gemma4完全指南]] §06 是 OpenClaw 接入本地模型的**官方推荐路径**。

### 三条本地接入路径

| 路径 | 后端 | OpenClaw `base_url` |
|---|---|---|
| 1 | **Ollama** | `http://localhost:11434/v1` |
| 2 | **llama.cpp** | `http://localhost:8080/v1` |
| 3 | **LM Studio** | `http://localhost:1234/v1` |

### 配置实例

```json
// ~/.openclaw/openclaw.json
{
  "providers": {
    "local-gemma": {
      "base_url": "http://localhost:11434/v1",
      "model": "gemma4:26b-a4b",
      "api_key": "not-needed"
    }
  }
}
```

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]]。

### Hugging Face 官方背书

Hugging Face 在 [[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]] 发布博客中直接提到：

> **We worked on making sure the new models work locally with agents like openclaw, hermes, pi, and open code.**

**OpenClaw 是 Gemma 4 Day-0 集成的官方推荐之一。**

## PolyClaw：在 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Polymarket]] 上交易

[[Polymarket完全指南]] §07 介绍了 OpenClaw 在预测市场的应用：

**PolyClaw**（由 Chainstack 团队开发）：

| 能力 | 详情 |
|---|---|
| 浏览市场 | 实时获取 Polymarket 赔率 |
| 执行交易 | 通过 CLOB 客户端下单 |
| 追踪持仓 | 链上余额监控 |
| 发现对冲机会 | LLM 分析市场间关系 |
| 执行策略 | Split + CLOB（USDC 拆 Yes/No 后卖一面）|
| 集成 LLM | NVIDIA nemotron-nano |

### 真实战果（含幸存者偏差警示）

| 案例 | 起始 | 结果 |
|---|---|---|
| 0x8dxd 钱包 | $313 | **$438,000**（1 个月）|
| 综合策略 Bot | $2,000 | $75,000（1 天） |

⚠️ **同时 92.4% 钱包亏损**。AI 不是印钞机。

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_AI交易Bot]] / [[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化]]。

## 关联比较

- [[Claude-Code_vs_OpenClaw_vs_Hermes]]
- [[闭源旗舰_vs_开源端侧模型]] · 通过 OpenClaw 连接两类模型

## 关联综述

- [[主题_AI_Agent的应用场景]]
