---
type: governance-pr-draft
tags: [vault治理, claude-workflows, CLAUDE-md]
created: 2026-05-30
status: 方案 A patch 已由 marx 应用(6770a1a)→ 待 push 开 PR
author: Claude Code（起草，治理文件 AI 不就地改）
relates: ["[[Claude-Dynamic-Workflows-辩论-20260530]]", "[[vault-delta-audit-试点设计-20260530]]"]
---

# PR 草案 · CLAUDE.md 加「`.claude/workflows/` 治理等级」规则

> [!warning] 治理类改动 — AI 仅起草
> 本文是给 `CLAUDE.md` 的**精确 patch 提案**。CLAUDE.md 是治理文件，AI 不就地 Edit。
> 落地：marx review → 应用 patch → `GOVERNANCE_PUSH_OK=1` push 分支 → 开 PR 评审（pre-push gate 不变）。

## 1. 目标（一句话）
把 Dynamic Workflow 资产 `.claude/workflows/` 的写权限等级，正式写进 CLAUDE.md，**等同 `.claude/skills/`**（团队共享治理资产：读+触发可，写改动走起草-review-Move），并固化辩论结论「workflow 只 `return`、写盘退回主循环」这条铁律。

## 2. 精确 patch
**位置**：`CLAUDE.md` §2.1，**在第 197 行**（`.claude/skills/` 例外那条）**之后新增一条 bullet**。

> ✅ 锚点已核（2026-05-30）：`CLAUDE.md` 第 195 行 = `### 2.1 隐藏目录…`、第 197 行 = `.claude/skills/` 例外行、第 198 行 = `### 2.2`。新增 bullet 插在 197 后即成新的 198 行，§2.2 顺延。`.claude/workflows/` 目录当前**尚不存在**、`.gitignore` 未提它——规则先于资产落文，首个 workflow 经 Move 落地时再建目录。

**上下文（patch 前，195–197 行）**：
```md
### 2.1 隐藏目录（默认禁止改动）
未经我明确要求，**不得修改或删除** `.obsidian/`、`.claude/`、`.claudian/` 及其他 `.` 开头目录中的任何内容。
- **例外**：`.claude/skills/` 是团队共享 skill 资产（2026-05-26 commit `d410b8f` 起）。允许 AI **读 + 触发使用**；但**写改动**（新增 skill / 改 SKILL.md / 删 skill）仍按"默认禁止"，走治理类起草-review-Move 流程。索引见 `.claude/skills/README.md`。
```

**新增行（插在 197 行后，成为新的 198 行）**：
```md
- **例外**：`.claude/workflows/`（Anthropic Dynamic Workflow 资产）写权限等级**等同 `.claude/skills/`**——允许 AI **读 + 触发/运行**；**写改动**（新增/改/删 workflow 脚本）仍按"默认禁止"，走治理类起草-review-Move（脚本草稿先落 `20_Members/{当前用户}/prototypes/`，review 后由用户用 Obsidian fileManager Move 入 `.claude/workflows/`）。**铁律**：Dynamic Workflow 后台运行、运行中无法向用户确认，故 workflow 只许 `return` 数据/提案，**任何写盘动作退回主循环（带确认权）执行，workflow 自身绝不写盘 / 不改 git**。Workflow 脚本若 shell 外部命令则适用 §5.x 跨平台基线（mac-only 片段不进团队共享）。
```

> 仅**新增**一行 bullet，不改动任何现有行 → 风险最小。

## 3. 为什么
- `.claude/workflows/` 与 `.claude/skills/` 同为「团队共享、可执行」资产，但 CLAUDE.md 现状只覆盖了 skills，workflows 是规则空白 → 默认从严但无明文，易生歧义。
- 辩论（[[Claude-Dynamic-Workflows-辩论-20260530]] §4.1/§5.2）已确认两条硬约束（只 return / 写盘退回主循环），写进 CLAUDE.md 才有团队约束力。
- vault-delta-audit 试点已按此规则跑通（脚本留 `prototypes/`、workflow 零写盘、报告由主循环写）——规则与实践已对齐，只差落文。

## 4. 影响范围
- 仅 `CLAUDE.md` 一个文件，§2.1 内**新增 1 行**；不动现有规则、不改任何反向链接。
- 对现有 skills/流程零影响（纯增量约束一个此前未明文的目录）。
- **不需要再动「治理类改动的执行边界」节**：该节「什么算治理类」已含「`.claude/`…下团队共享配置（除 `.gitignore` 列出的本机 per-user 项）」——`.claude/workflows/` 早被这条**隐式覆盖**。本 §2.1 新增只是把隐式变**显式**、并补「只 return / 写盘退回主循环」铁律，**不与执行边界节冲突、也无须并行编辑第二处**（评审若问「治理节要不要同步改」→ 不用）。

