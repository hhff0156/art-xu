# Mnemosyne 项目级 lessons 目录

本目录存放 **Mnemosyne-银河遗纪 IP** 的项目级 lessons，约定**一文件一篇**。

## 历史合集

老的 Mnemosyne lessons 壳子文档仍保留在上一级 `lessons.md`（[[1-项目 Projects/Mnemosyne-银河遗纪/task/lessons|Mnemosyne lessons 合集]]）。**老合集不再追加新内容**，未来增量 lesson 一律新建独立文件放本目录下。

历史合集本身**不动**，作为 MNM-档-2026-LES 入口与上下游索引保留。

## 新建 lesson 的约定

完整规范见 [[00_Team/Guidelines/命名规范]] §7。

简要 frontmatter 模板：

```yaml
---
title: <lesson 标题>
date: <YYYY-MM-DD>
author: <你的用户名>
project: Mnemosyne-银河遗纪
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
- 编号沿用历史合集 §1 的下一可用编号（L-001 / P-001 起步）

## 晋升到团队层

觉得某条 lesson 跨项目通用 → 在 `tags` 追加 `candidate-team`，等待团队评审。流程见 [[00_Team/Guidelines/命名规范]] §7.3。

> 晋升**不移动文件**，只改 frontmatter。文件永远留在本目录。
