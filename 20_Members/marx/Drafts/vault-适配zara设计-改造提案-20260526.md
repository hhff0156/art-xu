---
type: proposal
tags:
  - vault
  - 改造
  - zara-bridge
  - claudian
  - openclaw
  - hermes
  - 提案
  - 草稿
created: 2026-05-26
updated: 2026-05-26
status: 草稿待评审
scope: vault-wide（跨 claudian / openclaw / hermes / obsidian）
boundary: 不直接动 CLAUDE.md / 团队区 / .obsidian/ —— 仅提案，落地需走 §2.2 确认流程
related:
  - "[[20_Members/marx/Drafts/OpenClaw-飞书plugin-v2体验改进提案-20260526]]"
  - "[[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL]]"
  - "[[20_Members/marx/工具栈 README]]"
  - "[[CLAUDE.md]]"
aliases:
  - vault 适配 zara 改造
  - zara 思路 vault 化
placeholder_links: true
---

# vault 适配 zara 设计 · 跨工具改造提案

> [!info] 一句话
> 把 zara zhang `feishu-claude-code-bridge` 的三个核心思路（**streaming 过程透明 / 会话即可追溯文件 / workspace 上下文切换**）**反向**映射到本 vault 的 claudian + obsidian + openclaw + hermes 体系，让 vault 把 zara 那一档 UX 优势吃进来，且**用 wikilink 网络放大它**（zara 没有的那块）。
>
> Review 流程：你看完 → 决定哪些立刻落地（marx 自由区可直接做）/ 哪些走团队 review（CLAUDE.md / 团队区）/ 哪些做不到先记账。

---

## 0. 立场（开门见山）

| | |
|---|---|
| **vault 的本质优势** | wikilink 网络 + PARA + 知识沉淀 + 多 agent 同源 SOUL 哲学 |
| **zara 的本质优势** | UX 打磨极致（streaming card / 群=session / `/ws`），单点深 |
| **本提案的目标** | **不是抄 zara，是把 zara 的三个模式翻译成"vault 化"形态**，让单点 UX 优势变成"跨工具+可追溯"网络优势 |
| **本提案不做的** | 直接动 `CLAUDE.md` / 团队区 / `.obsidian/` 配置（按 CLAUDE.md §2.2 必须走人工 review） |

---

## 1. 三个模式的"vault 翻译"

### 1.1 模式 A · Streaming Card → "过程笔记即透明"

#### zara 的形态
- 飞书一张卡片实时刷新 agent 的思考 + 工具调用进度
- 用户**看见 agent 在干嘛**，而不是等 final reply

#### vault 翻译
不是简单复制 UI，是把"过程透明"翻译成 vault 原生语义：

> **每个 agent 长任务都生成一份 `*.live.md` 过程笔记**，agent 边干边 update，干完后 rename 为 `*.session.md` 归档。

| 工具 | 翻译形态 |
|---|---|
| **Claudian**（Obsidian 内 CC） | 长任务起 `20_Members/marx/Drafts/_live/<task>.live.md`，每个工具调用 append 一行 `▶ <动作>`，完成后改 `✓`/`✗`；任务结束自动 rename 为 `<task>-<date>.session.md` |
| **OpenClaw** | 同上路径，但飞书侧仍走 [[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL\|streaming card]]；vault 内文件由 OpenClaw 通过 [[20_Members/marx/openclaw-workspace/SOUL]] §2.3 的 logs 路径 + 一份新 `_live/` 写入权限实现 |
| **Hermes** | 24/7 后台跑，过程笔记落 `20_Members/marx/hermes-workspace/_live/<task>-<date>.live.md`；user 任何时候打开 vault 都能看到"夜班团队"现在在做什么 |

#### 收益（zara 没有的）
- **wikilink 引用**：过程笔记可以被其他笔记引用 `[[<task>.session.md]]`，把"agent 干了啥"沉淀进知识网络
- **跨工具可见**：CC 看得到 OpenClaw 在做什么、OpenClaw 看得到 Hermes 在做什么（都通过 `_live/` 目录）
- **可 review / 可 rollback**：过程笔记不只是日志，是可读可改可作证的资产

#### 风险 / 边界
- ⚠️ `_live/*.live.md` 写盘频次高 → 必须**节流**（每 N 秒 flush 一次，类比 zara streaming card 的 200ms 节流），否则 git status 噪声爆炸
- ⚠️ `_live/` **不进 git 追踪**（在 .gitignore 加 `**/_live/`），完成的 `*.session.md` 才进 git
- ⚠️ Claudian 长任务的"过程笔记"和现有 `.claudian/sessions/` 会**重复**——需要明确分工：`.claudian/sessions/` 是 transport 层（不可读 UUID），`*.live.md` 是用户层（人类可读）

---

