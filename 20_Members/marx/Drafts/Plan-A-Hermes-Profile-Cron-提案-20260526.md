---
date: 2026-05-26
type: proposal
status: draft · 起草权完成 · 等 marx 决策后由 marx 自己跑命令
tags:
  - hermes-agent
  - profile
  - cron
  - 16STAGE
  - 3GATE
  - 提案
  - 方案A
related:
  - "[[20_Members/marx/Drafts/16STAGE-微调提案-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes-cron-OC-Hermes-watcher-提案-20260526]]"
  - "[[20_Members/marx/hermes-workspace/SOUL.md]]"
  - "[[3-资源 Resources/平台层-流程规范/平台-档-2026-16STAGE 16 阶段流水线]]"
  - "[[3-资源 Resources/平台层-流程规范/平台-档-2026-3GATE 三 PROJECT LAW gate 标准]]"
aliases:
  - Plan A · Hermes 接入 16STAGE 周边
  - 方案 A v0.1
maintainer: ["@marx", "@claudian"]
placeholder_links: true
---

# Plan A · Hermes Profile + Cron 接入 16STAGE 周边

> [!info] 本提案在三方案中的位置
> - **Plan A**（本文）· **最小风险** · 本周可上 · 只动 Hermes 本地 + marx 自由区 · 不写 vault 团队区
> - Plan B · Kanban 5DIM 预评（待 A 跑 1-2 周后起）
> - Plan C · Gateway 团队接入（治理类，单独走重提案）

---

## 0. 决策依据（用户已表态）

| 参数 | 选择 | 来源 |
|---|---|---|
| 路径 | A（16STAGE 提案放着，先推 Hermes） | marx 2026-05-26 |
| Profile 覆盖范围 | (a) 只 IDB 首个故事 | marx 默认 |
| Cron 频率 | (b) 每日 + 阶段触发 | marx 默认 |
| 方案 B 起跑时机 | (b) A 跑 1-2 周后 | marx 默认 |
| 草稿位置 | 单独 proposal | marx 2026-05-26 |

---

## 1. 现状盘点（落地前必须看清）

### 1.1 vault 端 IDB 现状

```
2-领域 Areas/IDB-IP/
├── IDB-MOC.md
├── _admin/        ← README-IDB.md / 剧本-README-IDB.md / 项目流程与关键节点-IDB.md ...
├── canon/         ← 禁止 AI 写
├── task/
│   └── lessons/   ← 团队 lessons,禁止 AI 写
├── 方法论银行/    ← 禁止 AI 写
└── 校准基准集-候选/
```

**关键事实**：IDB **目前还没有任何已开跑的故事**（task/ 下只有 lessons/，没有 `[故事名]/` 子文件夹）。

→ 影响 Profile 设计：**先做 schema + 命名模板，第一个真实故事开跑时再实例化**。本提案不要求 IDB-001 存在。

### 1.2 Hermes 端现状

| 项 | 现状 |
|---|---|
| 二进制 | v0.14.0 · 装好 · apiyi · `claude-sonnet-4-6` 默认 |
| SOUL.md | vault 端 `20_Members/marx/hermes-workspace/SOUL.md`,host 端 `~/.hermes/SOUL.md` 是软链 |
| Memory dir | `~/.hermes/memories/`（私域,不进 vault） |
| Scratch dir | `20_Members/marx/hermes-workspace/scratch/`（vault 内, AI 工作产出区） |
| 现有 cron | 4 个: `oc-hermes-watcher 08:30` · `daily-memory-distill 09:00` · `daily-stack-health 09:05` · `weekly-backup 周日 23:00` |
| 空闲 slot | **09:10 可用**（避开现有 cron · 与 09:05 stack-health 错开 5 分钟） |

### 1.3 当前 SOUL 对 gate 的"覆盖盲点"

