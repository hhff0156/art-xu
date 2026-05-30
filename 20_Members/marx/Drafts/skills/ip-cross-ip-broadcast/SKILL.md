---
name: ip-cross-ip-broadcast
description: (v0.2 stub)IDB ↔ Mnemosyne 修改广播脚手架。当一个 IP 内的修改影响到另一个 IP 时(共享方法论 / 共享大师 / 跨 IP 命名冲突),自动起草广播稿到对方 IP 的广播日志。沿用现有「跨IP修改广播协议-10人轻量版」+「轻重提案二轨规范」。
Platform: cross-platform
version: 0.2-stub
status: stub · 等首个跨 IP 改动真实发生后再起完整草稿
parent_proposal: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
upstream:
  - "[[跨IP修改广播协议-10人轻量版]]"
  - "[[轻重提案二轨规范]]"
  - "[[广播日志]]"
placeholder_links: true
---

# ip-cross-ip-broadcast · 跨 IP 修改广播(v0.2 stub)

## 0. 为什么是 stub

跨 IP 广播的规则在 `[[跨IP修改广播协议-10人轻量版]]` 已经定义,但**触发条件**还没工具化:
- 改了 `3-资源 Resources/平台层-方法论银行/*` 算不算需要广播?
- 改了一个共享大师卡片(如 [[责编大师]])算不算?
- 一个 IP 故事用了一个名词,另一个 IP 后来也想用,怎么发现冲突?

需要真实跑过一两次跨 IP 改动才知道触发条件长什么样。先 stub。

## 1. 现状(v0.2 之前的人工流程)

- 跨 IP 改动:marx 在对应 IP 的 `广播日志.md` 手动追加
- 命名冲突:暂时靠 [[2-领域 Areas/Mnemosyne银河遗纪-IP/方法论银行/银河遗纪-命名学-v1.2|命名学]] 等人工查重

## 2. v0.2 起草前需要回答的开放问题

- 触发条件 1:平台层文件 git diff 命中,自动起草广播?
- 触发条件 2:某 IP 新增名词时,扫另一 IP 名词索引,有重叠就反问?
- 广播稿模板要不要做成 `_templates/广播-template.md`?

## Changelog
- v0.2-stub · 2026-05-27 · 占位
