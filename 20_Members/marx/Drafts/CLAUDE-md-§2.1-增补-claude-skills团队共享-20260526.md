---
type: governance-draft
tags:
  - draft
  - governance
  - claude-md
  - claude-skills
created: 2026-05-26
owner: marx
status: 草稿 · 治理类 · 待 marx review + 手动 Move 到 CLAUDE.md
related:
  - "[[CLAUDE.md]]"
  - "[[20_Members/marx/Drafts/team-claude-skills-入选提案/00-提案]]"
  - "[[20_Members/marx/Drafts/team-claude-skills-入选提案/README.draft]]"
placeholder_links: true
---

# CLAUDE.md §2.1 增补稿：明确 `.claude/skills/` 团队共享边界

> [!warning] 治理类草稿 · AI 不代执行
> 本草稿只是建议，对 [[CLAUDE.md]] 的实际修改必须 marx 在 Obsidian 里手动 edit（不用 Move file，因为是同文件内部条文新增）。AI 只起草、不动 CLAUDE.md。

---

## 背景

2026-05-26 commit `d410b8f` 把 7 个 marx 自写 MIT skill 入 vault `.claude/skills/`，加上原已存在的 `pm-gantt-chart`，现在 `.claude/skills/` 是 **团队共享内容**（不仅仅是 Claude Code 配置）。

但 [[CLAUDE.md]] §2.1 当前条文是：

```markdown
### 2.1 隐藏目录(默认禁止改动)
未经我明确要求,**不得修改或删除**以下目录中的任何内容:
- `.obsidian/` — Obsidian 配置、插件、主题、快捷键
- `.claude/` — Claude Code 项目配置
- `.claudian/` — Claudian 相关配置
- 其他以 `.` 开头的隐藏目录
```

`.claude/skills/` 落在 `.claude/` 范畴下 → 默认禁止改动。这条仍正确，但**没体现"团队共享内容"这一层**，未来队友的 AI 看到 `.claude/skills/` 不知道这是要给所有人用的资产，可能误判：
- "这是 marx 的配置我不该看" → 不读 → 不知道有这些 skill 可用
- "禁止改动" 但完全没说"可读 / 触发使用"

需要明确：**禁止 AI 自动改 / 加 / 删，但允许 AI 读 + 触发使用**。

---

## 修改方案（最小改动）

在 §2.1 的目录列表里，把 `.claude/` 这一行扩成两行（增补一行说明 `.claude/skills/` 子目录的特殊性）。

### 修改前

```markdown
### 2.1 隐藏目录(默认禁止改动)
未经我明确要求,**不得修改或删除**以下目录中的任何内容:
- `.obsidian/` — Obsidian 配置、插件、主题、快捷键
- `.claude/` — Claude Code 项目配置
- `.claudian/` — Claudian 相关配置
- 其他以 `.` 开头的隐藏目录
```

### 修改后

```markdown
### 2.1 隐藏目录(默认禁止改动)
未经我明确要求,**不得修改或删除**以下目录中的任何内容:
- `.obsidian/` — Obsidian 配置、插件、主题、快捷键
- `.claude/` — Claude Code 项目配置
  - **例外**:`.claude/skills/` 是**团队共享 skill 资产**(2026-05-26 commit `d410b8f` 起)。允许 AI **读 + 触发使用**;但**写改动**(新增 skill / 改 SKILL.md / 删 skill)仍按本节"默认禁止"处理,走 §"治理类改动的执行边界" 的起草-review-Move 流程。索引见 `.claude/skills/README.md`。
- `.claudian/` — Claudian 相关配置
- 其他以 `.` 开头的隐藏目录
```

---

## 为什么这么改（不大改 §2.1 整体）