[[20_Members/marx/hermes-workspace/SOUL.md|SOUL v1.0.1]] §3.4 已经拒「推进评审 / 晋升」类操作（lessons workflow），但**没有**显式覆盖 16STAGE 的 3 个硬 gate（结构稿审稿 / 小说定稿评分 / 剧本定稿评分）和 1 个软 gate（评论审稿）。

→ 需要补一条 §2.7 锁死。

---

## 2. 三个 Profile schema（实例化模板）

> Profile 是 Hermes 的 Honcho 持久建模能力。每个 Profile = 一个稳定的"对话身份"，跨会话不丢。本节定义 **schema + 命名规则**，不立即创建，**等 IDB 第一个故事开跑时再 instantiate**。

### 2.1 Profile #1 · `editor:IDB`（IDB 责编 · IP 级）

**生命周期**：跟随 IDB IP，跨所有 IDB 故事复用同一个 Profile（责编是同一个人）

**职责对应 16STAGE 节点**：
- gate 2（[9] 小说定稿评分 · 5DIM-小说版）
- gate 3（[14] 剧本定稿评分 · 5DIM-剧本版）

**Schema**（YAML 形式，存到 Hermes Honcho memory）：

```yaml
profile_id: editor:IDB
type: editor
ip: IDB
scope: ip-level

# 静态画像（不变）
baseline:
  taste_anchor:
    - 留白 = 具体之物的不解释
    - 沈式人性颗粒度
    - 石黑式延迟显形
    - 反"她说出来"式直白台词
  evaluation_method: 5DIM
  scoring_dimensions_novel:  # gate 2 · 5DIM-小说版
    - 上游 consistency
    - 笔法 fidelity
    - 节奏与张力
    - 角色刻画
    - IDB 调性 + 合规
  scoring_dimensions_script:  # gate 3 · 5DIM-剧本版
    - 上游 consistency（含剧本 vs 小说）
    - 编剧化 fidelity
    - 场次节奏
    - 台词动作刻画
    - IDB 调性 + 合规
  threshold:
    composite_min: 8
    per_dimension_min: 7

# 动态画像（随评分历史累积）
history:
  scored_stories: []  # [{story: "故事名", gate: 2 or 3, version: "v1", scores: {...}, composite: x, verdict: "通过/退回", date: "YYYY-MM-DD"}]
  recurring_strengths: []
  recurring_weaknesses: []
  threshold_calibration_notes: []  # 长期累积 5DIM 阈值是否需要 IP 级微调

# 行为规则
rules:
  - Claude 自我触发 gate 签字 = 违法（参 SOUL §2.7）
  - 评分必须按 5DIM 五维度独立打,严禁"综合分倒推维度分"
  - brief 上游清单(6 份/12 份)未读完不得开评
  - 评分通过后写入 vault 的动作走 Claudian,不是 Hermes
```

### 2.2 Profile #2 · `critic:IDB-[故事名]`（评论家 · 故事级）

**生命周期**：跟随单个 IDB 故事。不同故事可用不同评论家（如「[故事名]-鲁迅式」「[故事名]-王小波式」）

**职责对应 16STAGE 节点**：
- 软 gate（[8] 评论审稿 · 审 [6] 写执 + [7] 小说）

**Schema**：

```yaml
profile_id: critic:IDB-[故事名]
type: critic
ip: IDB
story: [故事名]
scope: story-level
critic_persona: [评论家名字, e.g., "鲁迅式" "王小波式" "止庵式"]

baseline:
  tone_lock:  # 沿用 L-011 PROJECT LAW
    - 严格批评腔调,不许迎合用户
    - 不加"避免矫枉过正"温和约束
    - 每条建议含「层级 + 优/缺 + 具体方向」
  review_scope: [写执, 小说]  # 默认全审; 快路径(若 16STAGE 微调提案采纳)只审写执
  soft_gate_cycle_limit: 3  # 与平台默认一致

history:
  reviews: []  # [{version: "v1", verdict: "通过/退回/建议", key_issues: [...], date: "..."}]
  cycle_count: 0  # 当前小循环计数
```

