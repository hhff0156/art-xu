---
type: concept
tags:
  - 概念
  - subagents
  - agent-teams
  - claude-code
  - hermes
  - 多agent
summary: 多 Agent 协作机制，包含 Claude Code 的 Subagents/Agent Teams 与 Hermes 的 delegate_task，对比 Anthropic 三 Agent 架构
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Claude-Code源码解析.pdf
  - raw/Hermes-Agent从入门到精通.pdf
updated: 2026-05-20
---

# 概念 · SubAgents & Agent Teams

## 定义

[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 中的**多 Agent 协作**有三个层级：

1. **多 Worktree 并行**：手动开多个独立 session（Git Worktrees）
2. **Subagents**：在当前主 session 中调一个「专家」处理子任务
3. **Agent Teams**（2026 年 2 月发布）：多个 session 自治协调、互相通信

## Subagents：给主 session 叫个帮手

### 目录结构

```
.claude/agents/
├── security-reviewer.md   # 安全审查专家
├── code-simplifier.md     # 代码精简专家
├── verify-app.md          # 应用验证专家
└── code-architect.md      # 架构设计专家
```

每个 agent 文件可定义：名称、工具集权限、权限模式，甚至指定使用的模型（如安全审查 agent 配只读权限 + 推理更强的模型）。

### 核心价值：独立上下文

> Subagents 最重要的特性**不是「专业分工」，而是独立上下文**。
>
> 每个 subagent 运行在自己的上下文窗口中，**不消耗主 session 的上下文空间**。主 session 对话很长、上下文快满时，调一个 subagent 处理子任务，相当于开了新的"思考空间"。

可以在 prompt 中加「use subagents」让 Claude 主动判断何时分配子任务。

### 实用组合

> `security-reviewer` + `verify-app` 这两个 subagent，覆盖了「写得对不对」和「跑得起来吗」两个最常见的验证需求。
> —— 书中推荐

## Agent Teams：让它们自己协调

2026 年 2 月发布。多个 session 之间能**互相通信、协调分工**，由一个 **team lead** 角色协调。

### 经典模式

#### 1. Writer / Reviewer 模式

```
Writer Agent 写代码 → Reviewer Agent 审代码 → Writer 根据反馈修改 → 迭代
```

类比人类团队：写代码的人易陷自己的思路，审代码的人能从不同角度发现问题。

#### 2. 测试驱动模式

```
Writer Test Agent 写测试 → Writer Impl Agent 写实现满足测试
```

**AI 版的 TDD**。

#### 3. Coordinator Mode（四阶段）

复杂任务自动走：

```
Research（多 worker 并行调查）
  → Synthesis（coordinator 综合发现，生成规格）
  → Implementation（worker 按规格修改）
  → Verification（验证结果）
```

无需手动配置。

## 多 Worktree 并行的基础设施

[[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny]] 日常：本地开 5 个 Claude Code 实例（独立 git checkout）+ 云端 5–10 个 `claude.ai/code` 会话。

### Git Worktrees

```bash
# 启动一个在独立 worktree 中运行的 Claude session
claude --worktree

# 在 Tmux 会话中启动（后台运行）
claude --worktree --tmux
```

### Shell 别名跳转

```bash
alias za="tmux select-window -t claude:0"
alias zb="tmux select-window -t claude:1"
alias zc="tmux select-window -t claude:2"
```

## Fan-out 批处理

### 非交互模式

```bash
claude -p "把这个文件从 JavaScript 迁移到 TypeScript"
```

### Shell 循环并行

```bash
for file in $(cat files-to-migrate.txt); do
  claude -p "Migrate $file from JS to TS" \
    --allowedTools "Edit,Bash(git commit *)" &
done
```

末尾的 `&` 让每个 Claude 实例后台并行。**50 个文件 = 50 个 Claude 同时跑，几分钟完成原本需要一整天的工作。**

### `/batch` 命令

简化版：Claude 交互式规划 → 你确认 → 数十个 agent 并行执行 → 汇总结果。

## 花叔的实战

> 写本书时同时开 **6 个 Claude Code 进程**，每个负责不同章节。2 小时完成 10 章初稿，花费约 50 美金。
> —— [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]

## 花叔总结的几条经验

1. **从 2 个 session 开始就好**，习惯后再加
2. **每个 session 给明确角色**：前端 / 后端 / 测试 / review
3. **用 git 分支隔离一切**：千万不要让多个 session 操作同一分支
4. **定期扫一眼**：每 15-20 分钟看进度，跑偏及时停掉

## 异步与远程

| 功能 | 用途 |
|---|---|
| **Remote Control** | 生成连接链接，手机远程启动本地 session |
| **`/schedule`** | 云端定时任务（电脑关机也跑） |
| **`/loop`** | 本地长时间任务（最多 3 天无人值守） |

## 关键洞察

> 你的工作从「写代码」变成「做项目管理」。把并行工作想象成管理一个远程团队。
> —— [[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny]]

## 源码视角的深度（来自 [[Claude-Code源码解析]]）

### 组织模型：像公司一样运转

源码 `src/utils/swarm/` 实现的核心组织模型：

| 角色 | 职责 | 权限 |
|---|---|---|
| **Team** | 一组 Agent 的容器，负责资源和目标管理 | 最高 |
| **Leader** | 分配任务、审批权限请求、合并结果 | 高 |
| **Teammate** | 执行具体任务、报告进度 | 受限 |

**和真实公司结构几乎一模一样。** Leader 就是 tech lead，Teammate 是开发者，Team 是项目组。

### 三种执行方式

| 方式 | 说明 | 适合 |
|---|---|---|
| **同进程隔离** | 通过 `AsyncLocalStorage` 实现上下文隔离 | 简单并行搜索 |
| **tmux 窗口** | 每个 Agent 独立 tmux 窗格 | 监控进度 |
| **iTerm2 分割窗格** | macOS + iTerm2 专属 | 视觉效果最直观 |

### 邮箱通信（最简单方案）

**Agent 之间不用 API 调用、不用消息队列。用邮箱文件。**

每个 Agent 有邮箱文件。其他 Agent 给它发消息 = 往这个文件里写。Agent 定期检查邮箱读新消息。

> 文件系统是最可靠的通信基础设施，不需要启动额外服务，不会有连接超时，重启后消息还在。延迟高（轮询）但对 Agent 级别的协作（分钟级任务）完全够用。

### 权限冒泡

Teammate 遇到需要确认的操作（如删除文件），权限请求**不直接弹给用户**，而是**冒泡给 Leader**。Leader 决定是否批准。

> 如果 5 个 Agent 同时工作，每个都弹权限确认窗口，用户会被淹没。**Leader 作为中间层批量处理。**

实现：`~/.claude/teams/{teamName}/permissions/{pending,resolved}/` 文件队列 + `.lock` 互斥锁。新版本逐步迁移到邮箱机制。

### Coordinator Mode 反偷懒规则

源码 prompt 明确禁止：

> "Never write 'based on your findings' or 'based on the research.' These phrases delegate understanding to the worker instead of doing it yourself."

Coordinator 收到 Worker 报告后必须**自己理解内容**，再写出包含**具体文件路径、行号、修改方案**的指令。

Verification 阶段：**"Verification means proving the code works, not confirming it exists"** —— 验证者必须实际跑测试，不能只看代码说"看起来没问题"。

### Continue vs Spawn 决策矩阵

| 场景 | 选择 | 原因 |
|---|---|---|
| Research 探索了恰好要编辑的文件 | **Continue** | Worker 已有文件在 context 中 |
| Research 很广但实现很窄 | **Spawn fresh** | 避免探索噪声干扰精准实现 |
| 第一次实现完全错误 | **Spawn fresh** | 错误方法的 context 会锚定重试 |
| 验证另一个 Worker 的代码 | **Spawn fresh** | 验证者应以新鲜眼光看代码 |

### Workers 看不到 Coordinator 和用户的对话

> 每个发给 Worker 的 prompt 必须是**自包含的**，包含所有必要上下文、文件路径、行号和具体要求。

**和很多人想象的多 Agent 系统不同**：很多人以为 Agent 间共享同一对话上下文，实际上每个 Worker 是独立的世界，只看到 Coordinator 给它的那一段指令。

**为什么**：共享上下文听起来方便，但会导致**上下文膨胀** + **信息干扰**（前一个 Worker 的探索噪声影响下一个）。

### Team 生命周期清理顺序

```
1. Kill Panes（先杀进程）
2. Destroy Worktrees
3. 清理 Team 目录
4. 清理 Tasks 目录
```

**为什么顺序重要**：先删目录再杀进程会导致**孤儿进程在 tmux 窗格里不断报错**，又没人清理。

### .worktreeinclude

被 gitignore 的文件（如 `.env`）在 worktree 中可能需要。`.worktreeinclude` 文件列出需从主 repo 复制到 worktree 的 gitignored 文件。

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness_Engineering]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Agentic_Coding]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]] · 权限冒泡机制
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_TAOR_Loop]] · 每个 Agent 自己跑 TAOR

