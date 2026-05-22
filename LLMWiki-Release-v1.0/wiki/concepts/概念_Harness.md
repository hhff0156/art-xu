---
type: concept
tags:
  - 概念
  - harness
  - claude-code
  - 工具链
summary: Claude Code 的扩展生态总称 —— Skills + Hooks + MCP + 多 Agent + CLAUDE.md 组合而成的个性化工具链
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Claude-Code源码解析.pdf
updated: 2026-05-20
---

# 概念 · Harness（工具链）

## 定义

**Harness** 是 [[产品_Claude_Code]] 用户**围绕 Claude 搭建的能力扩展层**。它不是单个工具，而是一整套机制的组合：

```
CLAUDE.md      →  项目持久记忆（建议）
Skills         →  可复用指令包（建议）
Hooks          →  生命周期强制脚本（强制）
MCP            →  外部世界连接器（强制）
SubAgents      →  多 Agent 协作
Plugins        →  上述四者的打包
```

## 关键洞察

> Claude Code **真正的价值不是它本身有多强，而是你能在它身上接多少东西**。
> —— [[人物_花叔]]

Harness 让 Claude Code 从"终端工具"变成"可以无限生长的工作台"。

## 三大扩展机制的协作关系

| 机制 | 本质 | 确定性 | 关键词 |
|---|---|---|---|
| [[概念_Skills]] | Markdown 指令包 | 高但非 100%（advisory） | 教 Claude **怎么做事** |
| [[概念_Hooks]] | Shell 脚本钩子 | 100% 确定执行 | 在关键节点**自动执行检查** |
| [[概念_MCP]] | 外部工具连接器 | 100% | 把**外面的世界**接进来 |

> Skills 教 Claude 怎么做事，Hooks 在关键节点自动执行检查，MCP 把外面的世界接进来。

## Plugins：打包好的扩展

Skills、Hooks、MCP 各自独立可用，组合才真正厉害。**Plugins** 就是这种组合的打包：

> 一个「代码智能」Plugin，可能同时包含：
> - 一个 Skill：告诉 Claude 如何利用符号导航理解代码结构
> - 一个 Hook：编辑后自动运行类型检查
> - 一个 MCP：连接语言服务器获取精确符号信息

`/plugin` 命令浏览插件市场。

## 协同工作示例

> **场景**：收到 bug 报告 → 定位问题 → 修复 → 跑测试 → 提交 PR → 通知相关人
>
> ```
> Slack MCP        Skill                 Hook                 Slack MCP
> 接收 bug 报告  →  fix-issue 标准流程  →  PostToolUse 跑测试 →  通知修复结果
> ```
>
> 三者单独有价值，组合就是完整的自动化 bug 修复流水线。

## 花叔的 Harness 规模

- **60+ 个 [[概念_Skills|Skills]]**
- 覆盖：内容创作、电子书出版、视频制作、数据分析、项目管理
- 每天 70% 工作量通过 Harness 完成

## 构建建议

> 不要想着一上来就搭一套完整的扩展体系。从你最痛的那一个重复操作开始：
> - 总在口述规则？写个 [[概念_Skills|Skill]]
> - 总忘记跑 lint？加个 [[概念_Hooks|Hook]]
> - 总在手动倒腾数据？接个 [[概念_MCP|MCP]]
>
> 一个一个加，慢慢你的 Claude Code 就变成了一个**为你量身定制的工作台**。

## 在本知识库中的应用

Harness 是 [[产品_Claude_Code]] 区别于 [[产品_Cursor]] 等 IDE Agent 的关键护城河（详见 [[Claude-Code_vs_Cursor]]）。

## 用户侧 Harness vs 产品侧 Harness

| | 用户侧 Harness（本页） | 产品侧 Harness Engineering |
|---|---|---|
| 视角 | 用户怎么扩展 Claude Code | Anthropic 怎么构建 Claude Code |
| 内容 | Skills / Hooks / MCP / Plugins | [[概念_工具系统]] / [[概念_权限系统]] / [[概念_记忆系统]] / [[概念_上下文管理]] / [[概念_SubAgents]] |
| 知识层 | 用户文档 | 源码设计决策 |
| 详见 | 本页 | [[概念_Harness_Engineering]] |

## 60/40 法则（来自 [[Claude-Code源码解析]]）

> Claude Code 好用，**60% 靠模型能力，40% 靠 Harness 工程**。

| | 含义 |
|---|---|
| 60% 模型 | 选对底层模型比什么都重要 |
| 40% Harness | 同样模型套上不同 Harness 就是完全不同的产品 |

**两者缺一不可。**

## 关联概念

- [[概念_Harness_Engineering]] · 方法论层（10 条原则 + 决策检查清单）
- [[概念_CLAUDE_md]]
- [[概念_Skills]]
- [[概念_Hooks]]
- [[概念_MCP]]
- [[概念_SubAgents]]
- [[概念_终端_Agent]]

## 关联来源

- [[Claude-Code从入门到精通]] · §01、§07、§08（用户侧）
- [[Claude-Code源码解析]] · Ch01、Ch12（产品侧 + 60/40 法则）