### 1.2 模式 B · 一群一 Session → "一笔记一上下文"

#### zara 的形态
- 飞书新建群 → 新建 session
- 群名 = 上下文标签，人脑就能找

#### vault 翻译
> **每个"长对话上下文"对应 vault 里一份具名笔记**，agent 进入该笔记时自动 attach 该笔记历史作为 session 上下文。

vault 现状（已部分实现，没系统化）：
- `1-项目 Projects/{IP}/task/{task-name}/README.md` —— 任务级上下文 ✓
- `2-领域 Areas/{IP}-IP/{sub-unit}/讨论-{topic}.md` —— 话题级上下文 ✓
- `.claudian/sessions/*.meta.json` —— transport 层 session（UUID） ⚠️ 用户不可见

#### 提议形态
增加一个**约定**：

> 任何 markdown 笔记可以在 frontmatter 声明 `session_context: true`，agent 进入这份笔记的"当前 note"时，**自动把该笔记 + wikilink 的一阶邻居** 作为初始 session 上下文。

frontmatter 示例：

```yaml
---
session_context: true
session_displayName: "IDB-第三幕-鱼骨图讨论"
session_anchor: 2026-05-26
session_workspace: claudian
related_sessions:
  - "[[IDB-第三幕-人物档案讨论]]"
---
```

agent 行为约束（要落到 CLAUDE.md / SOUL.md）：
- 读到 frontmatter 含 `session_context: true` → 该笔记的内容 + 一阶 wikilink 自动入 prompt
- 该笔记成为该次对话的"会话锚"，结束时 append 一段 "## 本次会话总结" 到笔记末尾
- 多次重启同一笔记 = **续在同一 session**，类似 zara 的"群 = session"

#### 收益（zara 没有的）
- **会话锚在 vault 里**，跨工具可读（claudian 起的对话，openclaw 之后也能续）
- **wikilink 自然带上下文**——zara 飞书群只能拉聊天记录，vault 笔记可以拉一整个引用网络
- **支持"分支"**：复制笔记 = fork session，比 zara 的 `/fork` 命令更直观

#### 风险 / 边界
- ⚠️ "自动把 wikilink 一阶邻居入 prompt" 会**爆 context**——必须有 token 预算（比如最多 5 个邻居或 50KB）
- ⚠️ `session_context: true` 不能默认，必须**显式声明**（避免每篇笔记都被当 session 锚拖累 agent）
- ⚠️ "session 续在笔记" 与 `.claudian/sessions/` 的关系：建议 `.claudian/sessions/` 记 `anchor_note: "<path>"`，反查可定位

---

### 1.3 模式 C · /ws 切换 → "workspace 注册中心"

#### zara 的形态
- config 注册若干 named workspace
- `/ws <name>` 运行时切

#### vault 翻译
vault 现状：
- 已经有"workspace 文件夹"分布（`20_Members/marx/openclaw-workspace/`、`hermes-workspace/`、`Drafts/`、`attachments/`、`Memory/` 等），但**没有索引**
- 切 workspace 实际上是切：① 工作目录 ② 加载的 SOUL/CLAUDE/README ③ 允许的工具集

#### 提议形态
在 `20_Members/marx/` 下新建一份 **workspace 注册中心**：

```
20_Members/marx/.workspaces.md   ← 注册表（marx 自己读 / agent 自动读）
```

frontmatter 设计：

```yaml
---
type: workspace-registry
tags: [workspace, registry]
---

# marx 的 workspace 注册表

| name | path | soul | description | allowed_tools |
|---|---|---|---|---|
| claudian-vault | `.` | `[[CLAUDE.md]]` | vault 主仓，所有 PARA 内容 | Read / Edit / Write（按 CLAUDE.md 边界） |
| openclaw | `20_Members/marx/openclaw-workspace/` | `[[20_Members/marx/openclaw-workspace/SOUL]]` | OpenClaw 飞书 / Telegram 入口 | Read / Write 限 logs+scratch |
| hermes | `20_Members/marx/hermes-workspace/` | `[[20_Members/marx/hermes-workspace/SOUL]]` | Hermes 24/7 后台 | TBD |
| drafts | `20_Members/marx/Drafts/` | （继承 CLAUDE.md） | 草稿暂存 | Read / Edit / Write |
```

agent 行为约束（要落到 CLAUDE.md）：
- 用户说 "切到 X workspace" / "/ws X" → claudian/openclaw/hermes 都读 `.workspaces.md`，按表切
- 切换 = ① 改 working directory（agent 内部）② 加载对应 SOUL ③ 限定 allowed_tools
- 切换前必须报 **diff 提示**："当前 claudian-vault（可写），切到 openclaw（仅 logs/scratch 可写），是否确认？"

