---
name: ip-stage-planner
description: (v0.2 stub · 待 P1 跑通后再起完整草稿)P1 阶段(立项 → 树状图 → 鱼骨图 → 结构稿)的脚手架。当用户说「[故事]立项」「[故事]开始 P1」时被调用,初始化 {故事}/ 目录骨架、生成 state/current.md 初始值。
Platform: cross-platform
version: 0.2-stub
status: stub · 等 P1 跑通后再起完整草稿
parent_proposal: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
placeholder_links: true
---

# ip-stage-planner · P1 阶段脚手架(v0.2 stub)

## 0. 为什么是 stub

本 skill 的内容**强依赖** P1 跑通 `ip-expert-reviewer` 的实战反馈——比如:
- 树状图 / 鱼骨图 的产出实际流程是什么样
- {故事}/ 目录的初始化能不能模板化
- state/current.md 的字段集需不需要调

这些只有 P1 跑过 [[杯水]] 一次才知道。**先 stub 占位,P1 跑通后回头补**。

## 1. 当前的承诺(占位)

- 触发语:`[故事]立项` / `[故事]开始 P1`
- 行为:**目前由 marx 手动完成**——本 skill 在 v0.2 之前不接管
- v0.2 起草时间点:第一个跑通 ip-expert-reviewer 的故事 gate 1 通过之后

## 2. v0.2 起草前需要回答的开放问题

- 立项是否需要 trigger 一个跨 IP 命名冲突 lint?
- 树状图 / 鱼骨图 的 template 要不要放进 `_templates/` 还是放进本 skill?
- 一个故事的初始 state/current.md 默认 stage 是 [1] 还是 [3]?

## Changelog
- v0.2-stub · 2026-05-27 · 占位
