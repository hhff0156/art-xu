---
type: source
tags:
  - polymarket
  - 预测市场
  - ai-bot
  - 加密
summary: 花叔撰写的 Polymarket 完全指南第二版，73 页 10 章，覆盖预测市场原理、创始人故事、AI 交易军备赛、监管格局
sources:
  - raw/Polymarket完全指南.pdf
updated: 2026-05-20
---

# 预测市场 · Polymarket 完全指南

> [!info] 来源信息
> - **书名**：预测市场 · Polymarket 完全指南
> - **副标题**：AI 交易 · 鲸鱼策略 · 深度实操
> - **作者**：[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 出品
> - **版本**：v2.0.0（2026-03-28，第二版）
> - **总页数**：73 页 · 10 章 · 3 个 Part
> - **声明**：本文档仅供学习参考，不构成投资建议

## 在橙皮书系列中的位置

本书是 [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 橙皮书系列中**唯一非 AI Agent 主题**的一本。但通过 §07 AI 军备赛章节，**它把本知识库的 Agent 工具落地到预测市场这个真实应用场景**。

## 与已有知识库的桥梁

| 主题 | 桥梁 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | **PolyClaw**（Chainstack 团队开发的 OpenClaw Polymarket 技能） |
| [[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化]] | **ClawWork**："OpenClaw 在 Polymarket 上对赌人类，月入数万美元" |
| [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]] | Polymarket 是本地 Agent 的真实战场 |
| [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]] | AI Bot 用 LangChain + Chroma 向量数据库 vs Karpathy LLM Wiki |

## 核心论点

1. **预测市场 = 用钱投票的真相机器**（Galton 公牛实验 + Hayek 价格信息论）
2. **Polymarket 2024 美国大选成名战** —— Trump 58-60%，民调 50:50，**预测市场赢**
3. **22 岁辍学生的两百亿帝国** —— Coplan 16 岁买 ETH（$0.3）创业
4. **AI Bot 已占领 Polymarket** —— 排行榜前 20 中 **14 个是 Bot**
5. **暗面**：以色列军事机密泄露案 + UMA 预言机被操纵 + **92.4% 钱包亏损**
6. **群雄逐鹿**：Polymarket vs Kalshi 双寡头（合计估值 **420 亿**）+ 多家追赶者
7. **三张面孔的根本张力**：金融衍生品 vs 赌博 vs 信息工具
8. **监管博弈**：CFTC 联邦放开 + 内华达州禁 + 国会"预测市场即博彩法"

## 章节速览

| 章节 | 核心产出 |
|---|---|
| **认知篇** | |
| §01 用钱投票的真相机器 | [[3-资源 Resources/AI Digest wiki/概念/概念_预测市场]] 原理（群体智慧 + Hayek） |
| §02 22 岁辍学生的两百亿帝国 | [[3-资源 Resources/AI Digest wiki/人物/人物_Shayne_Coplan]] 故事 |
| §03 成名之战 2024 美国大选 | Trump 58-60% vs 民调 50:50 |
| **实战篇** | |
| §04 从零开始（注册/充值/下注）| 操作教程 |
| §05 谁在赚钱（鲸鱼图鉴） | 链上追踪指南 |
| §06 六把钥匙赚钱策略 | 信息优势 / 体育 / 套利等 |
| **§07 AI 军备赛**：当 Bot 占领预测市场 | [[3-资源 Resources/AI Digest wiki/概念/概念_AI交易Bot]] 四层架构 |
| **深水区** | |
| §08 暗面：争议、操纵与亏损 | 以色列军事泄露 / UMA 操纵 / 25% 虚假交易 |
| §09 群雄逐鹿：预测市场战国时代 | Polymarket vs [[3-资源 Resources/AI Digest wiki/产品/产品_Kalshi]] + 监管博弈 |
| §10 未来：预测市场往何处去 | $POLY 代币 / 美国版 App / 监管前景 |

## 关键数据

| 指标 | 数据 |
|---|---|
| Polymarket 估值（洽谈中） | **200 亿美元** |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Kalshi]] 估值 | **220 亿美元** |
| 2025 全行业交易量 | **400 亿美元**（2024 年 4 倍） |
| Galton 公牛实验 | 787 人中位数 1207 磅 vs 实际 1198 磅（**误差 <1%**） |
| Coplan 16 岁买 ETH 价 | **$0.30**/枚 |
| Polymarket 排行榜前 20 Bot 占比 | **14 / 20** |
| Polymarket Agents 框架 GitHub stars | **2,700+** |
| 套利窗口压缩 | 12.3 秒 → **2.7 秒** |
| 100ms 以下 Bot 吃掉利润占比 | **73%** |
| **92.4% 钱包亏损** | 仅 7.6% 盈利 / 仅 0.51% > $1000 |
| 哥伦比亚大学发现虚假交易量 | **25%**（2024-12 峰值 60%）|

## 关键引文

> **价格是人类发明的最高效的信息聚合器。**
> —— Hayek《知识在社会中的运用》（1945）

> **AI 在信息处理速度上碾压人类，但在特定领域的深度判断力上，人类专家仍然有优势。**

> **关键问题不是"要不要用 AI"，而是"怎么用 AI 让自己的判断力变得更强"。**

> **Bot 不是印钞机，它只是把你的策略执行得更快更精确。如果策略本身是错的，Bot 只会让你亏得更快。**

## AI 军备赛的关键案例（§07）

| 案例 | 起始 | 结果 | 周期 | 策略 |
|---|---|---|---|---|
| 0x8dxd 钱包 | $313 | **$438,000** | 1 个月 | 延迟套利 |
| Claude Bot A | $1,000 | $14,216 | 48 小时 | 综合策略 |
| Claude + Cursor Bot | $2,000 | $75,000 | 1 天 | 多模型集成 |
| 集成概率模型 Bot | 未公开 | **$220 万** | 2 个月 | 新闻+社交训练 |

⚠️ **但 92.4% 钱包亏损** —— **幸存者偏差严重**。

## 暗面事件汇总

| 事件 | 涉及金额 | 性质 | 时间 |
|---|---|---|---|
| 以色列军事机密泄露 | $100 万+ | 内幕交易（93% 胜率交易者）| 2024-2026 |
| 马杜罗事件 | $43 万 | 行动前数小时精准下注 | 2026-01 |
| **UMA 预言机操纵**（乌克兰矿产协议）| $700 万 | 大户翻转结算结果 | 2025-03 |
| 诺克斯堡黄金失踪 | $350 万 | 操纵结算 | 2025-03 |
| UFO 解密文件 | $1,600 万 | 错误结算 YES | 2025-12 |
| 结算漏洞攻击 | 未知 | API + 链上转移 USDC | 2026-02 |

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] · 作者
- [[3-资源 Resources/AI Digest wiki/人物/人物_Shayne_Coplan]] · Polymarket 创始人
- [[3-资源 Resources/AI Digest wiki/人物/人物_Robin_Hanson]] · Futarchy 概念提出者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Polymarket]] · 主角
- [[3-资源 Resources/AI Digest wiki/产品/产品_Kalshi]] · 主要对手

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_预测市场]] · 核心原理
- [[3-资源 Resources/AI Digest wiki/概念/概念_AI交易Bot]] · §07 整章

## 关联综述

- [[主题_AI_Agent的应用场景]]

## 关联其它来源

- [[OpenClaw完全指南]] · §31 养虾文化提到 ClawWork
- [[Hermes-Agent从入门到精通]] · 本地 Agent 可用于 Polymarket
- [[Gemma4完全指南]] · 本地模型可作 Polymarket Bot 后端
