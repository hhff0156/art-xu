---
type: concept
tags:
  - 概念
  - lsp
  - language-server
  - claude-code
  - code-intelligence
  - 大型项目
  - llm-wiki
summary: Language Server Protocol —— Claude Code 通过 code intelligence 插件接入 LSP,把基于 grep 的模糊代码地图升级为符号级精确导航 + 编辑后即时诊断
sources:
  - https://code.claude.com/docs/en/discover-plugins
  - https://code.claude.com/docs/en/how-claude-code-works
  - https://www.youtube.com/watch?v=sBZOZyGheZ8
  - https://microsoft.github.io/language-server-protocol/
aliases:
  - LSP
  - Language Server Protocol
  - 语言服务器
  - code intelligence
updated: 2026-05-23
---

# 概念 · LSP(Language Server Protocol)

## 定义

**LSP(Language Server Protocol)** 是微软在 2016 年提出的开放协议,**把"语言理解"从编辑器里剥离出来**:

> 一份编辑器 + 多种语言 → 多种编辑器 + 多种语言 = N × M 个集成
> LSP 把它降到 N + M:**每个语言只需要一个 Language Server**,每个编辑器只需要实现一次 LSP 客户端。

它提供的能力包括:**跳转定义、查找引用、悬停类型、列出符号、查找实现、调用层级、诊断(errors/warnings)、重命名、补全**等。VS Code 的代码智能就是建立在 LSP 之上的。

## 在 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code|Claude Code]] 里的角色

Claude Code 默认是 **grep-based** 的(见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]] 和 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Code_Map]]),它**自带一个 LSP 工具**,但**默认不挂任何语言**——需要装一个 **code intelligence 插件** 才会启用:

> 官方原话(`/en/discover-plugins#code-intelligence`):
> *Code intelligence plugins enable Claude Code's built-in LSP tool, giving Claude the ability to jump to definitions, find references, and see type errors immediately after edits.*

也就是说:
- **LSP 工具 = Claude Code 自带**(harness 层)
- **Language Server 二进制 = 你自己装**(系统层,如 `gopls`、`pyright-langserver`、`rust-analyzer`)
- **插件 = 把二者粘起来**(配置层,从官方 marketplace 一键装)

## Anthropic 官方 11 个 LSP 插件

来自 [Anthropic Discover Plugins · Code intelligence](https://code.claude.com/docs/en/discover-plugins) 表格:

| 语言 | 插件名 | 需要的二进制 |
|---|---|---|
| C/C++ | `clangd-lsp` | `clangd` |
| C# | `csharp-lsp` | `csharp-ls` |
| Go | `gopls-lsp` | `gopls` |
| Java | `jdtls-lsp` | `jdtls` |
| Kotlin | `kotlin-lsp` | `kotlin-language-server` |
| Lua | `lua-lsp` | `lua-language-server` |
| PHP | `php-lsp` | `intelephense` |
| Python | `pyright-lsp` | `pyright-langserver` |
| Rust | `rust-analyzer-lsp` | `rust-analyzer` |
| Swift | `swift-lsp` | `sourcekit-lsp` |
| TypeScript | `typescript-lsp` | `typescript-language-server` |

> 不在列表里的语言可以**自己写 LSP 插件**:`/en/plugins-reference#lsp-servers`。

安装示例:

```shell
/plugin install pyright-lsp@claude-plugins-official
```

> 如果 `/plugin` Errors 标签显示 `Executable not found in $PATH`,说明你还没装对应的二进制(如 `brew install pyright`)。

## 装上之后,Claude 多了什么能力

官方文档用了两个标题概括 —— **"What Claude gains from code intelligence plugins"**:

### 1. 编辑后即时诊断(Automatic diagnostics)

> *after every file edit Claude makes, the language server analyzes the changes and reports errors and warnings back automatically.*

- 改完文件,**type errors、缺少 import、语法问题自动回流给 Claude**
- 它**当回合内就修**,不用你叫它跑 `tsc` / `pyright` / `cargo check`
- **零额外配置**,装完插件就有

> UI 提示:看到 "diagnostics found" 时按 **Ctrl+O** 可以看到详细 inline 报错。

### 2. 符号级代码导航(Code navigation)

| 能力 | grep 方式 | LSP 方式 |
|---|---|---|
| **找定义** | 全文搜函数名 | `Go to Definition`,跨文件、跨包**精确**跳 |
| **找引用** | grep 调用点(会漏、会误中字符串) | `Find References`,语义级,**不会误判** |
| **类型信息** | 看不到 | Hover 拿到精确类型 |
| **列出符号** | `grep "^class\|^def"` 凑 | `Document Symbols`,结构化 |
| **找实现** | 几乎做不到(尤其是接口/泛型) | `Find Implementations` 直达 |
| **调用层级** | 多轮 grep + LLM 拼凑 | `Call Hierarchy` 直接给图 |

> 官方注:*These operations give Claude more precise navigation than grep-based search, though availability may vary by language and environment.*

## 为什么这是对 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Code_Map]] 的**升级**而不是替代

| | grep-based code map(默认) | LSP-augmented code map(装插件后) |
|---|---|---|
| **匹配精度** | 文本字面 | **语义符号** |
| **跨文件解析** | LLM 自己拼 | 语言服务器算好 |
| **大型项目代价** | 多轮探索吃上下文 | 一跳到位,省 token |
| **维护** | 零 | 装二进制 + 装插件 |
| **依赖** | ripgrep | 每种语言一个 server 进程 |
| **场景** | 任意项目随开随用 | typed language 长期开发 |

> [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]] 的反共识仍然成立:**LLM 不需要预建索引**。但当**项目用强类型语言、且会长期工作**时,LSP 给的精度可以让 Claude **少走多轮 grep**,反而节省整体上下文。
> Anthropic Best Practices 的建议(原文):*If you work with a typed language, install a code intelligence plugin to give Claude precise symbol navigation and automatic error detection after edits.*

