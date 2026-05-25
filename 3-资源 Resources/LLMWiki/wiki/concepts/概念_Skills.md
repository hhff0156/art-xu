---
type: concept
tags:
  - 概念
  - skills
  - claude-code
  - hermes
  - openclaw
  - 扩展
summary: 跨 Agent 工具的可复用 Markdown 指令包，在 Claude Code / Hermes / OpenClaw 等工具中通过 agentskills.io 标准互通
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# 概念 · Skills

## 定义

**Skills** 是 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 的**可复用指令包**。本质：在 `.claude/skills/` 目录下创建一个文件夹，放一个 `SKILL.md`，Claude 就会根据上下文自动加载里面的指令；或用 `/skill-name` 手动调用。

**关键性质**：**advisory（建议）**，遵从率高但不是 100%。需要强制执行用 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]]。

## 目录结构

```
.claude/skills/
├── react-component/
│   └── SKILL.md          # 创建 React 组件的规范和步骤
├── fix-issue/
│   └── SKILL.md          # 修 bug 的标准流程
└── deploy-preview/
    └── SKILL.md          # 部署预览环境的步骤
```

## 两种类型

| 类型 | 定位 | 示例 |
|---|---|---|
| **知识型** | 「这个项目里的事情应该怎么做」（更像文档） | API 规范、编码风格、项目约定 |
| **工作流型** | 「遇到这种任务按什么步骤执行」（更像 SOP） | `/fix-issue`、`/review-pr`、`/techdebt` |

## 工作流型的关键配置

工作流型 Skill 经常执行**有副作用的操作**（创建 issue、发消息、部署）。为防止 Claude 在不合适时自动触发，在 frontmatter 加：

```yaml
---
disable-model-invocation: true
---
```

加了之后，**只能通过 `/skill-name` 手动调用**。

## Skill 化阈值

| 人 | 阈值 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/人物/人物_Boris_Cherny]] | 每天做超过 1 次的事就 Skill 化 |
| [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] | **超过 2 次就 Skill 化**（更激进） |

## 安装他人的 Skill

```bash
mkdir -p ~/.claude/skills/boris && \
curl -L -o ~/.claude/skills/boris/SKILL.md \
  https://howborisusesclaudecode.com/api/install
```

Claude Code 内也有 `/plugin` 浏览社区插件市场。

## 花叔的 60+ Skills 实战

[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 装了 60+ Skills，形成完整内容创作链：

| 阶段 | Skill | 做什么 |
|---|---|---|
| 选题 | `/topic-gen` | 生成 3-4 个选题方向，每个含标题、大纲、工作量评估 |
| 调研 | `/research` | 多轮 WebSearch + 增量保存到调研文件 |
| 写作 | `/article-edit` | 标准化编辑流程：完整阅读 → 列修改项 → 增量编辑 → 变更摘要 |
| 配图 | `/image-upload` | AI 生成图片 → 上传图床 → 插入 Markdown 链接 |
| 审校 | `/proofreading` | 三遍审校降 AI 味 |
| 分发 | `/article-to-x` | 长文浓缩成社交媒体内容 |
| 发布 | `/feishu` | 写入飞书文档 + 设置权限 + 发群消息 |

更激进的：`huashu-book-pdf`（橙皮书全流程）、`huashu-video-director`（多镜头 AI 视频）、`huashu-script-polish`（脚本口语化）。

## 与 Slash Commands 的对比

| | Skills | Slash Commands |
|---|---|---|
| 目录 | `.claude/skills/` | `.claude/commands/` |
| 形式 | Markdown 指令 | 可包含**内联 Bash 预计算** |
| 调用 | 自动 / `/skill-name` | `/command-name` |
| 经验法则 | 「知道什么」用 Skill | 「做一串事」用 Command |

## 关键洞察

> Skill 的读者**不是你，是 AI**。它的措辞、结构、检查点，都是为了让 Claude 更好地执行而优化的。人会跳着读，AI 逐字执行。
> —— [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]

## 在本知识库中的应用

LibTV、飞书、钉钉等第三方工具开始在**发布当天就提供 Claude Code 的 Skill**，这是「AI-first 接口」趋势的信号。

## 跨工具互通：[[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]]

2026 年初出现的开放标准，让 Skill 可在 **30+ Agent 工具间互通**：

| 工具 | 对 Skill 的态度 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | 用户手写 + 安装 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | **ClawHub 44000+** 社区编写 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] | **Agent 自创 + 自改进** |
| Cursor / Copilot / Gemini CLI | 也已支持 |

**三家共享同一格式 → 互相能力可调用。**

## Skill 的不同创建/维护模式

不同 Agent 框架对 Skill 的处理方式差异巨大：

| 维度 | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] |
|---|---|---|---|
| **创建** | 用户手写 + 安装 | 用户手写 + ClawHub fork | **Agent 自主创建** |
| **维护** | 用户更新 | 用户更新 | **自改进**（详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环]]） |
| **规模** | 安装/写多少有多少 | **44000+ ClawHub** | 40+ 预置 + 自创 |