| 选项 | 优 | 劣 |
|---|---|---|
| **A. 新增一个子项例外条款（本方案）** | 最小侵入；保留 §2.1 主结构 | 需要读者注意到子项 |
| B. 把 `.claude/skills/` 整段单独提到 §2.1 外面，加新 §2.1.x | 显眼 | 改动大，破坏 §2.1 "隐藏目录禁止" 这条主旨的紧凑性 |
| C. 改 §0 写权限表（新增一行） | §0 写权限的天然位置 | §0 已经在写"PARA 区"权限，混入隐藏目录概念会拉杂 |

**选 A**。理由：`.claude/skills/` 物理上仍是隐藏目录，"默认禁止改动" 的主旨没变，只是加一条例外说明"可读可用"。

---

## 同步 trigger 的其他改动（仅记录，不在本草稿范围）

以下条目本次**不改**，但应该在你 review 时一并考虑是否要后续起草：

| 文档 | 应否同步 | 原因 |
|---|---|---|
| [[CLAUDE.md]] §5 工具偏好 | 可选 | §5 已经"钦点" `obsidian-md-to-html` / `obsidian-md-to-revealjs` 是团队唯一指定 HTML 路径。现在这两个 skill 落 vault 了，§5 不改也成立；但可以加一句"以下 skill 已通过 vault `.claude/skills/` 团队共享，无需各自安装" |
| [[CLAUDE.md]] §0 写权限 | 不改 | §0 不涉及隐藏目录，不会冲突 |
| [[20_Members/marx/工具栈 README]] | 可选 | 可加一句"团队 skill 列表见 `.claude/skills/README.md`"，把决策矩阵和 skill 索引串起来 |
| `00_Team/` 下其他文档 | 视情况 | 如果 `00_Team/` 下有"新人入职" 类文档，应该指向 `.claude/skills/README.md` |

---

## 你的 Move 操作

由于改的是 CLAUDE.md 同一个文件的内部条文，**不用 Obsidian Move file 命令**。直接：

1. 在 Obsidian 打开 [[CLAUDE.md]]
2. 找到 §2.1 那段（搜索 "2.1 隐藏目录"）
3. 把 `- \`.claude/\` — Claude Code 项目配置` 这一行下面，**新增一行子项缩进**（按本草稿"修改后"的格式）
4. 保存

之后跑一次：

```bash
cd "/Users/marx13738460375/Documents/Obsidian Vault"
git diff CLAUDE.md         # 看 diff 是不是你想要的
git add CLAUDE.md
git commit -m "$(cat <<'EOF'
CLAUDE.md §2.1: 增补 .claude/skills/ 团队共享例外说明

呼应 d410b8f 入 vault 的 7 个团队 skill,明确"读+用"允许、写改动按治理流程
依据: 20_Members/marx/Drafts/CLAUDE-md-§2.1-增补-claude-skills团队共享-20260526.md
EOF
)"
```

---

## 风险评估

| 风险 | 概率 | 严重度 | 缓解 |
|---|---|---|---|
| 队友 AI（OpenClaw / Hermes / 他们的 Claudian）已读过旧版 §2.1，缓存了"`.claude/` 全禁"的理解 | 低 | 低 | AI 每次会话重读 CLAUDE.md，git pull 后自动跟上 |
| 增补条文措辞有歧义，AI 错判某些 skill 修改是"自动改"还是"用户授权" | 低 | 中 | 措辞参考 [[CLAUDE.md]] §"治理类改动的执行边界" 的三权分离，把判断推回那一节 |
| 例外条款开了口子，未来其他子目录也想例外（`.claude/agents/` 等） | 中 | 低 | 真要再开例外时，重新走治理类流程评估；不预设其他例外 |

---

## 关联

- 上游 commit：`d410b8f` `.claude/skills: 团队共享 7 个 marx 自写 MIT skill 入 vault`
- 配套草稿包：[[20_Members/marx/Drafts/team-claude-skills-入选提案/00-提案]]
- 索引文件：`.claude/skills/README.md`
- 治理规则：[[CLAUDE.md]] §"治理类改动的执行边界"

---

## 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-26 | 初稿：方案 A（§2.1 子项例外），最小侵入；附 Move 命令 + 风险评估 |