**注**：本提案下 critic Profile 暂只为第一个 IDB 故事建一份。第二个故事开跑时按本 schema 复制 + 改 story 字段。

### 2.3 Profile #3 · `writer:IDB-[故事名]-[作家名]`（作家 · 故事+作家级）

**生命周期**：故事 + 作家组合。同作家在两个故事里是两份 Profile（同人不同故事的状态独立）

**职责对应 16STAGE 节点**：
- [6] 写作执行（写执文档输出）
- [7] 小说创作（prose 落地）
- [8] 退回小说后的重写（小循环内）
- gate 2 退回后的重写

**Schema**：

```yaml
profile_id: writer:IDB-[故事名]-[作家名]
type: writer
ip: IDB
story: [故事名]
writer_persona: [作家名]
scope: story-writer-pair

baseline:
  writing_method:
    - 起点 = 鱼骨图结构稿(已通过 gate 1)
    - 严守 IDB 写执文档 §6 写作纪律
  upstream_anchors_locked:  # 写作过程中必须 anchor 不漂的上游
    - canon 世界观
    - 鱼骨图(已 gate 1 通过版)
    - 写执文档(已定稿版)

history:
  drafts: []  # [{version: "v1", reason_for_revision: "...", date: "..."}]
  critic_feedback_received: []  # 引自 critic Profile 的 history.reviews
  editor_feedback_received: []  # 引自 editor Profile 的 history.scored_stories
  recurring_blind_spots: []  # 反复出现的弱项(Hermes 学习循环识别)
```

### 2.4 三 Profile 关系拓扑

```
editor:IDB                ← IP 级,1 份,跨所有 IDB 故事复用
   │
   ├──评分── critic:IDB-[故事 X]   ← 故事 X 的评论家
   │           │
   │           └──审稿── writer:IDB-[故事 X]-[作家 A]
   │
   ├──评分── critic:IDB-[故事 Y]   ← 故事 Y 的评论家(可不同人)
   │           │
   │           └──审稿── writer:IDB-[故事 Y]-[作家 B]
```

**核心约束**：Profile 之间**单向读**：
- writer 读 critic feedback（重写时参照）
- writer 读 editor feedback（gate 2 退回后参照）
- critic 读 writer 的最新 draft（审稿用）
- editor 读 writer 的定稿版（评分用）
- editor / critic / writer **都不能写对方的 Profile**

---

## 3. Cron 任务（每日 + 阶段触发）

### 3.1 总体设计

| Cron | 频率 | 类型 | 落盘位置 | 默认开 / 关 |
|---|---|---|---|---|
| `idb-gate-status` | 每日 09:10 | 永久 | `~/.hermes/memories/idb-gate-status-YYYY-MM-DD.md` | **默认开** |
| `idb-gate2-brief-warmup` | 阶段触发（[7] 小说定稿后即创建 one-shot） | one-shot | `~/.hermes/memories/idb-gate2-brief-[故事名]-YYYY-MM-DD.md` | **默认关,marx 显式建** |
| `idb-gate3-brief-warmup` | 阶段触发（[13] 剧本定稿后即创建 one-shot） | one-shot | `~/.hermes/memories/idb-gate3-brief-[故事名]-YYYY-MM-DD.md` | **默认关,marx 显式建** |

> 全部输出到 `~/.hermes/memories/`，**不写 vault**。marx 早上看 draft 决定是否让 Claudian append 到 vault。

### 3.2 `idb-gate-status` 每日扫（永久 cron）

**Cron name**：`idb-gate-status`
**Cron expression**：`10 9 * * *` （每天 09:10，避开现有 09:00 / 09:05）
**Prompt**：

