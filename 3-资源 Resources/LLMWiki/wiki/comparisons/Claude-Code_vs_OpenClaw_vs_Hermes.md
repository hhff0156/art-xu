---
type: comparison
tags:
  - 比较
  - claude-code
  - openclaw
  - hermes
  - agent框架
summary: 三种 Agent 设计范式的对比 —— 交互编码 vs 配置即行为 vs 自主后台+自改进
sources:
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# Claude Code vs OpenClaw vs Hermes Agent

> [!info] 来源
> 本页基于 [[Hermes-Agent从入门到精通]] §16，[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 在用过三个工具半年/数月/最近几周后给出的综合判断。

## 核心论点

> 三个工具不是三条路，是三匹马。你要做的不是挑一匹，是**搞清楚谁拉货、谁赶路、谁看家**。
>
> 真正胜出的不是某个工具，而是**会组合工具的人**。

## 三种设计理念

| | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] |
|---|---|---|---|
| **本质** | 交互式编码 | 配置即行为 | 自主后台 + 自改进 |
| **你的角色** | 坐在终端前指挥 | 写配置文件定义行为 | 部署后偶尔检查 |
| **核心价值** | 实时代码生产力 | 可预测、可审计、可复制 | **自主性 + 自改进** |
| **类比** | 结对工程师 | 标准化员工 | **夜班团队** |

## 完整对比表

| 维度 | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] |
|---|---|---|---|
| **核心理念** | 交互式编码 | 配置即行为 | **自主后台 + 自改进** |
| **记忆机制** | [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md\|CLAUDE.md]] + auto-memory | 多层（SOUL.md + Daily Logs + 语义搜索），透明可控 | **[[3-资源 Resources/AI Digest wiki/概念/概念_三层记忆]] 自改进** |
| **Skill 来源** | 手动安装 | **ClawHub 44000+** 社区 | **Agent 自创 + 社区 Hub** |
| **Skill 维护** | 用户手动 | 用户手动 | **Agent 自动 + 人工干预** |
| **用户建模** | 无 | 基于 SOUL.md 配置 | **Honcho 辩证多维建模** |
| **多平台接入** | 终端为主 | **50+ 消息平台** | 12+ 平台 Gateway |
| **生态规模** | 40+ 内置工具 + [[3-资源 Resources/AI Digest wiki/概念/概念_MCP\|MCP]] | **ClawHub 44000+ Skill** | 40+ 内置工具 + MCP 6000+ |
| **运行模式** | 按需启动 | 按需启动 | **24/7 后台运行** |
| **部署方式** | 本地 CLI（订阅制） | 官方托管 / 自托管（免费+API费） | **$5 VPS / Docker / Serverless** |
| **许可证** | 闭源 + 订阅 | 开源 | **MIT 完全开源** |
| **Skill 互通** | ✅ | ✅ | ✅ |
| **Skill 标准** | [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] | [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] | [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] |

## 用户角色的根本差异

| | 你的角色 |
|---|---|
| **Claude Code** | 坐在终端前指挥（**全程在场**） |
| **OpenClaw** | 写配置文件定义行为（**先期投入**） |
| **Hermes** | 部署后偶尔检查（**几乎不在场**） |

这决定了不同的劳动模式（详见 [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]]）：

- **Claude Code** → in/on the loop
- **OpenClaw** → on the loop（你定规则它执行）
- **Hermes** → 向 out of the loop 推进（Agent 自己造缰绳）

## 场景推荐表

| 场景 | 推荐工具 | 理由 |
|---|---|---|
| 写新功能、重构代码 | **Claude Code** | 需要实时反馈和人的判断 |
| 给团队搭标准化 Agent | **OpenClaw** | SOUL.md 一目了然，可审计可复制 |
| 7×24 小时代码审查 | **Hermes** | cron 调度 + GitHub MCP，无人值守 |
| 个人知识助手 | **Hermes** | 三层记忆跨会话积累，越用越懂你 |
| 搭建客服/社区 Bot | **Hermes** | 原生 12+ 平台 Gateway，多端互通 |
| 快速验证产品想法 | **Claude Code** | 启动快、迭代快、实时调整方向 |
| 高度可控的企业场景 | **OpenClaw** | 配置透明、行为可预测 |
| 长期内容创作项目 | **Hermes + Claude Code** | Hermes 持续调研积累，Claude Code 写稿 |

**最后一行最重要**：很多场景**不是一个工具就能搞定**的。

## 趋同还是分化

### 看似趋同

> 这三个工具在**互相学习对方的长处**。
> - Claude Code 加了 auto-memory，向 Hermes 的持久记忆靠拢
> - OpenClaw 的 ClawHub 巨大，Hermes 也开始建自己的 Skill Hub
> - Hermes 支持 [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] 标准

### 实际分化在加大

| | 不变的本质 | 商业模式驱动 |
|---|---|---|
| **Claude Code** | 人和 AI 的**实时对话** | 订阅制（按时间收费）→ 强化实时交互 |
| **Hermes** | AI 在后台**自主运行** | MIT 开源 + 自托管 → 强化无人值守 |
| **OpenClaw** | **透明可控** | SOUL.md 一眼看清行为 → 强化合规审计 |

