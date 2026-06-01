---
date: 2026-06-01
type: tool-readme
campaign: 工作技能沉淀-2026
tags: [工作技能沉淀, 工作台, 工具]
port: 8765
maintainer: ["@marx"]
---

# 工作技能沉淀 · 前端工作台

把 campaign「工作技能沉淀」的 **Dataview markdown 看板**(只能在 Obsidian 里渲染、只读)
升级成一个**能跑、能筛、能点开**的本地网页操作台。

相关草稿:[[全员工作技能沉淀汇总-SOP-草稿-20260531]] · [[工作技能沉淀-汇总看板-草稿-20260531]] · [[工作技能沉淀-交付与推行清单-20260531]]

## 跑起来

```bash
cd "20_Members/marx/工作技能沉淀-工作台"
python3 server.py            # → http://127.0.0.1:8765
PORT=8770 python3 server.py  # 换端口
```

零依赖(Python 3 标准库),跨平台(符合 CLAUDE.md §5.x)。端口登记在
[[20_Members/marx/skills-board/PORT-REGISTRY.md]](8765)。

## 它做什么

实时扫描 `20_Members/{每个成员}/Drafts/工作技能沉淀/**/*.md`(判定:frontmatter
`type: 工作技能沉淀-draft` 或 tag 含 `工作技能沉淀`),渲染:

- **KPI**:卡片总数 / 已参与 vs 花名册 / 达标人数(≥3) / 覆盖维度 / 评审队列 / demo 数
- **按人进度**:每人对 3–5 配额,写作/视觉/媒体三色分段条,未达标/未开始一眼看出
- **维度覆盖 / 盲区**:0 条的维度标红 = 全队盲区,专场前定向约人补
- **评审专场队列**:带 `candidate-methodology` / `candidate-team` 的卡
- **全部卡片**:按 作者/域/维度/线 筛 + 搜索 + 列排序,每行 `Obsidian ↗` 深链直达
- **复制催办名单**:一键生成未达标同学名单(贴群用)
- **↻ 刷新扫描**:成员随时加卡,点一下就更新(对比 Dataview 要重开笔记)

## 边界(重要)

- **只读 vault,不写盘**。提名(加 candidate tag)、入库 Move、改 status,都按
  CLAUDE.md 治理规则**在 Obsidian 里由 marx 做**——工作台只给 `obsidian://` 深链直达。
- 写回他人 `20_Members/{他人}/Drafts/` 触碰治理边界,故意不做。

## demo 卡

首次预览放了 4 张 **demo 示例卡**(`20_Members/marx/Drafts/工作技能沉淀/_demo/`,
frontmatter `demo: true`),非真实手艺。**真实卡片进来后删掉整个 `_demo/` 文件夹**,
或在工作台右上勾「隐藏 demo 卡」。

## 文件

| 文件 | 作用 |
|---|---|
| `server.py` | 单文件服务(扫描 + 解析 frontmatter + 网页 + `/api/data`) |
| `README.md` | 本文件 |