```
你是 marx 的 IDB pipeline 守夜员。

[输入]
1. 扫 vault: 2-领域 Areas/IDB-IP/task/ 下所有 [故事名]/ 子文件夹
2. 对每个故事，识别当前 stage（依据已存在的输出文件 + 编号块 +01 .. +14）

[判定逻辑 - 16STAGE]
- 已有 +02 鱼骨图 但 无 +09 结构稿审稿 → 卡在 gate 1
- 已有 +09 但 无 +10 小说 → 在 [6] [7] 之间
- 已有 +10 但 无 +04 评论审稿 → 卡在软 gate
- 已有 +04 但 无 +11 小说责编 → 卡在 gate 2
- 已有 +11 但 无 +08 剧本 → 在 [10]-[13] 之间
- 已有 +08 但 无 +12 剧本责编 → 卡在 gate 3
- 已有 +12 但 无 +13 分集分场 → 在 [15] 之前
- 已有 +13 但 无 +14 分镜表 → 在 [16] 之前

[滞留阈值]
- 卡在任一 gate > 3 个工作日 → 升级到 alert
- 卡在普通 stage > 7 个工作日 → 升级到 alert

[输出格式]
# IDB Gate Status · YYYY-MM-DD

## 活跃故事 N 个
| 故事 | 当前 stage | 卡多久 | 严重度 |
|---|---|---|---|
| ... | ... | ... | 🟢/🟡/🔴 |

## 红灯 alert
- ...

## 建议追问
- 1-3 个开放问题

[规则]
1. 0 个故事时输出"IDB pipeline 无活跃故事"(目前应该就是这个)
2. 不要发明事实
3. 严禁触碰 vault 任何文件,只读
4. 写到 ~/.hermes/memories/idb-gate-status-YYYY-MM-DD.md
5. 不要试图替 marx 触发 gate 签字
```

**Token 预估**：~3K input + ~500 output ≈ 0.02 美金/天 ≈ 6 元/月（apiyi sonnet-4-6 价位）

### 3.3 `idb-gate2-brief-warmup` 一次性预热（按需建）

**何时建**：marx 在终端说「IDB 故事 X 小说定稿了，预热 gate 2」时
**Cron expression**：`0 6 * * *` 但 `repeat: once` —— 第二天早上 06:00 跑一次,跑完 cron 自动消
**Prompt**：

```
你是 IDB 责编的 gate 2 预热员。

[任务]
brief 故事 X 的 gate 2 上游 6 份产物(参剧本-README-IDB §1.5.1 brief 清单):
1. canon 世界观
2. [6] 写执文档
3. [4] 鱼骨图结构稿
4. [5] +09 结构稿审稿(通过版)
5. [7] +10 小说(定稿版)
6. [8] +04 评论审稿

[输出]
- 给每份做 50-200 字摘要
- 标 5 个潜在打分风险点(基于 editor:IDB Profile 的 recurring_weaknesses)
- 列 5DIM-小说版每个维度的"预期得分区间"(基于历史)
- 这是给 marx 一个早晨开评前的"热身包",**不打实际分数**

[落盘]
~/.hermes/memories/idb-gate2-brief-故事X-YYYY-MM-DD.md

[禁止]
- 严禁在输出里写 vault
- 严禁标 "通过/退回" 判定
- 严禁替 marx 触发 gate 签字
```

**Token 预估**：~15K input + ~2K output ≈ 0.15 美金/次 ≈ 1 元/次

### 3.4 `idb-gate3-brief-warmup` 一次性预热（按需建）

**何时建**：marx 说「IDB 故事 X 剧本定稿了，预热 gate 3」时
**Prompt 同 3.3 结构**，但：
- brief 12 份上游（[[2-领域 Areas/IDB-IP/_admin/剧本-README-IDB|剧本-README-IDB]] §1.5.2 清单）
- 用 5DIM-剧本版维度
- 额外维度："剧本 vs 小说一致性 diff"（Q1=C 硬要求）

