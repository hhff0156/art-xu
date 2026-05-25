---
type: concept
tags:
  - 概念
  - harness
  - claude-code
  - 工具链
  - lsp
  - subagents
summary: Claude Code 的扩展生态总称 —— 五层核心(CLAUDE.md / Hooks / Skills / Plugins / MCP) + 两大扩展能力(LSP 集成 / Subagents)组合而成的个性化工具链
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Claude-Code源码解析.pdf
  - https://code.claude.com/docs/en/discover-plugins
updated: 2026-05-23
---

# 概念 · Harness(工具链)

## 定义

**Harness** 是 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 用户**围绕 Claude 搭建的能力扩展层**。它不是单个工具,而是一整套机制的组合,可以浓缩成 **5 + 2 结构**:

```
五层核心(Core Layer)
├─ CLAUDE.md   →  上下文文件,告诉规范和结构(始终在上下文)
├─ Hooks       →  钩子,自动化触发(事件驱动)
├─ Skills      →  技能,专业工作流包(按需加载,虚线)
├─ Plugins     →  插件,打包分发(组合上述)
└─ MCP         →  服务器,连接外部系统(按需加载,虚线)

两大扩展能力(Extension Layer)
├─ LSP 集成    →  符号级代码导航 + 编辑后即时诊断
└─ Subagents   →  子代理 · 探索与编辑分离
```

> 完整可视化见下文 [[#鞍具生态系统全景图]] 章节。

## 鞍具生态系统全景图

> **核心承载**:鞍具(Harness)
> **公式**:Claude Code 的生态系统 = **五层核心 + 两大扩展能力**

### 五层核心(Core Layer)

| # | 名称 | 一句话定位 | 加载方式 | 详见 |
|---|---|---|---|---|
| 1 | **CLAUDE.md** | 上下文文件 —— 告诉规范和结构 | **每个 session 始终加载** | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] |
| 2 | **Hooks** | 钩子 —— 自动化触发的脚本 | 事件触发(deterministic) | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]] |
| 3 | **Skills** | 技能 —— 专业工作流包 | **按需加载**(描述常驻,内容懒加载) | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] |
| 4 | **Plugins** | 插件 —— 打包分发 | 安装时启用(可禁用/卸载) | 见下方"Plugins" |
| 5 | **MCP** | 服务器 —— 连接外部系统 | **按需加载**(tool search) | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] |

> ⚠️ **虚线语义**:**Skills 和 MCP** 在图中是虚线框,意思是**它们按需加载,不始终在上下文中** —— 这是它们能无限扩展能力却不撑爆 context 的关键设计。CLAUDE.md / Hooks / Plugins 则是"常在"或"事件触发"。

### 两大扩展能力(Extension Layer)

| 能力 | 一句话定位 | 何时该加 | 详见 |
|---|---|---|---|
| **LSP 集成** | 符号级代码导航 + 编辑后即时诊断 | typed language 长期开发(TS/Rust/Go/Java/Python/C++/C#/Swift/Kotlin/Lua/PHP) | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP]] |
| **Subagents** | 子代理 · 探索与编辑分离 | 长会话 / 大调研 / 独立 review | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] |

> 这两项**不是"核心"** —— 它们更靠近**专业化升级**:LSP 把 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Code_Map]] 从模糊文本图升级为精确符号图;Subagents 把长任务从主上下文里隔离出去。

### 建议构建顺序

```
CLAUDE.md → Hooks → Skills → Plugins → MCP → LSP + Subagents
   ①         ②        ③         ④        ⑤      ⑥
```

| 顺序 | 为什么放这一步 |
|---|---|
| ① **CLAUDE.md** | 零依赖、立即见效。`/init` 一键起步。**没有它,后面所有规则都飘在 prompt 里**。 |
| ② **Hooks** | 把"老忘记跑 lint"这种**确定性问题**先用确定性方案解决,不要交给 Claude 自觉。 |
| ③ **Skills** | 重复 prompt 3 次以上的工作流,沉淀成 Skill。**按需加载**,不污染默认上下文。 |
| ④ **Plugins** | 把 Skills + Hooks + MCP 打包,**社区/团队共享**,从 `/plugin` 市场拿现成的。 |
| ⑤ **MCP** | 接外部世界(GitHub / DB / Figma / Notion / 监控)。**最后接是因为它跨进程、跨网络,排障成本最高**。 |
| ⑥ **LSP + Subagents** | 进入"专业化升级"阶段。LSP 给精确符号图,Subagents 给隔离上下文。 |

> **不要一上来就上全套**。每加一个先用一段时间,确认它"省下的麻烦 > 它带来的复杂度"再加下一个。

