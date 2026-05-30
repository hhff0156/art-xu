---
tags: [团队规范, skills, vault治理, ai-agent]
created: 2026-05-25
updated: 2026-05-25
owner: 团队公共
status: draft
aliases: [Skills 标准, Claude Skills 规范, SKILL.md 模板, skills-standard]
placeholder_links: true
---

# Skills 标准

> [!important] 文档地位
> 本文是团队所有成员（5 编剧 + 5 导演 + 协作 AI）新增 / 改造 / 引用 **Claude Code Skill**（含跨工具 agentskills.io 兼容包）时的统一约定。所有 AI 写盘类插件（Claudian / Copilot / Smart Connections 等）也按本规范行事。
>
> 文档当前为 `status: draft`，正式发布前请在团队会上讨论。

> [!warning] 本规范只约束今后新增的 skill
> 现有 9 个 `~/.claude/skills/` 目录下的 skill（包括 `scholar-skill`、`follow-builders` 这类不完全符合本规范的）**不强制立即追溯改造**。要"清洗"需另发任务，列影响范围、走人工确认。见 §9。

---

## 1. 总则

### 1.1 Skill 是什么（指针，不在此重述）

定义、两种类型、跨工具互通见：

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] · Skill 本身
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]] · 跨工具开放标准
- [[20_Members/marx/Drafts/Skill 候选清单-20260525]] · 本团队的 skill 候选库（事实标准来源）

### 1.2 为什么要标准

- **降低新成员学习成本**：看 `~/.claude/skills/` 任意目录，骨架一致、读哪本都能立刻上手
- **保障 LLM 触发稳定性**：`frontmatter.description` 写法不统一时，模型识别"何时该用本 skill"的准确率会下降
- **跨工具可携**：让我们写的 skill 能在 Claude Code / OpenClaw / Hermes 三方共用（agentskills.io 互操作前提）
- **避免重复造轮子**：先有命名约定才能查到"这个 skill 是否已经存在"

### 1.3 适用范围

| 区域 | 是否适用 |
|---|---|
| `~/.claude/skills/**`（用户级，跨 vault 共享） | ✅ 适用 §2–§8 全部 |
| `<vault>/.claude/skills/**`（vault 局部，仅本 vault） | ✅ 适用，且 §5 给出"何时用 vault 局部"的判断树 |
| **不适用**：vault 内的"创作 Skills"类**文档**笔记（如 `2-领域 Areas/IDB-IP/_admin/skills-IDB.md`） | ❌ 那是创作方法论笔记，借用了同一词，不是 LLM 可调用的 skill |

---

## 2. 命名规则

### 2.1 文件夹名（slug）

**硬性规则**：

1. **kebab-case**：全小写、单词用 `-` 连接。例：`mermaid-visualizer`、`obsidian-md-to-html`。
2. **动作/对象命名优先**，**不加冗余后缀 `-skill`**。
   - ✅ `mermaid-visualizer`、`tutor`、`obsidian-canvas-creator`
   - ❌ `mermaid-skill`、`tutor-skill`、`scholar-skill`（现存"反例"，见 §9 差距盘点）
3. **避免泛词**：不要 `helper`、`utils`、`misc`、`tool` 这类无法识别意图的名字。
4. **长度 ≤ 32 字符**，超过就拆 skill 或换更精炼的动词。

**命名模式（按优先级降序）**：

| 模式 | 例子 | 适用 |
|---|---|---|
| `<动词>-<对象>` | `mermaid-visualizer` | 工作流型 skill：明确告诉模型"做什么" |
| `<对象>-<动词>` | `obsidian-md-to-html` | 转换/导出类：起点 → 终点更直观 |
| `<角色>` | `tutor`、`scholar` | 知识型 skill：扮演一个角色或专家 |
| `<角色>-<阶段>` | `tutor-setup` | 同一角色的不同阶段，用后缀区分 |

### 2.2 frontmatter 必填字段

每个 `SKILL.md` 顶部必须有 YAML frontmatter，**至少**包含：

```yaml
---
name: <slug，与文件夹名完全一致>
description: <一句话定位 + 触发条件 + 不适用场景；中英文均可，但全 vault 统一一种>
---
```

**`description` 写法约定**（决定 LLM 触发准确率，最重要的一行）：

- **第 1 句**：本 skill 做什么（动词开头）
- **第 2 句**：触发关键词（最少 3 个、用 `/` 分隔；中英文都可写）
- **第 3 句**（可选）：明确说"不适用于 X / 不是 Y"，帮助模型排除误触发

✅ 正例（取自现有 [[obsidian-md-to-html]]）：