商业模式决定产品方向，**底层本质难以趋同**。

## [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io|agentskills.io]] 的意义

| | 之前 | 之后 |
|---|---|---|
| Skill | 绑定特定工具 | **跨工具可移植** |
| 用户投资 | 换工具就归零 | **资产长期保留** |
| 平台关系 | 你绑定平台 | **平台共享生态** |

> 长远影响可能比任何单个工具本身都大。**不管你选哪匹马，马鞍是通用的。**

如果 ClawHub 44000+ Skill 通过 agentskills.io 被 Hermes 直接调用：
> Hermes 的能力边界瞬间就展开了。反过来，Hermes 自动创建和改进的 Skill 也可以反哺回整个生态。

## 花叔的最终判断

> 不要在这三个工具之间做"**选择**"。
>
> 问自己三个问题：
> 1. **什么任务需要我盯着？** → Claude Code
> 2. **什么任务可以放后台跑？** → Hermes
> 3. **什么场景需要透明可审计？** → OpenClaw
>
> 答案自然把它们分到不同的位置上。

## 三种"信任"的形状

| 选择 | 信任来源 |
|---|---|
| **Claude Code**（闭源订阅） | "我信任你的商业动机" |
| **OpenClaw**（透明配置） | "我信任配置文件 = 行为" |
| **Hermes**（开源自托管） | "我信任自己的审计能力" |

## 总结：三匹马，不是三条路

```
Claude Code  ─→  白天团队（人+AI 协作）
OpenClaw     ─→  标准化员工（可审计）
Hermes       ─→  夜班团队（自主运行）
```

> Agent 工具的竞争不会收敛到一个赢家。就像你不会用锤子拧螺丝一样，**交互编码、配置管理、自主运行是三种不同的工作模式，它们会长期共存**。
>
> 真正有意思的问题不是"哪个更好"，**而是"怎么让它们协作"**。[[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io|agentskills.io]] 已经在铺这条路了。

## 关联实体

- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]
- [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]]
- [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]]
- [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]
- [[3-资源 Resources/AI Digest wiki/公司/公司_Nous_Research]]

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_学习循环]]

## [[OpenClaw完全指南]] §33 的校准

OpenClaw 自己对这场对比有更精炼的总结：

> **Claude Code 管代码，OpenClaw 管生活。两者是互补关系，不是替代关系。**
>
> [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 的核心是 "agentic coding tool"
> [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 的核心是 "**self-hosted, multi-channel, agent-native gateway**"

### 养虾人追求的不是更强的 coding benchmark，而是：

- 一个能在 **WhatsApp/Telegram/飞书**里随手叫醒的 Agent
- 一个**长期在线、能积累人格和记忆**的 Agent
- 一个**可自托管、可 hack、可接各种设备**的个人系统

### openclaw-claude-code-skill 桥接

社区开发了通过 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] 协议让 OpenClaw 调用 Claude Code 全部工具的桥接：

```
飞书 → OpenClaw → openclaw-claude-code-skill → Claude Code → 代码库
```

**支持**：持久会话、Agent Teams、流式工具调用、权限模式、预算限制。

**最佳实践（来自 OpenClaw 完全指南）**：

> 用 **OpenClaw** 管理你的数字生活（消息、邮件、日程、网页操作）
> 用 **Claude Code** 管理你的代码库（编码、调试、重构、测试）
> **两者组合是 2026 年最完整的 AI 驱动工作流。**

## OpenClaw 数据校准（截至 2026-03）

[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw|OpenClaw]] 的实际数据让三方对比图更精确：

| | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] |
|---|---|---|---|
| GitHub Stars | 不公开（闭源） | **330,000+**（**GitHub 历史第一**） | 27,000+ |
| 增速记录 | - | 5 个月超越 React 和 Linux | 2 个月 27K |
| 安全事件 | v2.1.88 源码泄露（1 次） | **9+ 起 + CNNVD 82 漏洞 + 工信部预警** | 暂无报告 |
| 创始人去向 | [[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny]] 仍在 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] | [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] **加入 OpenAI** | Nous Research 团队 |
| 关键事件 | 内部产品演进 | **Meta 收购 [[3-资源 Resources/AI Digest wiki/产品/产品_Moltbook]]** | MIT 开源持续维护 |
| 行业地位 | Anthropic 旗舰 | **黄仁勋称"下一个 ChatGPT"** | 自改进先驱 |

## 三方哲学路线一句话总结

| | 哲学 |
|---|---|
| **Claude Code** | **企业级 + Anthropic 自家整套**（CLAUDE.md + 安全 + MCP） |
| **OpenClaw** | **极简 Unix + 反 MCP + 一切皆文本** ([[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] 立场) |
| **Hermes** | **自改进 + 不审查 + 用户控制优先** ([[3-资源 Resources/AI Digest wiki/公司/公司_Nous_Research]] 立场) |

## 关联来源

- [[Hermes-Agent从入门到精通]] · §16 整章（Hermes 视角）
- [[OpenClaw完全指南]] · §33 vs Claude Code（OpenClaw 视角）
