---
tags: [hermes, cron, 提案, openclaw, ai-agent, 已部署]
created: 2026-05-26
deployed: 2026-05-26
type: 提案
status: 已部署 · 等首次跑后回评
aliases:
  - oc-hermes-watcher cron 提案
placeholder_links: true
---

> [!success] 已部署 · 2026-05-26
> Hermes cron job `8824148250f2 · oc-hermes-watcher` 已创建,明早 08:30 第一次跑。
> 脚本:`~/.hermes/scripts/oc-hermes-watcher.sh`
> 详见本文 §10。

# Hermes cron 提案 · `oc-hermes-watcher`

> [!info] 这份是什么
> 按你 [[20_Members/marx/hermes-workspace/SOUL.md|Hermes SOUL §5.1]] 的硬性规定，cron 任务设立**之前**要先和 marx 确认：① schedule ② prompt ③ 输出去哪 ④ token 消耗。
> 这份提案给出全部 4 项的具体方案 + 风险评估 + 待定问题，你点头我才让 Hermes `cron create`。

---

## 0. 任务目标

让 Hermes 每天扫一遍 follow-builders feed，把和 OpenClaw / Hermes Agent / Nous Research / Steinberger / Teknium 相关的条目过滤出来，按你要的四象限（方案 / 技术 / 应用 / 思维结构）总结成 draft，落到 Hermes 私域 memory；早上你用 Claudian 决定是否落到 vault。

**为什么不让 Hermes 直接写 vault**：[[20_Members/marx/hermes-workspace/SOUL.md|Hermes SOUL §2.1]]——vault 默认只读，写盘走 Claudian。

---

## 1. Schedule（待你确认）

| 候选 | 时间 | 理由 |
|---|---|---|
| A | **08:30** | 抢在 marx 早上工作前出 draft，9:00 已有 daily-memory-distill 不撞 |
| B | 09:05 | 紧跟 daily-memory-distill 之后，连贯但可能 token 峰值堆叠 |
| C | 18:30 | 当天 builders feed 已稳定，但延迟 12+ 小时 |

**默认推荐 A（08:30）**——和 daily-memory-distill 错开 30 分钟，省 IO 争抢，且赶在你晨间 vault 治理之前。

---

## 2. Prompt（待你审）

```
你是 marx 的 OC/Hermes 产品动态追踪员。

[输入]
1. 读 ~/.claude/skills/follow-builders/ 的中央 feed（或等价 API），拿近 24 小时所有条目。
2. 如果 follow-builders 命令不可用，回退到读 vault 内 `3-资源 Resources/AI Digest Items/YYYY-MM-DD/` 当日目录。

[过滤关键词]
- OpenClaw 阵营: OpenClaw, OC, ClawHub, Moltbook, NemoClaw, ClawHavoc, Steinberger, steipete, 养虾人
- Hermes 阵营: Hermes Agent, Hermes-Agent, Nous Research, NousResearch, Teknium, Teknium1
- 关联产品: 任何 OC/Hermes 封装版国内产品 (MaxClaw, QClaw, AutoClaw, ArkClaw, KimiClaw, WorkBuddy, LobsterAI, CoPaw, miclaw)

[输出格式 - draft markdown]
# OC/Hermes 动态 · YYYY-MM-DD

## 今日命中
- 总扫描条目数: N
- OC 相关: X 条
- Hermes 相关: Y 条
- 关联产品: Z 条

## 按四象限分类
### 方案 (产品定位 / 商业 / 团队)
- [一条一行,带原始 wikilink]

### 技术 (架构 / 记忆 / Skill / 运行)
- ...

### 应用 (场景 / 谁用 / 生态)
- ...

### 思维结构 (哲学 / 范式 / 信任)
- ...

## 信号差异
- OC vs Hermes 当日命中比

## 建议追问 (open questions)
- 由今日内容衍生的 1-3 个开放问题

[规则]
1. 如果当日 0 命中,输出"无新动态"+ 总扫描数 + 已扫描的 builders 名单 (审计用)
2. 不要发明事实,每一条结论必须能引用回原始条目
3. 不要写到 vault,只写到 ~/.hermes/memories/draft-oc-hermes-watch-YYYY-MM-DD.md
4. 写完在终端 echo 一句 "draft ready at <path>",方便 marx 早上看
```

