---
type: concept
tags:
  - 概念
  - code-map
  - 代码地图
  - claude-code
  - 大型项目
  - agentic-loop
  - llm-wiki
summary: Claude Code 在大型项目中"理解代码"的方式 —— 不预建索引,而是在 agentic loop 中通过 Explore → Plan → Code 隐式构建一张"心智代码地图"
sources:
  - https://code.claude.com/docs/en/best-practices
  - https://code.claude.com/docs/en/how-claude-code-works
  - https://www.youtube.com/watch?v=sBZOZyGheZ8
aliases:
  - Code Map
  - 代码地图
updated: 2026-05-23
placeholder_links: true
---

# 概念 · Code Map(代码地图)

## 定义

**Code Map** 在 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code|Claude Code]] 的语境里**不是一个数据结构,也不是一个文件**,而是 Agent 在 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_TAOR_Loop|agentic loop]] 中**隐式构建**的一张"心智地图":

> Claude 通过 `Read` / `Grep` / `Glob` 等工具**按需探索**项目,在对话上下文里累积出"这个项目长什么样、谁调谁、风险在哪"的全局认识。

它的对立面是 **预建索引(pre-built index)**:Aider 的 `repomap`、传统 IDE 的 symbol cache、向量数据库等都是预建索引。Claude Code **故意不走这条路**(同 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]] 的反共识)。

## 反共识:为什么不预建一张 Code Map

> 51 万行 Claude Code 源码里,**0 个向量数据库,0 个 embedding,0 个 semantic search**。—— 见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]]

原因可以浓缩成三条:

1. **LLM 自己就是最强的"理解引擎"** —— 不需要预先建好的图来帮它理解代码关系;给它 grep 结果它能自己推断调用链。
2. **零维护胜过高精度** —— 预建索引意味着 chunk 大小、embedding 模型、索引重建、跨项目首次冷启动……Claude Code 的承诺是"打开任何项目就能用",任何预处理都是阻力。
3. **上下文窗口已经够大** —— 200K / 1M token 时代,"暴力搜索 + 现读现用"在多数项目里已经够。

## Claude 实际怎么"画"这张地图

[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code|Claude Code]] 官方最佳实践推荐的**四阶段工作流**就是在描述"代码地图怎么长出来":

> **Explore → Plan → Implement → Commit**
> *(原文 "Explore first, then plan, then code" —— [[Anthropic Best Practices]])*

### Step 1 · Explore(画地图)

在 **Plan Mode** 下,Claude 只读不写,用三件套刷出整个相关区域:

```
Glob  →  Grep  →  Read
发现   定位     精读
```

示例 prompt:

```
read /src/auth and understand how we handle sessions and login.
also look at how we manage environment variables for secrets.
```

> 此时 Claude 心里那张"代码地图"开始有 [[src/auth]] 节点、[[概念_环境变量管理|环境变量管理]] 节点,以及它们之间的边。

### Step 2 · Plan(定路线)

让 Claude 输出**详细实施计划**。这一步**是 code map 的"显式化"**——它把刚才隐式累积的认识写成可被你审阅的文字:

> *I want to add Google OAuth. What files need to change? What's the session flow? Create a plan.*

`Ctrl+G` 可以在编辑器里直接改这份计划。

### Step 3 · Implement(沿路施工)

退出 plan mode,Claude 按计划改代码,边改边对照计划验证。

### Step 4 · Commit

写好 message,开 PR。

## 关键工具(画图工具箱)

| 类别 | 工具 | 角色 |
|---|---|---|
| **File operations** | `Read` / `Edit` / `Write` | 读文件 = 把节点的"内容"放进上下文 |
| **Search** | `Glob` / `Grep` | 在地图上跨节点跳跃 |
| **Execution** | `Bash` / `git` | 验证、看 git history |
| **Code intelligence** | LSP 系列 | 把"模糊的代码地图"升级为**精确符号图**(见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP]]) |

> 这 5 类内置工具来自 Anthropic 官方 [[概念_how-claude-code-works|how-claude-code-works]] —— 其中 **Code intelligence** 类别**默认不开**,需要装 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP|LSP 插件]]。

## 大型项目的关键约束:**上下文是有限的**

> Most best practices are based on one constraint: Claude's context window fills up fast, and performance degrades as it fills. —— Anthropic Best Practices

这就意味着 **code map 不是越大越好**,而是要**精炼**:

| 反模式 | 表现 | 解法 |
|---|---|---|
| **The kitchen sink session** | 一个会话里塞了一堆不相关任务,上下文里全是噪音 | `/clear` 切换任务 |
| **The infinite exploration** | 让 Claude "investigate" 但没限定范围,读了几百个文件 | **用 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] 做调研**,主会话只接收摘要 |
| **The over-specified CLAUDE.md** | CLAUDE.md 太长,真正重要的规则被淹没 | 狠剪枝;每行问"删了会出错吗" |
| **Correcting over and over** | 反复纠正 = 上下文被失败方案污染 | 纠正 2 次以上就 `/clear` 重来 |

## 让 Code Map 更精确的官方手段

1. **CLAUDE.md** —— 持久层的"地图图例":构建命令、代码风格、坑、约定。每个 session 自动加载。见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]]。
2. **Skills** —— 域知识/工作流按需加载,不污染默认上下文。见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]]。
3. **Subagents** —— 在**独立上下文**里跑调研、code review,只把摘要送回主会话。见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]]。
4. **MCP servers** —— 接外部工具(GitHub / DB / Figma / 监控),把外部世界拼进 code map。见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]]。
5. **LSP 插件(code intelligence)** —— 把模糊的"文件+行号"升级为**符号级精确地图**。见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP]]。
6. **`/init`** —— 自动扫描项目,给你一份 CLAUDE.md 起步模板。
7. **`@file` 引用** —— prompt 里 `@src/auth/session.ts` 直接把节点拉进上下文,比口头描述精准。
8. **`/context`** —— 看当前 code map 占了多少上下文。

## 与 Aider repomap 的对比

| | Claude Code 的 Code Map | Aider repomap |
|---|---|---|
| **本质** | 上下文中累积的**心智地图** | tree-sitter 预解析出的**符号图谱**(文本形式) |
| **构建时机** | 现读现用,按需扩张 | 启动 / 改动时重建 |
| **介入 LLM 的方式** | 由 LLM 自己选择 `Grep` / `Read` 探索 | 直接把 ranked top-K 符号塞进 system prompt |
| **大型项目策略** | Explore → Plan → 用 Subagent 隔离调研 | top-K 抽样 + token 预算 |
| **依赖** | 无 | tree-sitter + 语言语法 |

> 两条路线**都有效**,Claude Code 选了"用更聪明的模型 + 更朴素的工具"。

## 何时 Code Map 会"画不清"

来自 [[Anthropic Best Practices]] 的 *Avoid common failure patterns* 章节:

1. **没有 verification** —— Claude 画出来看似合理实则错误的实现。修法:测试、截图、可运行的检查。
2. **context 污染** —— 失败方案、不相关闲聊堆积。修法:`/clear` + 更具体的 prompt。
3. **prompt 过于含糊** —— "fix the login bug" → Claude 不知道从哪里开始画地图。修法:指明文件、可能位置、"修好"的标准。
4. **CLAUDE.md 过长** —— 关键规则被淹没。修法:每条规则问"删掉会出错吗"。

## 核心洞察

> **Code Map 不是一个工件,而是一个过程**:它在 agentic loop 里持续生长、被压缩(auto-compact)、被 `/clear` 推倒重来。
> 大型项目里的真正瓶颈不是"地图够不够全",而是**"上下文够不够干净"**。

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_TAOR_Loop]] · Explore = Think + Act 阶段,Plan = Observe + Reflect 阶段
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]] · 为什么不预建索引(同根反共识)
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]] · Read/Grep/Glob 三件套底层
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理]] · code map 不能越长越好
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP]] · 用语言服务器把模糊地图升级为精确符号图
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] · code map 的"持久图例"
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] · 隔离上下文做调研
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] · 按需挂载的领域地图
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] · 把外部世界接进 code map
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]] · 整套 code map 工作流的承载层
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Agentic_Coding]] · 上层方法论

## 关联来源

- [Anthropic · Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)
- [Anthropic · How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Anthropic · Discover plugins(code intelligence)](https://code.claude.com/docs/en/discover-plugins)
- [AI随风 · Claude Code 大型项目最佳实践(YouTube)](https://www.youtube.com/watch?v=sBZOZyGheZ8)
- [[Claude-Code源码解析]] · Ch08(代码搜索视角,见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]] 引用)

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_Code_Map|AI Digest · 概念_Code_Map]](从 AI Digest items 自动提取的反链)