## [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent|Hermes]] 的 delegate_task

[[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] 提供类似机制，但有几个关键差异：

| 维度 | Claude Code | **Hermes delegate_task** |
|---|---|---|
| 角色 | Agent Teams（lead + workers） | 主 Agent → 子 Agents（星形） |
| **并发上限** | 无硬上限（Boris 5 个本地 + 云端） | **硬编码 3 个**（注意力分散问题） |
| 上下文 | 独立 | **独立**（不污染主 Agent） |
| 工具集 | 可指定 | **受限工具集**（最小权限原则） |
| 终端会话 | 共享 git worktree | **每个子 Agent 独立终端会话** |

### 3 个并发的来源

> Nous Research 在测试中发现，**超过 3 个子 Agent 后，主 Agent 的汇总质量会急剧下降**。不是算力不够，是**大模型在整合过多独立信息源时的注意力分散问题**。

### 受限工具集 = 安全机制

> 想象一个场景：你让子 Agent 去网上搜索一段代码，它搜到了一个有恶意注入的代码片段。如果这个子 Agent 同时有 terminal 权限，**它可能会执行这段代码**。但如果它只有 web 权限，搜索结果只会作为文本返回给主 Agent 审查。

**最小权限原则在 Agent 层面的落地。**

## 与 Anthropic 三 Agent 架构的关系

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic|Anthropic]] 在 Agent 设计指南中提出经典的三 Agent 架构：
- **Planner** 负责规划
- **Generator** 负责执行
- **Evaluator** 负责评估

