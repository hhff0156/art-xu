---
文档编号: 提案-2026-0531-CLAUDE-SLIM
文档类型: 提案 · 治理类（改 vault 根 CLAUDE.md）
版本: v1.0（marx 已决策 · 定稿待执行）
状态: 定稿 · 未执行（execution 在 marx，建议走 PR）
最后更新: 2026-05-31
maintainer: ["@marx"]
起草: Claudian（只读评估后起草，未改任何治理文件、未动 git）
决策: marx 2026-05-31 — H1=Option A · H2=保守版
---

# 提案 · CLAUDE.md 瘦身 + lessons 路径修正（定稿）

> [!warning] 治理类提案，决策已定但**尚未执行**
> marx 已拍板（见 frontmatter `决策`）。按根 `CLAUDE.md` §治理三权分离：决策权已行使，**执行权仍在 marx**——AI 不得自行 Edit `CLAUDE.md` / 自动 git。本文件是执行用的定稿 spec；落地由 marx 手动改（CLAUDE.md 改动优先走 PR）。

## 提案类型

- [x] 重提案（改 vault 根 `CLAUDE.md`，影响全体 AI 与成员）
- 两块：**H1 lessons 路径修正**（已定 Option A）+ **H2 CLAUDE.md 瘦身/外迁**（已定保守版）

---

## H1 · lessons 路径修正 → 采用 Option A

### 决策

**采用 Option A**：统一以 `2-领域 Areas/{IP}-IP/task/lessons/` 为 lesson 唯一家。理由：匹配磁盘（IDB 46 条在此）、与根 CLAUDE.md 第 8 行写权限一致、零文件搬动。
（Option B「1-项目 / 2-领域 两层设计」已否决。）

### 改动 1：根 `CLAUDE.md` L162（精确到字符）

```diff
- 1. 上述写入目标都在 `1-项目 Projects/{IP}/task/lessons/`（按写权限属“默认禁止 AI 写入”）。但用户明确发起本节指令即构成 explicit user instruction，可执行——**严格限定本节指令范围、只改 frontmatter、每次单文件**。超范围仍走“先向用户确认”。
+ 1. 上述写入目标都在 `2-领域 Areas/{IP}-IP/task/lessons/`（按写权限属“默认禁止 AI 写入”）。但用户明确发起本节指令即构成 explicit user instruction，可执行——**严格限定本节指令范围、只改 frontmatter、每次单文件**。超范围仍走“先向用户确认”。
```

唯一变化：`1-项目 Projects/{IP}/` → `2-领域 Areas/{IP}-IP/`。L8 写权限本就正确，无需动。

### 改动 2：下游 4 处口径对齐（都属团队/项目区，逐份 review）

| 文档 | 现状 | 改法 |
|---|---|---|
| `1-项目 Projects/IDB/CLAUDE.md` §1 结构图 + §3 | 把 `1-项目/.../task/lessons/**` 当 lesson 工作目录 | 改指针：lesson 库在 `2-领域/IDB-IP/task/lessons/`；本目录 `task/lessons/` 仅留历史合集 `lessons.md` |
| `1-项目 Projects/IDB/task/lessons/README.md` | "新 lesson 放本目录" | 改为"新 lesson 去 `2-领域/IDB-IP/task/lessons/`"，本 README 降为历史归档说明 |
| `2-领域 Areas/团队 lessons/README.md` 分类表 | IP 级→`canon/lessons-{IP}特定/`、项目级→`1-项目` | IP/项目级统一为 `2-领域/{IP}-IP/task/lessons/`（注：此表在 Proposal 2 根治版里会整体重写，可合并执行） |
| Mnemosyne 各纪元 `task/lessons/` README | 多为空 | 同步口径，防 Mnemosyne 重蹈漂移 |

**H1 影响**：根 CLAUDE.md 改 1 行；下游 4 份口径；**不动 46 个 lesson 文件 → 零反链风险**。

---

