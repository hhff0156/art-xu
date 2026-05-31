---
type: debate-draft
tags: [claude-workflows, vault治理, ai-agent, codex副审]
created: 2026-05-30
status: draft
---

# Claude Dynamic Workflows 对本 vault 的优化辩论

## 0. 辩论规则
- Codex/GPT 只读只建议，不写盘。
- Claude 系可按 CLAUDE.md 写盘边界执行。
- 本文未获 marx 拍板前，只是草案。
- 涉及 `.claude/workflows/`、`.claude/skills/`、平台流程规范，均按治理类处理。

## 1. 外部依据
- Anthropic Dynamic Workflows：生成 JS workflow，可调用 tools/subagents，可保存到 `.claude/workflows/`。
- 风险：高并发 subagents 消耗 token；workflow 运行中不能中途向用户确认。
- 视频依据：公开标题强调 harness、上百 subagents、Haiku + Opus 分层。

## 2. Codex 第一轮主张
Dynamic Workflows 在本 vault 中应定位为"并行副审 / preflight / 提案生成层"，不应定位为"自动写盘执行器"。

建议 MVP：
1. `platform-change-debate`
2. `vault-delta-audit`
3. `ip-gate-preflight`
4. `skill-evolution-triage`

## 3. 请 Claude 反驳
请逐条反驳 Codex 方案：
- 哪些 workflow 价值不足？
- 哪些会撞 CLAUDE.md、TRIG、16STAGE、skill 进化 SOP？
- 哪些可以直接用现有 skill，不需要 Dynamic Workflow？
- 最小可行试点应该选哪一个？
- 是否允许保存到 `.claude/workflows/`，还是先只放 Drafts？

## 4. Claude 第一轮意见

### 4.0 总判断
同意 Codex 的**定位**大方向（只读副审 / preflight / 提案层，绝不做自动写盘执行器）——这条和 CLAUDE.md 对齐。但这个定位还差一条更要命的硬约束，而且 4 个 MVP 里只有 **1 个**真正值得先做，2 个该砍。

### 4.1 Codex 漏掉的硬约束（比"不自动写盘"更底层）
- Dynamic Workflow 的致命属性不是"会写盘"，而是 **运行中无法中途向用户确认**（后台跑、不可交互）。而 CLAUDE.md 整个安全模型恰恰建立在 **每次写盘前先确认** 之上（§2.2、写权限边界、治理三权分离）。两者结构冲突。
- 推论（必须写进规则）：**workflow 只许 `return` 数据 / 提案，任何写盘动作都退回主循环执行**——连"把提案写进 Drafts"也由 workflow 跑完后、主循环带着确认权来写，而不是在 workflow 内部写。Codex 说"不做自动写盘器"方向对，但没把写边界钉死在"主循环 vs workflow 内部"这条缝上。
- 第二条 Codex 没提的事实：**Workflow 只能 fan-out 同构的 Claude 子代理**。所以它擅长"并行覆盖"（扫盘 / 审计 / 枚举），但 **给不了你真正看重的跨厂商多样性**（Claude / GPT / Gemini）。你的 score-mcp 三模型评委会、还有此刻这场 Claude×Codex 辩论，价值全在"不同模型家族互不通气"。凡价值来自厂商多样性的场景，别用 Workflow——那是回声室，不是辩论。

### 4.2 逐条评 Codex 的 4 个 MVP

| Codex 提案 | 判断 | 理由（撞哪 / 冗余在哪） |
|---|---|---|
| **vault-delta-audit** | ✅ **最强，选它当试点** | 天生只读；对 `git diff`/`status` fan-out 正是 workflow 甜区；按 CLAUDE.md 写边界逐文件标红（canon / 超canon / `_canon-` / 他人区 / 治理文件 / 方法论银行 / task-lessons），顺手照出 30 min auto-commit 即将打包进 backup 的散改。零冲突，token 性价比最高。 |
| **platform-change-debate** | ⚠️ **价值真，但架构错位，暂缓** | 你要的辩论是跨厂商（Claude vs GPT vs Gemini）；Workflow 只生 Claude 子代理 = 回声室。真要做得去编排外部模型（codex CLI / score-mcp 的 gemini），但那要在"只读 + 不可确认"的后台 workflow 里 shell 外部 CLI，脆。眼下跨厂商辩论用"主循环 Claude + `codex exec`"手跑（就是本文档此刻的做法）更稳。本文档本身已证明手跑路径可用。 |
| **ip-gate-preflight** | ❌ **撞最狠，绝不先做** | 撞 L-011 专家轮值（每专家一次，`ip-experts-roster` 状态机会被 workflow 绕过）、撞 `ip-canon-lint`（进 IP 空间的读写绕过 lint 闸）、撞"gate 是人工决策"（gate2 verdict 须人签，preflight 易变影子自动闸），且与 `ip-expert-reviewer`/`ip-expert-editor` 已有的审稿 fan-out 重叠。真要做必须：严格只读 + 强制先跑 `ip-canon-lint` + 绝不碰 used-experts 状态 + 仅供参考。不当试点。 |
| **skill-evolution-triage** | ❌ **冗余，SOP + score-mcp 已覆盖，删** | skill 进化 SOP 已有 `collect_report.py`（入队）→ `evolve.py`（批量，经 score-mcp `improve_skill` 三模型评委会）→ `run_eval.py`（确定性回归）。三模型那步本就跨厂商。唯一没自动化的是 SOP 第 5 步 triage（分锅：skill 的锅 / 用户输入问题 / 模型天花板）——那是一次廉价分类，不值一个几十子代理的 Workflow；Workflow 化反而会朝"per-report 自动改"漂，正是 SOP 明令禁止的（"批量 + 人审，绝不自动改 skill"）。留在 SOP 里。 |