## 鞍具组件速查表

把"五层核心 + 两大扩展能力"的 7 个组件按 **4 个维度**横向对比 —— 这张表的真正价值在最后一列 **"常见误区"**:每一行都对应一个**用户实际踩过的坑**。

| 组件 | 是什么 | 何时加载 | 最适用场景 | ⚠️ 常见误区 |
|---|---|---|---|---|
| **[[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md\|CLAUDE.md]]** | Claude 自动读取的上下文文件 | **每次会话** | 项目特定约定、代码库知识 | **把应放在 Skill 中的可复用专业知识塞进来**(导致文件膨胀,规则被淹没) |
| **[[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks\|Hooks]]** | 在关键时刻运行的脚本 | **由事件触发** | 自动化一致行为、捕获会话学习 | **用提示词做应该自动运行的事情**(把确定性需求交给 Claude 自觉) |
| **[[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills\|Skills]]** | 针对特定任务类型的打包指令 | **按需加载,当相关时** | 跨会话和项目的可复用专业知识 | **把所有内容都堆到 CLAUDE.md 里**(没用 Skills 的按需特性) |
| **Plugins** | 打包的技能、钩子和 MCP 配置 | **配置后始终可用** | 在组织内分发有效的设置 | **让好的设置停留在"部落知识"中**(没打包成 plugin 复用) |
| **[[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP\|LSP]]** ⭐ | 通过语言特定服务器提供实时代码智能 | **配置后始终可用** | 符号级导航和类型语言的自动错误检测 | **以为它默认启用**(其实必须装对应 plugin + 二进制) |
| **[[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP\|MCP 服务器]]** | 连接外部工具和数据的接口 | **配置后始终可用** | 让 Claude 访问无法直接触及的内部工具 | **在基础配置还没搞好之前就先建 MCP 连接**(本末倒置) |
| **[[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents\|Subagents]]** ⭐ | 针对特定任务的独立 Claude 实例 | **被调用时** | 探索与编辑分离、并行工作 | **在同一会话里同时跑探索和编辑**(上下文被污染) |