## 何时**应该**装 LSP 插件

✅ **典型适用场景**

- typed 语言项目(TS / Rust / Go / Java / C# / Swift / Kotlin / C++)
- 项目规模 ≥ 中型,会长期开发
- 大量跨文件重构、接口实现、依赖追踪
- 希望 Claude 改完代码自己看到 type errors 并修复

❌ **可以不装**

- 脚本、玩具项目、一次性任务
- 内存吃紧的机器(见下文)
- 语言不在支持列表且自己不想写插件

## 已知坑(来自官方 Troubleshooting)

| 症状 | 解释 / 解法 |
|---|---|
| **Language server not starting** | 二进制没装 / 不在 `$PATH`。查看 `/plugin` Errors 标签 |
| **High memory usage** | `rust-analyzer`、`pyright` 在大项目上很吃内存。`/plugin disable <name>` 关掉,退回 grep |
| **False positive diagnostics in monorepos** | workspace 没配好时,内部包的 import 会误报"未解析"——不影响 Claude 编辑能力,可以忽略 |

## LSP 在 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness|鞍具生态系统]] 里的位置

按官方 **"五层核心 + 两大扩展能力"** 分类(详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness#鞍具生态系统全景图]]),**LSP 集成属于"两大扩展能力"之一**,与 Subagents 并列在 Core Layer 之外:

### 五层核心(LSP 不在其中)

| # | 名称 | 与 LSP 的关系 |
|---|---|---|
| 1 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md\|CLAUDE.md]] | 可写"本项目用 LSP 偏好"作为提示,但不直接调用 |
| 2 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks\|Hooks]] | 不相关(Hooks 是 shell 脚本;LSP 是协议) |
| 3 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills\|Skills]] | 不相关(Skills 是 Markdown 指令包) |
| 4 | **Plugins** | **LSP 通过 plugin 形式分发**(`pyright-lsp`、`gopls-lsp` 等 11 个官方插件) |
| 5 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP\|MCP]] | **协议层近亲** —— 都是 JSON-RPC 风格的工具协议,但角色不同(见下文) |

### 两大扩展能力(LSP 在其中)

| 能力 | 给 Claude 的东西 | 何时该开 |
|---|---|---|
| **LSP 集成** ⬅️ **本节主角** | 符号级代码导航 + 编辑后即时诊断 | typed language 长期开发 |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents\|Subagents]] | 独立上下文做调研 / review | 长会话 / 大调研 |

