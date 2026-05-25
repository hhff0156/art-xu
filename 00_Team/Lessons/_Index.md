# Lessons 索引

本页用 Dataview 自动聚合全 vault 的 lessons。新写的 lesson 只要 frontmatter 字段对就会自动出现，**不需要手工登记**。

## 团队级 Lessons（跨项目通用）

```dataview
TABLE author AS "作者", project AS "源项目", phase AS "阶段", lesson_type AS "类型", file.mtime AS "更新"
FROM #lesson AND #team-lesson
SORT file.mtime DESC
```

## 各项目层 Lessons

```dataview
TABLE author AS "作者", phase AS "阶段", lesson_type AS "类型", file.mtime AS "更新"
FROM #lesson
WHERE scope = "project"
SORT project ASC, file.mtime DESC
GROUP BY project
```

## 待评审是否晋升到团队层

```dataview
TABLE author AS "作者", project AS "源项目", phase AS "阶段", lesson_type AS "类型", file.mtime AS "更新"
FROM #lesson AND #candidate-team
SORT file.mtime DESC
```

> 评审通过：`scope` 改为 `team`，tags 里 `candidate-team` 换成 `team-lesson`
> 评审驳回：tags 里删掉 `candidate-team`

## 待补元数据的 Lessons

```dataview
TABLE file.folder AS "位置"
FROM #lesson AND #needs-metadata
SORT file.mtime DESC
```
