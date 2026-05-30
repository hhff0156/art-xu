---
name: ip-lessons-bifurcate
description: (v0.2 stub)在每个故事完成阶段后,把对话尾部用户口述的 lessons 自动分类为 meta(给创作者的坑)或 in-world(史内训诫,作为作品内素材),分别落到 {故事}/timeline/meta-lessons.md 或 in-world-lessons.md。Mnemosyne 强制启用 in-world 分支;IDB 只用 meta。
Platform: cross-platform
version: 0.2-stub
status: stub · 等 lessons 分类规则在 P1-P3 实战中沉淀后再起完整草稿
parent_proposal: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
upstream:
  - "[[跨纪元-创作lessons-v1.0]] · 二分原则"
  - "[[CLAUDE]] · Lesson 工作流指令映射"
placeholder_links: true
---

# ip-lessons-bifurcate · lessons 二分入库(v0.2 stub)

## 0. 为什么是 stub

二分(meta vs in-world)的规则在 Mnemosyne 方法论银行有明文,但具体**怎么自动判定**还没有沉淀:
- 关键词触发?(如出现"避免""下次注意" → meta)
- 角色/纪元 anchor?(提到"摇篮纪""第七圣城" → in-world)
- 全部交人工标注?

实战跑几次才知道。先 stub。

## 1. 现状(v0.2 之前的人工流程)

CLAUDE.md "Lesson 工作流指令映射" 已经定义了完整的人工流程:
- 推进评审队列:加 `candidate-team` 标签
- 通过晋升:scope 从 project 改 team

本 skill 在 v0.2 之前**只读**这套规则,不自动写。

## 2. v0.2 起草前需要回答的开放问题

- IDB 不强求 in-world,本 skill 在 IDB 时是否完全跳过 in-world 分支?
- 自动分类的置信度阈值多低就反问用户?
- meta-lessons.md / in-world-lessons.md 的 schema 要不要和 lessons-IDB特定.md 兼容?

## Changelog
- v0.2-stub · 2026-05-27 · 占位
