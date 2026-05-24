---
编号: IDB-档-2026-MOC
类型: 索引
子类型描述: IDB IP · Map of Content(Dataview 自动聚合入口)
上游: "[[IDB世界观-主-v2.1]]"
配套:
  - "[[名词索引-IDB-v1.1]]"
  - "[[永久不解释清单-IDB-v1.1]]"
关联:
  - "[[README-IDB]]"
  - "`[[_IDB反链待办]]` (已删除)"
tags:
  - idb
  - idb/索引
  - idb/MOC
ACCESS_LEVEL: CREATOR
生效时间: 宇宙纪元 001
---

# IDB · Map of Content(MOC)

> 文档类型:IDB IP 总入口 · Dataview 自动聚合
> 创建:@marx + @claude · 2026-05-21
> 用途:用 Dataview 查询全 vault 内所有 `#idb` 标签笔记,按编号 / 类型 / 上游 / 关联展示
> 依赖:Obsidian Dataview 插件

---

## 一、三联枢纽(canon 核心)

> [!important] 这三份永远是 IDB 真理之源
> - [[IDB世界观-主-v2.1]] · IDB-档-2026-001-A · 世界观主体
> - [[名词索引-IDB-v1.1]] · IDB-档-2026-001-B · 跨故事查重 + 术语索引
> - [[永久不解释清单-IDB-v1.1]] · IDB-档-2026-001-C · 留白边界

---

## 二、全量索引(Dataview)

```dataview
TABLE 类型 AS "类型", 上游 AS "上游", 关联 AS "关联"
FROM #idb
WHERE 编号
SORT 编号 ASC
```

---

## 三、按类型分桶

### 3.1 枢纽 / canon

```dataview
TABLE 编号, 子类型描述
FROM #idb/枢纽 OR #idb/世界观 OR #idb/名词索引 OR #idb/永久不解释清单
SORT 编号 ASC
```

### 3.2 故事结构(跨故事 canon)

```dataview
TABLE 编号, 子类型描述
FROM #idb/故事结构
SORT 编号 ASC
```

### 3.3 小说 / 校准基准集

```dataview
TABLE 编号, 子类型描述
FROM #idb/小说
SORT 编号 ASC
```

### 3.4 剧本 / 分镜 / 视觉(单故事工作文件)

```dataview
TABLE 编号, 类型, 子类型描述
FROM #idb/剧本 OR #idb/分镜 OR #idb/视觉风格
SORT 编号 ASC
```

### 3.5 配置 / 流程 / 技能

```dataview
TABLE 编号, 类型, 子类型描述
FROM #idb/配置 OR #idb/流程 OR #idb/技能
SORT 编号 ASC
```

### 3.6 方法论 / 教训 / 记忆

```dataview
TABLE 编号, 类型, 子类型描述
FROM #idb/方法论 OR #idb/教训库 OR #idb/记忆
SORT 编号 ASC
```

### 3.7 归档草稿

```dataview
TABLE 编号, 子类型描述, 归档日期
FROM #idb/归档
SORT 编号 ASC
```

---

## 四、按故事分桶

### 故事索引(静态 wikilink · 图谱可见 · 2026-05-24 新增)

5 个故事各自的工作文件索引,从这里进入对应故事的全量文件:

- [[充电宝-索引]] — 13 份工作文件
- [[夹层-索引]] — 12 份工作文件
- [[站台-索引]] — 12 份工作文件
- [[筹码-索引]] — 12 份工作文件
- [[跑鞋-索引]] — 13 份主文件 + 48 份历史快照(待 dedup)

### IP 级方法论银行 · 入口(2026-05-24 新增)

> [!info] IDB 创作方法论的集中入口
> 包含 IDB 审稿系统(gate 1)+ 大师库 + 平台方法论的引用关系。

→ [[IDB-方法论银行-MOC]]

### 4.1 化妆镜

```dataview
LIST
FROM #idb/化妆镜
SORT file.name ASC
```

### 4.2 跑鞋

```dataview
LIST
FROM #idb/跑鞋
SORT file.name ASC
```

### 4.3 站台 / 充电宝 / 夹层 / 筹码(校准基准故事)

```dataview
LIST
FROM #idb/站台 OR #idb/充电宝 OR #idb/夹层 OR #idb/筹码
SORT file.name ASC
```

---

## 五、最近修改(近 7 天)

```dataview
TABLE file.mtime AS "修改时间", 编号, 类型
FROM #idb
WHERE file.mtime > date(today) - dur(7 days)
SORT file.mtime DESC
```

---

## 六、缺 YAML 编号的 IDB 文件(待补)

```dataview
LIST
FROM #idb
WHERE !编号
```

---

## 七、跨故事任务 TODO

```dataview
TABLE 编号, 子类型描述
FROM "1-项目 Projects/_跨故事-平台改造任务"
WHERE contains(file.name, "TODO") OR contains(file.name, "接力")
SORT 编号 ASC
```

---

## 八、_canon 历史残留(2026-05-24 待 dedup 复核)

> [!warning] 旧命名版本残留,待人工复核后归档
> 以下 3 份与连字符命名的"正版"在 `_canon/` 同目录共存,内容已发散(diff 34~57 行),不是同步副本。已在此显式列出救入图谱,**待决定**:① 合并差异回正版后归档旧版;② 或确认旧版已废,直接移入 `4-归档 Archives/`。
>
> - 旧:[[IDB 故事核心树状图]] ↔ 正:[[IDB-故事核心树状图]]
> - 旧:[[IDB 故事鱼骨图（三段·不归点结构）]] ↔ 正:[[IDB-故事鱼骨图(三段·不归点结构)]]
> - 旧:[[工具+思维结构+方法论]] ↔ 正:[[IDB-工具+思维结构+方法论]]

---

## 九、与 README-IDB 的关系

- [[README-IDB]] 是 IDB IP 的**叙事性入口**(给人读的)
- 本文件(IDB-MOC)是 IDB IP 的**结构性入口**(给 Dataview 聚合的)
- 两者互相反链,@marx 进入 vault 时建议:
  - 想知道"IDB 是什么" → 看 [[README-IDB]]
  - 想"找一份具体文件 / 看全量分布" → 看本文件(IDB-MOC)

---

## Changelog

- v1.0 · 2026-05-21 · 创建 · 48 文件批量元数据写入后产出

---

## 相关笔记
- 上游：[[IDB世界观-主-v2.1]]
- 同级：[[README-IDB]]、`[[_IDB反链待办]]` (已删除)
- 下游/衍生：所有 `#idb` 标签笔记
- 引用术语：[[名词索引-IDB-v1.1]]
