---
type: heartbeat-checklist
tags:
  - hermes
  - heartbeat
created: 2026-05-26
---

# HEARTBEAT.md — Hermes 心跳清单

> 这份是 Hermes daemon 跑起来后,周期性自检的清单。
> **空着 = 不发心跳 API 调用**(默认状态,省钱)。
> 当 marx 说"开心跳"+ 给具体检查项时,把检查项填到下面。

---

## 当前状态

**心跳:关闭**(2026-05-26)

理由:Hermes 刚部署,先空跑 1 周观察。等 marx 明确"开心跳,检查 X" 再启用。

---

## 候选检查项(等 marx 决定要不要开)

每条带 ⏳ = 候选,marx 点头才搬到上面"当前状态"里启用。

### ⏳ 每 30 分钟 · API 余额查 apiyi

- 触发:`/heartbeat` poll 收到
- 行为:`curl apiyi 查 balance` → 余额 < $10 时给 marx 写一条 alert 到 memory
- 风险:每 30 分钟 一次 API 调用,略浪费,可以拉到 2 小时

### ⏳ 每 2 小时 · 检查 ~/.hermes/memories/<今天>.md 是否被写入

- 触发:`/heartbeat` poll 收到
- 行为:如果今天还没任何 entry,提醒"今天还没动 memory,要不要补一条?"
- 仅工作时段(09:00–22:00),深夜跳过

### ⏳ 每 6 小时 · 检查 launchd 状态

- 触发:`/heartbeat` poll 收到
- 行为:`launchctl list | grep hermes` 看 PID + uptime,自己写一条 status 到 memory
- 用途:发现自己崩了重启过的话,留痕(以后查问题)

### ⏳ 每天一次(早上 9 点)· memory 整理提议

- 触发:`/heartbeat` poll 收到 + 时间窗 9:00–10:00 + 上次执行 > 20h
- 行为:扫 `~/.hermes/memories/` 最近 7 天,挑 3 条值得 curate 到 `MEMORY.md` 的,问 marx 要不要做
- 注意:**只是提议**,不直接改 `MEMORY.md`

---

## 边界(重要)

- 23:00–08:00 默认 `HEARTBEAT_OK`(静默,见 SOUL §5.2)
- 任何对外发消息的 heartbeat 检查 → **拒**(SOUL §2.4)
- 任何会写 vault 的 heartbeat 检查 → **拒**(SOUL §2.1)

---

## 调整方式

marx 想改这份心跳清单时:
1. 在 Obsidian 用 Claudian 直接 edit 本文件
2. 跑 `launchctl kickstart -k gui/$UID/ai.hermes.gateway` 让 Hermes 重读

Hermes 自己**不要修改本文件**(自改 = 自改 SOUL 的延伸)。

---

## Related

- [[20_Members/marx/hermes-workspace/SOUL.md]] §5(cron/heartbeat 行为)
- [[20_Members/marx/hermes-workspace/AGENTS.md]] §5(cron 模板)