### 与 Hermes delegate_task 的关系

| 维度 | Anthropic 三 Agent | **Hermes delegate_task** |
|---|---|---|
| 角色划分 | **固定角色**（规划/执行/评估） | 任务驱动，角色灵活 |
| 通信方式 | 链式（规划→执行→评估） | **星形**（主↔子） |
| 并行性 | 通常串行 | **最多 3 个并发** |
| 记忆 | 无内置 | 主 Agent 保持完整记忆 |

> Anthropic 的三 Agent 架构是**思维框架**，告诉你"复杂任务可以拆成规划、执行、评估"。
> Hermes 的 delegate_task 是**执行工具**，让你把框架落地。
> **一个管设计，一个管实现。**

## 多 Agent 编排的陷阱

> 多 Agent 编排**容易过度设计**。
> - 不是所有任务都需要拆成子 Agent
> - 如果一个任务在单 Agent 的上下文窗口里就能处理好，**拆分反而会增加通信开销和汇总错误**
> - **只在上下文不够用或者需要并行加速时，才考虑 delegate_task**

经验法则：

> 如果你发现自己要给主 Agent 写很长的汇总指令来整合子 Agent 的结果，**说明任务拆分可能有问题**。好的拆分应该让汇总变得简单：每个子 Agent 的输出是**自包含的、格式统一的、可以直接拼接的**。

## 关联来源

- [[Claude-Code从入门到精通]] · §08（用户视角）
- [[Claude-Code源码解析]] · Ch09（源码视角）
- [[Hermes-Agent从入门到精通]] · §06 / §15（Hermes 视角 + 3 并发的实证）

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents|AI Digest · 概念_SubAgents]](从 AI Digest items 自动提取的反链)