## H2 · CLAUDE.md 瘦身 → 采用保守版

### 原则

`CLAUDE.md` 只留 **①always-on 硬约束（违反即损坏）+ ②触发词 + 指针**；详细 SOP 移到各自平台层文档（媒体已有先例，SOP 在 [[平台层-MCP操作SOP]]）。**保守版 = 外迁过程性细节，安全红线保留在 always-on。**

### 外迁清单（逐段，每段一个语义 commit）

| CLAUDE.md 段 | 行 | 留下（always-on，含安全红线） | 外迁到 | 外迁内容 |
|---|---|---|---|---|
| 媒体工作流 | 77–91 | 铁律 2–3 行：不落本地/不进 git、内联用 COS URL、登记记录本 + 指针 | [[平台层-MCP操作SOP]] | 7 条硬规则细节、poster 规则、压缩参数 |
| 成稿打分 | 95–108 | 铁律 2 行：=调 `score_draft`、**不自动签 verdict**（红线留） + 指针 | [[审稿系统-Hermes]] / [[打分loop-SOP]] | 记录路径、记忆维护、模型版本、密钥规则 |
| skill 进化 | 112–129 | 铁律 2 行：**绝不自动改 skill**（红线留）、改进必配回归测试 + 指针 | [[skill进化-Hermes]] / [[skill进化-SOP]] | field report 流程、evolve/run_eval、triage |
| lesson 指令映射 | 133–165 | 触发词清单 + **晋升 honor-system 确认那句**（红线留）+ "完整指令规范见 [[命名规范]] §7" | `00_Team/Guidelines/命名规范` §7 | 5 条指令的前置/操作细节 |

预估 260 行 → **约 160–175 行（−33%）**，零安全损失。

> [!important] H2 与 Proposal 2 的交汇点
> lesson 指令细则外迁的目标 `命名规范 §7`，**正是 Proposal 2 根治版要改写成"统一标签制 spec"的那一节**。所以 §7 一处同时承接：① H2 搬过来的 5 条指令细则；② 根治版的统一机制定义。**建议 Proposal 2 先落、把 §7 改成统一机制，H2 再把 lesson 指针指向它**，避免改两遍。

### 防再膨胀机制（针对上次 `CLAUDE-压缩-20260528` 被新增内容反超）

1. **单一事实源**：工作流细则 canonical 在平台层文档；`CLAUDE.md` 只放铁律+指针。
2. `CLAUDE.md` 顶部加一行硬约束："本文件只放 always-on 硬约束 + 指针。新增前先自问：不在 always-on 会不会出安全事故？否则进平台层文档。"
3. 软上限 ≤180 行作为 review 触发线。

---

## 影响范围（合计）

- **文件**：根 `CLAUDE.md`（H1 改 1 行 / H2 改 4 段 + 顶部加 1 行）；H1 下游 4 份；H2 接收方平台层 4 份。
- **wikilink**：H2 新增 `CLAUDE.md`→平台层文档指针（目标已存在，无红链）。
- **反链**：H1/H2 均不重命名、不搬文件 → **零反链风险**。
- **执行方式**：治理类，开 PR（根 CLAUDE.md §治理改动 push 优先走 PR）。

## 风险与回滚

- H1：仅 1 行，`git revert` 即回滚。
- H2：保守版每段独立 commit，逐段可 revert；安全红线（不自动签 verdict / 不自动改 skill / 晋升 honor-system 确认）保留在 always-on，外迁不丢红线。
- 共同前提：动手前 `git status` 看并发 session（本 vault 常 8+ session 共用 HEAD），精确 `git add` 仅本次涉及文件，禁 `git add -A`。

## 执行顺序（建议）

1. **H1 改动 1**（根 CLAUDE.md 1 行）——急、低风险，先解掉 AI 走错路径。
2. **Proposal 2 根治版**——把 `命名规范 §7` 改成统一标签制机制（同时吃掉 H1 改动 2 里的"团队 lessons README 重写"）。
3. **H2 保守版**——分段外迁 CLAUDE.md 工作流细则，lesson 段指针指向已统一的 §7。

