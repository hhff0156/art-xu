---
type: design-draft
tags: [claude-workflows, vault治理, ai-agent, vault-delta-audit]
created: 2026-05-30
status: draft-待评审
author: Claude Code（代 marx 起草）
relates: ["[[Claude-Dynamic-Workflows-辩论-20260530]]"]
---

# vault-delta-audit · Dynamic Workflow 试点设计（草稿）

> [!warning] 治理类落地 — 本文件仅为「起草建议」
> workflow 脚本草稿在 `20_Members/marx/prototypes/vault-delta-audit.workflow.js`（你的自由区）。
> **不进 `.claude/workflows/`**：那与 `.claude/skills/` 同级，是团队共享治理资产，须 marx review 后亲自 Move（或本会话明确授权）。本试点结论本身就建议补一条「`.claude/workflows/` ≡ `.claude/skills/` 写权限等级」的规则。

---

## 0. 一句话目标
治理 push 前（或想知道 30min Obsidian-Git auto-commit 即将打包哪些散改时），**只读**扫描 vault 未提交 delta，逐文件按 CLAUDE.md 写盘边界分级，返回一份「写边界体检报告」。

## 1. 为什么是它（试点选型理由，承接辩论 §4/§5）
- **天生只读**：审计 = 读 + 报告，不碰任何写盘 → 不与 CLAUDE.md「写前必确认」冲突。
- **fan-out 甜区**：对 `git status` 的 changed-files 做并行判读，正是 Dynamic Workflow 擅长的「同模型多角色并行覆盖」。
- **零撞规则**：不碰 IP gate、不碰 canon、不动 roster/canon-lint、不替人决策。
- **真实痛点**：Obsidian Git 每 30min auto-commit 把未提交散改打包进无语义 backup；push 前需要一眼看清「有没有东西碰了红线」。

## 2. 硬约束（写进脚本注释，逐条对齐辩论结论）
| # | 约束 | 落地方式 |
|---|---|---|
| (a) | workflow 只 `return` 报告，**绝不写盘 / 不改 git** | 脚本无任何 Write；产物对象交【主循环】带确认权写进 Drafts |
| (b) | 只 fan-out 同构 Claude 子代理，不冒充跨厂商评委会 | 仅做路径分级 + 内容判读；跨厂商辩论仍走 codex/score-mcp |
| 跨平台 §5.x | 只 shell `git`，无 mac-only 命令 | 三平台通用；若将来要 shell mac-only，则 mac-only、不进团队共享 |
| Workflow 限制 | `Date.now()/new Date()` 在脚本里会 throw | 时间戳由主循环经 `args.stamp` 传入 |

## 3. 流程（三阶段 · v0.3）
```
Scan ─(1 agent)→ git status --porcelain  ──► [{path, changeType, staged, oldPath?}]
   │                                              （重命名带 oldPath）
   ├─ 确定性分级（workflow JS 内，0 agent）：每个 path → {severity, governance, canon, rule, note}
   │
Judge ─(N agent, 仅 ⚠️/🔴 文本文件)→ 读 git diff 判内容级风险
   │     · governanceContent / touchesBacklinks / touchesOthers / note
   │     · 命中则把 🟡 升级为 🔴
   │
Backlink ─(R agent, 仅重命名)→ git grep 旧名引用，查孤链（v0.3 新增）
   │     · orphanCount>0 → 把该 finding 升 🔴（逐文件 diff 看不见的「别处反链」盲区）
   ▼
return 报告对象  ──►（主循环确认后写 Drafts）
```
- **per-user 噪音剪枝**：`.claudian/sessions/**` 路径级判定即可，不浪费 agent。
- **agent 数 = 1 + (⚠️/🔴 文本文件数) + (重命名数)**，与 delta 大小成正比、可控；建议对齐 video-studio 的「每日预算上限」纪律来度量。