**关键词清单审核点**（你来定）：
- [ ] 我列的关键词够吗？还要加什么？（例如：openclaw-claude-code-skill / DM Pairing / SOUL.md 这种概念词要不要也命中？）
- [ ] 国内 10+ 封装版要全部列还是只列 top 5？

---

## 3. 输出去哪（待你确认）

### 3.1 Hermes 私域（必定）
- `~/.hermes/memories/draft-oc-hermes-watch-YYYY-MM-DD.md`
- 这是 Hermes 自己的本子（SOUL §2.6 memory 自管允许），不动 vault

### 3.2 vault 落盘流程（你来选一种）

| 方案 | 落盘到哪 | 优点 | 缺点 |
|---|---|---|---|
| **方案 X**（默认推荐） | 每日 draft → 你用 Claudian append 到 [[20_Members/marx/Drafts/OC-Hermes-动态-首版基线-20260526]] §1.1 表格末尾 | 一份滚动表，趋势看得见 | 那份基线笔记会越来越长 |
| 方案 Y | 每日 draft → 你用 Claudian 落到新建目录 `20_Members/marx/Inbox/oc-hermes-动态/YYYY-MM-DD.md` | 一天一文，清爽 | 文件爆炸，每周要合并 |
| 方案 Z | 每日 draft → 你用 Claudian 直接追加到 [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] 末尾的「动态时间线」section（要新建） | 直接进 entity 文件，对未来读者最有用 | 治理类改动，影响其他成员读这两个 entity → 要走 §"治理类改动" 起草-review 流程 |

---

## 4. Token 预估 / 钱

| 项 | 估值 |
|---|---|
| Builders feed 平均规模 | ~10-15 条 / 天 × ~300 token / 条 = ~4K input |
| 过滤 + 四象限总结 | ~1K output |
| 单次总 token | ~5K |
| Sonnet 单价 ~$0.003 / 1K input · $0.015 / 1K output | ≈ **$0.03 / 天** ≈ **$1 / 月** |
| 走 DeepSeek fallback | ≈ $0.001 / 天 ≈ $0.03 / 月（**忽略不计**） |
| Haiku 中间档 | ≈ $0.005 / 天 |

**推荐**：跑 Sonnet（信号质量优先，钱不算事）。如果跑出来内容质量不佳再考虑加 reasoning effort。

---

## 5. 风险 / 已知坑

| 风险 | 应对 |
|---|---|
| Builders feed 对 Hermes 信号弱（近 7 天 0 命中）→ 长期可能 80% 「无新动态」 | **加监控源**：nousresearch X / Teknium1 X / GitHub releases `NousResearch/hermes-agent` —— 但这是 Hermes 不支持的额外 skill，可能要写一个 `github-release-watcher` skill |
| Steinberger 进 OpenAI 后，他个人推可能不再聚焦 OC | 关键词加品牌词（ClawHub / NemoClaw / Meta-Moltbook），不只追人 |
| follow-builders feed schema 变了，prompt 失效 | cron 模板要写防御性逻辑：feed 拿不到就回退到 vault AI Digest Items 目录 |
| draft 累积，~/.hermes/memories/ 膨胀 | 30 天后由 daily-memory-distill 自动卷起或人工归档；不是 P0 |
| cron 跑挂了你不知道 | Hermes SOUL §6 已经规定故障行为；建议跑 7 天后看 logs |

---

## 6. 落地步骤（你点头之后我会做）

> ⚠️ 注意：步骤 2 是 host 上的操作（`hermes cron create`），按 SOUL §2.3 不属于 vault 写，但属于「让 Hermes 自己跑长期任务」——我**只能起草**，**实际执行你来做**或你**显式授权**我做。

1. 你确认本提案 → 我把本文件移到 `20_Members/marx/Drafts/` 改 status 为「已确认」
2. 你（或显式授权我）跑 `hermes cron create --schedule "30 8 * * *" --name oc-hermes-watcher --prompt <上面 §2 的 prompt>`
3. 跑 1 天先看 draft 是否合理（晨间 review）
4. 跑 7 天后回评：信号 / 噪声比、token 实耗、是否要加监控源、落盘方案选 X / Y / Z

---