```yaml
description: Convert Obsidian-flavored Markdown notes into standalone, printable HTML using a zero-dependency Python script. Triggers on requests like "导出为 HTML / 转 html / 把这几篇 md 导成可分享的网页 / make a static site from these notes / export to html / 打印版 / printable version". Supports Obsidian-specific syntax ... — ideal when the user wants to read, share, or print vault notes outside Obsidian.
```

❌ 反例（过于笼统）：

```yaml
description: A helpful skill for documents.
```

**`description` 长度上限**：单行 800 字符以内。再长就该拆 skill 或挪到 SKILL.md 正文。

**可选字段**（建议但非必填）：

| 字段 | 用途 | 例 |
|---|---|---|
| `disable-model-invocation` | 仅手动 `/slug` 触发，禁止模型自动调用（写盘/有副作用的 skill 推荐） | `true` |
| `version` | 大改时手动更新，便于 Lessons 追溯 | `1.0` |
| `owner` | 维护人，方便其他成员知道找谁 | `marx` |
| `cross-tool` | 是否符合 agentskills.io，可跨 Claude Code / OpenClaw / Hermes 用 | `true` |

### 2.3 内部目录命名（固定值）

| 目录名 | 用途 | 强制 |
|---|---|---|
| `SKILL.md` | 主指令文件 | **必有** |
| `references/` | 模型按需读的次级文档（详细说明、外部链接、长例子） | 可选 |
| `assets/` | skill 用到的非代码静态资源（图片、模板片段、SVG） | 可选 |
| `scripts/` 或单个 `*.py` / `*.sh` | 可执行脚本（如 `convert.py`） | 可选 |
| `examples/` | 输入/输出样例 | 可选 |

**禁止**：

- ❌ 在 skill 目录里塞 `.git/`、`README.md`、`requirements.txt`、`LICENSE` 等"独立项目"残留物——skill 是单个能力包，不是子项目
- ❌ 嵌套子 skill（`mermaid-visualizer/sub-skill/SKILL.md`）——拆成同级两个 skill

---

## 3. SKILL.md 文档骨架（完整骨架）

每个 `SKILL.md` **必须**有以下 4 个一级小节（其余可选）：

```markdown
---
name: <slug>
description: <见 §2.2>
---

# <Skill 显示名>

<一段话概述，1–3 句>

## 何时触发                  ← 必填
## 不适用场景                ← 必填
## 输出物                    ← 必填
## 示例                      ← 必填（≥ 1 条完整例子）
```

### 3.1 「何时触发」必含内容

- 用户的**自然语言触发句式**，至少 3 种不同表达（中英文混合可）
- 触发的**前置条件**（例：当前在 vault 内 / 当前笔记带某 frontmatter / 选中了某段文本）

### 3.2 「不适用场景」必含内容

明确写出本 skill **不**处理的情况，让模型主动让出。例：

> 不适用：
> - 单纯把 markdown 渲染成 PDF → 让用户先 HTML 再用浏览器打印
> - 大型站点 / 多层目录 / 主题切换 → 本 skill 走的是"几篇笔记 + 一个导航"的轻量场景

### 3.3 「输出物」必含内容

- 文件名规则（带后缀，例：`*.reveal.js.html`）
- 落盘位置（用 CLAUDE.md §0 的写权限规则；如果是写到团队区，必须先 Drafts → 人工 review）
- 是否有副作用（修改了哪些 vault 文件、是否动了 frontmatter）

### 3.4 「示例」必含内容

至少一组**输入 → 输出**完整例子，附带可复制的命令或调用方式。

### 3.5 推荐但非必填的小节

- `## 内部实现` — 简述脚本/算法，方便 review
- `## 已知坑` — 实测过的失败案例，比 lessons 早一步
- `## 触发关键词补充` — frontmatter description 装不下时挪这里
- `## 跨工具映射` — agentskills.io 兼容的 skill 要写：在 OpenClaw / Hermes 怎么用

---

## 4. 选 vault 局部还是用户级

### 4.1 判断树

```
新 skill 要落在哪？
├─ 全公司所有 vault / 所有项目都可能用？           → 用户级 ~/.claude/skills/
├─ 只对本 vault 有意义（依赖本 vault 路径 / 命名 / IP）？  → vault 局部 <vault>/.claude/skills/
└─ 只对 IDB / Mnemosyne 等单 IP 有意义？           → 不要做成 skill；放 IP 内 _admin/ 做成文档
```

### 4.2 用户级（`~/.claude/skills/`）的特征

- 通用能力（visualizer、tutor、md→html）
- 不引用任何 vault 内特定路径
- 不假设 PARA 结构
- 可在任意 Claude Code 项目中工作

### 4.3 vault 局部（`<vault>/.claude/skills/`）的特征