> 这两项**互补不互斥**:LSP 给精度,Subagents 给隔离;一个让单步动作更准,一个让长任务不爆 context。

### LSP vs MCP —— 协议层近亲,但角色完全不同

| | **LSP** | **MCP** |
|---|---|---|
| 协议方向 | "**语言**信息" | "**外部工具**调用" |
| 协议本体 | Microsoft LSP(2016) | Anthropic MCP(2024) |
| 服务进程 | Language Server(`gopls` / `pyright` ...) | MCP Server(GitHub / DB / Figma ...) |
| 启动方 | Claude Code **内置 LSP 工具** + 插件配置 | `claude mcp add` 显式连接 |
| 给 Claude 的 | 代码符号、引用、诊断 | 任意外部世界 |
| 上下文成本 | 仅在调用时返回结果 | tool 定义可 deferred + 调用时返回结果 |

> 一句话区分:**LSP 让 Claude "看懂你的代码";MCP 让 Claude "看到外面的世界"。**
> 这也是为什么 LSP 插件叫"plugin"而不是"MCP" —— 它**直接配置 Claude Code 内置的 LSP 工具**,不引入新协议层。

### 构建顺序里的位置

参照 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness#建议构建顺序]]:

```
CLAUDE.md → Hooks → Skills → Plugins → MCP → LSP + Subagents
                                              ↑
                                         第 6 步:专业化升级
```

> LSP **不是第一步该装的东西** —— 先把前 5 步稳定下来,再用 LSP 给长期 typed 项目加一层精度。一上来就装 LSP,容易因为二进制没就位 / 内存爆 / 误报诊断,反而把体验拖累。

## 与 IDE 里的 LSP 有何不同

- **协议本身一样** —— 复用整个 LSP 生态(`gopls`、`pyright` 这些原本就是给 VS Code / Neovim 用的)
- **客户端不同** —— VS Code 把结果**渲染给人看**,Claude Code 把结果**回流给 Agent 推理**
- **触发时机不同** —— 人是"光标移到哪里查哪里",Agent 是"我刚改完这个文件,有错吗 / 我要找这个符号的引用"

> 一句话:**LSP 让 Claude 也能用上 IDE 级的代码理解,但消费者是 LLM 不是人**。

## 核心洞察

> 默认的 grep + LLM 已经足够强 → 见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]]
> **当项目变大、语言强类型、且会长期工作时,LSP 把 code map 从"模糊文本图"升级为"精确符号图",同时让 Claude 在改完代码后自己看到错误并修复**。
> 这是 Claude Code **从"通用文本 agent"过渡到"工程级 coding agent"的关键升级**。

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Code_Map]] · LSP 是 code map 的**精度升级**,不是替代
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]] · 默认 grep-based 的反共识,LSP 是补强而非否定
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]] · LSP 是第 5 类内置工具:**Code Intelligence**
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]] · LSP 工具内建于 harness,插件配置二进制
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] · 协议层近亲,但角色不同
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] · 另一种扩展路线
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] · 当 LSP 仍不够精确时,subagent 也能调研
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]] · LSP 走的是文件读取,受常规权限约束
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Agentic_Coding]] · 上层方法论
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] · 项目级 LSP 偏好可以写进 CLAUDE.md

## 关联来源

- [Anthropic · Discover plugins — Code intelligence](https://code.claude.com/docs/en/discover-plugins) ← 11 个语言的 LSP 插件清单 + Claude 获得的两项能力
- [Anthropic · How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) ← Code intelligence 作为第 5 类内置工具
- [Anthropic · Best Practices](https://code.claude.com/docs/en/best-practices) ← "若用 typed 语言,装 code intelligence 插件"
- [Microsoft · Language Server Protocol 官方规范](https://microsoft.github.io/language-server-protocol/)
- [Anthropic · Plugins reference(自定义 LSP)](https://code.claude.com/docs/en/plugins-reference#lsp-servers)
- [AI随风 · Claude Code 大型项目最佳实践(YouTube)](https://www.youtube.com/watch?v=sBZOZyGheZ8)

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_LSP|AI Digest · 概念_LSP]](从 AI Digest items 自动提取的反链)
