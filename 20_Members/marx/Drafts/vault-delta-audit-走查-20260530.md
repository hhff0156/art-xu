---
type: walkthrough-review
tags: [claude-workflows, vault治理, vault-delta-audit, 走查]
created: 2026-05-30
status: 走查完成 → v0.3 已落（待 harness 实跑验证 rename 分支）
author: Claude Code（marx 授权自主走查 + 修复）
relates: ["[[vault-delta-audit-试点设计-20260530]]", "[[vault-delta-audit-报告-20260530]]", "[[CLAUDE-md-workflows治理规则-PR草案-20260530]]"]
---

# vault-delta-audit · 走查报告（2026-05-30 夜）

> [!note] 背景
> marx 授权「所有选择交给我、把任务做完」后，对 vault-delta-audit 三件套（workflow.js / 设计 / 首跑报告）做的一次走查 + 落修。
> 全部改动在自由区（`prototypes/`、`Drafts/`），已精确 add、语义 commit、**未 push**。

## 0. 走查对象
| 文件 | 角色 |
|---|---|
| `prototypes/vault-delta-audit.workflow.js` | workflow 脚本（被审主体） |
| `Drafts/vault-delta-audit-试点设计-20260530.md` | 设计文档 |
| `Drafts/vault-delta-audit-报告-20260530.md` | 首跑报告（v0/v0.2） |

## 1. ✅ 铁律合规验证（闭环 workflows 治理 PR）
这条 workflow 正好是 [[CLAUDE-md-workflows治理规则-PR草案-20260530]] 那条铁律的**首个落地样本**，逐条对：

| CLAUDE.md 铁律 | 验证结果 |
|---|---|
| workflow 只 `return`、绝不写盘/改 git | ✅ 脚本零 `Write`/`fs`，结尾 `return`；两个（v0.3 三个）agent 提示词都明写「只读、不要写任何东西」，只跑 `git status`/`git diff`/`git grep` |
| §5.x 跨平台 | ✅ 只 shell `git`（含 `git grep`，三平台都有）；`core.quotepath=false` 处理中文路径；无 `Date.now()`（workflow 内会 throw），时间戳走 `args.stamp` |
| 分级器忠实 CLAUDE.md 写边界表 | ✅ canon / 治理文件 / skills / workflows / 他人区 / lessons / 方法论银行 … 逐行对得上 |

> 结论：试点不止"能跑"，而是**严格遵守了我们正在固化的治理铁律**——它本身就是该规则的合规证据。

## 2. 走查发现 & 处置
| # | 发现 | 严重度 | 处置 |
|---|---|---|---|
| 1 | **文档漂移**：设计 §4 表 `.claudian/sessions/**` 仍写 🟡 warn，但 v0.2 校准后代码（`TEAM_SHARED_DOT`）+ 报告都已是 🟢 ok | 低（doc） | ✅ 已修：§4 改 🟢，注明走 `TEAM_SHARED_DOT` |
| 2 | **rename→反链断裂盲区**：`classify()` 只看新路径、逐文件 diff 只看单文件，看不见「重命名 X 导致别处 `[[X]]` 变孤链」（孤链在**其他**文件里） | **中（真实盲区）** | ✅ 已落 v0.3：新增 Phase 3 `Backlink`，对每个 R 类 grep 旧名引用、命中升 🔴。⚠ 该逻辑尚未在 harness 实跑（本批 delta 无重命名走不到），待验证 |
| 3 | **死代码**：`classify()` 第 71 行 `if(base==='SOUL.md')` 永不执行（第 56 `isGovFile` 含 SOUL.md，先命中返回） | 低（cleanup） | ✅ 已删 + 加注「SOUL.md 已被 isGovFile 拦」 |
| 4 | `isGovFile` 按 basename 全局匹配——自由区里任何 `CLAUDE.md`/`SOUL.md` 也判 block | 低（设计取舍） | ✅ 加注释标明「有意偏保守，非 bug」 |
| 5 | block 文本文件仍会派 judge agent，但 judge 只能 warn→block、对已 block 没用（只丰富 note） | 低（效率） | 📝 未改：是「省 agent」vs「block 也要内容 note」的取舍，留给 marx 定。本批 judged=0 没踩到 |

## 3. v0.3 改了什么（代码层）
- `meta.phases` 加 `Backlink` 相；脚本头加 v0.3 changelog。
- `SCAN_SCHEMA` + scan 提示词：重命名回传 `oldPath`。
- 新增 Phase 3：`renames = R 且有 oldPath` → 每个派只读 agent `git grep` 旧名（`[[base]]`/`[[base|`/`[[base#`/`![[base.ext]]`/带路径），返回 `orphanCount`+samples。
- 组装：`orphanCount>0` 且当前非 block → 升 🔴（`escalated`），note 追加「⚠重命名留 N 处孤链」，finding 带 `orphanBacklinks`/`orphanSamples`。
- 返回对象加 `version:'v0.3'`、`summary.renamesChecked`。
- 语法已按 harness async-body 方言校验通过（`node --check` 当普通 ESM 会误报 "Illegal return"，因 harness 把脚本体包进 async 函数）。

## 4. 仍待 marx（明天）
1. **实跑验证 v0.3 rename 分支**：造一次含重命名的 delta（比如 Move 一个 `20_Members/marx/` 下的草稿），跑 workflow，确认 Backlink 相真能 grep 出孤链并升 🔴。通过后把设计/代码里的「待验证」标记拿掉。
2. **效率 #5 定夺**：block 文本文件要不要继续派 judge（换内容 note）？倾向保留（治理项也想要"为什么红"的说明）。
3. 设计 §8 原有四问仍在：跑法确认 / `.claude/workflows/` 治理规则（已随 PR 落，见 PR 草案）/ 何时 Move 进 `.claude/workflows/` / 接不接每日预算上限。
4. **分级器自动化（v0.4 设想）**：`TEAM_SHARED_DOT` 现与 `.gitignore` 手动同步——可让 scan agent 跑 `git check-ignore` 运行时生成，免漂移。

## 5. 整体判断
试点**扎实**：铁律守得干净、跨平台合规、分级器忠实、自带 per-user 剪枝与 resume 缓存意识。本轮补齐了唯一的**功能性盲区**（rename 反链）与两处 cleanup；剩下的都是取舍题与"何时上正轨"的治理决策。建议 marx 明天先做 §4.1 的 rename 实跑验证，再考虑 Move 进 `.claude/workflows/`。