- 写盘路径依赖本 vault PARA / Members 结构
- 引用本 vault 的命名规范（人物_/产品_/概念_ 前缀）
- 引用 CLAUDE.md 的写权限规则
- 团队成员都用这同一份 vault，跨电脑通过 git 同步

**例**：第一批本团队应做成 vault 局部的候选——见 [[20_Members/marx/Drafts/Skill 候选清单-20260525]] §1、§2、§5、§6、§7（这 5 个全部强依赖 vault 结构 / CLAUDE.md / IDB Memory）。

### 4.4 落到 vault 局部时的额外约束

- 必须遵守 CLAUDE.md §0 的写权限规则（不写团队区、不写 canon、不写他人 Members）
- 必须遵守 CLAUDE.md §5 的工具偏好（HTML 类不能手写）
- `version` 字段建议填，因为 git 历史里可追溯
- frontmatter 加 `owner` 字段，便于团队知道找谁改

---

## 5. 新增 / 修订 / 废弃流程

### 5.1 新增

1. **先查重**：在 `~/.claude/skills/` 和 `<vault>/.claude/skills/` 全文搜功能关键词，确认无既有 skill 覆盖
2. **草案落 Drafts**：
   - 用户级 skill → 草稿先放 `20_Members/{你}/Drafts/skills-<slug>-草稿.md`
   - vault 局部 skill → 同上
3. **团队 review**（如果是 vault 局部）：在 Daily Notes 或 PR 评论里贴草案链接
4. **正式落位**：
   - 用户级：移动到 `~/.claude/skills/<slug>/SKILL.md`
   - vault 局部：移动到 `<vault>/.claude/skills/<slug>/SKILL.md`（团队区，由用户用 Obsidian Move 移动）
5. **联动更新**：
   - 把这条 skill 加入 [[20_Members/marx/Drafts/Skill 候选清单-20260525]] 或它的正式版
   - 如果改变了 CLAUDE.md §5 的工具偏好，按 §6 备忘流程提案改 CLAUDE.md

### 5.2 修订

- 小改（修 typo、加触发关键词、补例子）：直接改，bump `version` 的 patch 位
- 大改（改 description 触发关键词集 / 改输出物 / 改判断逻辑）：bump `version` 的 minor 位 + 在修订记录追一行
- 破坏性改（重命名 slug / 移除触发关键词）：等同于 §5.3 废弃 + §5.1 新增

### 5.3 废弃

- **不删除目录**：移到 `~/.claude/skills/_deprecated/<slug>/`（或 vault 局部的同名子目录）
- 在 SKILL.md 顶部加 callout：`> [!warning] Deprecated 2026-MM-DD. 用 [[<新 skill>]] 替代。`
- 在被引用的所有 CLAUDE.md / vault 笔记里同步更换指针

---

## 6. 反模式（从现有 9 个 skill 实测）

> [!warning] 这些是已发生的问题
> 下面 5 条都是在 2026-05-25 扫描 `~/.claude/skills/` 时实测到的现存问题，建议在做"清洗任务"时一并修。

### 反模式 1：冗余 `-skill` 后缀污染命名

```
~/.claude/skills/scholar-skill/      ❌
```

**为什么不行**：目录本来就在 `skills/` 下，slug 再加 `-skill` 是重复。会破坏统一性，模型在 `description` 里写"This scholar-skill helps..."读起来很别扭。

**修法**：rename 为 `scholar`。同步改 frontmatter `name` 字段和所有引用处。

### 反模式 2：skill 目录里塞独立项目残留物

```
~/.claude/skills/follow-builders/
├── .git/                          ❌
├── .github/                       ❌
├── README.md（5KB）                ❌
├── README.zh-CN.md（5KB）          ❌
├── LICENSE                        ❌（scholar-skill 也有）
├── CHANGELOG.md                   ❌
├── PUBLISHING.md                  ❌
├── requirements.txt               ❌
├── feed-*.json
└── SKILL.md
```

**为什么不行**：skill 是单个能力包，不是子项目。这些残留物让 skill 的"接口边界"模糊：到底要不要读 README？SKILL.md 和 README 哪个权威？还增加 vault 体积（如果有人把它当 vault 局部 skill 引入）。

**修法**：把可执行的留下（脚本、配置），其他的迁到 `references/` 或直接删。

### 反模式 3：`description` 写得太笼统，触发不稳

```yaml
description: A helpful skill for handling files.   ❌
```

**为什么不行**：模型靠 `description` 决定何时调用 skill。笼统描述会导致：
- 该触发的没触发（用户说"导出 HTML"模型不知道用这个）
- 不该触发的乱触发（用户随便说"帮我处理一下文件"就被命中）

**修法**：按 §2.2 三句结构改写。

### 反模式 4：触发关键词只写英文（或只写中文）

```yaml
description: Convert markdown to HTML. Use when user says "export to html".   ❌
```

