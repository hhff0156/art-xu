---
tags: [lesson, 团队, 创作环节]
type: team-lesson
status: 审核中
阶段: 跨阶段
project: 平台级
submitter: marx
submit_date: 2026-05-26
reviewer: marx
review_date:
review_note:
severity: medium
aliases: []
---

# 后台进程"CPU 0%"不等于 hang——先看子进程再 kill

> **TL;DR**(一句话):
> 父进程在 wait() 等子进程时 CPU 为 0 是正常行为,不是 hang,kill 前先 `pstree` / `ps --forest` 看子进程在干什么。

---

## 🎯 背景 Context

昨晚跑 `hermes postinstall` 时,主进程 PID 25531 持续 50+ 秒 CPU 时间几乎不增。部署 Hermes Agent 时的经验不足,误判为"进程卡在等 stdin 输入",手动 kill 了主进程。

## 🐛 现象 Symptom

- `hermes postinstall` 主进程 CPU 长期停在极低值(接近 0%)
- `top` / `htop` 里看着像 hang
- kill 主进程后,子进程成了孤儿进程,但 npm install 已经跑到尾声,`agent-browser` 包最终还是装上了
- 结果:work 没丢,但部署流程乱了,后续不得不手动清理

## 🔍 根因 Root Cause

`postinstall` 内部 fork 了 `npm install` 子进程来安装依赖,主进程的行为是 `waitpid()` 阻塞等子进程结束。父进程 wait() 期间几乎不占 CPU 是 Unix 进程管理的正常机制,不是 hang。

误判根因:**只看父进程 CPU,没有先看进程树**。`CPU 0%` 被错误地映射成"什么都没在跑"。

## ✅ 解法 Resolution

遇到"看似 hang"的进程,排查三步走:

```bash
# 步骤 1:看进程树——是否有活跃子进程
pstree -p <PID>
# 或者
ps -ef | grep -A5 <PID>

# 步骤 2:看是否真的在等 stdin/tty
lsof -p <PID> | grep -E "(stdin|tty|pipe)"
# 有 tty / pipe 说明在等 I/O;没有就继续等

# 步骤 3:看磁盘/网络活动
# macOS 上:
sudo fs_usage <PID>
# 或用 iotop(brew install iotop)

# 只有确认:①无活跃子进程 ②真的等 stdin/tty ③无 I/O 活动
# 才考虑 kill
```

## 🚧 适用边界 Boundaries

- **适用**:build / install / postinstall / 编译类长任务——这类任务父进程普遍 wait() 子进程,CPU 低是正常态。
- **不适用**:明确知道是 hang 的服务进程(例如 web server 不响应请求,那种情况应 restart 而不是等)。
- **失效信号**:子进程也全部退出、进程树已空、磁盘/网络无任何活动超过 5 分钟,这才是真 hang,可以 kill。

## 📌 给未来自己的话 Note to Self

**CPU 0% ≠ hang。** 默认假设"它在等子进程"而不是"它卡住了"。排查顺序:先 pstree → 再 lsof stdin/tty → 最后才 kill。对于任何安装类脚本,给够 5 分钟,不要急。

---

## 🔗 关联

- 关联流程文档:[[20_Members/marx/Drafts/睡醒看-Hermes 部署结果-20260526]]
- 关联其他 lesson:[[20_Members/marx/hermes-workspace/scratch/lesson-01-SOUL软链而非复制-vault是权威源-20260526]]
- 关联人才库 / 方法论:[[20_Members/marx/hermes-workspace/AGENTS.md]]

## 📝 审核记录(reviewer 填)

- [ ] 内容真实(不是猜测)
- [ ] 根因挖到底了(不止表象)
- [ ] 解法可复用(不是 one-off)
- [ ] 适用边界清晰(避免被误套)
- [ ] 与现有平台 lessons 不冲突
