---
文档编号: 平台-档-2026-INDEX-LM
文档类型: 平台层目录入口
上游: 无 - 目录入口自身
版本: v1.0
状态: 活跃
最后更新: 2026-05-21
maintainer: ["@marx"]
ACCESS LEVEL: PLATFORM
placeholder_links: true
---

# Lore Master 岗位手册 · 入口

平台级治理规范四件套 + _canon YAML schema · 跨 IP 共享 · 由 Lore Master 维护。

四件套对位 vault 治理职能:

| 文件 | 职能 |
|------|------|
| [[三联枢纽规范]] | A/B/C 三联文档治理模式 · 最高级别概念的拆分规范 |
| [[_canon-YAML-schema]] | _canon 文件 YAML frontmatter 规范 · lock 矩阵 / 超硬锁 / 版本号约定 |
| [[反链待办工作法]] | 反链 review 4 步流程 + Changelog 写法 |
| [[归档移交包规范]] | 归档命名 / 移交包结构 / 保留策略 |

## Lore Master 术语 micro 页(由本目录文档使用)

下列 micro 页是 Lore Master 各规范文档中**反复引用的术语**(yaml 示例 / 设计概念 / 集合代号)。每页 1-2 段说明其引用语境,确保术语映射到实页:

| 术语 | 引用源 | 性质 |
|---|---|---|
| [[回响会]] | [[三联枢纽规范]] §1.3 yaml 示例 | 示例术语(虚构) |
| [[反链档案]] | [[反链待办工作法]] §2.4 | 归档目录的代称 |
| [[_canon-IDB]] | [[_canon-YAML-schema]] | IDB IP 的 canon 集合标记 |
| [[_canon-MNM]] | [[_canon-YAML-schema]] | Mnemosyne IP 的 canon 集合标记 |

## 目录内容(Dataview 自动列举)

```dataview
TABLE 文档类型 AS "类型", 版本 AS "版本", 最后更新 AS "更新"
FROM "2-领域 Areas/AI 工作流治理/Lore Master 岗位手册"
WHERE file.name != "Lore Master 岗位手册"
SORT file.name ASC
```

## 相关入口

- 上游接力:`[[followup-平台层索引追加-2026-05-21|Phase 2 待办合集]]` (已删除) / `[[followup-Q1边界v1.1-待首份canon实例]]` (已删除)
- 同层平台目录:
  - [[平台层-方法论银行]]
  - [[平台层-人才库]]
  - [[平台层-审稿系统]]
  - [[平台层-lessons-全局]]
- 同治理目录:[[2-领域 Areas/创作管线方法论/README|创作管线方法论]](轻重提案二轨 / 跨 IP 修改广播 / 作者品味-跨IP)
- 平台规范:[[平台-档-2026-13STAGE 13 阶段流水线|13STAGE]] / [[平台-档-2026-2GATE 双 PROJECT LAW gate 标准|2GATE]] / [[平台-档-2026-TRIG 触发语驱动协议|TRIG]]

## Changelog

- **v1.0** · 2026-05-21 · @marx + @claude · Phase 2 B5 初版 · 消除 C#1 / T5 类目录路径红链(`[[2-领域 Areas/AI 工作流治理/Lore Master 岗位手册]]` × N 处)

---

> 平台。
