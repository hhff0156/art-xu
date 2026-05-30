---
type: draft-audit
tags:
  - draft
  - claude-code
  - skills
  - license
  - redistribute
  - team-asset-candidate
created: 2026-05-26
owner: marx
status: 草稿 · 信息清单 · marx 已确认 Group B 7 个全为自写（2026-05-26）· 提案见 [[20_Members/marx/Drafts/team-claude-skills-入选提案/00-提案]]
related:
  - "[[20_Members/marx/Drafts/agent-setup-templates/00-README]]"
  - "[[20_Members/marx/Drafts/agent-setup-templates/05-skills-选用方法论]]"
  - "[[20_Members/marx/工具栈 README]]"
  - "[[CLAUDE.md]]"
placeholder_links: true
---

# Claude Code Skills · 团队 redistribute 可行性清单（仅起草）

> [!warning] 本文件不触发任何治理类改动
> 这只是 **信息收集和分析**。不会写入 `.claude/skills/`、不会改 `00_Team/`、不会动 git。
>
> 入团队共享区（vault `.claude/skills/`）是治理类操作（影响所有团队成员的 Claude Code 加载行为），按 [[CLAUDE.md]] §"治理类改动的执行边界" 必须由你 review 并手动执行。

---

## 背景

上一轮讨论得出：

- 你 host 上 `~/.claude/skills/` 有 9 个 skill
- vault `.claude/skills/` 只有 1 个 `pm-gantt-chart`（已团队共享）
- 队友 clone vault 后，**那 9 个他们拿不到**，要各自装
- 一个可能的解：把"零依赖、有 license、对团队普遍有用"的几个挪进 vault `.claude/skills/`，跟随 git 分发

**但**前提是：**确认每个 skill 的 license 允许 redistribute**。本文就是这个前置调查。

---

## 调查结果一览

