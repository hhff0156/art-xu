---
tags: [Claude-Code, 最佳实践, 大型代码库, AI编程]
source: https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start
author: Anthropic Applied AI Team
published: 2026-05-14
created: 2026-05-23
aliases: [Claude Code 大型代码库最佳实践, How Claude Code works in large codebases]
---

# Claude Code 在大型代码库中的最佳实践

> [!info] 文章元信息
> - **原标题**:How Claude Code works in large codebases: Best practices and where to start
> - **类别**:Enterprise AI / Claude Code
> - **发布**:2026-05-14 · 阅读约 5 min
> - **作者团队**:Anthropic Applied AI Team
> - **系列**:Claude Code at scale(新企业级最佳实践系列)
> - **原文链接**:[claude.com 原文](https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start)

---

## 一、结构框架(原文章节)

```
1. 引言:大型代码库的多样性
2. Claude Code 如何在大型代码库中导航(Agentic Search vs RAG)
3. 核心论点:Harness 与模型同等重要
   3.1 CLAUDE.md   — 上下文文件(基础)
   3.2 Hooks       — 自动化与自我改进
   3.3 Skills      — 按需加载的专家工作流
   3.4 Plugins     — 分发可用配置
   3.5 LSP         — 符号级精准导航
   3.6 MCP Servers — 接入内部工具
   3.7 Subagents   — 分离"探索"与"编辑"
4. 三种成功部署模式
   4.1 让代码库可导航(Navigability)
   4.2 持续维护 CLAUDE.md(跟随模型演进)
   4.3 明确 Claude Code 的所有权与治理
5. 适用边界与非典型场景
6. Getting Started Checklist
```

---

## 二、核心知识点提炼

### 1. 大型代码库的定义

> [!quote]
> "Large codebase" 包含**百万行 monorepo / 数十年遗留系统 / 跨数十仓库的微服务**,或它们的任意组合。

- Claude Code 同样适用 C、C++、C#、Java、PHP 等传统 AI 编码工具覆盖不足的语言。

### 2. 导航机制:Agentic Search 优于 RAG

| 维度 | RAG 系统 | Agentic Search(Claude Code) |
|---|---|---|
| 维护 | 需要 embedding pipeline | 无中心索引 |
| 时效 | 数据数天/数周陈旧 | 实时读活代码 |
| 准确性 | 可能返回已删除/重命名内容 | 文件系统遍历 + grep + 引用追踪 |

> [!important] 关键约束
> Claude 的导航质量 **受限于代码库的"可被找到性"** —— 即 CLAUDE.md 与 skills 是否布置得当。

### 3. Harness 七大扩展点

> [!tip] 中心论点
> "围绕模型的生态(harness)对 Claude Code 表现的影响 **大于模型本身**。"

| 组件 | 类型 | 加载时机 | 最适用场景 | 常见误用 |
|---|---|---|---|---|
| **CLAUDE.md** | 上下文文件 | 每次会话 | 项目约定、代码库知识 | 把可复用专长塞进来 |
| **Hooks** | 脚本 | 事件触发 | 自动化、捕获学习 | 用 prompt 做本该自动化的事 |
| **Skills** | 打包指令 | 按需 | 任务型可复用专长 | 全部放进 CLAUDE.md |
| **Plugins** | 配置打包 | 配置完成后 | 全组织分发 | 让好配置停留在"部落知识" |
| **LSP** | 代码智能 | 配置完成后 | 符号级导航 | 以为是自动生效 |
| **MCP Servers** | 工具接入 | 配置完成后 | 接入内部工具 | 基础未稳就先建 |
| **Subagents** | 隔离实例 | 主动调用 | 探索/编辑分离 | 混在同一会话 |

#### 关键细节

- **CLAUDE.md**:根目录放全局概览,子目录放局部约定;Claude 沿目录树自动累加加载。
- **Hooks**:除阻断坏操作外,可用 **Stop hook** 反思会话并建议更新 CLAUDE.md;**Start hook** 动态加载团队上下文。
- **Skills**:支持"渐进式披露",可绑定到特定目录(例如支付服务的 skill 只在该目录激活)。
- **Plugins**:通过 managed marketplaces 分发;新人入职即获得统一环境。
- **LSP**:多语言代码库中"投入产出比最高"的投资之一;某大型软件公司在全公司铺 LSP 后才推 Claude Code(尤其为 C/C++)。
- **Subagents**:典型用法 —— 只读子代理映射子系统并落盘,主代理基于完整图景做编辑。