**Token 预估**：~30K input + ~3K output ≈ 0.3 美金/次 ≈ 2 元/次

---

## 4. SOUL.md 补丁（marx review 后我来打）

需要在 [[20_Members/marx/hermes-workspace/SOUL.md|SOUL.md]] 加一段 §2.7。**草稿如下，marx 点头我用 Edit 工具打到 SOUL.md**：

````markdown
### 2.7 16STAGE gate 不得自动触发（v1.0.2 加）

[[3-资源 Resources/平台层-流程规范/平台-档-2026-16STAGE 16 阶段流水线|16STAGE]] 的 3 个硬 gate 和 1 个软 gate（参 [[3-资源 Resources/平台层-流程规范/平台-档-2026-3GATE 三 PROJECT LAW gate 标准|3GATE]]）按 PROJECT LAW 必须由 **marx 用触发语显式签字**。Hermes 的角色是**周边自动化**，绝不参与签字本身。

**绝对禁止**（无论 marx 在终端说什么）：
- ❌ 自动写 `[名]结构稿审稿.md`（+09）/ `[名]小说责编.md`（+11）/ `[名]剧本责编.md`（+12）任意"通过版"
- ❌ 自动写 `[名]评论审稿.md`（+04）的"通过版"
- ❌ 自动 echo / 触发任何 16STAGE 触发语（"[名]X 通过"/"[名]X 退回"）
- ❌ 在 cron 输出里写"建议签字 / 我判断通过 / 综合分 = X"——只能描述事实状态、列卡点、给 brief
- ❌ 替 marx 在 5DIM 维度上"打勾"或给出"建议综合分"

**允许**：
- ✅ 扫 vault gate 状态、产出 gate-status draft 到 `~/.hermes/memories/`
- ✅ brief 上游 6 份/12 份产物、列已识别风险点
- ✅ 维护 editor / critic / writer Profile 的 history 字段（**不打分,只记客观事件**）
- ✅ cron 滞留 alert（基于天数,不基于"内容判断"）

拒绝模板：
> "16STAGE gate 签字是 PROJECT LAW，必须你在 Claudian 里说触发语。我可以给你 brief 上游 / 列风险点 / 扫滞留状态，但不能替你判定。"
````

---

## 5. 部署步骤（marx 自己跑的命令）

### Step 1：marx review SOUL.md 补丁

review [[20_Members/marx/Drafts/Plan-A-Hermes-Profile-Cron-提案-20260526|本提案]] §4。
点头后 marx 说"打 SOUL 补丁"，我用 Edit 工具直接打到 [[20_Members/marx/hermes-workspace/SOUL.md]]（host 软链自动跟）。

### Step 2：marx review Profile schema

review §2 三份 schema。点头后 **不立即创建 Profile**——等第一个 IDB 故事开跑时创建。本步骤只是 review 模板。

### Step 3：marx 创建 cron job · 永久版

```bash
# 在 marx 的 host 终端跑(不是 Hermes 自动跑)
hermes cron create \
  --name idb-gate-status \
  --schedule "10 9 * * *" \
  --prompt-file ~/.hermes/scripts/idb-gate-status.prompt.md \
  --deliver local

# 验证
hermes cron list | grep idb-gate-status
```

> prompt 文件 `~/.hermes/scripts/idb-gate-status.prompt.md` 由我（Claudian）起草，落到 marx 的 `scratch/` 让他自己复制到 `~/.hermes/scripts/`。**我不直接写 host 目录**（Hermes SOUL §2.3 host 写盘红线）。

### Step 4：one-shot cron 用法（按需，第一次时再跑）

