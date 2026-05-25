---
type: concept
tags:
  - 概念
  - ai-bot
  - 预测市场
  - polymarket
  - 量化交易
summary: 在 Polymarket 等预测市场上自动交易的 AI Agent，四层架构：数据/决策/执行/风控
sources:
  - raw/Polymarket完全指南.pdf
updated: 2026-05-20
---

# 概念 · AI 交易 Bot

## 定义

**AI 交易 Bot** 是部署在 [[3-资源 Resources/AI Digest wiki/产品/产品_Polymarket]] 等预测市场上的**自动化 AI Agent**，通过四层架构持续在市场上交易。

> 2026 年 3 月，一个 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code|Claude]] 驱动的 Bot 以 **$313 起步，一个月后变成 $438,000**。
> Polymarket 排行榜前 20 最赚钱钱包中 **14 个是 Bot**。

## 这是本知识库 Agent 工具的真实应用场景

[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] / [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] 这些 Agent 工具，**有了一个真实的"竞技场"**：

| Agent 工具 | 应用 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | **PolyClaw**（Chainstack 开发的官方技能）|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | 大量 Claude Bot 直接驱动交易 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] | 24/7 后台运行 = 完美的 Bot 角色 |
| 本地 Ollama + [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] | 零成本 Bot 后端 |

## 四层架构

> 不管是哪个 Bot，底层架构大同小异，**可以拆成四层来理解**。

### Layer 1：数据层（眼睛和耳朵）

Bot 需要同时监听多个数据源：

| 数据源 | 提供 |
|---|---|
| Polymarket Gamma API | 市场列表 + 实时赔率 |
| CLOB WebSocket | 实时订单流 |
| Polygon 链上数据 | 钱包余额 + token 流转 |
| 新闻 API（Bloomberg / Reuters） | 重大事件触发 |
| 社交数据（X/Twitter）| 情绪分析 |

**越好的 Bot 接入的数据源越多，反应速度越快。**

### Layer 2：决策层（大脑）

主流方案是**多模型集成投票**：

```
多个 LLM 独立预测事件概率
   → trimmed mean 或加权平均聚合
   → 权重按历史 Brier Score 动态调整
```

**Brier Score 越准的模型，下次决策时权重越大。**

#### 4 种决策类型

| 类型 | 触发条件 | 例子 |
|---|---|---|
| **概率偏差交易** | 市场定价 vs 模型预测有显著差 | 市场 40%、模型 60% → 买入 |
| **延迟套利** | Polymarket 价格引擎反应慢 | 抢在重新定价前下单 |
| **新闻驱动** | 实时新闻 → AI 分析影响 | 抢在市场反应前下单 |
| **对冲发现** | LLM 分析市场间逻辑关系 | 找反向头寸组合 |

### Layer 3：执行层（手和脚）

通过 CLOB 提交签名订单。**关键细节**：

| 项 | 详情 |
|---|---|
| 必填字段 | `feeRateBps`（否则被拒绝）|
| 小额订单 | **Simple**（单笔限价单） |
| 大额订单 | **TWAP**（时间加权切片，避免冲击市场）|
| 极大额订单 | **Iceberg**（只显示 20% 真实挂单量）|

### Layer 4：风控层（刹车）

> **这一层决定 Bot 是赚钱工具还是亏钱机器。**

| 机制 | 详情 |
|---|---|
| **Kill switch** | 一键停止所有交易 |
| 最大回撤止损 | 默认 **20%** |
| 四级热度分级 | Normal → Warning → Critical → Max |
| 单市场仓位限额 | 防止过度集中 |
| 每日亏损上限 | 防止单日爆仓 |
| **最低净边际要求** | 默认 **4%**（扣费后不到 4% 不交易）|

## Polymarket 官方 Agents 框架（开源邀请进场）

| 项 | 详情 |
|---|---|
| GitHub stars | **2,700+** |
| Forks | **600+** |
| 技术栈 | Python 3.9 + LangChain + Chroma 向量数据库 |
| 推理 | OpenAI API |
| 执行 | CLOB 客户端 |

> Polymarket **不禁 Bot，给你工具**。

## 主流 AI Bot 产品

### PolyClaw（[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 生态）

| 项 | 详情 |
|---|---|
| 开发方 | Chainstack 团队 |
| 能力 | 浏览市场 / 执行交易 / 追踪持仓 / 发现对冲机会 |
| 执行策略 | Split + CLOB（USDC 拆 Yes/No 后卖一面）|
| 集成 LLM | NVIDIA nemotron-nano |

