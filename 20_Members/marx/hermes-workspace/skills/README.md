---
type: skill-selection
tags:
  - hermes
  - skills
  - selection
created: 2026-05-26
---

# Hermes Skills · marx 的选用清单

> [!info] 用途
> Hermes 自带 24 个 skill 类别,合计 ~90 个具体 skill,大部分对 marx 不适用(游戏 / 智能家居 / 媒体平台 / 元宝 等)。
> 这份清单**按 marx 的工作场景**重新分级,标"用 / 不用 / 评估中",指导 Hermes 启动时只加载相关的、避免误调外部服务。
>
> 来源:`~/.hermes/skills/` · 扫描日期:2026-05-26 · Hermes v0.14.0
>
> 对照参考:[[20_Members/marx/openclaw-workspace/skills/README.md|OpenClaw skill 迁移清单]](OC 用的是从 Claude Code skills 迁过来,Hermes 直接用内置)

---

## 总结(一段话)

**24 个类别里,核心用 4 个(software-development / github / autonomous-ai-agents / research),按需用 5 个(apple / email / mcp / note-taking / social-media),其余 15 个暂不用**。这是"轻量启动"路径——让 Hermes 跑起来先少出错,后续真用到再开。

---

## 核心用(daily driver · 必装)

### `software-development` ⭐⭐⭐ — 12 个 skill

marx 写代码的主场。

| skill | 用途 | marx 用法 |
|---|---|---|
| `plan` | 制定实现计划 | 代码任务起手第一步 |
| `spike` | 探索性原型 | 不确定怎么做时 |
| `systematic-debugging` | 系统化调试 | bug 难找时 |
| `debugging-hermes-tui-commands` | 调 Hermes TUI 内部 | 偶尔 |
| `hermes-agent-skill-authoring` | 写新 Hermes skill | 想给 Hermes 加能力时 |
| `node-inspect-debugger` | Node 项目调试 | 跨故事-平台改造任务可能用 |
| `python-debugpy` | Python 项目调试 | 偶尔 |
| `requesting-code-review` | 请人 review | 通常 marx 自己定 |
| `subagent-driven-development` | 多 agent 协作 | 暂不用(单 agent 就够) |

> 注:`software-development` 在 Hermes daemon 起来后默认全部可用,你只需在 SOUL 边界内调它们(SOUL §2.3 host 代码可写,但 git push / publish 要 review)。

---

### `github` ⭐⭐⭐ — 7 个 skill

marx 用 GitHub 管多个项目。

| skill | 用途 | 是否启用 |
|---|---|---|
| `github-auth` | OAuth | ✅(等需要时第一次走流程) |
| `github-issues` | 读 / 创建 issue | ✅ |
| `github-pr-workflow` | PR 全流程 | ✅(但 push / merge 走 SOUL §2.3 review) |
| `github-code-review` | review PR | ✅ |
| `github-repo-management` | repo 设置 | ✅ |
| `codebase-inspection` | 代码库扫描 | ✅ |

---

### `autonomous-ai-agents` ⭐⭐⭐ — 6 个 skill(关键:`claude-code`)

跨工具协作的核心。

| skill | 用途 | 启用 |
|---|---|---|
| `claude-code` | 调 Claude Code(把任务桥接给 Claudian)| ✅ ⭐ **核心**——这是 Hermes 把 vault 写盘任务转给 Claudian 的桥 |
| `codex` | OpenAI Codex | ⏳ 评估 |
| `hermes-agent` | 调另一个 Hermes 实例 | ❌ 不用(就你一个实例) |
| `opencode` | OpenCode 项目 | ❌ 不用 |
| `kanban-codex-lane` | Kanban 配合 codex | ❌ 不用 |

---

### `research` ⭐⭐ — 6 个 skill(关键:`blogwatcher` / `llm-wiki`)

follow builders pipeline 用得上。

| skill | 用途 | 启用 |
|---|---|---|
| `blogwatcher` | 订阅 blog/news,定期摘要 | ✅(配合 cron 跑 follow builders) |
| `llm-wiki` | 维护 LLM 知识 wiki | 🟡 marx 在 vault 里有自己的 [[3-资源 Resources/LLMWiki/wiki/index]],hermes 这个 skill 看是不是重复 |
| `arxiv` | 查 arxiv 论文 | ✅ 按需 |
| `research-paper-writing` | 写论文 | ❌ 不用 |
| `polymarket` | 预测市场 | ⏳ marx 兴趣有限 |

---

## 按需用(场景到了再开)

### `apple` ⭐⭐ — 6 个(macOS 集成)

