---
type: ai-digest-dashboard
auto_updated: true
last_updated: 2026-06-01T08:41:29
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
| Digest 落点 | `3-资源 Resources/AI Digest/`(`config.json` subfolder) |
| 拆分笔记落点 | `3-资源 Resources/AI Digest Items/<YYYY-MM-DD>/` |
| 归档目的地(自动 · ≥7 天且无反链) | `4-归档 Archives/AI Digest/` + `4-归档 Archives/AI Digest Items/` |
| 配置文件 | `~/.follow-builders/config.json` |
| Launchd plist | `~/Library/LaunchAgents/com.user.follow-builders.plist` |
| 运行脚本 | `~/.follow-builders/run-digest.sh` |
| 完整日志 | `~/.follow-builders/digest.log` |

> [!tip] 修改触发时间的正确流程
> `config.json` 的 `deliveryTime` **只是注释**,真正的触发时间在 plist 里。改时间必须同时改两边并执行 `launchctl unload && launchctl load ~/Library/LaunchAgents/com.user.follow-builders.plist`。

## 📈 最近 7 天运行状态

| 日期 | 状态 | 时间 | 文件大小 | items 数 | 位置 |
|---|---|---|---|---|---|
| 2026-06-01 | ❓ in-progress? | 07:00:01 | 19.3 KB | 10 | Resources |
| 2026-05-31 | ✅ | 07:00:03 | - | - | — |
| 2026-05-30 | ✅ | 07:00:02 | 15.4 KB | 9 | Resources |
| 2026-05-29 | ❌ (1) | 07:00:05 | 8.0 KB | 5 | Resources |
| 2026-05-28 | ✅ | 07:00:04 | 27.0 KB | 12 | Resources |
| 2026-05-27 | ❓ in-progress? | 08:41:19 | 12.4 KB | 7 | Resources |
| 2026-05-26 | ✅ | 07:00:01 | 15.3 KB | 9 | Resources |

> items 数 = 主 digest 里 `### H3` 标题数(每个 builder 推文 / 每篇 blog / 每集 podcast 算一个)

## ⚠️ 当前异常

- ❌ Digest 生成失败:`2026-05-29 ❌ Digest Failed.md`

## 🗄️ 上次自动归档(2026-06-01)

| 文件 | 动作 | 备注 |
|---|---|---|
| `2026-05-22 AI Builders Digest.md` | ⏸️ skipped | 有 18 个反链: AI builder 谈未来工作形态-对话框还是 agent 编队.md, MCP-server设计与公司大脑工作流.md, 概念_Forward_Deployed_Engineer.md... |
| `2026-05-23 AI Builders Digest.md` | ⏸️ skipped | 有 4 个反链: AI builder 谈未来工作形态-对话框还是 agent 编队.md, 概念_RL.md, 模型_Claude_Sonnet_4.6.md... |
| `2026-05-24 AI Builders Digest.md` | ⏸️ skipped | 有 5 个反链: AI builder 谈未来工作形态-对话框还是 agent 编队.md, 概念_Capex.md, 概念_Multiagent_Orchestration.md... |
| `2026-05-25 AI Builders Digest.md` | ⏸️ skipped | 有 2 个反链: AI builder 谈未来工作形态-对话框还是 agent 编队.md, 概念_Fine-tuning.md |

## 📦 待归档候选(实时 · Dataview)

> [!tip] 自动归档规则
> 每天 `run-digest.sh` 跑完后，**第 8 天到了（age≥7）且无反链** 的 digest 自动从 Resources move 到 Archives，列表始终保持最近 7 天。
> 想立刻提前归档：在 Obsidian 里用 **Move file**(`Cmd+P` → "Move current file") 把它拖到 `4-归档 Archives/AI Digest/`。

```dataview
TABLE WITHOUT ID
  file.link AS "文件",
  (date(today) - date(file.frontmatter.date)).days AS "年龄(天)",
  choice((date(today) - date(file.frontmatter.date)).days >= 7, "🟡 将在今日脚本归档", "⏳ 还需 " + (7 - (date(today) - date(file.frontmatter.date)).days) + " 天") AS "状态"
FROM "3-资源 Resources/AI Digest"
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