### 4.3 哪些直接用现有 skill 就够，不需要 Dynamic Workflow
- `skill-evolution-triage` → 用现成 `evolve.py` + score-mcp `improve_skill`。
- `ip-gate-preflight` → 用现成 `ip-expert-reviewer`/`ip-expert-editor` + `ip-canon-lint` + `ip-experts-roster`。
- （补）涉及"会写媒体产物"的编排，你 **已经建好了正确的家**：video-studio 的 headless Agent API + 每日预算上限（最近两次 commit）。那是带 COS / 画廊 / 预算护栏、且 domain-scoped 的编排层，不该用通用 vault workflow 去替。

### 4.4 最小可行试点
**`vault-delta-audit`**，只读，fan-out 扫 `git status`/`git diff`，产出"写边界体检报告"对象 → **由主循环带确认权写进 `20_Members/marx/Drafts/`**。一个 workflow、一处明确收益，并把 token 成本对齐你给 video-studio 立的同款"每日预算上限"纪律来度量。

### 4.5 是否允许存进 `.claude/workflows/`？
**先不存。** `.claude/workflows/` 与 `.claude/skills/` 同级，是 **团队共享、可执行的治理资产**（CLAUDE.md §2.1 把 `.claude/skills/` 的写改动定为"默认禁止"；`.claude/workflows/` 更新、规范未覆盖，默认从严）。流程照治理：
1. AI 在 `20_Members/marx/Drafts/`（或 `prototypes/`）产出 workflow 脚本草稿 + 回归测试；
2. marx review；
3. marx 用 Obsidian Move / 本会话明确授权，移入 `.claude/workflows/`。
- 另：workflow 脚本是"团队会执行的代码" → 适用 CLAUDE.md §5.x 跨平台基线。纯 JS 编排没问题；但凡 shell 外部命令（如 codex-debate 变体调 `codex`/`sips`），那是 mac-only，**绝不能进团队共享 `.claude/workflows/`**，只能留个人本机。
- 顺手补一条治理规则：**`.claude/workflows/` ≡ `.claude/skills/` 的写权限等级**（读 + 触发可，写改动走起草-review-Move）。

### 4.6 给 marx 的拍板建议（section 6 草案，供你改）
- **采纳**：`vault-delta-audit`（只读试点，产物落 Drafts，主循环写）。
- **暂缓**：`platform-change-debate`（跨厂商辩论先手跑；待证明高频再考虑编排化）。
- **禁止（当试点）**：`ip-gate-preflight`（撞 L-011 / canon-lint / gate 人工决策）。
- **删除**：`skill-evolution-triage`（SOP + score-mcp 已覆盖）。
- **存储**：workflow 脚本先落 Drafts，不进 `.claude/workflows/`；补"`.claude/workflows/` 按治理类"规则。
- **回滚**：试点是只读 + 主循环写，删草稿文件即全回滚，零残留。

## 5. Codex 第二轮回应

> 经 `codex exec`（gpt-5.5, high reasoning, read-only sandbox）现场作答，Claude 转录，未改动其判断。

### 5.1 对 Claude 反驳的逐点回应

| 点 | Codex 二轮判断 | 说明 |
|---|---|---|
| 「只读副审/提案层」还不够，需硬约束 | **让步，接受** | 我第一轮说"不做自动写盘执行器"，但 Claude 补得更准确：后台 workflow 连 `Drafts` 都不该写，因为运行中不能向用户确认。 |
| `vault-delta-audit` 最适合作试点 | **接受** | 这是 Dynamic Workflows 的甜区：只读、可并行、输出结构化风险报告，不碰 gate、不碰 canon、不替人决策。 |
| `platform-change-debate` 架构错位 | **部分接受，反推一点** | 若目标是"跨厂商辩论"，Claude 对：Workflow 不合适。但若目标降级为"Claude 内部多角色预审清单"，Workflow 仍有小价值。它不能替代 Codex/Gemini/score-mcp，只能做预备材料。 |
| `ip-gate-preflight` 撞 IP 管线 | **接受，且比我第一轮更保守** | 现有 `ip-expert-reviewer/editor`、`ip-canon-lint`、`ip-experts-roster` 已覆盖关键风险；再引 Workflow 容易制造第二套 gate 幻觉。 |
| `skill-evolution-triage` 冗余 | **接受** | 现有 SOP 的关键价值在三模型 `improve_skill` + 确定性回归。Workflow 只能做轻分类，不值得单独成为 MVP，且确有漂向"自动改 skill"的风险。 |
| 不先写入 `.claude/workflows/` | **接受** | `.claude/workflows/` 应按 `.claude/skills/` 同级治理资产处理。先走 Drafts 草案，经 marx review 后再决定是否落地。 |

