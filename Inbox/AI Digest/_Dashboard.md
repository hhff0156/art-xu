---
type: ai-digest-dashboard
auto_updated: true
last_updated: 2026-05-28T07:04:46
tags: [ai-digest, dashboard, do-not-edit-manually]
---

# 📊 AI Digest Dashboard

> [!warning] 自动更新文件
> 本文件每次 `run-digest.sh` 跑完后**整体重写**,手动改的内容会丢失。
> 如需调整布局,改 `~/.follow-builders/run-digest.sh` 里的 Python heredoc。

## 🔧 当前配置

| 项目 | 值 |
|---|---|
| 触发时间 | **每天 07:00 Asia/Shanghai**(由 launchd plist 控制) |
| Digest 落点 | `Inbox/AI Digest/`(`config.json` subfolder) |
| 拆分笔记落点 | `Inbox/AI Digest Items/<YYYY-MM-DD>/` |
| 归档目的地(自动 · >7 天且无反链) | `3-资源 Resources/AI Digest/` + `3-资源 Resources/AI Digest Items/` |
| 配置文件 | `~/.follow-builders/config.json` |
| Launchd plist | `~/Library/LaunchAgents/com.user.follow-builders.plist` |
| 运行脚本 | `~/.follow-builders/run-digest.sh` |
| 完整日志 | `~/.follow-builders/digest.log` |

> [!tip] 修改触发时间的正确流程
> `config.json` 的 `deliveryTime` **只是注释**,真正的触发时间在 plist 里。改时间必须同时改两边并执行 `launchctl unload && launchctl load ~/Library/LaunchAgents/com.user.follow-builders.plist`。

## 📈 最近 7 天运行状态

| 日期 | 状态 | 时间 | 文件大小 | items 数 | 位置 |
|---|---|---|---|---|---|
| 2026-05-28 | ❓ in-progress? | 07:00:04 | 27.0 KB | 12 | Inbox |
| 2026-05-27 | ❓ in-progress? | 08:41:19 | 12.4 KB | 7 | Inbox |
| 2026-05-26 | ✅ | 07:00:01 | 15.3 KB | 9 | Resources |
| 2026-05-25 | ✅ | 07:00:02 | 15.8 KB | 8 | Resources |
| 2026-05-24 | ✅ | 07:00:04 | 18.2 KB | 7 | Resources |
| 2026-05-23 | ✅ | 07:00:04 | 25.8 KB | 11 | Resources |
| 2026-05-22 | ✅ | 07:00:02 | 23.5 KB | 11 | Resources |

> items 数 = 主 digest 里 `### H3` 标题数(每个 builder 推文 / 每篇 blog / 每集 podcast 算一个)

## ⚠️ 当前异常

_(无)_

## 🗄️ 上次自动归档(2026-05-28)

_(今天没有需要归档的文件 · 自动归档规则:>7 天 且 无反链)_

## 📦 待归档候选(实时 · Dataview)

> [!tip] 自动归档规则
> 每天 `run-digest.sh` 跑完后,Inbox 里 **>7 天 且 无反链** 的 digest 自动 move 到 Resources。本表展示 Inbox 当前剩余的 digest 与它们距离自动归档还有多久。
> 想立刻提前归档:在 Obsidian 里用 **Move file**(`Cmd+P` → "Move current file") 把它拖到 `3-资源 Resources/AI Digest/`。

```dataview
TABLE WITHOUT ID
  file.link AS "文件",
  (date(today) - date(file.frontmatter.date)).days AS "年龄(天)",
  choice((date(today) - date(file.frontmatter.date)).days > 7, "🟡 待自动归档(待下次脚本跑)", "⏳ 还需 " + (7 - (date(today) - date(file.frontmatter.date)).days) + " 天") AS "状态"
FROM "Inbox/AI Digest"
WHERE file.frontmatter.type = "ai-digest"
SORT file.frontmatter.date ASC
```

> 注:Dataview 块需要 vault 装了 Dataview 插件。看不到表格 = 插件未启用 / `type: ai-digest` frontmatter 缺失。

## 🛠️ 手动操作速查

- **立即重新生成今天的 digest**: `~/.follow-builders/run-digest.sh`
- **查看完整日志**: `tail -100 ~/.follow-builders/digest.log`
- **查看错误日志**: `cat ~/.follow-builders/digest.error.log`
- **重载 launchd 任务**: `launchctl unload ~/Library/LaunchAgents/com.user.follow-builders.plist && launchctl load ~/Library/LaunchAgents/com.user.follow-builders.plist`
- **看下次触发时间**: `launchctl print gui/$(id -u)/com.user.follow-builders | grep -i 'next'`

## 🔗 关联

- [[2-领域 Areas/AI 工作流治理/AI Digest 链接命名规范]] · wikilink 命名规范 + 死链处理