## 附录 A · H1 执行物料（直接可用）

> 仅覆盖**执行链第 1 步**（根 `CLAUDE.md` L162 改 1 行）。建议 H1 单独开一个小 PR 先合（急、低风险）；步骤 2–3（Proposal 2 根治 + H2 外迁）走后续 PR。

### A.1 Commit message（走 `git-commit-helper` 规范）

```
fix(claude): 修正 lessons 写入路径为 2-领域/{IP}-IP/task/lessons

CLAUDE.md「Lesson 工作流·通用规则 #1」原写 lesson 写入目标在
`1-项目 Projects/{IP}/task/lessons/`，与同文件写权限段（把
`{IP}-IP/task/lessons/**` 列为受保护路径）自相矛盾。

磁盘真实：IDB 的 46 条 lesson（L-001~038、P-001~014）全在
`2-领域 Areas/IDB-IP/task/lessons/`；`1-项目` 侧仅 README + 1 测试。
旧路径会让 AI 执行 lesson 指令时定位/写到错目录。

本次只改这 1 行。下游文档口径对齐 + 机制合并见
20_Members/marx/Drafts/ 两份提案，另行 PR。

Co-Authored-By: Claude <noreply@anthropic.com>
```

### A.2 PR 描述（粘贴到 GitHub）

```markdown
## fix(claude): 修正 lessons 写入路径 (H1)

一行修正：lesson 写入目标 `1-项目 Projects/{IP}/task/lessons/` →
`2-领域 Areas/{IP}-IP/task/lessons/`。

### 背景 / 问题
- `CLAUDE.md` L162（Lesson 工作流通用规则 #1）与 L8（写权限·受保护清单）
  对 lesson 路径自相矛盾。
- 磁盘真实：IDB 46 条 lesson 在 `2-领域/IDB-IP/task/lessons/`；
  `1-项目/IDB/task/lessons/` 仅 README + L-TEST-001。
- 后果：AI 执行「推进评审 / 晋升」等 lesson 指令时会去错目录。

### 改动
CLAUDE.md L162，仅路径段：
`1-项目 Projects/{IP}/` → `2-领域 Areas/{IP}-IP/`

### 影响范围
- 根 CLAUDE.md 1 行；不重命名/不搬任何 lesson 文件 → 零反链风险。
- 下游 4 处口径对齐（IDB 项目 CLAUDE.md、IDB lessons README、团队 lessons
  README、Mnemosyne 纪元 README）不在本 PR，随机制合并 PR 一起做。

### 验证
合并后 `2-领域 Areas/{IP}-IP/task/lessons/` 为 lesson 唯一写入家，
与 L8 写权限一致；glob 两路径可确认 46 vs 1。

### 回滚
单行改动，`git revert` 即可。

### 关联
- 提案：20_Members/marx/Drafts/提案-CLAUDE瘦身与lessons路径修正-20260531.md
- 提案：20_Members/marx/Drafts/提案-lessons落点决策树-20260531.md

> 治理类改动，按团队规则走 PR 评审（不缺省 bypass 分支保护）。
```

> 注：执行时仍守并发纪律——`git status` 看 8+ 并发 session，精确 `git add CLAUDE.md`（禁 `-A`），只 commit 不擅自 push，push 由你 `GOVERNANCE_PUSH_OK=1` / 走 PR。

## Changelog

- **v1.1** · 2026-05-31 · Claudian 追加附录 A（H1 的 commit message + PR 描述）
- **v1.0** · 2026-05-31 · marx 决策（H1=A / H2=保守）→ Claudian 改定稿
- **v0.1** · 2026-05-31 · Claudian 初稿（含 Option A/B、保守/激进供选）

---

> 关联：[[提案-lessons落点决策树-20260531]]（根治版 · 统一机制设计，是本提案执行顺序第 2 步）。