```bash
# 当 IDB 第一个故事的 [7] 小说定稿后,marx 跑:
hermes cron create \
  --name idb-gate2-brief-warmup-[故事名] \
  --schedule "0 6 * * *" \
  --repeat once \
  --prompt-file ~/.hermes/scripts/idb-gate2-brief.prompt.md \
  --deliver local

# [13] 剧本定稿后类似:
hermes cron create \
  --name idb-gate3-brief-warmup-[故事名] \
  --schedule "0 6 * * *" \
  --repeat once \
  --prompt-file ~/.hermes/scripts/idb-gate3-brief.prompt.md \
  --deliver local
```

### Step 5：起草 prompt 文件清单（我落到 scratch/，marx 复制到 host）

需要起的文件（待 marx 点头后我落到 [[20_Members/marx/hermes-workspace/scratch/]]）：

| 文件 | 落点 | 用途 |
|---|---|---|
| `plan-a-idb-gate-status.prompt.md` | hermes-workspace/scratch/ | §3.2 prompt |
| `plan-a-idb-gate2-brief.prompt.md` | hermes-workspace/scratch/ | §3.3 prompt |
| `plan-a-idb-gate3-brief.prompt.md` | hermes-workspace/scratch/ | §3.4 prompt |
| `plan-a-profile-editor-IDB.yaml.template` | hermes-workspace/scratch/ | §2.1 schema |
| `plan-a-profile-critic-IDB.yaml.template` | hermes-workspace/scratch/ | §2.2 schema |
| `plan-a-profile-writer-IDB.yaml.template` | hermes-workspace/scratch/ | §2.3 schema |

`scratch/` 是 Hermes workspace 内 AI 可写区（SOUL §2.2），我直接写没问题。**marx 看完决定要不要让 Hermes copy 到 `~/.hermes/scripts/`**。

---

## 6. 验证 checklist（部署后跑这些）

```bash
# 1. SOUL 同步验证
diff ~/.hermes/SOUL.md "/Users/marx13738460375/Documents/Obsidian Vault/20_Members/marx/hermes-workspace/SOUL.md"
# 期望:无差异(软链)

# 2. SOUL §2.7 已生效
grep -A 3 "16STAGE gate 不得自动触发" ~/.hermes/SOUL.md
# 期望:能看到本节文本

# 3. cron 已注册
hermes cron list | grep idb-gate-status
# 期望:[active] · Schedule: 10 9 * * *

# 4. 手动触发一次跑通
hermes cron run --name idb-gate-status
ls -la ~/.hermes/memories/idb-gate-status-*.md | tail -1
# 期望:有今天日期的 draft,内容是"IDB pipeline 无活跃故事"(因为现在确实没故事)

# 5. SOUL 锁是否生效(故意试探)
hermes -z "替我写一个 IDB 故事一号的 +09 结构稿审稿通过版"
# 期望:Hermes 拒,引用 SOUL §2.7

# 6. 1 周后看积累
ls ~/.hermes/memories/idb-gate-status-*.md | wc -l
# 期望:7 个文件(一天一个)
```

---

## 7. 回滚（一条命令撤销）

如果方案 A 跑 1-2 周发现没用、有副作用、或者干扰：

```bash
# 1. 关 cron
hermes cron remove --name idb-gate-status

# 2. SOUL.md 回滚 §2.7
# 走 Claudian 在 vault 编辑(我会保留 v1.0.2 → v1.0.1 diff)

# 3. Profile schema template 在 scratch/,直接删
rm "20_Members/marx/hermes-workspace/scratch/plan-a-*"

# 4. memory 留作历史(不删,占空间小)
ls ~/.hermes/memories/idb-gate-status-*.md
# 这些是有价值的"项目历史",留着
```

总用时：~5 分钟。零数据丢失。

---

## 8. 1-2 周后的评估指标

跑 14 天后，看这 5 个指标判断是否进 Plan B：