#### 收益（zara 没有的）
- 注册表本身是 vault 文件，**git 可追踪**，谁加了新 workspace 一目了然
- 跨工具复用：claudian / openclaw / hermes 读同一份注册表，**workspace 概念在三个 agent 间统一**
- **wikilink 直达 SOUL**：注册表里点 `[[SOUL]]` 就能读到对应人格

#### 风险 / 边界
- ⚠️ 切 workspace 时 SOUL 切换 = 人格切换，**必须重启 session 上下文**（不能把 SOUL-A 的对话拿到 SOUL-B 里续）
- ⚠️ 注册新 workspace 涉及边界更改，**要走 review**——不能 agent 自己 append 注册表
- ⚠️ 不要把 vault 主仓注册成"openclaw 可写"workspace（破 SOUL §2.1）

---

## 2. 改造矩阵（按"能不能现在做"切片）

| # | 改造项 | 涉及范围 | 自由度 | 状态 |
|---|---|---|---|---|
| **A1** | `20_Members/marx/Drafts/_live/` 目录 + .gitignore | marx 自由区 + 项目根 .gitignore | ✅ marx 自由 / ⚠️ .gitignore 改一行需 review | 立刻可做 |
| **A2** | claudian / openclaw 写 `*.live.md` 节流逻辑 | claudian 本体（设置） + openclaw plugin | ⚠️ 涉及 .claudian/ 隐藏目录 + plugin 改造 | 中期 |
| **A3** | hermes-workspace `_live/` 同上 | marx 自由区 | ✅ marx 自由 | hermes 装好后立刻 |
| **B1** | `session_context: true` frontmatter 约定（写到 [[CLAUDE.md]] §1.3） | **CLAUDE.md** | ❌ 需团队 review（§2.2） | 走 review 流程 |
| **B2** | claudian 读到 `session_context: true` 自动 attach 上下文 | claudian 本体 | ⚠️ 涉及 .claudian/ 配置 | 中期 |
| **B3** | `.claudian/sessions/*.meta.json` 增加 `anchor_note` 字段 | claudian 本体 | ⚠️ 涉及 .claudian/ | 中期 |
| **C1** | 建 `20_Members/marx/.workspaces.md` 注册表 | marx 自由区 | ✅ marx 自由 | 立刻可做 |
| **C2** | CLAUDE.md 增补"读 `.workspaces.md` 切上下文"行为约束 | **CLAUDE.md** | ❌ 需团队 review | 走 review 流程 |
| **C3** | openclaw / hermes SOUL.md 同步增补 | openclaw / hermes-workspace（marx 自由） | ✅ marx 自由 | C2 通过后做 |

---

## 3. 推荐落地顺序

### Phase 1 · 不动 CLAUDE.md，只在 marx 自由区做（今天 - 一周内）

立刻可做：

1. **建 `20_Members/marx/Drafts/_live/`** 空目录 + 一份 `README.md` 说明用途
2. **建 `20_Members/marx/.workspaces.md`** 注册表（按 §1.3 schema）
3. **建 `20_Members/marx/hermes-workspace/_live/`** 空目录（等 hermes 装好用）

需要确认（涉及项目根 `.gitignore`，**问 marx**）：

4. **在 `.gitignore` 加 `**/_live/`** —— 一行改动，但项目根不在 marx 自由区，需要 review

### Phase 2 · 在 openclaw / hermes-workspace 内落地（一到两周）

- 把 `_live/` 写入约束写进 [[20_Members/marx/openclaw-workspace/SOUL]] v1.1（用 [[20_Members/marx/Drafts/openclaw-Phase2-红线-草稿]] 同款 review 流程）
- 把 `.workspaces.md` 读取行为写进 OpenClaw SOUL §3 / Hermes SOUL（hermes-workspace SOUL 待写）

### Phase 3 · 走 CLAUDE.md review（一个月内）

- 起一份 **CLAUDE.md §1.3 wikilink 与引用增补提案**：加 `session_context: true` frontmatter 约定
- 起一份 **CLAUDE.md §3 PARA 组织增补**：加 workspace 注册中心约定
- 都走 §2.2 流程：草稿 → 列影响范围 → marx 确认 → 由 marx 用 claudian 改 CLAUDE.md → 团队广播

### Phase 4 · 上 claudian / openclaw / hermes 本体改造（如有必要）

- 长任务节流 streaming write 到 `_live/`
- session 锚自动 attach 上下文
- 三 agent 都识别 `.workspaces.md`

---

## 4. 与现有体系的协调

### 4.1 与 CLAUDE.md（§1.1 链接与引用）协调

CLAUDE.md §1.1 已有约束：**优先使用双链**、**不破坏笔记之间已有的链接关系**。

本提案对应：
- 过程笔记 `*.live.md` / `*.session.md` 用 wikilink 互引
- workspace 注册表里所有 SOUL 用 wikilink 指
- session 锚的 `related_sessions` 字段用 wikilink

