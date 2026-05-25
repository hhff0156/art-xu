---
type: entity
tags:
  - 公司
  - ai-公司
  - anthropic
summary: Claude 系列大模型与 Claude Code 的研发公司，MCP 协议的发起方，AI 安全研究的领导者
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Claude-Code源码解析.pdf
  - raw/Claude-Opus4.7-System-Card中文版.pdf
updated: 2026-05-20
---

# 公司 · Anthropic

> [!info] 基本信息
> - **核心产品**：Claude 系列模型、[[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]]
> - **关键人物**：[[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny]]（Claude Code 创建者）
> - **协议倡导**：[[3-资源 Resources/AI Digest wiki/概念/概念_MCP|MCP（Model Context Protocol）]]

## 在本知识库中的角色

本知识库中以下来源直接关联 Anthropic：

- [[Claude-Code从入门到精通]] · 大量引用 Anthropic 官方文档与员工分享
- [[Claude-Code源码解析]] · 基于 v2.1.88 源码泄露的设计决策拆解
- [[Claude-Opus4.7-System-Card]] · Anthropic 官方 System Card 中文版

## 主要产品矩阵

| 产品 | 性质 |
|---|---|
| **Claude 系列模型** | Opus 4.6 / Sonnet 4.6 / Haiku 4.5 / **[[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7]]**（2026-04 最新） |
| **Claude Mythos Preview** | 前沿试验模型，能力更强但未公开发布 |
| [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] | 终端原生 AI 编程 Agent |
| MCP | 开放标准（详见 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]]） |
| `claude.ai/code` | Claude Code 的 Web 版本 |

## 关键报告与文档

- **「How Anthropic Teams Use Claude Code」白皮书**：记录内部数据基础设施、安全、营销、法务等团队的真实用法
- **「Agentic Coding Trends Report」**（2026 年初）：78% 会话涉及多文件编辑、平均会话 23 分钟、每会话 47 次工具调用

## 来自的来源

- [[Claude-Code从入门到精通]]

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny]]
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]]

## 工程文化（来自源码泄露事件）

### 2026 年 3 月源码泄露

- 漏源原因：npm 构建脚本没排除 `.map` 文件
- [[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny|Boris]] 公开声明：
  > "This was human error. There was a manual deploy step that should have been better automated. **No one was fired** — this was an honest mistake. As a team, it's important to recognize that this is **never an individual's fault — it's a process, culture, or infrastructure issue**."

**"不怪个人怪流程"** —— 这句话比任何技术分析都更能说明 Anthropic 的工程文化。

### 内外部产品差异（"两个 Claude Code"）

Anthropic 自己用 Claude Code，内部版本比外部版本**更严格**：
- 不粉饰测试结果
- 不写不必要的注释
- 完成前必须验证

> 这不是特权，是产品自信的来源。自己都不用自己的 AI 产品，怎么知道它好不好？

[[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering|Harness Engineering]] 第 8 条原则："**内部和外部应该是同一个产品**"。

## 官方安全机制（来自 System Card）

Anthropic 是 AI 行业**安全机制最系统化**的公司之一。三大支柱：

| 机制 | 关注 | 文档载体 |
|---|---|---|
| [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策\|RSP]] | **风险** —— 不要做危险的事 | 风险报告 |
| [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法]] | **价值** —— 应该怎么做事 | 宪法文档 |
| [[3-资源 Resources/AI Digest wiki/概念/概念_系统安全卡\|System Card]] | **透明度** —— 公开评估结果 | 每次重大发布的 System Card |

### 数据爬取与训练

- 通用网络爬虫 **ClaudeBot**
- 遵循行业标准，尊重 `robots.txt`
- 不访问受密码保护页面、不访问需 CAPTCHA 验证页面
- 与数据工作平台合作时**要求公平合理报酬 + 安全工作环境**

### 独有研究方向

[[3-资源 Resources/AI Digest wiki/概念/概念_模型福祉]] —— 认真对待"AI 模型是否可能拥有道德上值得关注的体验或需求"。这是 Anthropic **独有且独特**的研究方向。

### Anthropic Ireland, Limited

是 Anthropic 通用 AI 模型在欧洲经济区（EEA）的提供者。

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny]] · 员工 · [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] 创建者
- [[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7]] · 当前旗舰模型
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] · 主要产品之一

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] · Anthropic 推出的开放协议
- [[3-资源 Resources/AI Digest wiki/概念/概念_Agentic_Coding]] · Anthropic 推动的范式
- [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]] · Anthropic 在 Claude Code 中实践的工程学科
- [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策]] · 风险评估框架
- [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法]] · 价值对齐机制
- [[3-资源 Resources/AI Digest wiki/概念/概念_系统安全卡]] · 透明度机制
- [[3-资源 Resources/AI Digest wiki/概念/概念_模型福祉]] · 独有研究方向