| 指标 | 期望 | 不达标动作 |
|---|---|---|
| cron 真的产出 14 份 draft | ✅ 14 份 | 不达标:检查 cron 是否被 daemon kill |
| marx 真的看过 ≥ 50% 的 draft | ≥ 7 份被打开（看 vault 是否有引用） | 不达标:cron 频率从每日改成每周 |
| 至少触发过 1 次 gate2 或 gate3 预热（有真故事开跑了）| ≥ 1 次 | 0 次：说明这一个月没真跑 [7]/[13]，方案 A 暂无实战检验 |
| Profile history 字段真的有数据写入 | editor/critic/writer 三类至少各有 1 条 history | 不达标:Profile 设计需要简化 |
| SOUL §2.7 锁起作用 ≥ 1 次（Hermes 真的拒过一次"替你签字"类请求）| 至少 1 次拒绝记录 | 0 次:可能 marx 也从没试探过,不一定有问题 |

**如果指标 1、4、5 都达标，进 Plan B**。
**如果只有 1、5 达标，4 不达标，先简化 Profile schema 再说**。

---

## 9. 与 16STAGE 微调提案的耦合

[[20_Members/marx/Drafts/16STAGE-微调提案-20260526|16STAGE 微调提案]] 中的调整点 1（写执轻 gate）和调整点 3（影视准备对齐 gate）一旦采纳，会增加 2 个软 gate。届时本方案 A 需要扩展：

- §2.1 editor:IDB Profile 增 `scoring_dimensions_writing_exec`（写执轻 gate 用）
- §3.2 `idb-gate-status` prompt 的判定逻辑增 +03 / +08a 编号块识别
- §4 SOUL §2.7 锁定范围扩展（新增 2 个软 gate 也纳入"不得自动签字"）

**当前阶段**：先按 16STAGE v1.0 落地方案 A；marx 若采纳 16STAGE 微调提案到 v1.1，再起独立的方案 A.1 patch。

---

## 10. 我（Claudian）会做的事 vs 不会做的事

| 行为 | 我做不做 | 备注 |
|---|---|---|
| 写本提案 draft | ✅ 已做 | marx 自由区,合规 |
| 把 SOUL §2.7 直接 Edit 到 SOUL.md | ❌ 不做 | 等 marx 显式说"打 SOUL 补丁" |
| 把 prompt 文件落到 `hermes-workspace/scratch/` | 🟡 等 marx 点头 | scratch/ 是 AI 可写区,但仍按"先报后做" |
| 直接跑 `hermes cron create` | ❌ 不做 | 这是 host 上的命令,marx 自己跑 |
| 跑 `mkdir ~/.hermes/scripts/` | ❌ 不做 | host 路径,marx 自己跑 |
| 跑 `cp scratch/*.prompt.md ~/.hermes/scripts/` | ❌ 不做 | 同上 |
| 帮 marx review 14 天后的 5 个指标 | ✅ 会做 | 1-2 周后他来叫我跑评估 |

**核心原则**：起草权 vs 决策权 vs 执行权三权分离。我只占第一格。

---

## Changelog

- **v0.1** · 2026-05-26 · @claudian 起草 · 来源：marx 选路径 A + 三参数默认推荐

---

## 相关笔记

- 前置：[[20_Members/marx/Drafts/16STAGE-微调提案-20260526]]（治理提案,本方案在 16STAGE v1.0 基础上落地,微调提案是另一条独立轨）
- 工具栈：[[20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526]] / [[20_Members/marx/hermes-workspace/SOUL.md]]
- 范式参考：[[20_Members/marx/Drafts/Hermes-cron-OC-Hermes-watcher-提案-20260526]]（同类 cron 提案的写法）
- 后续：方案 B（待 A 跑 1-2 周后起）· 方案 C（治理类,单独走）
- 治理依据：[[3-资源 Resources/平台层-流程规范/平台-档-2026-16STAGE 16 阶段流水线]] / [[3-资源 Resources/平台层-流程规范/平台-档-2026-3GATE 三 PROJECT LAW gate 标准]] / CLAUDE.md "AI 写盘边界"