| skill | 用途 | 启用 |
|---|---|---|
| `apple-notes` | Apple Notes | ❌ 不用(都在 Obsidian) |
| `apple-reminders` | 提醒事项 | 🟡 可能用(替代 cron 给 marx 推提醒) |
| `findmy` | 设备定位 | ❌ 不用 |
| `imessage` | iMessage 收发 | 🟡 评估(marx 可能用,但当心隐私) |
| `macos-computer-use` | macOS UI 自动化 | 🟡 评估(强大但风险大,要 review) |

### `email` ⭐⭐ — 2 个

| skill | 用途 | 启用 |
|---|---|---|
| `himalaya` | TUI 邮件客户端 | 🟡 marx 用 webname.com 邮箱,如果想让 Hermes 处理邮件分类可以开 |

### `mcp` ⭐⭐ — 2 个

| skill | 用途 | 启用 |
|---|---|---|
| `native-mcp` | MCP 协议支持 | ✅(为了和 vault-media 等 MCP 工具协作) |

### `note-taking` ⭐ — 2 个(⚠️ 注意边界)

| skill | 用途 | 启用 |
|---|---|---|
| `obsidian` | Obsidian 集成 | 🟡 **要小心**——Hermes 默认 obsidian skill 可能会写 vault,违反 SOUL §2.1。建议**只读模式**或干脆不启用,让 marx 用 Claudian 处理 |

> 这条要重点 review SKILL.md,如果它有 write/edit 能力,在 marx 决定之前不要启用。

### `social-media` ⭐ — 2 个

| skill | 用途 | 启用 |
|---|---|---|
| `xurl` | X / Twitter 内容拉取 | 🟡 marx 关注 AI builders,可能用(follow builders pipeline 已经有自己的实现,看是否重复) |

---

## 不用(暂时不开,避免误触发外部服务)

| 类别 | 数量 | 不用原因 |
|---|---|---|
| `creative` | 21 | 创意是 Claudian 的主场(IDB 创作),Hermes 不写剧本 |
| `data-science` | 2 | marx 不做数据科学项目 |
| `devops/kanban-*` | 2 | marx 没用 kanban 协作工具 |
| `gaming` | 3 | 完全无关 |
| `media` | 6 | 媒体平台(spotify/youtube)不用 |
| `mlops` | 8 | marx 不训模型(都用 API) |
| `productivity` | 10 | airtable/notion/linear/google-workspace marx 不用 / powerpoint 用 reveal.js 替 |
| `red-teaming` | 1 | `godmode` —— **永远不开** |
| `smart-home` | 2 | 无智能家居 |
| `yuanbao` | 1 | 元宝 不用 |
| `diagramming` / `domain` / `gifs` / `inference-sh` | 各 1 | 类别空目录,只有 DESCRIPTION.md |
| `dogfood` | 1 | Hermes 自测元 skill |

---

## 启用方式(技术)

Hermes 默认会扫 `~/.hermes/skills/` 全部目录,加载 SKILL.md。

要**限制**只用某几个 skill,有两种办法:

1. **CLI 临时:** `hermes --skills "software-development.plan,github.github-auth,..." -z "..."`
2. **persistent:** 用 `hermes bundles create marx-default --skills "..."` 建一个 bundle,以后 `hermes --skills marx-default`
3. **大砍刀:** 直接 `rm -rf ~/.hermes/skills/<不要的类别>`(可逆,因为 hermes update 会拉回来)—— 不推荐,留着以备不时之需

**推荐做法**:暂时不动 host 上的 90 个,通过 SOUL.md 的边界 + AGENTS.md 的"不主动启用陌生 skill"纪律约束。

---

## 待办

- [ ] 第一次跑 Hermes daemon 起来后,看它默认加载哪些 skill(`hermes skills list` / `hermes status`)
- [ ] 把"核心用 4 类 + 按需 5 类"做成 bundle:`hermes bundles create marx-default ...`
- [ ] 关键:review `note-taking.obsidian` 这个 skill 是否有写 vault 能力——如果有,**禁用它**(SOUL §2.1)
- [ ] review `apple.macos-computer-use` —— 强大但风险大,只在 marx 明确说"用 computer-use 做 X"时启用
- [ ] 装 `claude-code` skill 桥接 verifies——和 OpenClaw 的 `openclaw-claude-code-skill` 形成"两个方向都能桥接"

---

## 关联

- 上游:[[20_Members/marx/工具栈 README]]
- SOUL 配套:[[20_Members/marx/hermes-workspace/SOUL.md]]
- 守则:[[20_Members/marx/hermes-workspace/AGENTS.md]]
- 装机报告:[[20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526]]
- 类比:[[20_Members/marx/openclaw-workspace/skills/README.md]]