## 7. 待你回的问题（汇总）

| # | 问题 | 我的推荐 |
|---|---|---|
| Q1 | Schedule 走 A (08:30) 还是 B (09:05) 还是 C (18:30) | A |
| Q2 | Prompt §2 的关键词清单要加什么 | 看你 |
| Q3 | 落盘走方案 X (滚动表) / Y (一天一文) / Z (进 entity 文件) | X（最简） |
| Q4 | 跑 Sonnet 还是默认 fallback 到 Haiku/DeepSeek | Sonnet |
| Q5 | 要不要现在就加 Hermes 监控源（github-release-watcher） | **不要**——先跑 7 天看现状再决定 |
| Q6 | 跑 7 天试运行 OK 吗？还是先跑 1 天 review | 跑 7 天 |

---

## 8. 关联

- 姊妹文档：[[20_Members/marx/Drafts/OC-Hermes-动态-首版基线-20260526]]
- Hermes 规则源：[[20_Members/marx/hermes-workspace/SOUL.md]] §5.1（cron 任务建立流程）
- 现有 cron 参考：daily-memory-distill（见 [[20_Members/marx/工具栈 README]] §阶段 2）

---

## 9. 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-26 | 初稿：由 Claudian 起草，等 marx 回 Q1-Q6 后再 `hermes cron create` |
| 2026-05-26 | marx 回完 Q1-Q6，Claudian 执行部署。详见 §10 |

---

## 10. 部署结果 · 2026-05-26

### 10.1 marx 的选择

| Q | 答 |
|---|---|
| Q1 Schedule | A · 08:30 |
| Q2 关键词 | 默认主品牌词 + 概念词（SOUL.md / agentskills.io / openclaw-claude-code-skill / scratch-log / Harness Engineering / 三层记忆 / 学习循环 / DM Pairing / requireMention / allowFrom） |
| Q3 落盘 | **X · 7 天滚动表**（每日 draft → review 后追加到当前周文件 §10；每 7 天新建周文件，旧周归档到 `4-归档 Archives/oc-hermes-动态-周报/`，详见 §10.6） |
| Q4 模型 | Sonnet |
| Q5 监控源 | 加 GitHub releases 监控（`NousResearch/hermes-agent` + `openclaw/openclaw`，带 state 文件去重） |
| Q6 试运行 | 7 天 |

### 10.2 实际部署

| 项 | 值 |
|---|---|
| Hermes job ID | `8824148250f2` |
| Job name | `oc-hermes-watcher` |
| Schedule | `30 8 * * *`（每天 08:30） |
| Mode | agent mode（Sonnet，默认 model） |
| Script | `~/.hermes/scripts/oc-hermes-watcher.sh`（chmod +x · 周滚动版，2026-05-26 升级，详见 §10.6） |
| State 目录 | `~/.hermes/state/`（已建）—— 存 `NousResearch_hermes-agent-last-seen.txt` / `openclaw_openclaw-last-seen.txt` |
| Draft 输出 | `~/.hermes/memories/draft-oc-hermes-watch-YYYY-MM-DD.md` |
| Fallback 路径 | vault 内 `3-资源 Resources/AI Digest Items/YYYY-MM-DD/`（仅读） |
| Deliver | local |
| Next run | 2026-05-27T08:30:00+08:00 |

### 10.3 已知坑 / 第一次跑时要注意

1. **Dry-run 已经把当前 latest tag 写入 state 文件**——明早第一次正式跑会显示 `[unchanged since last run]`，这是 expected。真有新版本时 `[⚠️ NEW VERSION]` 才会触发。
2. 第一次部署捕获到的两个 latest tag（已写 state）：
   - `NousResearch/hermes-agent` → `v2026.5.16` @ 2026-05-16
   - `openclaw/openclaw` → `v2026.5.25-beta.1` @ 2026-05-26（**今天上午刚发的 beta**！）
3. base prompt 占位文本是 `(prompt 由 oc-hermes-watcher.sh 脚本 stdout 动态注入，详见脚本内容)`——这是因为 hermes cron create 要求 prompt 或 skill 至少一个，实际 prompt 由 script stdout 提供。

### 10.4 7 天回评清单（2026-06-02）

