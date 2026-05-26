---
tags: [meta, git-log]
created: 2026-05-26
aliases: [Push 日志, git push log]
---

# Git Push 日志

本文件由 `.git/hooks/pre-push` 自动追加。每次 `git push` 前会在下方追加一条记录。

> [!note] 已知边界
> - 这是**本机**记录,`.git/hooks/` 不在版本库中,新机器需要重新装一遍 hook
> - hook 内部 `exit 0` 兜底,**失败不会阻断 push**
> - 删除分支会标记为 `DELETE`,新分支显示最近 20 条 commit
> - 用户名从 `.claudian/claudian-settings.json` 的 `userName` 字段动态读取
> - 如果本文件被删除,hook 会静默跳过(不会自己重建)——这是有意的,留给你一个"关闭开关"

---
