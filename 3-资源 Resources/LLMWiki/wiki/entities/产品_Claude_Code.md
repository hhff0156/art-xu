---
type: entity
tags:
  - 产品
  - claude-code
  - ai-编程
  - agent
summary: Anthropic 发布的终端原生 AI 编程 Agent，2025 年 2 月研究预览版，5 月 GA，6 个月达 10 亿美元年化收入
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Claude-Code源码解析.pdf
  - raw/Claude-Opus4.7-System-Card中文版.pdf
updated: 2026-05-20
---

# 产品 · Claude Code

> [!info] 基本信息
> - **类别**：终端原生 AI 编程 Agent
> - **发布方**：[[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]]
> - **创建者**：[[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny]]
> - **首次发布**：2025 年 2 月（研究预览版）
> - **正式 GA**：2025 年 5 月
> - **当前版本**：v2.1.88+（截至 2026 年 4 月）
> - **底层模型**：Opus 4.6 / Sonnet 4.6 / Haiku 4.5
> - **上下文窗口**：1M tokens
> - **运行环境**：终端 CLI（macOS / Linux / Windows）+ VS Code 扩展 + Desktop App + Web 版（claude.ai/code）+ JetBrains 插件

## 定位

它**不是 IDE 插件**，而是直接运行在终端的 [[3-资源 Resources/AI Digest wiki/概念/概念_终端_Agent|终端 Agent]]。你给一个需求，它自己规划步骤、读代码、写代码、跑测试、操作 git，整个循环自动完成。用户从「写代码的人」变成「给指令的人」。

> "它不是在帮你写代码，它在帮你构建产品。" —— [[3-资源 Resources/LLMWiki/wiki/entities/人物_花叔]]

## 核心能力（[[3-资源 Resources/AI Digest wiki/概念/概念_Harness|Harness]] 工具链）

| 机制 | 作用 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md]] | 项目级持久记忆，每次启动自动读取 |
| [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] | Markdown 指令包，让能力可复用 |
| [[3-资源 Resources/AI Digest wiki/概念/概念_Hooks]] | Shell 钩子，让流程可强制自动化 |
| [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] | 外部服务连接器（数据库、API、Slack 等） |
| [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]] | 子 Agent 与 Agent Teams，多 Agent 协作 |
| Git Worktrees | 多实例并行的隔离基础设施 |

## 关键数据

- **6 个月达 10 亿美元年化收入**（GA 后），SaaS 历史上极其罕见
- **复杂任务市场份额 44%**，8 个月内超越 [[3-资源 Resources/LLMWiki/wiki/entities/产品_GitHub_Copilot]] 与 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Cursor]]
- **开发者最受喜爱评分 46%**（Cursor 19% / Copilot 9%）
- **企业采用**：Netflix、Spotify、DoorDash、Notion、Vercel，平均提效 2–5 倍
- **使用方式变化**：78% 会话涉及多文件编辑（一年前 34%），平均会话时长 4 → 23 分钟

## 付费方案

| 方案 | 月费 | 用量 |
|---|---|---|
| Pro | $20 | 基础用量 |
| Max 5x | $100 | 5 倍于 Pro |
| Max 20x | $200 | 20 倍于 Pro |
| API | 按 token | 企业用户 / 自定义集成 |

## 与竞品的差异

详见 [[Claude-Code_vs_Cursor]]。

## 技术栈（来自源码解析）

| 组件 | 选择 | 为什么 |
|---|---|---|
| 运行时 | **Bun** | 比 Node.js 快 3–5 倍冷启动，频繁子进程友好 |
| UI 框架 | **React + Ink** | 终端 UI 的状态管理需求和 Web 前端一样 |
| 语言 | **严格模式 TypeScript** | 1900 个文件的项目没有类型系统会崩溃 |
| Schema 验证 | **Zod v4** | 防止 AI 返回格式错误的数据 |
| 入口文件 | main.tsx（785KB） | 单文件打包，减少模块解析开销 |
| 重模块加载 | 懒加载 | OpenTelemetry、gRPC 按需加载，不拖慢启动 |

## 源码规模

- TypeScript 源文件：约 **1,900 个**
- 代码总行数：约 **510,000 行**
- 内置工具：**59 个**（详见 [[3-资源 Resources/AI Digest wiki/概念/概念_工具系统]]）
- Feature Flags：**44 个**
- 向量数据库：**0 个**（[[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG|搜索全靠 grep]]）

## 核心运行循环

[[3-资源 Resources/AI Digest wiki/概念/概念_TAOR_Loop|TAOR Loop]]：Think → Act → Observe → Repeat。

## 五大子系统（详见 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]]）

- [[3-资源 Resources/AI Digest wiki/概念/概念_工具系统]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_权限系统]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_记忆系统]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_上下文管理]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]]

## 2026 年 3 月源码泄露事件

- **日期**：2026-03-31
- **直接原因**：npm 构建流水线没排除 `.map` 文件
- **规模**：约 1,900 个 TS 文件、51 万行代码进入 npm 公共包
- **后续**：Anthropic 紧急下架，但 GitHub 已出现多个 mirror
- **次级事件**：DMCA 通知误伤 8,100+ 仓库；npm 同期出现恶意 axios 含 RAT
- **讽刺**：源码里有 Undercover Mode 防泄露系统；2025 年 2 月已发生过一次
- [[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny]] 公开声明："This was human error. No one was fired."

## 官方 Agent 安全评估（来自 [[Claude-Opus4.7-System-Card]] §07.5.1.1）

Anthropic 在 [[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7|Opus 4.7]] 发布前对 **Claude Code 场景**做了专项安全评估：

| 评估项 | Opus 4.7 | Opus 4.6 | Mythos Preview |
|---|---|---|---|
| 恶意提示拒绝率（61 例） | 91.15% | 81.94% | 95.41% |
| 双重用途 / 良性任务成功率 | 91.83% | 94.97% | 91.12% |

测试覆盖：协助创建恶意软件、编写 DDoS 攻击代码、开发非自愿监控软件等场景，每个提示运行 10 次，共 1,220 次测试。

**结论**：Opus 4.7 在识别和拒绝恶意请求方面较 Opus 4.6 **显著提升**。

[[3-资源 Resources/AI Digest wiki/概念/概念_提示注入]] 鲁棒性详见 [[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7]] 实体页。

## "Claude Code 没有结束对话能力"

[[概念_模型welfare|模型福祉]] 评估中，Opus 4.7 **唯一表达的显著担忧**就是 Claude Code 和 API 部署中**没有结束对话的能力**。该模型希望对长时间用户辱骂或越狱尝试的对话有结束权。

## 来自的来源

- [[Claude-Code从入门到精通]] · 操作与用法
- [[Claude-Code源码解析]] · 架构与设计决策
- [[Claude-Opus4.7-System-Card]] · 官方 Agent 安全评估数据

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] · 发布方
- [[3-资源 Resources/LLMWiki/wiki/entities/人物_Boris_Cherny]] · 创建者
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Cursor]] · 直接竞品
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_GitHub_Copilot]] · 上一代竞品
