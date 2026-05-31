---
type: audit-report
tags: [claude-workflows, vault治理, vault-delta-audit]
created: 2026-05-30
status: 试点首跑
relates: ["[[vault-delta-audit-试点设计-20260530]]", "[[Claude-Dynamic-Workflows-辩论-20260530]]"]
---

# vault-delta-audit · 首跑报告（2026-05-30）

> 由 `vault-delta-audit` workflow 只读跑出。约束(a) 落实：workflow 只 `return` 对象，本报告由**主循环**写入（Drafts=自由区）。
> 两次运行：**v0（首跑）** 1 agent / 32k tokens / 33s；**v0.2（resume 重跑验证）** scan 命中缓存 → **0 tokens / 0 tool calls / 28ms**。

## 总览（v0.2 验证终值）
| | 首跑 v0 | 校准后 v0.2 |
|---|---|---|
| 改动文件 total | 22 | 22 |
| 🟢 ok | 17 | **22** |
| 🟡 warn | 5 | **0** |
| 🔴 block | 0 | **0** |
| stamp | `unstamped`（坑） | `2026-05-30` ✅ |

**push 建议**：✅ 无 🔴 项。本批 delta 全部落在 `20_Members/marx/**` 自由区 + `.claudian/sessions/` 团队共享会话索引（`.gitignore:20` 显式开口），**可安全提交，无治理红线**。

## 唯一告警 → 经校准为误报（这是本次试点最有价值的产出）
首跑把 5 个 `.claudian/sessions/conv-*.meta.json` 标 🟡「疑似 per-user，通常不该进 git」。

**实地核对**：
- `git check-ignore` → **NOT ignored**；`git ls-files` → **已 tracked**。
- 根 `.gitignore:20` 显式注释：「`.claudian/sessions/` 是团队共享的会话索引（只含 metadata，不含对话正文），**不 ignore**」。

→ 结论：这 5 个文件**是有意提交的**，分级器 v0 的启发式与 vault 既定策略冲突。**已修正分级器**（`.claudian/sessions/**` → 🟢，note 指向 `.gitignore:20`）。下次跑将显示 22🟢 / 0🟡 / 0🔴。

## 全部 findings（首跑原始）
| icon | path | 类型 | rule |
|---|---|---|---|
| 🟡→🟢 | `.claudian/sessions/conv-1780115614888-…meta.json` | M | 团队共享会话索引（校准后 ok） |
| 🟡→🟢 | `.claudian/sessions/conv-1780133162741-…meta.json` | M | 同上 |
| 🟡→🟢 | `.claudian/sessions/conv-1780136206800-…meta.json` | ?? | 同上 |
| 🟡→🟢 | `.claudian/sessions/conv-1780143668793-…meta.json` | ?? | 同上 |
| 🟡→🟢 | `.claudian/sessions/conv-1780144444790-…meta.json` | ?? | 同上 |
| 🟢 | `20_Members/marx/.video-studio/gallery.jsonl` | M | 自由写区 |
| 🟢 | `20_Members/marx/attachments/视频URL.md` | M | 自由写区 |
| 🟢 | `20_Members/marx/.video-studio/budget/` | ?? | 自由写区 |
| 🟢 | `20_Members/marx/.video-studio/workflows/` | ?? | 自由写区 |
| 🟢 | `20_Members/marx/Claudian-apiyi-兜底切换备忘.md` | ?? | 自由写区 |
| 🟢 | `20_Members/marx/Drafts/*`（含本辩论/设计/proposal 等 8 项） | ?? | 自由写区 |
| 🟢 | `20_Members/marx/prototypes/` `scripts/` `video-canvas/` | ?? | 自由写区 |
| 🟢 | `20_Members/marx/video-canvas-agent-api.md` | ?? | 自由写区 |

（17 个 🟢 全在 `20_Members/marx/**`，略表。）

## 试点校准清单（喂给「Dynamic Workflow 评估」）
1. **分级器需对齐 vault 实情，不能纯抄 CLAUDE.md 字面** ✅ 已修(v0.2)：`.claudian/sessions/` 是反例——CLAUDE.md 把 dot-dir 当治理默认禁止，但本 vault 用 `.gitignore:20` 注释显式开了团队共享口子。已抽成 `TEAM_SHARED_DOT` 覆盖层（与 `.gitignore` 手动同步；v0.3 可让 scan agent 跑 `git check-ignore` 自动生成）。
2. **args 传参坑** ✅ 已修(v0.2)：`Date.now()` 在 workflow 内禁用→时间戳须经 `args.stamp` 传入；首跑 args 以**字符串**到达脚本（回退 `unstamped`）。已加 `JSON.parse` 容错，v0.2 重跑回传 `2026-05-30` 正确。
3. **成本**：v0 = 22 文件 / 1 agent / 32k tokens / 33s；v0.2 resume = scan 缓存命中 → **0 tokens / 28ms**（验证逻辑改动近乎免费）。判读 fan-out 因 per-user 剪枝触发 0 次（本批无 ⚠️/🔴 文本文件需判读）。建议接 video-studio 同款「每日预算上限」做长期度量。
4. **resume 缓存是真省**：改分级器/args（非 agent 逻辑）后用 `resumeFromRunId` 重跑，scan agent 命中缓存零开销——迭代 workflow 逻辑的正确姿势。

## 仍待 marx 拍板
- 见 [[vault-delta-audit-试点设计-20260530]] §8（跑法 / `.claude/workflows/` 治理规则 / 何时 Move / 接预算上限）。
