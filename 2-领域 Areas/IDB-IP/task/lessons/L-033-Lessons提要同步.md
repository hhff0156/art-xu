---
title: L-033 · 【项目铁律】Project Lessons 提要必须随 lessons 库同步刷新 · 禁止硬编码停止编号
date: 2026-05-17
author: marx
project: IDB
phase: 协作
kind: 教训
lesson_type: 流程
scope: project
tags:
  - lesson
  - idb
source: lessons-IDB特定 / L-033
---

# L-033 · 【项目铁律】Project Lessons 提要必须随 lessons 库同步刷新 · 禁止硬编码停止编号

- **场景**：CLAUDE.md §Project Lessons / §Development Workflow / 创作工作流配置指南.md 等"提要型"位置引用 lessons 范围时
- **错误反应**：
  ① 把 lessons 范围硬编码为「L-001 ~ L-026」「L-001 ~ L-031」等具体停止编号·新 L 立法后这些提要立刻失同步
  ② 提要里逐条罗列高优 L 条目·但 lessons.md 升级后不回头同步提要·读者读到的是过期清单
  ③ 提要随手抄 lessons.md 的某个版本快照·然后两边各自漂移
- **正确反应**：**提要永远写「L-001 ~ 最新L编号」泛指**·并在每次新增 L 条目时主动同步以下三处提要——

  **提要同步强制清单**（每次新增 L 都跑一遍）：
  1. **CLAUDE.md §Project Lessons**：高优硬规则列表，若新 L 属于"高频踩雷 / 最高优先级铁律"，必须追加一行；否则不动
  2. **CLAUDE.md §Development Workflow 第 2 步注释**："L-001 ~ 最新L编号"措辞不许改成具体编号
  3. **task/lessons.md §1.3 下一可用编号行**：每次立新 L 必更新「下一可用编号」与已立清单
  4. **task/lessons.md §1.5 主题索引**：新 L 必须归到某个主题分类（§1.5.x）·没有合适分类则新立 §1.5.x
  5. **创作工作流配置指南.md §起步建议**："L-001 ~ 最新 L 编号"措辞不许改成具体编号

- **未来检查点**：每次写完一条 L 后·5 个同步动作逐项打勾·缺一项 = 立法不完整。本规则与 L-023（自我维护）同源·L-023 管 lessons + memory 自身·L-033 管 lessons 对外的"提要面"。
- **来源**：阶段三 audit · 2026-05-17（用户原指令第二条「Project Lessons 提要同步纪律」+ F4 实战「L-001 ~ L-026」硬编码 bug）
- **沉淀时间**：2026-05-17
- **铁律级别**：⚡ **PROJECT LAW**（与 L-023 自我维护 / L-029 零号入口 / L-022 文件夹完整性 同层 · 共同构成「文档自维护」铁律组）

---
*拆自 [[lessons-IDB特定#L-033 · 【项目铁律】Project Lessons 提要必须随 lessons 库同步刷新 · 禁止硬编码停止编号]] · 2026-05-25*