### 4. 三大成功部署模式

#### 模式 1 · 让代码库在大规模下"可导航"

> [!note] 六条具体建议
> 1. **CLAUDE.md 保持精简且分层**:根文件只放指针与关键陷阱;子目录文件放局部约定。
> 2. **在子目录初始化**,而非仓库根 —— Claude 自动向上累加。
> 3. **测试/Lint 命令按子目录限定**,避免跑全量套件超时。
> 4. **用 `.ignore` 与 `.claude/settings.json` 的 `permissions.deny`** 排除生成文件、构建产物、第三方代码。
> 5. **为非常规结构构建 codebase map**:仓库根放轻量 markdown,逐层列出顶级目录及一句描述。
> 6. **运行 LSP 做符号级搜索**:把"几千次 grep 命中"压成"该符号的真实引用",过滤在 Claude 读文件前完成。

> [!warning] 边界提醒
> 分层 CLAUDE.md 方案在 **数十万目录 / 上百万文件** 或非 git 版本控制系统中会失效。

#### 模式 2 · 跟随模型演进维护 CLAUDE.md

- **风险**:为旧模型写的规则可能 **反过来限制新模型**。
  - 例:"每次重构只改一个文件"曾帮老模型守住边界,却阻碍新模型做跨文件协同。
- **过期补丁**:Perforce hook 强制 `p4 edit` —— 在 Claude Code 原生支持 Perforce 后就成了多余。
- **节奏建议**:每 **3-6 个月** 检视一次,或在新模型发布且表现停滞时检视。

#### 模式 3 · 明确所有权与治理

> [!important] 关键判断
> "技术配置本身不会驱动采用率。"

- **小团队预先布线** → 第一线工程师 Day 1 即拿到能跑的环境。
- **最小可行配置**:**1 个 DRI(直接负责人)**,拥有 settings / permissions / plugin marketplace / CLAUDE.md 规范的决定权。
- **新兴角色**:**Agent Manager** —— 介于 PM 与工程师之间,管理 Claude Code 生态。
- **风险**:纯自下而上的采用会"碎片化",知识停留在部落层级,采用率封顶。
- **受监管行业的治理问题**:
  - 谁批准 skills/plugins?
  - 如何防止数千工程师重复造轮子?
  - 如何让 AI 生成的代码走与人写代码相同的评审流程?
- **建议**:从一组"已批准 skills"起步,先限制访问,再随信心扩张;最佳部署来自 **工程 + 安全 + 治理** 的跨职能工作组。

### 5. 适用边界

| 适配良好 | 需额外配置 |
|---|---|
| 工程师为主要贡献者 | 含大量二进制资产的游戏引擎 |
| 使用 Git | 非常规版本控制系统 |
| 标准目录结构 | 非工程师参与代码贡献 |

---

## 三、一句话总结

> [!quote] One-liner
> **在大型代码库中,影响 Claude Code 表现的不是模型本身,而是围绕它构建的 harness —— CLAUDE.md 分层、Hooks 自动化、Skills 按需加载、Plugins 全组织分发、LSP 符号级导航、MCP 接内部工具、Subagents 分离探索与编辑 —— 加上一位明确的负责人(DRI),并每 3-6 个月跟随模型演进做一次配置体检。**

---

## 四、相关资料

- [Best practices for Claude Code — Claude Code Docs](https://code.claude.com/docs/en/best-practices)
- [Claude Code Memory(CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Claude Code Hooks Guide](https://code.claude.com/docs/en/hooks-guide)
- [Claude Code Skills](https://code.claude.com/docs/en/skills)
- [Claude Code Plugins](https://code.claude.com/docs/en/plugins)
- [Claude Code Sub-agents](https://code.claude.com/docs/en/sub-agents)
- [How Anthropic teams use Claude Code (PDF)](https://www-cdn.anthropic.com/58284b19e702b49db9302d5b6f135ad8871e7658.pdf)

---

## 五、Vault 内关联

- 实操配置见:[[Claude Code grep+LSP 双模式搜索配置]]
- 产品页:[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]
- 核心论点对应概念:[[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]]
- 导航机制对应概念:[[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]]
- 符号级搜索对应概念:[[3-资源 Resources/AI Digest wiki/概念/概念_LSP]]
