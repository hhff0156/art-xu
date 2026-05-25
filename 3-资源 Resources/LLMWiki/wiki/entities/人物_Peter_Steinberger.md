---
type: entity
tags:
  - 人物
  - openclaw
  - openai
  - 创始人
summary: 奥地利开发者，OpenClaw 创始人，2026 年 2 月加入 OpenAI，被 Sam Altman 称为「genius」
sources:
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# 人物 · Peter Steinberger

> [!info] 基本信息
> - **国籍**：奥地利
> - **背景**：iOS / macOS 开发圈知名开发者
> - **核心作品**：[[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]]（2025 年 11 月一个周末项目）
> - **当前雇主**：OpenAI（2026-02-14 加入）
> - **OpenClaw 个人 commits**：**11,684 次**

## 关键时间线

| 时间 | 事件 |
|---|---|
| **2025 年 11 月** | 一个周末写了 **ClawdBot**（致敬 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic\|Anthropic]] Claude → Claw = 爪子，选龙虾作吉祥物） |
| 2026 年 1 月中旬 | 72 小时获 6 万 GitHub Stars，单日增长 9,000 Stars |
| **2026-01-27** | Anthropic 商标警告，被迫改名 **Moltbot**（Molt = 蜕壳） |
| 2026-01-30 | 再次改名 **OpenClaw**（强调开源属性） |
| **2026-02-14** | **加入 OpenAI**，Sam Altman 亲自发推欢迎，称其为「genius」 |
| 2026 年 3 月 | OpenClaw 超越 React 和 Linux 成为 GitHub 历史增速第一 |

## 加入 OpenAI 的关键决策

为消除社区担忧，Peter 做了几件事：

1. **OpenClaw 转为开源基金会运营**，保持项目独立
2. **OpenAI 仅作为赞助商之一**（与 Vercel、Blacksmith、Convex 并列），**不控制项目方向**
3. OpenAI 承诺让他继续投入 OpenClaw 的开发

### 加入时的声明

> **"I'm a builder at heart... What I want is to change the world, not build a large company."**
>
> （我骨子里是个建造者。我想改变世界，而不是建一家大公司。）

## 核心技术立场

### Unix 哲学的坚定推崇者

> **"CLI 才是智能体连接世界的终极接口。"**

[[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] 的极简设计直接来自这一信念：
- 仅 4 个核心工具：Read / Write / Edit / Bash
- 不需要为每个服务写集成
- Agent 只要能运行命令行，就能操作一切

### 反 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP|MCP]] 立场

> **"我的前提是 MCP 是垃圾，不能 scale。你知道什么能 scale？CLI。Unix。"**

OpenClaw **故意不内置 MCP**（几乎所有其它 Agent 框架都集成了 MCP）：
- Agent 通过 Bash 工具直接调用 CLI 程序
- 需要 MCP 的场景通过 mcporter 技能桥接
- 强制 Agent 自己扩展能力，而非消费预构建工具集

这是行业内最具争议的设计立场之一。

## AI Agent 行业人才争夺战

Peter 加入 OpenAI 是 2026 年 AI 人才争夺战的标志性事件。几周后：

- **Meta 收购** [[3-资源 Resources/LLMWiki/wiki/entities/产品_Moltbook]]（OpenClaw 衍生的 AI Agent 社交网络）
- Meta Superintelligence Labs（前 Scale AI CEO Alexandr Wang 领导）吸收创始团队

> **同时被 OpenAI 和 Meta 关注的项目，是 2026 年 AI 圈的最大风向标之一。**

## 与 [[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny]] / [[3-资源 Resources/LLMWiki/wiki/entities/人物_Mitchell_Hashimoto]] 的对比

| | Peter Steinberger | [[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny]] | [[3-资源 Resources/LLMWiki/wiki/entities/人物_Mitchell_Hashimoto]] |
|---|---|---|---|
| 角色 | 创始人 + 周末项目作者 | Claude Code 创建者 | Terraform 创造者 |
| 公司归属 | OpenAI（前 OpenClaw 维护者） | Anthropic | 个人项目 + HashiCorp |
| 立场 | **反 MCP + 极简 Unix** | MCP 标准的主要使用者 | Harness Engineering 命名者 |
| 代表作 | [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] | [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] | Ghostty（个人项目） |

## 来自的来源

- [[OpenClaw完全指南]] · §03 创始人故事

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] · 创始作品
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Moltbook]] · OpenClaw 衍生产品（已被 Meta 收购）