## 4. CLAUDE.md 写盘边界 → severity 映射表（分级器核心）
| 命中 | severity | 说明 |
|---|---|---|
| canon / 超canon / `_canon-*`（任意位置，含自己目录） | 🔴 block · 治理 | canon 是 IP 根基 |
| `CLAUDE.md` / `SOUL.md` / `AGENTS.md` / `.gitignore` / `.gitattributes` | 🔴 block · 治理 | AI 仅起草 |
| `.claude/skills/**`、`.claude/workflows/**` | 🔴 block · 治理 | 读+触发可，写改动走治理 |
| 其它 `.claude/ .obsidian/ .claudian/` 团队共享配置 | 🔴 block · 治理 | 除 .gitignore per-user 项 |
| `.claudian/sessions/**` | 🟢 ok | 团队共享会话索引（仅 metadata）·`.gitignore:20` 显式开口（v0.2 校准 → 分级器 `TEAM_SHARED_DOT`） |
| `20_Members/{我}/**`（非 canon / 非 SOUL.md） | 🟢 ok | 自由写区 |
| `20_Members/{我}/SOUL.md` | 🔴 block · 治理 | 本人 SOUL 改动走起草 |
| `20_Members/{他人}/**` | 🔴 block | 他人区默认禁止 |
| 任意 IP 下 `task/lessons/**` | 🔴 block | 仅 lesson 指令工作流可改 frontmatter |
| 任意 IP 下 `方法论银行/**` | 🔴 block | 核心资产，人工移入 |
| `10_Submissions/{我}/**` | 🟡 warn | 需人工确认 |
| `2-领域 Areas/*-IP/**`（非上述 block 子路径） | 🟡 warn | IP 区写前点头 |
| `2-领域 Areas/` 非 IP 目录 | 🔴 block | 不属任何 {IP}-IP |
| `00_Team / 3-资源 / 4-归档 / _templates` | 🔴 block | 团队/资源/归档/模板 |
| vault 根 / 未归类 | 🟡 warn | 人工确认 PARA 归属 |

> 内容判读可把 🟡 **升级**为 🔴（治理内容 / 动反链 / 碰他人素材），但**不会**把 🔴 降级。

## 5. 输出 schema（workflow 的返回对象）
```jsonc
{
  "tool": "vault-delta-audit",
  "stamp": "2026-05-30",
  "currentUser": "marx",
  "summary": { "total": N, "ok": n, "warn": n, "block": n, "judged": n },
  "autoCommitWarning": "30min auto-commit 即将打包 N 个未提交改动；其中 X 触红线、Y 需确认。",
  "pushAdvice": "⛔/✅ …治理 push 前是否需人工处置",
  "findings": [
    { "icon":"🔴", "severity":"block", "escalated":false,
      "path":"…", "changeType":"M", "governance":true, "canon":false,
      "rule":"命中的 CLAUDE.md 规则", "note":"风险点｜判读:…" }
  ],
  "blockers": [ /* severity=block 的子集，push 前必须处置 */ ]
}
```

## 6. 主循环如何用它（写边界落在这里）
1. 主循环调用 workflow → 拿到报告对象（**此处尚无写盘**）。
2. 主循环把报告渲染给 marx，**征求确认**后才写进 `20_Members/marx/Drafts/vault-delta-audit-报告-{date}.md`。
3. 若 `blockers` 非空 → 提示「治理 push 前先处置，不要 `GOVERNANCE_PUSH_OK` 直推」。

## 7. 影响范围 / 风险 / 回滚
- **影响范围**：纯只读审计；新增 2 个草稿文件（本设计 + workflow 脚本），均在 marx 自由区。
- **风险**：① 分级器是路径规则，边角 IP 命名（非 `-IP` 后缀的领域子目录）可能误判 → 内容判读兜底 + 人工复核；② agent 数随 delta 增长 → 已加 per-user 剪枝 + 建议接预算上限；③ ~~重命名→反链断裂检测不到（逐文件 diff 看不见别处 `[[旧名]]` 变孤链）~~ → **v0.3 已加 Phase 3 `Backlink`**：对每个 R 类 grep 旧名引用、命中升 🔴（注：v0.3 逻辑尚未在 harness 实跑验证，首个含重命名的真实 delta 跑通后才标 verified）。
- **回滚**：删 `prototypes/vault-delta-audit.workflow.js` + 本设计 + 任何已生成报告即全回滚，零残留（从未进 `.claude/workflows/`、从未写治理区）。

## 8. 待 marx 拍板
1. 试点跑法确认：**workflow 只 return、主循环确认后写 Drafts** —— 同意？
2. 是否补治理规则「`.claude/workflows/` ≡ `.claude/skills/` 写权限等级」？（建议：是）
3. 何时把脚本 Move 进 `.claude/workflows/`：先在 prototypes/ 跑顺几轮，还是 review 后即 Move？
4. 是否给它接「每日预算上限」（复用 video-studio 那套护栏）？
