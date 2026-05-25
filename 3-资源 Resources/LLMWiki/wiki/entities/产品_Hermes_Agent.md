---
type: entity
tags:
  - 产品
  - hermes-agent
  - agent框架
  - 自改进
  - nous-research
  - 开源
summary: Nous Research 2026 年 2 月发布的开源 AI Agent 框架，把 Harness Engineering 方法论产品化，MIT 许可证
sources:
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/Gemma4完全指南.pdf
updated: 2026-05-20
---

# 产品 · Hermes Agent

> [!info] 基本信息
> - **类别**：自主后台 + 自改进的 AI Agent 框架
> - **发布方**：[[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]]
> - **发布时间**：2026 年 2 月
> - **当前版本**：v0.7.0（2026-04-03）
> - **许可证**：**MIT**（完全开源）
> - **GitHub stars**：27,000+（发布两个月）
> - **核心定位**：**第一个出厂就带缰绳的 Agent**

## 定位

> 7×24 小时在线、通过 Telegram/Discord 随时可达的**自主后台引擎**。
> 部署在 $5/月 VPS 上，自己跑、自己学、自己进化。

| 维度 | Hermes |
|---|---|
| **用户角色** | 部署后偶尔检查（**不需要在场**） |
| **运行模式** | 24/7 后台运行 |
| **改进方式** | 自动学习 + 自动维护 Skill |
| **类比** | "夜班团队" |

## 是 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering|Harness Engineering]] 的产品化

Hermes 把 Harness 五个组件**全部内建并自动化**：

| Harness 组件 | 手动实现（如 Claude Code） | Hermes 内建 |
|---|---|---|
| 指令层 | 手写 [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md\|CLAUDE.md]] / AGENTS.md | Skill 系统（自动创建+自改进） |
| 约束层 | hooks / linter | Tool permissions + sandbox + toolset |
| 反馈层 | 人工审查 | 自改进 [[3-资源 Resources/AI Digest wiki/概念/概念_学习循环\|学习循环]] |
| 记忆层 | 手动 knowledge base | [[3-资源 Resources/AI Digest wiki/概念/概念_三层记忆]] + Honcho |
| 编排层 | 自搭多 Agent pipeline | delegate_task + cron 调度 |

## 核心架构

```
学习循环 → 三层记忆 → Skill 系统 → 40+ 工具 → 多平台 Gateway
```

| 模块 | 一句话 |
|---|---|
| **学习循环** | 心脏：每次完成任务后自动复盘（详见 [[3-资源 Resources/AI Digest wiki/概念/概念_学习循环]]） |
| **三层记忆** | 大脑：会话/持久/Skill 各司其职（详见 [[3-资源 Resources/AI Digest wiki/概念/概念_三层记忆]]） |
| **Skill 系统** | 技能库：会自我进化的 Markdown 文件 |
| **40+ 工具** | 手脚：执行/信息/媒体/记忆/协调五大类 |
| **多平台 Gateway** | 入口：Telegram / Discord / Slack / WhatsApp / Signal / CLI 等 12+ 平台 |

## 关键数据

| 指标 | 数据 |
|---|---|
| GitHub stars | 27,000+（两个月） |
| 内置工具 | 40+ |
| 支持平台 | 12+ |
| MCP 可接入 | 6,000+ 应用 |
| 子 Agent 并发上限 | **3 个**（注意力分散问题） |
| 最低部署成本 | **$5/月 VPS** |
| 内存占用 | <500MB（不跑本地 LLM） |

## 工具体系

### 五大类工具

| 类别 | 核心工具 | 干什么 |
|---|---|---|
| 执行 | terminal / code_execution / file | 跑命令、执行代码（沙箱）、读写文件 |
| 信息 | web / browser / session_search | 搜索、浏览器、检索历史对话 |
| 媒体 | vision / image_gen / tts | 看图、生图、文转语 |
| 记忆 | memory / skills / todo / cronjob | 操作记忆、管理 Skill、定时任务 |
| 协调 | delegation / moa / clarify | 委派子 Agent、多模型集成、请求澄清 |

### Toolset 按需启用

```yaml
# config.yaml
toolsets:
  - web
  - terminal
  - file
  - skills
  # - homeassistant  # 不需要就注释掉
```

启用越少 → 注意力越集中 → 响应越快 → token 消耗越少。

### MCP 集成

通过 stdio 或 HTTP 连接任意 MCP Server，支持 **per-server 工具过滤**（详见 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]]）。

## delegate_task 多 Agent 协作

最多 **3 个子 Agent** 并发，特点：
- 独立上下文
- 受限工具集（最小权限原则）
- 独立终端会话
- 结果回传给主 Agent

> 3 个并发是 Nous Research 测试得出的"注意力分散临界点"，**不是技术限制**。

## 与 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] 的关系

**不是替代，是分工**（详见 [[Claude-Code_vs_OpenClaw_vs_Hermes]]）：

| | Claude Code | OpenClaw | **Hermes** |
|---|---|---|---|
| 定位 | 交互编码 | 配置即行为 | **自主后台 + 自改进** |
| 你的角色 | 坐终端前 | 写配置 | **部署后偶尔检查** |
| 类比 | 结对工程师 | 标准化员工 | **夜班团队** |

三者**采用相同的 [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] 标准**，Skill 可互通。

## Hermes 模型家族（同名同源）

[[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]] 出品的 Hermes 模型家族：
- Hermes 4: 14B / 70B / 405B
- 8B 版本
- 纯靠**后训练**达到前沿水平（不需要从头预训练）

**Hermes Agent 框架可以用任意 LLM API**（不绑定 Hermes 模型）。

## 核心原则（Nous Research）

> - **用户控制优先**：模型是可控的（steerable），按需调整行为
> - **不审查**："unencumbered by censorship, neutrally aligned"
> - **完全开源**：MIT 许可证
> - **创造力与性能不妥协**

## 来自的来源

- [[Hermes-Agent从入门到精通]] · 完整入门教程

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]] · 发布方
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] · 对比对象（白天）
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] · 对比对象（中间层）
- [[3-资源 Resources/LLMWiki/wiki/entities/人物_Mitchell_Hashimoto]] · Harness Engineering 提出者

## 本地模型后端选项（来自 [[Gemma4完全指南]] §06）

Hermes Agent 支持通过 OpenAI 兼容 API **接入本地模型**（[[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]] / Ollama / llama.cpp / LM Studio）。

Hugging Face 在 Gemma 4 发布博客原话：

> **We worked on making sure the new models work locally with agents like openclaw, hermes, pi, and open code.**

**Hermes 是 Gemma 4 Day-0 集成的官方推荐之一。**

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]]。

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_学习循环]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_三层记忆]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]] · 配合 Gemma 4 实现零成本运行