→ 没有冲突，是 §1.1 精神的扩展。

### 4.2 与 SOUL.md 的协调

`openclaw-workspace/SOUL.md`：
- §2.3 写盘只许 logs/ + scratch/ → 增补 `_live/` 第三个允许路径（涉及 SOUL 修订，走 [[20_Members/marx/Drafts/openclaw-Phase2-红线-草稿|同款流程]]）

`hermes-workspace/SOUL.md`：
- 尚未起草。本提案 §1.1 §1.2 §1.3 三项约束建议直接写进 hermes SOUL v1.0 初稿（等 hermes 装到那一天）

### 4.3 与 vault-media MCP 协调

CLAUDE.md 「图片/视频生成工作流」节已规定生图落 `20_Members/{user}/attachments/`。

本提案的 `_live/` 不冲突——`_live/` 是过程笔记，attachments/ 是产物。

### 4.4 与 PARA 协调

CLAUDE.md §3：PARA 不允许在主仓乱建目录。

`_live/`、`.workspaces.md` 都在 `20_Members/marx/` 下，**不破坏 PARA**。

---

## 5. 反向问题：vault 的优势 zara 反过来可以借吗

提案做正向适配的同时，记一下"zara 应该借鉴 vault 的"：

| vault 的优势 | zara bridge 应该考虑 |
|---|---|
| wikilink 网络 | 飞书卡片里直接渲染 wikilink，点击跳 vault |
| PARA 分类 | bridge 启动时让用户选当前对话归 P/A/R 哪类 |
| SOUL.md 人格内核 | bridge 支持 per-workspace 加载 CLAUDE.md/SOUL.md |
| 写权限分级 | bridge 在 IM 里展示当前操作的"写权限层级"，避免 CC `--dangerously-skip-permissions` 黑盒 |

→ 这些可以作为给 zara repo 提 issue 的素材（如果你想反向贡献）。

---

## 6. 评审 checklist（给 marx）

**Phase 1（立刻可做）**：
- [ ] 同意建 `20_Members/marx/Drafts/_live/` 空目录吗？
- [ ] 同意建 `20_Members/marx/.workspaces.md` 注册表吗？（schema 同意还是要调？）
- [ ] `.gitignore` 加 `**/_live/` 这一行 —— 是 marx 自己改，还是走团队 review？

**Phase 2（一到两周）**：
- [ ] OpenClaw SOUL v1.1 是否合并本提案 §1.1 节流约束？
- [ ] Hermes SOUL v1.0 起草时直接吸纳本提案三项约束？

**Phase 3（一个月）**：
- [ ] 起 CLAUDE.md 增补提案（§1.3 frontmatter / §3 workspace registry）走 §2.2 review？

**长期**：
- [ ] 是否反向给 zara repo 提 issue（vault 思路反哺 bridge）？

---

## 7. 不做什么（明确边界）

| 不做 | 理由 |
|---|---|
| 在本提案里直接改 [[CLAUDE.md]] | §2.2 要求人工 review，本提案不能跳过流程 |
| 在本提案里直接改 `.gitignore` | 项目根文件，等 marx 决定后由 marx 改 |
| 直接改 `.obsidian/` / `.claudian/` 配置 | CLAUDE.md §2.1 隐藏目录默认禁止 |
| 把 vault 主仓注册为"OpenClaw 可写"workspace | 破 SOUL §2.1 |
| 把"过程笔记 `*.live.md`"放在 vault 主分支 git 追踪 | 写盘频次会爆 git status |
| 复制 zara bridge 的所有 feature | 只取"过程透明 + 会话即文件 + workspace 切换"三件，其余照 vault 自己的哲学走 |

---

## 8. 关联

- 主提案（飞书 plugin 层）：[[20_Members/marx/Drafts/OpenClaw-飞书plugin-v2体验改进提案-20260526]]
- 配套 skill：[[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL]]
- vault 治理：[[CLAUDE.md]]
- 工具栈决策：[[20_Members/marx/工具栈 README]]
- 三工具关系：[[3-资源 Resources/LLMWiki/wiki/comparisons/Claude-Code_vs_OpenClaw_vs_Hermes]]
- OpenClaw 人格：[[20_Members/marx/openclaw-workspace/SOUL]]
- OpenClaw Phase 2 红线：[[20_Members/marx/Drafts/openclaw-Phase2-红线-草稿]]
- 当前部署实况：[[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]]
- 灵感来源：https://github.com/zarazhangrui/feishu-claude-code-bridge

---

## 9. 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-26 | 初稿：三模式 vault 翻译（streaming → live note / 群→笔记锚 / `/ws` → workspace registry）+ 改造矩阵 + Phase 1~4 路线图 + 反向贡献清单 |
