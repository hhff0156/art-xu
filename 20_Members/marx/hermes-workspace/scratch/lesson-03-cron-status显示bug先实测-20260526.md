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

# `hermes cron status` 报"没跑"时先实测最小用例,不要直接重装

> **TL;DR**(一句话):
> CLI 的 status 命令可能是显示 bug 而非功能 bug——先跑一个最小用例验证实际行为,再决定要不要重装。

---

## 🎯 背景 Context

部署 Hermes 并创建 cron job 后,`hermes cron status` 持续显示"Gateway is not running"。实际上 gateway daemon 正常运行,cron ticker 也在 tick,创建的 job 也能正常 fire 并产生输出。

## 🐛 现象 Symptom

- `hermes cron status` 输出类似:"Gateway is not running"
- 但 `hermes cron list` 能列出 job
- 手动创建一个 1 分钟后触发的测试 job,到点正常 fire,output 目录出现产物
- 实际功能完全正常,只是 status 命令的判断逻辑有 bug

## 🔍 根因 Root Cause

CLI 的 `status` 命令和实际 daemon 用的是不同的判断路径:daemon 通过某个 IPC socket / file lock / endpoint 通信,而 `status` 命令查的可能是另一个 endpoint 或者文件路径,导致结果不一致。

这类问题在开源工具和自家 daemon + CLI 体系中极为常见:status 命令往往是事后补做的,逻辑覆盖不全。"功能正常,只是显示错"是最常见的情形。

## ✅ 解法 Resolution

遇到 status 命令报异常时:

```bash
# 1. 不要立刻 reinstall,先创建一个最小测试 job
hermes cron create \
  --name "smoke-test" \
  --schedule "*/1 * * * *" \
  --prompt "echo smoke-test OK > /tmp/cron-smoke-$(date +%s).txt"

# 2. 等 1–2 分钟,检查产物
ls /tmp/cron-smoke-*.txt

# 3. 有产出 = 功能正常,status 是 bug,记录并继续用
# 4. 没有产出 = 功能真的有问题,再去查 daemon 日志 / reinstall
```

## 🚧 适用边界 Boundaries

- **适用**:所有自家 daemon + CLI 体系(hermes、launchd 服务等);开源工具的 status / health check 命令
- **不适用**:明确看到 daemon 进程不存在(`ps aux | grep hermes` 找不到)、或者 daemon crash log 里有 panic 的情况——那种才是真的没跑
- **失效信号**:实测用例 fire 了但产物内容不对(比如输出空文件、报错),说明 daemon 跑着但内部有问题,此时需要查日志

## 📌 给未来自己的话 Note to Self

status 命令报"没跑"时,不要把它当 ground truth。
**先跑最小用例验证功能,再用功能结果决策**——这比读 status 输出可靠得多。
发现 status bug 后在 memory 里记一条,避免下次重复惊慌。

---

## 🔗 关联

- 关联流程文档:[[20_Members/marx/Drafts/睡醒看-Hermes 部署结果-20260526]]
- 关联其他 lesson:[[]]
- 关联人才库 / 方法论:[[]]

## 📝 审核记录(reviewer 填)

- [ ] 内容真实(不是猜测)
- [ ] 根因挖到底了(不止表象)
- [ ] 解法可复用(不是 one-off)
- [ ] 适用边界清晰(避免被误套)
- [ ] 与现有平台 lessons 不冲突
