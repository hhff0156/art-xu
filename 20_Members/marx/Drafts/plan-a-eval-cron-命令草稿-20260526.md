---
date: 2026-05-26
type: cron-command-draft
status: 草稿 · 等 marx 审阅后自行执行
tags:
  - hermes-agent
  - cron
  - plan-a
  - 本地命令
related:
  - "[[20_Members/marx/Drafts/Plan-A-Hermes-Profile-Cron-提案-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes-cron-OC-Hermes-watcher-提案-20260526]]"
placeholder_links: true
---

# 本地 Hermes cron 命令草稿 · `plan-a-eval`

> [!info] 这份是什么
> Plan A 14 天评估的**本地** `hermes cron create` 命令草稿。
> 与[[20_Members/marx/Drafts/Plan-A-Hermes-Profile-Cron-提案-20260526|Plan A 提案]]里的远端 CCR routine（`plan-a-2week-eval` / `trig_01KHF9UE41DJD5reqbW3CjU1`）**互补**：
> - 远端 CCR = 云端闹钟，只能发 Obsidian 提醒，看不到本地文件
> - **本地 hermes cron = 真正的诊断员**，能读 `~/.hermes/memories/`、Profile 存储、SOUL 日志
>
> **⚠️ 按 SOUL §5.1：命令草稿只是草稿，marx 自己跑。**

---

## 0. 四项确认（SOUL §5.1 硬性要求）

| # | 项目 | 本草稿的答案 |
|---|---|---|
| ① | 触发时间 | `30 9 9 6 *` = **2026-06-09 09:30 CST**（one-shot） |
| ② | Prompt | 见 §2（通过脚本 stdout 注入） |
| ③ | 输出位置 | `~/.hermes/memories/plan-a-eval-20260609.md` |
| ④ | Token 消耗 | 约 8K tokens × 一次 ≈ **0.05 USD（一次性）** |

---

## 1. 需要提前建好的文件

### 步骤 A：建目录

```bash
mkdir -p ~/.hermes/scripts/
mkdir -p ~/.hermes/memories/
```

### 步骤 B：落 prompt 脚本

> 推荐先把 `hermes-workspace/scratch/plan-a-eval.sh` 复制过去（见 §3），
> 或直接用下方 heredoc 原地创建：

```bash
cat > ~/.hermes/scripts/plan-a-eval.sh << 'SCRIPT'
#!/usr/bin/env bash
# plan-a-eval.sh — Plan A 14天评估 prompt 生成器
# 脚本的 stdout 会被 hermes cron 当作 prompt 送给 LLM

TODAY=$(date +%Y-%m-%d)

# --- 预填计数，减轻 LLM 的 IO 负担 ---
GATE_STATUS_COUNT=$(ls ~/.hermes/memories/idb-gate-status-*.md 2>/dev/null | wc -l | tr -d ' ')
GATE2_COUNT=$(ls ~/.hermes/memories/idb-gate2-brief-*.md 2>/dev/null | wc -l | tr -d ' ')
GATE3_COUNT=$(ls ~/.hermes/memories/idb-gate3-brief-*.md 2>/dev/null | wc -l | tr -d ' ')
GATE_STATUS_FILES=$(ls ~/.hermes/memories/idb-gate-status-*.md 2>/dev/null | xargs -I{} basename {} | tr '\n' ',' | sed 's/,$//')

cat << EOF
你是 marx 的 Plan A 14 天评估员。今天是 ${TODAY}，Plan A（Hermes Profile + Cron 接入 16STAGE 周边）已跑满 14 天。
请按以下 5 个指标评估，生成一份诊断报告，最终写到：~/.hermes/memories/plan-a-eval-20260609.md

---

[预检计数 - bash 已帮你跑完]
- idb-gate-status-*.md 数量：${GATE_STATUS_COUNT} 份
- 文件列表：${GATE_STATUS_FILES}
- idb-gate2-brief-*.md 数量：${GATE2_COUNT} 份
- idb-gate3-brief-*.md 数量：${GATE3_COUNT} 份

---

[5 个指标 - 逐一核查]

## 指标 1 · idb-gate-status cron 产出文件数
- 预检已给出实测数量：${GATE_STATUS_COUNT} 份
- 期望：≥ 14 份（2026-05-27 ～ 2026-06-09）
- 达标判断：${GATE_STATUS_COUNT} >= 14 → 达标；< 7 → 可能 daemon 被 kill，建议检查 launchd

## 指标 2 · gate 预热是否被触发
- 预检已给出：gate2 ${GATE2_COUNT} 份，gate3 ${GATE3_COUNT} 份
- 期望：≥ 1 份（有故事跑到 [7] 或 [13] 了）
- 0 份不一定是问题：说明 IDB 还没跑到那两个阶段，标注 NA

## 指标 3 · Profile history 字段状态
- 读 Hermes Honcho / Profile 存储（路径尝试：~/.hermes/memories/profiles/ 或 ~/.hermes/profiles/）
- 检查 editor:IDB / critic:IDB-* / writer:IDB-* 三类 Profile 的 history 字段
- 期望：至少有 1 个 Profile 的 history 非空列表
- 如果目录不存在或所有 history 为空 → 诊断"Profile 系统尚未激活"

## 指标 4 · SOUL §2.7 拒绝记录
- 搜 ~/.hermes/memories/ 所有 .md 文件，grep "§2.7\|refused.*gate\|gate.*签字\|拒绝.*自动"
- 期望：≥ 1 条明确拒绝记录
- 0 条不一定有问题（可能 marx 没测试过）—— 标注 NA 并建议 marx 手动测试一次

## 指标 5 · 综合判断
- 指标 1 + 3 + 4 全达标 → 建议进 Plan B（Kanban 5DIM 预评）
- 指标 1 达标但 3 未达标 → 建议先简化 Profile schema，不要急着进 B
- 指标 1 < 7 份 → cron 稳定性问题，先修 cron 再评
- 指标 2 为 NA（无故事开跑）→ Plan A 本周期无实战检验，结论附加"待首个故事开跑后复评"

---

[输出格式]

写到 ~/.hermes/memories/plan-a-eval-20260609.md，内容如下：

# Plan A 14 天评估报告 · ${TODAY}

## 评估结论（一句话）
（进 Plan B / 调整 Profile / 先修 cron / 无实战但基建达标）

## 5 指标核查
| 指标 | 期望 | 实测 | 达标？ |
|---|---|---|---|
| 1 idb-gate-status 产出数 | ≥ 14 份 | X 份 | ✅/❌ |
| 2 gate 预热触发 | ≥ 1（有故事才计入） | X 份 | ✅/NA |
| 3 Profile history 有数据 | ≥ 1 类非空 | X 类 | ✅/❌ |
| 4 SOUL §2.7 拒绝记录 | ≥ 1（建议测试） | X 条 | ✅/NA |
| 5 综合 | 1+3+4 全达标→进 B | - | 进B/调整/暂停 |

## 详细数据
（各指标原始 grep/list 结果，原文附录）

## 下一步建议
（3 条以内，具体到操作指令）

---

[规则]
1. 只读 ~/.hermes/memories/ 和 Profile 存储，不写 vault 任何文件
2. 不要猜测或发明数据，实测就是实测，缺数据就说"无法获取"
3. 严禁触碰 vault 任何文件（vault 路径不在你的读写范围）
4. 不要替 marx 做"是否进 Plan B"的决定，只给诊断和建议
5. 最终写到 ~/.hermes/memories/plan-a-eval-20260609.md，如文件已存在则覆盖
EOF
SCRIPT

chmod +x ~/.hermes/scripts/plan-a-eval.sh
```

