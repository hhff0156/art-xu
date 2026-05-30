---
type: claude-pointer
ip: IDB
scope: project-workspace
upstream:
  - "[[2-领域 Areas/IDB-IP/_admin/CLAUDE-IDB|CLAUDE-IDB.md]]"
  - "[[2-领域 Areas/IDB-IP/_admin/README-IDB|README-IDB.md]]"
created: 2026-05-25
aliases:
  - IDB 项目工作区入口
  - IDB-CLAUDE-pointer
ACCESS_LEVEL: CREATOR
---

# IDB · 项目工作区入口(AI 锚点)

> [!important] 本文件不是规则正文,只是指针
> 真正的 IDB 创作纪律 / Claude 工作指令 canonical 在 `2-领域 Areas/IDB-IP/_admin/` 下。本文件只负责把进入 `1-项目 Projects/IDB/` 的 AI 与人转发过去。
> 任何规则更新都改 canonical,**不在本文件复制内容**——避免双份维护漂移。

## 0. AI 进入本目录前必读(按顺序)

| # | 文档 | 用途 |
|---|------|------|
| 1 | [[2-领域 Areas/IDB-IP/_admin/CLAUDE-IDB\|CLAUDE-IDB.md]] | 项目级 Claude 工作指令(Creative Stack / Workflow / 子代理 / PostWrite 自检) |
| 2 | [[2-领域 Areas/IDB-IP/_admin/README-IDB\|README-IDB.md]] | IDB IP 总入口 / 文件索引 / 创作纪律 |
| 3 | `task/lessons.md`(本目录下) | 项目级教训日志 |
| 4 | `task/memory.md`(本目录下) | 项目级备忘 |
| 5 | [[2-领域 Areas/IDB-IP/_admin/项目流程与关键节点-IDB\|项目流程与关键节点-IDB.md]] | 16 阶段流水线 + gate 定位 |

> **唯一例外**:用户只问元问题(如"下一步是什么"、"这个文档在哪")时,可不读 canonical,直接答。

## 1. 本目录结构速查

```
1-项目 Projects/IDB/
├── CLAUDE.md            ← 本文件(指针)
├── task/
│   ├── lessons.md       项目级教训(可推团队评审)
│   ├── lessons/         lessons 工作目录
│   ├── memory.md        项目级备忘
│   └── memory/          memory 工作目录
└── {6 个故事工作区}/     各故事的 14 份标准产物
```

## 2. 6 个故事工作区索引

| 故事 | 索引入口 |
|------|---------|
| 充电宝 | [[充电宝-索引]] |
| 化妆镜 | [[化妆镜剧本\|化妆镜（索引待补，先指向剧本）]] |
| 夹层 | [[夹层-索引]] |
| 站台 | [[站台-索引]] |
| 筹码 | [[筹码-索引]] |
| 跑鞋 | [[跑鞋-索引]] |

## 3. 写权限边界(继承 vault 根 CLAUDE.md §1)

- ✅ `task/lessons/**` 与 `task/memory/**`:用户明确触发后可写(见 vault 根 CLAUDE.md "Lesson 工作流指令映射")
- ⚠️ 6 个故事工作区内的产物文件:**需要用户明确指令才能写**,默认禁止主动改剧本 / 鱼骨 / 树状图
- ❌ canonical 规则在 `2-领域 Areas/IDB-IP/_admin/`,**严禁**从本目录改它们

## 4. 相关

- 平级 IP 指针:[[1-项目 Projects/Mnemosyne-银河遗纪/README|Mnemosyne 项目根 README]]
- IDB 领域层根:`2-领域 Areas/IDB-IP/`
- vault 根规则:[[CLAUDE]]

---

> 本文件为薄指针 by design,不要在此处堆积规则。若需补充规则,请改 canonical 文档。