> ⭐ 标记的是**两大扩展能力**(LSP / Subagents),其余 5 项是**五层核心**。详见 [[#鞍具生态系统全景图]]。

### 速查表能马上回答的 7 个问题

| 你心里冒出的问题 | 答案在哪一列 |
|---|---|
| 这个组件**到底是干嘛的**? | "是什么" |
| 它**何时进入 Claude 的视野**? | "何时加载" |
| 它**最该被用来解决什么问题**? | "最适用场景" |
| 我**会不会用错**? | "常见误区" |
| 它和 CLAUDE.md / Skill 怎么分工? | 横向看相邻两行 |
| 我该不该现在就装它? | 对照 [[#建议构建顺序]] |
| 它属于核心还是扩展? | 看 ⭐ 标记 |

### 三大"误区聚类"

把 7 条误区归类,会发现它们其实围绕**三个反复出现的认知错误**:

1. **"什么都往 CLAUDE.md 里塞"**(CLAUDE.md 误区 + Skills 误区)
   → 没理解 CLAUDE.md 是**护栏**而非手册,Skills 才是**按需加载**的专业知识载体。修法见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md#核心心法]]。

2. **"用提示词解决确定性问题"**(Hooks 误区 + MCP 时序误区)
   → 把确定性需求(每次提交跑 lint)和外部世界连接(查 DB)交给 prompt + 自觉,而不是用 Hooks / MCP 显式实现。

3. **"扩展能力被误以为是默认能力"**(LSP 误区 + Subagents 误区 + Plugins 误区)
   → 没意识到 LSP 要装 plugin + 二进制、Subagents 要显式调用、好的本地设置要打包成 plugin 才能跨人复用。

> 这三类误区**几乎覆盖了所有 Harness 翻车现场**。

## 构建优先级金字塔

> **核心心法**:从底层往上逐级构建,**每一层都是上层的基础**。跳过底层直接搭顶层 = 空中楼阁。

### 金字塔示意图

```
                ╱──╲              ← 顶 · 5
               ╱ 5  ╲                MCP Servers + Subagents
              ╱──────╲               扩展外部连接 & 子代理
             ╱   4    ╲            ← 4
            ╱──────────╲             Plugins(插件)
           ╱     3      ╲             打包 Skills + Hooks + MCP · 一键分发
          ╱──────────────╲          ← 3
         ╱       2        ╲           Skills(技能)
        ╱──────────────────╲          按需加载的专业工作流 · 渐进式披露
       ╱─────── 1 ─────────╲        ← 2
      ╱                      ╲         Hooks(钩子)
     ╱     CLAUDE.md(底层)  ╲        事件触发的自动化脚本(lint·format·经验记录)
    ╱──────────────────────────╲    ← 1 · 底层
   ════════════════════════════════    CLAUDE.md(上下文文件)
     代码库可导航性(Pre-Layer 0)      每次会话自动读取 · 代码库的"地图"+"规矩"
   目录结构清晰 · .ignore 排噪 · 轻量级代码地图  ← 0 · 元基础(金字塔之外)
```

### 每一层的角色

| 层 | 组件 | 一句话定位 | 关键属性 |
|---|---|---|---|
| **顶 · 5** | **MCP Servers + Subagents** | 扩展外部连接 & 子代理 | 连接内部服务 / 复杂探索任务 |
| **4** | **Plugins** | 打包 Skills + Hooks + MCP · 一键分发 | 团队 / 社区资产沉淀 |
| **3** | **Skills** | 按需加载的专业工作流 · 渐进式披露 | 跨会话 / 跨项目可复用 |
| **2** | **Hooks** | 事件触发的自动化脚本 · lint · format · 经验记录 | 确定性,无遗漏 |
| **1 · 底** | **CLAUDE.md** | 每次会话自动读取 · 代码库的"地图"+"规矩" | **一切的基础** |
| **0 · 地基** | **代码库可导航性** | 目录结构清晰 · `.ignore` 排噪 · 轻量级代码地图(见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Code_Map]]) | **元基础**,本身不是 Harness 组件 |

> ⚠️ 注意:本金字塔的"顶层"把 **MCP 和 Subagents 合并成一层**,且**没有把 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP|LSP]] 画进来**。原因见下文 [[#LSP 为什么不在金字塔里]]。

### 为什么是这个顺序(构建顺序与理由)

| # | 该层 | 为什么必须在它之上的层之前先建好 |
|---|---|---|
| **0** | **代码库可导航性** | **金字塔之外的元基础** —— 一个 1000 文件没 `.ignore` 的代码库,CLAUDE.md 写得再好也救不回来 |
| **1** | **CLAUDE.md** | **没有上下文地图,Claude 只能盲找** —— 后面任何扩展都基于"它理解你的项目"这个前提 |
| **2** | **Hooks** | **自动化检查替代手动指令,降低出错频率** —— 在 Skills 复杂化之前先把确定性需求落地 |
| **3** | **Skills** | **把专业知识做成可复用工具,而非每次手写指令** —— Skills 的价值在 Hooks 已经把基础检查搞定后才显现 |
| **4** | **Plugins** | **打包共享,沉淀团队/社区资产** —— Plugin 打包的就是上面三层,跳过它们没东西可打包 |
| **5** | **MCP + Subagents** | **连接内部服务 & 复杂探索任务** —— 一旦能接外部世界和并行调研,前 4 层就是它的脚手架 |

### 两条铁律(图原文)

> ⚠️ **在底层做好之前,不要跳到顶层**
> 看到 MCP 很 fancy 就先去接 Notion/Figma/数据库?顶层闪光、底层稀薄是 Harness **最常见的翻车姿势**。

> ⚠️ **顶层缺乏底层支撑时效果极差**
> MCP / Subagents 单独存在没有意义 —— 它们要**消费 CLAUDE.md 的项目知识、被 Skills 调用、依赖 Hooks 做后处理**。地基不稳,顶层越花哨越翻车。

### 金字塔 vs 建议构建顺序 —— 一张图的两个视角

之前 [[#建议构建顺序]] 是**线性时间序列**,本节是**立体支撑关系**,两者是同一事实的两个视角:

| | [[#建议构建顺序]](线性) | 本节金字塔(立体) |
|---|---|---|
| 视角 | **时间顺序**:先做谁、后做谁 | **支撑关系**:谁是谁的基础 |
| 形式 | 单向箭头 | 5 层金字塔 + 1 层地基 |
| 顶层处理 | MCP → LSP + Subagents(分两步)| MCP + Subagents **合并**(LSP 不在金字塔)|
| 强调 | "一个一个加" | "缺底层 → 顶层失效" |
| 独有内容 | LSP 也算专业化升级第 6 步 | **多了"代码库可导航性"** 作为 Pre-Layer 0 |

> 两者**互补不冲突**:一个回答"**什么时候做**",一个回答"**为什么必须是这个顺序**"。

### LSP 为什么不在金字塔里

[[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP|LSP 集成]] 在 [[#鞍具生态系统全景图]] 里属于**"两大扩展能力"之一**,但本金字塔聚焦"**通用核心 5 层 + 1 地基**":

- **金字塔上的 5 层 + 1 个地基** = 任何项目都该按顺序建的**通用工具链**
- **LSP** = typed language 长期项目的**精度升级**,有显著的语言/规模门槛,**不在主线**
- Subagents 之所以出现在金字塔顶部,因为它几乎所有"长任务/复杂项目"都用得到;LSP 则更挑场景

详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP#构建顺序里的位置]]。

### Pre-Layer 0:代码库可导航性,被忽视的真正元基础

这张图相对 [[#鞍具生态系统全景图]] 最大的新增信息,是把 **"代码库可导航性"** 单独抽出来作为**金字塔之外的地基**:

| 维度 | 具体做法 |
|---|---|
| **目录结构清晰** | 模块化、命名一致、深度可控;避免一个 `utils/` 装下半个项目 |
| **`.ignore` 排噪** | `.gitignore` / `.claudeignore` 排除 `node_modules` / `dist` / `vendor` / 大日志 / 生成文件 |
| **轻量级代码地图** | 见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Code_Map]] —— Claude 在 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_TAOR_Loop\|agentic loop]] 里现读现用,但**项目本身要让"读"这件事高效** |

> **一个写得好的 CLAUDE.md 救不了一个目录混乱的项目**。如果 `grep` 一个函数名跳出 200 个候选,Claude 的探索成本是指数级上升的。
> 这一层不是"做完它就能见效",而是"**不做它,上面 5 层全部打折扣**"。

## 关键洞察

> Claude Code **真正的价值不是它本身有多强，而是你能在它身上接多少东西**。
> —— [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]

Harness 让 Claude Code 从"终端工具"变成"可以无限生长的工作台"。

## 三大扩展机制的协作关系

| 机制 | 本质 | 确定性 | 关键词 |
|---|---|---|---|
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] | Markdown 指令包 | 高但非 100%（advisory） | 教 Claude **怎么做事** |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]] | Shell 脚本钩子 | 100% 确定执行 | 在关键节点**自动执行检查** |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] | 外部工具连接器 | 100% | 把**外面的世界**接进来 |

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

- **60+ 个 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills|Skills]]**
- 覆盖：内容创作、电子书出版、视频制作、数据分析、项目管理
- 每天 70% 工作量通过 Harness 完成