- [ ] 实际命中 OC / Hermes 条目数（信号 vs 噪声比）
- [ ] draft 质量（四象限分类是否合理 / 有无幻觉）
- [ ] 实际 token 消耗 vs 提案 §4 的 ~$0.03/天 估计
- [ ] GitHub releases NEW VERSION 是否触发过
- [ ] Hermes 监控信号是否仍稀（预测：7 天内 0-2 条 Hermes 命中）
- [ ] 落盘方案 X 是否合理（7 篇 daily entry 追加到基线笔记后，该笔记还能不能读）
- [ ] 是否要进一步加 `Teknium1` / `nousresearch` X 账号监控（取决于上一条）

### 10.5 操作命令备忘

```bash
# 看 cron 状态
hermes cron list | grep -A 6 oc-hermes-watcher

# 暂停 / 恢复
hermes cron pause oc-hermes-watcher
hermes cron resume oc-hermes-watcher

# 立刻强制跑一次（下一个 scheduler tick）
hermes cron run oc-hermes-watcher

# 看 script stdout dry-run
~/.hermes/scripts/oc-hermes-watcher.sh

# 重置 state（强制 NEW VERSION 在下次跑时触发）
rm ~/.hermes/state/NousResearch_hermes-agent-last-seen.txt
rm ~/.hermes/state/openclaw_openclaw-last-seen.txt

# 删除 cron
hermes cron remove oc-hermes-watcher
```

---

### 10.6 周滚动机制（2026-05-26 增补）

> 起因：marx 提出"每 7 天新建一个文档，替代原来的基线笔记，被替代的基线笔记归档"。
> 替换掉原 Q3 的"无限滚动一份基线"方案。

**核心约定**：

| 项 | 值 |
|---|---|
| 部署起始日 | 2026-05-26 = W0 Day 1 |
| 周区间 | W0 = 2026-05-26 至 2026-06-01，W1 = 2026-06-02 至 2026-06-08，依此类推 |
| 周文件命名 | `OC-Hermes-动态-W{n}-{起日}-至-{止日}.md` |
| 周文件位置 | `20_Members/marx/Drafts/`（自由区） |
| 归档位置 | `4-归档 Archives/oc-hermes-动态-周报/`（治理类写盘，**marx 用 Claudian 操作**） |
| W0 起源 | 即 [[20_Members/marx/Drafts/OC-Hermes-动态-首版基线-20260526]]（待 marx rename） |

**脚本周计算逻辑**：

```
DAYS_SINCE_START = (today - 2026-05-26) days
WEEK_N           = DAYS_SINCE_START / 7    (整数除)
DAY_IN_WEEK      = DAYS_SINCE_START % 7 + 1
IS_NEW_WEEK_DAY1 = (DAY_IN_WEEK == 1 AND WEEK_N > 0)
```

每天的 prompt 顶部都注入：
- 当前 W{N} Day {d}/7
- 本周落盘目标（绝对 vault 路径）
- 上周文件路径（如果存在）
- IS_NEW_WEEK_DAY1 标志

**W{N} → W{N+1} 切换流程**（每周二早上由 marx 在 Claudian 完成）：

1. Hermes 在 W{N+1} Day 1 的 draft 顶部输出 `[!warning] ✋ 周滚动 · W{N+1} 起始` callout，列出三步操作
2. marx 用 Claudian:
   - (a) 把 W{N} 文件移到 `4-归档 Archives/oc-hermes-动态-周报/`
   - (b) 在 Drafts 新建 W{N+1} 文件，复制 W{N} 的 §1-§9 知识体作为骨架，清空 §10 日条目
   - (c) 把今日 daily draft 追加到 W{N+1} §10

**第一次切换日**：2026-06-02 周二早晨（W1 Day 1）。

**Dry-run 验证**（2026-05-26）：脚本已分别验证 W0 Day 1（无 callout）和模拟 W1 Day 1（callout 触发，路径正确）两种态。

**关键不变量**：
- Hermes **不动** vault（归档/新建周文件都由 marx 用 Claudian 完成）
- 周文件保留**完整 §1-§9 知识体 + 当周 7 天日条目** → 半年后回看任意一周都能拿出完整快照
- 归档目录 `4-归档 Archives/oc-hermes-动态-周报/` 是治理类位置，**只允许 marx 通过 Claudian 写入**
