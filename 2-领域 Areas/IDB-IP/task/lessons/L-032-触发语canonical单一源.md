---
title: L-032 · 【项目铁律】触发语 canonical 单一源 = 剧本/README.md §2 · 其他位置必须显式回指·禁止平行定义
date: 2026-05-17
author: marx
project: IDB
phase: 协作
kind: 教训
lesson_type: 工具
scope: project
tags:
  - lesson
  - idb
source: lessons-IDB特定 / L-032
---

# L-032 · 【项目铁律】触发语 canonical 单一源 = 剧本/README.md §2 · 其他位置必须显式回指·禁止平行定义

- **场景**：任何文档（CLAUDE.md / 协作对齐清单 / 项目流程与关键节点 / 创作工作流配置指南 / 各大师库 / lessons / memory）涉及"触发语"时
- **错误反应**：
  ① 在多份文档里各自列「触发语 → Claude 动作」对照表·内容随时间漂移·三份文档说三个版本
  ② 改了 `剧本/README.md §2` 触发语·忘了同步其他位置·导致 Claude 跟错版本执行
  ③ 临时在某份文档新增触发语·没回写到 `剧本/README.md §2`·别处 Claude 读不到
- **正确反应**：**触发语只有一份权威定义·所有其他位置必须显式回指**——

  **触发语 canonical 单一源 = `剧本/README.md §2 触发语速查表`**

  **其他位置的规则**：
  - 可以**引用 + 转述要点**·但必须在引用处**显式写「canonical 源：剧本/README.md §2」**
  - **禁止**在其他文档定义新触发语而不回写到 canonical 源
  - **禁止**在其他文档列出完整触发语表·只许做精简引用（"详见 剧本/README.md §2"）
  - 新触发语立法流程：先在 `剧本/README.md §2` 追加 + version bump → 再 cascade 到引用方

- **未来检查点**：每次准备引用触发语时·先在引用句末加「canonical 源：剧本/README.md §2」尾标；每次准备在非 canonical 位置定义新触发语时·先停下·去 canonical 源加完了再回来引用。
- **来源**：阶段三 audit · 2026-05-17（用户原指令第一条「触发语 canonical 单一源 = 剧本/README.md §2」）
- **沉淀时间**：2026-05-17
- **铁律级别**：⚡ **PROJECT LAW**（与 L-022 文件夹完整性 / L-029 零号入口 同层 · 共同构成「权威源单点」铁律组 · 与 L-033 提要同步纪律呼应）

---
*拆自 [[lessons-IDB特定#L-032 · 【项目铁律】触发语 canonical 单一源 = 剧本/README.md §2 · 其他位置必须显式回指·禁止平行定义]] · 2026-05-25*