## 构建建议

> 不要想着一上来就搭一套完整的扩展体系。从你最痛的那一个重复操作开始：
> - 总在口述规则？写个 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills|Skill]]
> - 总忘记跑 lint？加个 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks|Hook]]
> - 总在手动倒腾数据？接个 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP|MCP]]
>
> 一个一个加，慢慢你的 Claude Code 就变成了一个**为你量身定制的工作台**。

## 在本知识库中的应用

Harness 是 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 区别于 [[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]] 等 IDE Agent 的关键护城河（详见 [[Claude-Code_vs_Cursor]]）。

## 用户侧 Harness vs 产品侧 Harness

| | 用户侧 Harness（本页） | 产品侧 Harness Engineering |
|---|---|---|
| 视角 | 用户怎么扩展 Claude Code | Anthropic 怎么构建 Claude Code |
| 内容 | Skills / Hooks / MCP / Plugins | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_记忆系统]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] |
| 知识层 | 用户文档 | 源码设计决策 |
| 详见 | 本页 | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness_Engineering]] |

## 60/40 法则（来自 [[Claude-Code源码解析]]）

> Claude Code 好用，**60% 靠模型能力，40% 靠 Harness 工程**。

| | 含义 |
|---|---|
| 60% 模型 | 选对底层模型比什么都重要 |
| 40% Harness | 同样模型套上不同 Harness 就是完全不同的产品 |

**两者缺一不可。**

## 关联概念

**五层核心**
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] · 第 1 层
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]] · 第 2 层
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] · 第 3 层(按需加载)
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] · 第 5 层(按需加载)

**两大扩展能力**
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_LSP]] · 符号级代码导航 + 编辑后即时诊断
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] · 探索与编辑分离

**方法论与同源概念**
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness_Engineering]] · 方法论层(10 条原则 + 决策检查清单)
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Code_Map]] · Harness 作用的对象:Claude 在大型项目里的"心智代码地图"
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Agentic_Coding]] · 上层方法论
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_终端_Agent]]

## 关联来源

- [[Claude-Code从入门到精通]] · §01、§07、§08(用户侧)
- [[Claude-Code源码解析]] · Ch01、Ch12(产品侧 + 60/40 法则)
- [Anthropic · Discover plugins](https://code.claude.com/docs/en/discover-plugins) · 五层核心 + LSP 集成的官方分类

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_Harness|AI Digest · 概念_Harness]](从 AI Digest items 自动提取的反链)
