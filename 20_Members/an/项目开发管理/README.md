---
tags: [project, skill-board]
created: 2026-05-25
aliases: [项目开发管理, Skills 看板]
---
# 📋 项目开发管理 · Skills 看板

管理个人 skills / agents 的**台账 + 版本看板**。一处维护、多视图呈现。

## 🎯 解决什么

skills 越来越多、越来越散,记不清"有哪些、什么版本、什么状态、哪些该优化"。本项目用一份数据统一管起来。

## 🏗️ 架构:一份数据，多个视图

```
skills/*.md   ← 唯一数据源（每个 skill 一个笔记，frontmatter 记录版本/状态/优化项，打 #skill-registry 标签）
     │
     ├─ 视图/Dataview-skills看板.md   读 #skill-registry 自动汇总（已装 Dataview，开箱即用）
     ├─ 视图/skills看板.base          Bases 原生数据库视图（表格 / 卡片，可筛选排序）
     └─ exports/skill-dashboard.html  HTML 仪表盘（由 skill 一键生成，给老板/团队看的快照）
```

**只维护 `skills/` 这一处**,三个视图全跟着变。视图用**标签查询**而非写死路径,因此整个项目以后移到 `1-项目 Projects/` 也不会断。

## 📝 每个 skill 笔记的 frontmatter 规范

```yaml
---
type: skill
skill: <名字>
version: <x.y>
status: 想法 | 开发中 | 已上线 | 待优化 | 已弃用
location: <skill 实际路径，如 .claude/skills/xxx>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
next: "<下一步优化>"
tags: [skill-registry]
---
```
正文写「用途」+「## 版本日志」(每行一条:`- **v1.1** (日期) 改了什么`)。

## 🔁 日常怎么用（配合「看板 skill」）

- **新增**:让 Claudian"登记新 skill",或"扫描 .claude/skills 自动登记"
- **升版**:"把 code-review 升到 v1.3,这次加了 PR 评论" → 自动改 frontmatter + 追加版本日志
- **改状态**:"vault-media-saver 上线了" → status 改为 已上线
- **刷新**:"刷新看板 HTML" → 重新生成 exports/skill-dashboard.html

> 「看板 skill」已安装到 `.claude/skills/skill-board/`;设计草稿见 [[skill-board-SKILL草稿]]。

## 📂 入口

- 看板(表格/分组):[[Dataview-skills看板]]
- 看板(Bases):`视图/skills看板.base`
- HTML 仪表盘:`exports/skill-dashboard.html`(浏览器打开)