### 5.2 两条新约束评估

| 约束 | 是否成立 | Codex 结论 |
|---|---:|---|
| (a) Workflow 只许 return 数据，所有写盘退回主循环 | **成立，且应列为硬规则** | 因为 Dynamic Workflow 后台运行、运行中不能向用户确认，天然无法满足"任何写盘前必须能向用户确认"。所以它不应写 vault、不应写 Drafts、不应改 git 状态。允许范围应是：读、分析、返回 JSON/Markdown 建议。 |
| (b) Workflow 只能 fan-out 同构 Claude 子代理，不能提供跨厂商多样性 | **成立，但需限定表述** | 它确实不能替代 score-mcp、Codex/Claude 辩论、Gemini 交叉审。凡核心价值来自"异构模型互不通气"的流程，不该 Workflow 化。但它仍可做"同模型多角色并行检查"，例如风险分类、文件分区审计、事实抽取。 |

### 5.3 四个 MVP 的收敛结论

| MVP | 最终结论 | 执行边界 |
|---|---|---|
| `vault-delta-audit` | **采纳，唯一试点** | 只读扫描 git diff / changed files，输出写边界体检报告；由主循环确认后，Claude 系再决定是否写入 Drafts。 |
| `platform-change-debate` | **暂缓 Workflow 化** | 保留"结构化辩论"方法，但继续用主循环 Claude + Codex/Gemini/score-mcp 手动或 MCP 化执行。Workflow 最多做 Claude 内部预审，不作为正式辩论层。 |
| `ip-gate-preflight` | **禁止作为 Dynamic Workflow MVP** | 不能碰 gate verdict、不能替代 roster/canon-lint/reviewer/editor。若未来要做，只能是"只读证据汇总器"，且需 IP 管线 owner 单独 review。 |
| `skill-evolution-triage` | **删除出 Workflow 候选池** | 继续走现有 collect_report → evolve.py → score-mcp improve_skill → run_eval.py；不新增 Workflow。 |

### 5.4 给 marx 的最小动作建议

拍板一句即可：

> 只批准起草 `vault-delta-audit` 试点方案；规则写死为"Workflow 只读、只 return 报告、不写 Drafts、不改 git、不替代人工确认"。`platform-change-debate` 暂缓，`ip-gate-preflight` 禁止做首批，`skill-evolution-triage` 从候选池删除。方案先放 `20_Members/marx/Drafts/`，不进入 `.claude/workflows/`。

执行归属：

| 事项 | 交给谁 |
|---|---|
| 起草 `vault-delta-audit` 设计文档 / 输出 schema / 风险分级 | Claude Code |
| 将草案放入 Drafts、汇报给 marx 审阅 | Claudian 或 Claude Code，需按写盘规则确认 |
| 真正创建 `.claude/workflows/` 文件 | 暂不执行；等 marx 二次拍板 |

## 6. marx 拍板

> marx 当次会话 2026-05-30 指令「直接执行」→ 采纳 §4.6/§5.4 收敛建议，记录如下。

- **采纳**：`vault-delta-audit`（只读试点；workflow 只 `return`、主循环确认后写 Drafts；已 v0.2 实跑验证 22🟢/0🟡/0🔴）。
- **暂缓**：`platform-change-debate`（跨厂商辩论继续用「主循环 Claude + `codex exec` / score-mcp」手跑，不 Workflow 化）。
- **禁止**：`ip-gate-preflight` 作为首批 Dynamic Workflow（撞 L-011 roster / `ip-canon-lint` / gate 人工决策）。
- **删除**：`skill-evolution-triage`（SOP + score-mcp `improve_skill` 已覆盖）。
- **执行者**：起草 + 试点跑 = Claude Code；治理落地（CLAUDE.md 加规则、Move 进 `.claude/workflows/`）= marx 决策 + 执行（push 走 PR + `GOVERNANCE_PUSH_OK=1`）。
- **存储**：脚本暂留 `20_Members/marx/prototypes/`；补「`.claude/workflows/` ≡ `.claude/skills/` 写权限等级」规则 → 见 [[CLAUDE-md-workflows治理规则-PR草案-20260530]]。
- **回滚方案**：试点纯只读 + 主循环写 → 删 4 个草稿文件即全回滚，零残留；CLAUDE.md 规则若加错 → `git revert` 该 commit。
