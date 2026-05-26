---
tags: [skill-board-view]
---
# 🗂️ Skills 看板 · Dataview 视图

> 读取所有带 `#skill-registry` 标签的笔记。**用标签查询、不写死路径**——将来整个项目移到 `1-项目 Projects/` 也不会断。改任意 skill 的 frontmatter,这里自动刷新。

## 总览（按状态）

```dataview
TABLE WITHOUT ID
  ("[[" + file.path + "|" + skill + "]]") AS "Skill",
  ("v" + version) AS "版本",
  status AS "状态",
  source AS "来源",
  owner AS "owner",
  next AS "下一步 / 合规"
FROM #skill-registry
SORT status ASC, source ASC
```

## 按来源分组（用户级 / vault局部 / 桌面待装 / 实战手册）

```dataview
TABLE WITHOUT ID
  ("[[" + file.path + "|" + skill + "]]") AS "Skill", ("v"+version) AS "版本", status AS "状态"
FROM #skill-registry
GROUP BY source AS "来源"
```

## 🔧 待优化清单

```dataview
TABLE WITHOUT ID skill AS "Skill", ("v"+version) AS "版本", next AS "要做什么"
FROM #skill-registry
WHERE status = "待优化"
```

## 按状态分组（最像"看板列"）

```dataview
TABLE WITHOUT ID
  ("[[" + file.path + "|" + skill + "]]") AS "Skill", ("v"+version) AS "版本", next AS "下一步"
FROM #skill-registry
GROUP BY status AS "状态"
```