验证脚本能跑（dry-run）：

```bash
~/.hermes/scripts/plan-a-eval.sh
# 应该输出 prompt 文本，含已填入的计数（目前应该是 0）
```

---

## 2. hermes cron create 命令（one-shot）

```bash
hermes cron create \
  --name "plan-a-eval" \
  --schedule "30 9 9 6 *" \
  --script ~/.hermes/scripts/plan-a-eval.sh \
  --once
```

> [!note] 关于 `--once` flag
> 如果你的 Hermes 版本不支持 `--once`，去掉这个 flag 也没问题：`30 9 9 6 *` 这个表达式每年只匹配一次（6 月 9 日 09:30），只要在评估完成后手动 `hermes cron remove plan-a-eval` 清掉即可。

---

## 3. 验证命令

```bash
# 确认 cron 已创建
hermes cron list | grep plan-a-eval

# 看详情
hermes cron get plan-a-eval

# 立刻强制跑一次验证脚本正常（生成测试报告，会写到 memories/）
hermes cron run plan-a-eval

# 看报告是否生成
ls -la ~/.hermes/memories/plan-a-eval-20260609.md
cat ~/.hermes/memories/plan-a-eval-20260609.md
```

---

## 4. 评估日（2026-06-09）后清理

```bash
# 如果没用 --once，评估完手动删除
hermes cron remove plan-a-eval

# 结果归档（可选，把报告落到 vault 供 Claudian 引用）
# → 跑完后告诉 Claudian "把 plan-a 评估报告落到 vault"，Claudian 再 read + write
```

---

## 5. 与远端 CCR routine 的关系

| 角色 | CCR routine（云端） | 本地 hermes cron |
|---|---|---|
| ID | `trig_01KHF9UE41DJD5reqbW3CjU1` | `plan-a-eval` |
| 触发时间 | 2026-06-09 09:30 CST | 2026-06-09 09:30 CST（同步） |
| 能读本地文件？ | ❌（沙箱隔离） | ✅ |
| 能读 `~/.hermes/memories/`？ | ❌ | ✅ |
| 能写 vault？ | 原则上可以但本 routine 不做 | ❌（只写 `~/.hermes/memories/`） |
| 用途 | 日历提醒 + 推送通知 | **真正的诊断报告** |

**预期工作流**：
1. 09:30 CCR routine 触发 → 发 Obsidian 提醒给 marx
2. 09:30 本地 cron 同步触发 → 生成 `~/.hermes/memories/plan-a-eval-20260609.md`
3. marx 看到提醒 → 打开 Obsidian → 告诉 Claudian "把 plan-a 评估报告落到 vault"
4. Claudian 读报告 → 追加到 marx 自由区草稿

---

## 6. 可选：先把脚本落到 scratch/ 再 review

> Claudian 可以把 `plan-a-eval.sh` 先写到 `hermes-workspace/scratch/`（AI 可写区），
> 你看完没问题再 `cp` 到 `~/.hermes/scripts/`。
>
> 说"把 eval 脚本落到 scratch"就会执行。

---

## 7. 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-26 | Claudian 起草初稿，等 marx 审阅后自行执行 |