## 5. 回滚
- `git revert <该 commit>`，或人工删除新增的那行 bullet。零连带。

## 6. 落地命令（marx 执行；治理 push 走 PR）

> ✅ **当前状态（2026-05-30 23:31）**：方案 A 的 §2 bullet 已由 marx 应用进 CLAUDE.md 并本地提交（`6770a1a`），本草稿提交于其上（`5fb4867`），同在本地分支 `governance/claude-workflows-rule`、**均未 push**。下面只剩最后两步 `push` + `gh pr create`（治理 push 仍须人工 `GOVERNANCE_PUSH_OK=1`）。前两条 `checkout -b` / `commit` 已完成，保留作记录。
```bash
# 在 vault 根，确认在干净分支
git checkout -b governance/claude-workflows-rule
# —— 手动把 §2 的新增 bullet 插入 CLAUDE.md 第 197 行之后 ——
git add CLAUDE.md
git commit -m "docs(governance): 明确 .claude/workflows/ 写权限等级等同 .claude/skills/

把 Dynamic Workflow 资产纳入治理：读+触发可，写改动走起草-review-Move；
固化「workflow 只 return、写盘退回主循环」铁律。源自 Dynamic Workflows 辩论 §4.1/§5.2。

Co-Authored-By: Claude <noreply@anthropic.com>"
GOVERNANCE_PUSH_OK=1 git push -u origin governance/claude-workflows-rule
gh pr create --title "明确 .claude/workflows/ 治理等级" --body "见 20_Members/marx/Drafts/CLAUDE-md-workflows治理规则-PR草案-20260530.md"
```
> 我（Claude）不执行上面任何一条 push/PR——治理 push 须人工 `GOVERNANCE_PUSH_OK=1`。需要我代跑「建分支 + 应用 patch + 本地 commit」（不 push）的话，你说一声即可。

## 7. 评审注记（marx 拍板用）

### 7a. 一个结构判断题：铁律放哪？（✅ marx 2026-05-30 拍板 **方案 A**）
「workflow 只 `return`、写盘退回主循环」是**运行时行为规则**，塞进 §2.1（隐藏目录*写权限*）位置略偏。两个放法，marx 已选 **A**：

- **方案 A（当前推荐 · 最小改动）**：全塞 §2.1 新增的那一个 bullet 里。优点：仅新增 1 行、零现有行改动、`git revert` 一刀回滚；缺点：铁律藏在目录权限 bullet 末尾，读 §2.1 才撞见。
- **方案 B（更正位 · 改两处）**：§2.1 只放「写权限等级 ≡ skills」；铁律单独挪到「治理类改动的执行边界」节（或新起一个 `## Dynamic Workflow 运行边界` 小节），与「AI 写盘前须能向用户确认」的既有逻辑并列。优点：行为规则归行为节、更易被读到；缺点：触及两处、回滚两 hunk、PR diff 略大。

> 我倾向 **A**（与你草稿原意一致：先把规则落文、风险压到最小；铁律即便位置偏，内容已在）。若你日后觉得团队总有人没读到铁律，再单提 B 的「正位」PR——纯文字搬移、零语义变化。

### 7b. 落地后补 README 索引（对称 skills）
skills 例外行末有「索引见 `.claude/skills/README.md`」。`.claude/workflows/` 首个脚本落地时，**比照建 `.claude/workflows/README.md`**（一行一条：workflow name · 用途 · 触发语 · 平台），并在 §2.1 新增 bullet 末尾追一句「索引见 `.claude/workflows/README.md`」。本 PR 暂不含（目录还没建），列为**落地后随附**。

### 7c. 与既有规则的接缝（已自查无冲突）
- `.claude/.gitignore` 若日后排除某些 per-user workflow 产物（如本机 run journal），按「除 `.gitignore` 列出的本机 per-user 项」既有口径走，本规则不覆盖那些。
- workflow 脚本含 shell 外部命令 → §5.x 跨平台基线（bullet 已点明）；纯 JS 编排不受限。
- 触发/运行 workflow ≠ 写 workflow：**读 + 触发/运行**始终允许（同 skills），受限的只有「新增/改/删脚本」这类写改动。
