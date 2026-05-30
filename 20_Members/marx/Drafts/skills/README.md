---
date: 2026-05-27
type: draft-index
status: draft · 等 marx review
parent: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
tags:
  - 提案
  - 治理类
  - 工作台
  - skills
placeholder_links: true
---

# 文案工作台 · 9 个 skill 草稿索引

> [!warning] 治理边界
> 这 9 个 SKILL.md 都是**团队共享 skill** 的草稿。AI **只起草、不 Move**;marx review 后**由 marx 用 Obsidian Move file** 把每个目录搬到 `.claude/skills/{skill 名}/`。

## 草稿清单(P1 / P2 / P3 / 全局 分组)

| 优先级 | Skill 目录 | Phase | 状态 | 说明 |
|---|---|---|---|---|
| ⭐⭐ | [[ip-expert-reviewer/SKILL]] | P1 | 完整草稿 v0.1 | 评论审稿大师,跑 4 层 25 项审稿 |
| ⭐⭐ | [[ip-canon-lint/SKILL]] | 全局 | 完整草稿 v0.1 + lint.py | canon 路径强保护 |
| ⭐⭐ | [[ip-experts-roster/SKILL]] | 全局 | 完整草稿 v0.1 | L-011 同故事不复用专家状态机 |
| ⭐ | [[ip-expert-writer/SKILL]] | P2 | 完整草稿 v0.1 | 写作执行大师 |
| ⭐ | [[ip-expert-editor/SKILL]] | P3 | 完整草稿 v0.1 | 责编大师,gate 2 综合 ≥ 8 |
| ⭐ | [[ip-pipeline-router/SKILL]] | 全局 | 完整草稿 v0.1 | 触发语 → phase → agent 路由(只读) |
| · | [[ip-stage-planner/SKILL]] | P1 | v0.2 stub | P1 阶段调度脚手架 |
| · | [[ip-lessons-bifurcate/SKILL]] | 全局 | v0.2 stub | lessons 自动二分 meta/in-world |
| · | [[ip-cross-ip-broadcast/SKILL]] | 全局 | v0.2 stub | IDB ↔ Mnemosyne 修改广播 |

## review 顺序建议

1. **先看 §6 的 `ip-canon-lint`**——它管所有其他 skill 写盘前的 lint,先把它的规则定了,其他 skill 才有边界
2. **再看 `ip-experts-roster`**——L-011 状态机,所有 expert skill 都依赖它的 schema
3. **再看 3 个 expert** (reviewer / writer / editor)——它们最长、最复杂
4. **最后看 `ip-pipeline-router`** + 3 个 v0.2 stub——确认骨架完整,内容等 P1 跑通

## review 完后的执行步骤(marx 自己跑,AI 不代劳)

```
# 在 Obsidian 内,对每个目录:
#   右键 → Move file → 目标:.claude/skills/{skill 名}/
# 重复 9 次。
# 然后 git status 看一眼,确认没有漏到其他路径。
```