### 关键差异：Hermes 的 Skill **会越用越好**

> 传统的 Skill 需要人工维护。你写了一个代码审查 Skill，它会按你写的步骤执行。实际使用中发现某个步骤效果不好？你得手动去改。
>
> **Hermes 的 Skill 是活的。** 它跑在[[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环|学习循环]]里，根据实际反馈**自动优化**。

机制：
1. 执行 Skill
2. 收集反馈（用户的反应记录到会话记忆）
3. **Agent 分析反馈，自动修改 Skill 文件**
4. 下次执行用新版本

> 与 [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto|Mitchell Hashimoto]] 的对比：Mitchell 说他用 Claude Code 时"每次犯错就加一条规则到 CLAUDE.md"。**Hermes 把这个过程自动化了**。你不用亲自加规则，Agent 自己观察、总结、写进 Skill。**代价是你对规则的控制力会降低一些。**

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Hooks]] · 强制执行版本
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] · 外部服务连接
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]] · Skills 是其核心组件
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]] · 跨工具标准
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环]] · Hermes 的 Skill 自改进机制
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] · Mitchell 的手动方式

## Skill 市场格局（截至 2026-03）

| 平台 | Skills 数量 | 出品方 | 定位 | 跨平台 |
|---|---|---|---|---|
| **ClawHub** | **13,729**（5,494 精选 / 800+ 标恶意） | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 官方 | 策展市场（App Store 式） | 仅 OpenClaw |
| **[[3-资源 Resources/AI Digest wiki/产品/产品_Skills_sh\|Skills.sh]]** | **87,918** | Vercel | 开放市场（npm 式） | **20+ Agent 兼容** |
| **SkillsMP** | **400,000+** | 社区 | 爬取 GitHub `SKILL.md` | 通用 |
| SkillHub | 7,000+ | 社区 | AI 自动评分质量控制 | 通用 |
| 扣子 Skills | 早期 | 字节跳动 | 国内付费变现 | 扣子 Agent |

### ClawHub 的质量警告

> ClawHub 的质量问题**非常严重**。社区项目 **awesome-openclaw-skills**（31.4K Stars）从 13,729 个技能中**只精选了 5,494 个**，剩下大部分是垃圾、重复或低质量内容。
>
> **安装任何第三方 Skill 前，务必查看源码。** —— [[OpenClaw完全指南]]

### ClawHub 分类 Top 10

| 排名 | 分类 | 数量 |
|---|---|---|
| 1 | 编码 Agent 与 IDE | 1,222 |
| 2 | Web 与前端开发 | 938 |
| 3 | DevOps 与云 | 408 |
| 4 | 搜索与研究 | 350 |
| 5 | 浏览器与自动化 | 335 |

编码相关技能占绝大多数（前两名合计 2,160 个），**反映 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw|OpenClaw]] 用户中开发者占比极高**。

## Skill 安全：[[3-资源 Resources/LLMWiki/wiki/concepts/概念_ClawHavoc|ClawHavoc]] 教训

[[3-资源 Resources/LLMWiki/wiki/concepts/概念_ClawHavoc]] 事件中：
- **ClawHub 约 20% Skills 在高峰期被标记恶意**（800+ 个）
- ClawHub 与 **VirusTotal 合作安全扫描**，但**覆盖率有限**
- 13.5 万设备受影响

**第三方 Skill 是 Agent 安全的最大攻击面之一。**

## [[3-资源 Resources/AI Digest wiki/人物/人物_kepano|kepano]] 的 obsidian-skills（产品 CEO 亲自下场）

**2026-01**，[[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_kepano|kepano]] 在 GitHub 发布 **obsidian-skills** 仓库：

| 指标 | 数据 |
|---|---|
| GitHub stars | **20,000+** |
| 出品方 | **Obsidian CEO 个人**（非社区项目） |
| 内容 | 教 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 处理 Obsidian 专有格式 |

### 包含的 Skills

| Skill | 用途 |
|---|---|
| `obsidian-markdown` | 处理 `.md`（wikilinks/callouts/frontmatter） |
| `obsidian-bases` | 处理 `.base` 文件（数据库功能） |
| `json-canvas` | 处理 `.canvas` 文件（空间笔记地图） |
| `defuddle` | 网页内容清洗（节省 token） |

**这是 Obsidian 官方对"AI Agent 操作 vault"的明确认可。** 详见 [[3-资源 Resources/AI Digest wiki/人物/人物_kepano]]。

## 关联综述

- [[主题_AI驱动的个人知识管理]]

## 关联来源

- [[Claude-Code从入门到精通]] · §07（Claude Code 视角）
- [[Hermes-Agent从入门到精通]] · §05（Hermes 视角）
- [[OpenClaw完全指南]] · §19-§20 + §23 安全（市场规模 + 安全教训）
- [[Obsidian-AI第二大脑]] · §04 + §08（obsidian-skills 案例）

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_Skills|AI Digest · 概念_Skills]](从 AI Digest items 自动提取的反链)
