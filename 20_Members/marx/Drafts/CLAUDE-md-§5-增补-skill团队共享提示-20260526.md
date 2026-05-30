---
type: governance-draft
tags:
  - draft
  - governance
  - claude-md
  - claude-skills
  - tool-preference
created: 2026-05-26
owner: marx
status: 草稿 · 治理类 · 待 marx review + 手动 Edit CLAUDE.md
related:
  - "[[CLAUDE.md]]"
  - "[[20_Members/marx/Drafts/CLAUDE-md-§2.1-增补-claude-skills团队共享-20260526]]"
  - "[[20_Members/marx/Drafts/team-claude-skills-入选提案/00-提案]]"
placeholder_links: true
---

# CLAUDE.md §5 增补稿：明确"工具偏好"的两个 HTML skill 已团队共享

> [!warning] 治理类草稿 · AI 不代执行
> 与 [[20_Members/marx/Drafts/CLAUDE-md-§2.1-增补-claude-skills团队共享-20260526]] 同一性质,改 [[CLAUDE.md]] 本体只能 marx 在 Obsidian 里手动 edit。

---

## 背景

commit `d410b8f` 把 7 个 marx 自写 skill 入 vault `.claude/skills/`,其中**两个就是 §5 钦点的 HTML/演示 skill**:

- `obsidian-md-to-revealjs`(演示)
- `obsidian-md-to-html`(阅读)

但 [[CLAUDE.md]] §5 当前文本是这样写路径的:

```markdown
| 演示用 HTML... | `~/.claude/skills/obsidian-md-to-revealjs/convert.py` | `*.reveal.js.html` |
| 阅读 / 打印... | `~/.claude/skills/obsidian-md-to-html/convert.py` | `*.html` |
```

**对队友(没装 host `~/.claude/skills/`)来说**,这个路径技术上不准。Claude Code 是按 skill **name** 加载的,所以触发还是会成功(因为 vault `.claude/skills/` 里也有同名 skill),但读 CLAUDE.md 的人会误以为"我需要装 host 副本",或在终端跑 `python ~/.claude/skills/...` 时一脸懵。

需要让 §5 体现"现在 vault 自带"。

---

## 两个方案

### 方案 A · 加一条说明(最小侵入,推荐)

不改表格,在"硬性约定"列表末尾加一条:

```markdown
6. **以上两个 skill 已通过 vault `.claude/skills/` 团队共享**(2026-05-26 commit `d410b8f` 起,索引见 [[CLAUDE.md|.claude/skills/README.md]])。队友 git pull 后 Claude Code 自动按 name 加载,**无需各自装**。本节路径列 `~/.claude/skills/` 是 marx 个人习惯位置;触发只看 skill name,host 或 vault 路径均可命中。
```

**优**:不动表格、不影响现有行号、与 §2.1 增补一致风格
**劣**:表格里 `~/.claude/skills/` 路径仍在,对新人有轻微迷惑

### 方案 B · 更新表格路径(更精确,但改动大)

把表格里两条改成 vault 相对路径:

```markdown
| 需求场景 | 走哪个 skill | 输出文件后缀 |
|---|---|---|
| **演示用 HTML / 给团队展示 / 投屏 / 幻灯片** | `obsidian-md-to-revealjs`(已团队共享,见 `.claude/skills/`) | `*.reveal.js.html` |
| 阅读 / 打印 / 邮件分享用的静态网页 | `obsidian-md-to-html`(已团队共享,见 `.claude/skills/`) | `*.html` |
```

并把硬性约定 #3 里的 "obsidian-md-to-revealjs 依赖 obsidian-md-to-html" 表述保持不变(本就是 by name 引用)。

**优**:表格干净,直接呈现"按 name 触发"的事实,新人不被路径误导
**劣**:表格列宽变化,如果有其他笔记引用 §5 内容(wikilink 锚点等)可能需同步;改动比方案 A 大

### 推荐:方案 A

理由:

- 方案 A 与 §2.1 增补同形态(都是"在列表末加例外说明"),保持 CLAUDE.md 治理类增补的一致风格
- §5 的表格内容是"语义对应"(场景 → skill),路径只是辅助;加说明就足够
- 方案 B 改动表格列文字时容易破坏 Obsidian 的某些 markdown 渲染(table cell 含链接 + 括号 + 中英文混排)

