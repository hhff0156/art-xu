# IDB 项目级 lessons 目录

本目录存放 **IDB IP** 的项目级 lessons，约定**一文件一篇**。

## 历史合集

老的 IDB lessons 合集仍保留在上一级 `lessons.md`（[[1-项目 Projects/IDB/task/lessons|IDB lessons 合集]]）。**老合集不再追加新内容**，未来增量 lesson 一律新建独立文件放本目录下。

历史合集本身**不动**，作为已成型的 P/L 编号索引保留。

## 新建 lesson 的约定

完整规范见 [[00_Team/Guidelines/命名规范]] §7。

简要 frontmatter 模板：

```yaml
---
title: <lesson 标题>
date: <YYYY-MM-DD>
author: <你的用户名>
project: IDB
phase: <编剧 / 导演 / 后期 / 协作 / 其他>
lesson_type: <流程 / 创作 / 协作 / 工具 / 其他>
scope: project
tags: [lesson]
---
```

新文件被 [[00_Team/Lessons/_Index]] 的 Dataview 自动聚合，无需手工登记。

## 文件命名建议

- `L-XXX-短描述.md`（教训 / Lesson）
- `P-XXX-短描述.md`（优秀实践 / Pattern）
- 编号沿用历史合集 L/P 序列，避免冲突（当前历史合集最后编号见 `lessons.md` 顶部说明）

## 晋升到团队层

觉得某条 lesson 跨项目通用 → 在 `tags` 追加 `candidate-team`，等待团队评审。流程见 [[00_Team/Guidelines/命名规范]] §7.3。

> 晋升**不移动文件**，只改 frontmatter。文件永远留在本目录。
