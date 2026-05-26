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

# status 命令报"未运行"时先实测最小用例,别急着 reinstall

> **TL;DR**(一句话):
> CLI status 命令的判断逻辑常落后于实际 daemon 状态,遇到"not running"先跑一个最小功能用例验证真实情况,再决定 reinstall。

---

## 🎯 背景 Context

今早调试 Hermes cron 功能时,`hermes cron status` 持续报"Gateway is not running"。当时已经确认 gateway launchd daemon 在跑(ps 可见),cron ticker 的 tick 也在日志里出现,但 status 命令始终报错。

## 🐛 现象 Symptom

```
$ hermes cron status
Error: Gateway is not running. Start it with: hermes gateway start
```

实际情况:
- `ps aux | grep hermes` 显示 gateway 进程存活
- `hermes logs` 里可以看到 cron ticker 定时 tick
- 手动 `hermes cron create` 创建一个 1 分钟后 fire 的 job,等了 1 分钟,job 正常执行,output 目录有产出

## 🔍 根因 Root Cause

CLI `status` 命令的健康检查逻辑和实际 daemon 状态使用了不同的判断入口——可能是查询不同的 endpoint、file lock、或 IPC socket。功能本身完全正常,只是 status 命令的"是否在跑"判断逻辑有 bug 或尚未实现完整。

这是开源工具的常见模式:`status` 命令往往是 UI 层补写的,逻辑不全,落后于实际功能实现。

## ✅ 解法 Resolution

不要只信 status 命令。验证 daemon 真实状态的方法:

```bash
# 1. 实测最小功能用例——比 status 命令更可靠
hermes cron create \
  --schedule "* * * * *" \
  --prompt "echo hello from cron test" \
  --name "cron-health-check"

# 等 1 分钟,看是否有产出
ls ~/.hermes/cron-outputs/ | head -5

# 2. 从日志确认 daemon 活跃
hermes logs | grep -i "tick\|cron\|fire" | tail -20

# 3. 确认 launchd 服务状态(macOS)
launchctl list | grep hermes
```

如果最小用例能跑通 → 功能正常,status 命令是显示 bug,记录后继续工作,不需要 reinstall。

## 🚧 适用边界 Boundaries

- **适用**:所有自家 daemon + CLI 体系(hermes / openclaw / 任何有 `status` 命令的服务);开源工具尤其常见。
- **不适用**:status 命令本身就是功能测试(例如 `ping` 是真实 I/O,`curl health-check` 直接打业务端口),那种 status 失败就是真失败。
- **失效信号**:最小功能用例也失败(job 没 fire、output 目录空)+ 日志里没有 tick——这才是真的没跑,考虑 reinstall。

## 📌 给未来自己的话 Note to Self

status 命令告诉你的是"CLI 认为如何",最小用例告诉你的是"实际功能如何"。**永远用最小用例做终判**。遇到 status 报错:先测功能,功能好 → 记录 bug report,继续工作;功能也坏 → 再走 reinstall 路径。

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