---

## 方案 A 的精确 diff(给 marx 照着改)

### 修改前(§5 末尾"硬性约定"列表)

```markdown
**硬性约定**:

1. 演示类 HTML 文件名**必须**以 `.reveal.js.html` 结尾,普通静态 HTML 用 `.html`,便于一眼区分
2. 两个 skill 都是零外部依赖(Python 3 标准库 + jsdelivr CDN),可在 vault 内任何位置执行
3. `obsidian-md-to-revealjs` 依赖 `obsidian-md-to-html` 的 parser(改 parser 两边都受益),不要复制粘贴 parser 代码
4. **不要直接 Write 一份手写 HTML**,即便用户只是"想要个 HTML"——先确认目的、再选 skill、再跑 skill
5. 输出位置遵守 §0 写权限:落到 `00_Team/`、`3-资源 Resources/` 等"默认禁止"区,**必须先向用户确认**
```

### 修改后(在 #5 后面新增 #6)

```markdown
**硬性约定**:

1. 演示类 HTML 文件名**必须**以 `.reveal.js.html` 结尾,普通静态 HTML 用 `.html`,便于一眼区分
2. 两个 skill 都是零外部依赖(Python 3 标准库 + jsdelivr CDN),可在 vault 内任何位置执行
3. `obsidian-md-to-revealjs` 依赖 `obsidian-md-to-html` 的 parser(改 parser 两边都受益),不要复制粘贴 parser 代码
4. **不要直接 Write 一份手写 HTML**,即便用户只是"想要个 HTML"——先确认目的、再选 skill、再跑 skill
5. 输出位置遵守 §0 写权限:落到 `00_Team/`、`3-资源 Resources/` 等"默认禁止"区,**必须先向用户确认**
6. **以上两个 skill 已通过 vault `.claude/skills/` 团队共享**(2026-05-26 commit `d410b8f` 起,索引见 `.claude/skills/README.md`)。队友 git pull 后 Claude Code 自动按 skill name 加载,**无需各自装**。本节路径列 `~/.claude/skills/` 是 marx 个人习惯位置;触发只看 skill name,host 或 vault 路径均可命中。
```

---

## 你的 Move 操作

```
1. Obsidian 里打开 CLAUDE.md
2. 搜索 "5. 输出位置遵守 §0 写权限"(§5 硬性约定的第 5 条)
3. 在那一行下面新增第 6 条(见上方"修改后")
4. 保存
```

然后:

```bash
cd "/Users/marx13738460375/Documents/Obsidian Vault"
git diff CLAUDE.md
git add CLAUDE.md
git commit -m "$(cat <<'EOF'
CLAUDE.md §5: 增补两个 HTML skill 已团队共享的说明

接 2dbfdaf(§2.1 例外) + d410b8f(skill 入 vault),让 §5 表格的 host 路径不再误导队友
依据: 20_Members/marx/Drafts/CLAUDE-md-§5-增补-skill团队共享提示-20260526.md
EOF
)"
```

---

## 风险评估

| 风险 | 概率 | 严重度 | 缓解 |
|---|---|---|---|
| §5 表格路径仍写 `~/.claude/skills/`,新人没看到 #6 就误以为要装 host 副本 | 中 | 低 | 表格上方"任何...做 HTML 的需求"那句已是入口,#6 紧跟其后,顺序读到的概率高 |
| 方案 A vs B 选择争议 | 低 | 低 | marx review 时可改成方案 B |
| 第 6 条措辞太长,稀释前 5 条硬性约定的力度 | 低 | 中 | 把 #6 写成单独段落而非列表项(看你 review 后判断) |

---

## 关联

- 上游 commit:`2dbfdaf`(§2.1 增补)· `d410b8f`(7 skill 入 vault)
- 同期治理增补:[[20_Members/marx/Drafts/CLAUDE-md-§2.1-增补-claude-skills团队共享-20260526]]
- 团队 skill 索引:`.claude/skills/README.md`
- 入选历史:[[20_Members/marx/Drafts/team-claude-skills-入选提案/00-提案]]

---

## 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-26 | 初稿:方案 A(最小侵入,加 #6)推荐 / 方案 B(更新表格)备选;附 Move 命令 |