| Skill | 来源（git remote / 推测） | License | 可 redistribute? | 团队潜在价值 | 建议 |
|---|---|---|---|---|---|
| `follow-builders` | ✅ [zarazhangrui/follow-builders](https://github.com/zarazhangrui/follow-builders.git) | ✅ **MIT**（README §License 明确） | ✅ 可 | 中（关注 AI builders 的人才用） | **可入**，但建议让团队各自 git clone 拿最新 feed |
| `scholar-skill` | ❓ 无 git remote，但带完整 [LICENSE 文件] + CONTRIBUTING + PUBLISHING | ✅ **MIT**（Copyright (c) 2026 ScholarSkill Contributors） | ✅ 可 | 低（学术研究类） | **可入**，但优先级低（marx 自己都标"建议跳过"） |
| `mermaid-visualizer` | ❌ 不是 git 仓库 / 无 LICENSE / SKILL.md 无作者元数据 | ⚠️ **未知** | ⚠️ 不能确定 | **高**（你最常用） | ❌ **暂不入**，先回忆来源 |
| `obsidian-canvas-creator` | ❌ 同上 | ⚠️ **未知** | ⚠️ 不能确定 | **高** | ❌ **暂不入**，先回忆来源 |
| `excalidraw-diagram` | ❌ 同上 | ⚠️ **未知** | ⚠️ 不能确定 | **高** | ❌ **暂不入**，先回忆来源 |
| `obsidian-md-to-html` | ❌ 同上 · 但有 `convert.py`（真实代码） | ⚠️ **未知** | ⚠️ 不能确定 | **高** | ❌ **暂不入**，先回忆来源（**特别建议**：如果是你自写的，直接 license 它） |
| `obsidian-md-to-revealjs` | ❌ 同上 · 依赖 `obsidian-md-to-html` 的 parser | ⚠️ **未知** | ⚠️ 不能确定 | **高**（[[CLAUDE.md]] §5 工具偏好里钦点的演示工具） | ❌ **暂不入**，与 md-to-html 配套处理 |
| `tutor` | ❌ 同上 | ⚠️ **未知** | ⚠️ 不能确定 | 中（团队有学习需求时） | ❌ **暂不入**，先回忆来源 |
| `tutor-setup` | ❌ 同上 | ⚠️ **未知** | ⚠️ 不能确定 | 中（与 tutor 配套） | ❌ **暂不入**，先回忆来源 |

---

## 分组结论

### ✅ Group A · 可直接入 vault `.claude/skills/`（2 个）

| Skill | 操作建议 |
|---|---|
| `follow-builders` | 入 vault；附 [[20_Members/marx/Drafts/claude-code-skills-redistribute-清单-20260526]] 的本节作为入选凭据 |
| `scholar-skill` | 入 vault；同上 |

> 但 `follow-builders` 的 feed 是 [skip ci] auto-update 的 —— 入 vault 后队友 git pull 才更新，可能不如让他们各自 git clone 接最新 feed。**建议**：vault 里只放 SKILL.md + scripts（功能描述），feed 文件让队友各自从上游同步。

### ❌ Group B · 暂不入 vault，先溯源（7 个）

这 7 个是你**最常用 + 团队最受益**的 skill，但**没有任何 license 痕迹**。

可能的来源（你回忆一下是哪种）：

| 可能性 | 含义 | 后续动作 |
|---|---|---|
| **你自写的**（特别像 `obsidian-md-to-html` / `md-to-revealjs`：中文 SKILL.md + 你的命名风格） | 版权归你 | 给它加一个 LICENSE（建议 MIT 或 CC-BY），然后入 vault |
| 从公开 GitHub 仓库装的 | 版权归原作者 | 找到原仓库 → 看 LICENSE → 若 MIT/Apache/BSD 系列，入 vault 时**保留原 LICENSE + 注明 source** |
| 从 anthropic-cookbook / agentskills.io 类公共目录抓的 | 一般 MIT | 同上 |
| 从某个朋友 / 内部分享拿到的 | 不确定 | 不要 redistribute，让队友自己问朋友 / 各自装 |
| 想不起来了 | 风险 | 不要 redistribute，让队友各自找原始来源 |

### 🚫 Group C · 永不入 vault（明确边界）

| 类别 | 例子 | 不入原因 |
|---|---|---|
| Claude Code 内置 | `init` / `review` / `run` / `verify` / `loop` / `schedule` / `security-review` | 装 Claude Code 自带 |
| Obsidian Claude 插件附带 | `obsidian:obsidian-cli` / `obsidian:obsidian-markdown` / `obsidian:json-canvas` / `obsidian:obsidian-bases` / `obsidian:defuddle` | 装插件自带 |
| Anthropic 官方系统级 | `claude-api` / `update-config` / `keybindings-help` / `code-review` / `fewer-permission-prompts` | 装 Claude Code 自带 |
| Plugin 命名空间 | `obsidian-*` 前缀的（vault 内插件） | 不是 vault 资产 |

---

## marx 该做的事（按优先级）

1. **回忆 Group B 这 7 个 skill 的来源**
   - 最简单的方法：翻聊天记录 / `~/.claude/skills/` 各目录的 mtime + 当时下载用的命令
   - 如果是 `mermaid-visualizer` / `obsidian-canvas-creator` / `excalidraw-diagram` 这种公共主题的，搜一下 github 应该能找到原仓库
   - 如果是 `obsidian-md-to-html` / `obsidian-md-to-revealjs` —— 它们是中文 SKILL.md，[[CLAUDE.md]] §5 都 "钦点" 用了，**很可能是你自写的**。如果是：给它加 LICENSE，然后整理后入 vault

2. **`tutor` / `tutor-setup` 怎么处理**
   - 这俩 SKILL.md 看格式可能来自同一作者（都是 `argument-hint` / `allowed-tools` 这种风格）
   - 团队不一定都需要 tutor，**优先级低**，回头再溯源也行

3. **决定后的下一步（治理类，不在本草稿范围）**
   - 起一个新草稿 `team-claude-skills-入选提案.md`，列出最终入选名单 + 每个的 LICENSE 文件 + source attribution
   - 由你 review
   - 由你手动 Move 到 vault `.claude/skills/`（或新建一个 stub 让 git 跟踪）
   - 在 vault `.claude/skills/README.md`（如果有）里加索引

---

## 不推荐的做法（避免踩坑）

| 做法 | 为什么不推荐 |
|---|---|
| 把全部 9 个不分青红皂白都 cp 进 vault `.claude/skills/` | 没 license 的 7 个 → 法律风险（即便是团队内部分享，redistribute 也属于 license 范围） |
| 让队友照着 vault `20_Members/marx/Drafts/agent-setup-templates/05-skills-选用方法论` 里的"可迁层 1/2"自己抄你的 | 同样 license 问题 —— 你的 host 上是你私人副本，不能让别人照你的清单去你装的源拿 |
| 让队友直接 cp `~/.claude/skills/*` 给他们（绕过 git） | 同上 + 凭据风险（如果你 skill 里有 token / 配置就泄露了；查 `follow-builders` 里有 `state-feed.json` 之类可能含 user state） |

---

## 安全提示

把任何 skill 入 vault 前**必须**：

- [ ] 删干净 secrets / token / cache（特别是 `follow-builders/state-feed.json` 这类 runtime state）
- [ ] 删 `__pycache__/`（`obsidian-md-to-html/` 已有一个，是 macOS 上跑过留下的）
- [ ] 确认 SKILL.md 没有硬编码绝对路径（`/Users/marx13738460375/...`）
- [ ] 加 LICENSE（自写的）或 NOTICE（声明出处）

---

## 关联

- 上游讨论：本次对话（marx 问"队友拿到 vault 还要装 OpenClaw / Hermes 吗"→ 引申到"skill 怎么共享"）
- 配套草稿：[[20_Members/marx/Drafts/agent-setup-templates/00-README]] · 6 个 deploy / RUNBOOK / 方法论模板
- 治理规则：[[CLAUDE.md]] §0（写权限）· §"治理类改动的执行边界"
- 方法论：[[20_Members/marx/Drafts/agent-setup-templates/05-skills-选用方法论]] §"跨工具 skill 的迁移"

---

## 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-26 | 初稿：调查 host 上 9 个 Claude Code skill 的来源 / license / redistribute 可行性；2 个明确 MIT 可入，7 个待溯源 |
| 2026-05-26 | **marx 确认**：Group B 7 个全为 marx 自写（含 `mermaid-visualizer` / `obsidian-canvas-creator` / `excalidraw-diagram` / `obsidian-md-to-html` / `obsidian-md-to-revealjs` / `tutor` / `tutor-setup`）。版权归 marx，可自定 license 后入 vault。后续提案见 [[20_Members/marx/Drafts/team-claude-skills-入选提案/00-提案]] |