### Polystrat（Pearl 平台）

| 项 | 详情 |
|---|---|
| 发布 | 2026-02 |
| 定位 | 24/7 自动交易 Agent |
| 一个月内执行 | 超 **4,200 笔交易** |
| 单笔最高回报 | **376%** |
| 钱包密钥 | **用户自持**（Agent 只是执行层）|

### 开源全自动 Bot

GitHub 最成熟项目集成三个模型：

| 模型 | 默认权重 |
|---|---|
| GPT-4o | 40% |
| Claude | 35% |
| Gemini | 25% |

权重按 Brier 分数动态调整，**默认运行在纸盘交易模式，需要通过三道独立门禁才能切换到实盘**。

## 知名 Bot 战绩

| Bot | 起始 | 结果 | 周期 | 核心策略 |
|---|---|---|---|---|
| 0x8dxd 钱包 | $313 | **$438,000** | 1 个月 | 延迟套利 |
| Claude Bot A | $1,000 | $14,216 | 48 小时 | 综合策略 |
| Claude + Cursor Bot | $2,000 | $75,000 | 1 天 | 多模型集成 |
| 集成概率模型 Bot | 未公开 | **$220 万** | 2 个月 | 新闻+社交训练 |

## 重要数据：两极分化

| 指标 | 数据 |
|---|---|
| Bot 在套利策略下利润 | **$206,000**（接近人类的 2 倍） |
| Bot 胜率 | **85%+** |
| **使用 AI Agent 的钱包正 PnL 比例** | **37%**（人类约 7.6%）|
| 92.4% 钱包亏损 | 包含大量使用 AI Agent 的钱包 |

> **AI 确实提高了胜率**，但 37% 的盈利率仍然意味着 **63% 在亏**。

## 竞争环境恶化

| 指标 | 2024 | **2026 Q1** | 变化 |
|---|---|---|---|
| 平均套利窗口 | 12.3 秒 | **2.7 秒** | **压缩 78%** |
| 100ms 以下 Bot 占利润比 | — | **73%** | **绝对主导** |
| 中位套利价差 | — | 0.3% | 几乎无利可图 |

> 如果你的 Bot 反应速度超过 100 毫秒，**你连汤都喝不到**。

## 2026-02 Polymarket 规则变更

| 变更 | 目的 |
|---|---|
| 取消 500ms Taker 延迟 | Taker 订单即时成交 |
| 引入动态 Taker 费用（峰值 1.56%） | **压缩高频套利空间** |
| 200ms 阈值 | 做市 Bot 必须 200ms 内更新价格 |

> **思路：不禁止 Bot，但重塑游戏规则。**

## 给普通人的三条建议

> 这三条比任何策略都重要。

1. **不要试图跟 Bot 比速度**（套利窗口 2.7 秒、73% 利润被 100ms 以下 Bot 拿走）
2. **用 AI 辅助决策，而非自动执行**（让 AI 做研究助理，不是基金经理）
3. **领域专精 > 算法速度**（深耕 NCAA 篮球十年的人对伤病信息的理解，任何通用 AI 都无法替代）

## 关键警示

> **Bot 不是印钞机，它只是把你的策略执行得更快更精确。**
> **如果策略本身是错的，Bot 只会让你亏得更快。**

⚠️ 这些 **$313 → $43.8 万**的故事有**严重的幸存者偏差**。看不到的是成千上万亏损的 Bot。

## 关键洞察

> 关键问题不是"要不要用 AI"，而是**"怎么用 AI 让自己的判断力变得更强"**。
>
> AI 在信息处理速度上碾压人类，**但在特定领域的深度判断力上，人类专家仍然有优势**。

## 关联实体

- [[3-资源 Resources/AI Digest wiki/产品/产品_Polymarket]] · 主要战场
- [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] · PolyClaw 应用
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] · 常用 Bot 引擎

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_预测市场]] · 上游原理
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_本地AI部署]] · Bot 后端选项
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_养虾文化]] · ClawWork 实例

## 关联综述

- [[主题_AI_Agent的应用场景]]

## 关联来源

- [[Polymarket完全指南]] · §07 整章

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_AI交易Bot|AI Digest · 概念_AI交易Bot]](从 AI Digest items 自动提取的反链)