**为什么不行**：本团队 5 编剧 + 5 导演中文工作环境，但 Skill 候选清单和 CLAUDE.md 又有大量英文术语。单语言触发会漏掉一半的自然表达。

**修法**：description 里中英文混合，用 `/` 分隔多种说法。

### 反模式 5：把 IP / 项目专属逻辑塞进用户级 skill

假想例：`~/.claude/skills/idb-cascade/` 直接读 `20_Members/marx/Memory/IDB-审美画像.md`。

**为什么不行**：

- 别的 vault 没有这个文件 → 切换 vault 就崩
- 别的成员的 Memory 路径不同 → 跨成员不能用
- 违反 §4.1 判断树（这种应该是 vault 局部）

**修法**：迁到 `<vault>/.claude/skills/`，frontmatter 加 `owner` 和 `cross-tool: false`。

---

## 7. 新建 skill 前的检查清单

> [!todo] 建 skill 之前，60 秒过一遍
> - [ ] **查过重了吗？** 在两个 skills 目录全文搜功能关键词，确认无既有覆盖
> - [ ] **位置选对了吗？** 用 §4.1 判断树过一遍（用户级 vs vault 局部 vs 不该做成 skill）
> - [ ] **slug 命名规范吗？** kebab-case、动词/对象、无 `-skill` 后缀、≤ 32 字符（§2.1）
> - [ ] **frontmatter 必填项齐了吗？** `name` + `description`（三句结构），有写盘副作用的加 `disable-model-invocation: true`
> - [ ] **SKILL.md 4 小节齐了吗？** 何时触发 / 不适用 / 输出物 / 示例（§3）
> - [ ] **跨语言触发关键词**？description 至少含 3 种中英混合说法
> - [ ] **不读 vault 专属路径**？（用户级 skill）或 **明确标注 owner**？（vault 局部）

七条都过了再正式落位。

---

## 8. 与 CLAUDE.md 的关系

本规范是 CLAUDE.md §5「工具偏好」的扩展。CLAUDE.md §5 只点名了 2 个 skill（`obsidian-md-to-html`、`obsidian-md-to-revealjs`），告诉 Claudian 在 HTML 制作场景该走哪个。本规范覆盖**全部 skill**的命名/骨架/选址。

**建议 CLAUDE.md §5 增加一条指针**（不在本草稿里直接改 CLAUDE.md；由用户在 review 后人工添加）：

```markdown
3. **新增 / 修订 skill 走哪本规范**：见 [[00_Team/Guidelines/skills-标准]]
```

---

## 9. 附录：本规范与现有 9 个 skill 的差距

> [!note] 不立即应用
> 本规范是"今后新建 skill"的约定，**不立即追溯改造现有 9 个 skill**。如果要做"清洗",需要另起一个任务，按 CLAUDE.md §2.2 的影响范围 / 清单 / 确认流程走。

差距清单（供未来清洗任务参考）：

| skill | 主要差距 | 严重性 |
|---|---|---|
| `scholar-skill` | slug 含冗余 `-skill` 后缀；目录含 .git/ + 大量独立项目残留物（README × 2、LICENSE、CHANGELOG、PUBLISHING、requirements.txt） | 高（命名 + 结构） |
| `follow-builders` | 目录含 .git/ + README × 2 + 多个 feed-*.json 数据文件混在根级 | 中（结构） |
| `mermaid-visualizer` | description 全英文，缺中文触发关键词 | 低 |
| `tutor` / `tutor-setup` | 两个互为前后阶段，但 SKILL.md 之间没有显式互相指针 | 低 |
| `obsidian-md-to-html` / `obsidian-md-to-revealjs` | 基本合规；revealjs 的 description 已经在 CLAUDE.md §5 被复用，是事实标准 | 低（参考样板） |
| `obsidian-canvas-creator` | 基本合规 | 低（参考样板） |
| `excalidraw-diagram` | 基本合规 | 低（参考样板） |

---

## 10. 修订记录

| 日期 | 修订人 | 内容 |
|---|---|---|
| 2026-05-25 | Claudian（auto-draft） | 初稿，基于团队决策（A+C 范围 / 00_Team 落位 / 完整骨架严格度）+ 现有 9 个 skill 实测扫描生成。`status: draft`。 |

---

## 11. 关联

- 上游：[[CLAUDE.md]] §5 工具偏好
- 同级：[[00_Team/Guidelines/命名规范]]、[[00_Team/Guidelines/Claudian 常用指令]]
- 概念：[[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]]、[[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]]
- 候选库：[[20_Members/marx/Drafts/Skill 候选清单-20260525]]
- 评审流程参考：[[00_Team/Guidelines/Lessons 评审 SOP]]、[[00_Team/Guidelines/方法论评审 SOP]]
