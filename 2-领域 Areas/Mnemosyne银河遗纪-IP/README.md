---
tags:
  - mnemosyne
  - mnemosyne/导航
  - ip-导航
created: 2026-05-24
aliases:
  - Mnemosyne 导航
  - 银河遗纪 导航
  - Mnemosyne-IP-README
ACCESS_LEVEL: CREATOR
---

# Mnemosyne · 银河遗纪 — IP 总导航

> [!important] 命名约定
> **Mnemosyne ≡ 银河遗纪** — 同一个 IP 的双名称。
> - **Mnemosyne**:英文项目代号(用于文档编号 `MNM-档-...`、配置文件 `CLAUDE-MNM.md`、`.claude/commands/`)
> - **银河遗纪**:IP 中文正式名(用于对外作品名、世界观文档、纪元 canon)
>
> 两者可互换。**2026-05-24 第 2 轮重组**已把 vault 中分散的 Mnemosyne / 银河遗纪 内容统一并入本目录,详见下方分布速查。

---

## 🗺 vault 内分布速查(2026-05-24 重组后)

| 层级 | 路径 | 作用 | 主入口文件 |
|---|---|---|---|
| **🟦 项目层(Projects)** | [[1-项目 Projects/Mnemosyne-银河遗纪]] | 具体作品落地:副轨 / 正片 / task | `README.md`、`task/lessons.md`、`task/memory.md` |
| **🟩 领域层 IP 统一根**(本目录) | `2-领域 Areas/Mnemosyne银河遗纪-IP/` | **IP 所有领域资产的统一根** | 本 README + 下列 7 个子目录 |
| ↳ `_admin/` | IP 主配置 + 协作规则 | [[Mnemosyne银河遗纪-IP/_admin/CLAUDE-MNM\|CLAUDE-MNM.md]] |
| ↳ `超canon/` | IP 顶层规范(跨 5 纪元共享 · 9 份) | [[Mnemosyne银河遗纪-IP/超canon/README\|README]] · [[银河遗纪-超世界观-v1.1\|超世界观 v1.1]] · [[_银河遗纪-超canon-说明-v1.0\|超canon 说明]] |
| ↳ `纪元-摇篮纪/_canon-摇篮纪特定/` | 第 1 纪元(3 份) | 世界观切片-v1.1 / 创作lessons-v1.0 / 史内训诫-v1.0 |
| ↳ `纪元-大探索纪/_canon-大探索纪特定/` | 第 2 纪元(3 份) | 同上 |
| ↳ `纪元-大繁荣纪/_canon-大繁荣纪特定/` | 第 3 纪元(3 份) | 同上 |
| ↳ `纪元-大衰退纪/_canon-大衰退纪特定/` | 第 4 纪元(3 份) | 同上 |
| ↳ `纪元-熵烬纪/_canon-熵烬纪特定/` | 第 5 纪元(3 份) | 同上 |
| **🟥 归档层** | [[4-归档 Archives/银河遗纪-canon-历史版本-v1.0]] | 被 v1.1 超越的 v1.0 切片(7 份) | — |
| **🟥 归档层** | [[4-归档 Archives/Mnemosyne-双轨清理-2026-05-24]] | 重组前的无版本号占位 + lessons 空壳(11 份) | — |
| **🟥 归档层** | [[4-归档 Archives/平台改造-已完成/TODO-银河遗纪-超canon拆分-v1.0\|TODO-银河遗纪-超canon拆分-v1.0]] | 本次拆分的执行 TODO(已 🟢 完成) | — |

---

## 🚀 新协作者建议阅读顺序

1. **本页**(你正在看的)— 全局结构;
2. [[Mnemosyne银河遗纪-IP/_admin/CLAUDE-MNM|CLAUDE-MNM.md]] — IP 主配置 + 路径对照表;
3. [[_银河遗纪-超canon-说明-v1.0|_超canon 说明]] — 元约定 + 协作规则;
4. [[银河遗纪-超世界观-v1.1|超世界观 v1.1]] — IP 顶层规范;
5. [[永久不解释清单-超级版-v1.1|永久不解释清单 v1.1]] — 知道什么不能写;
6. **你负责的纪元切片**(在 `Mnemosyne银河遗纪-IP/纪元-X纪/` 下);
7. [[跨纪元-创作lessons-v1.0|跨纪元创作 lessons]] — 前人的坑;
8. 写作期间随时查:[[跨纪元-名词索引-v1.0|跨纪元名词索引]]。

---

## 📋 重组留痕

- **第 1 轮(2026-05-24)**:从 `银河遗纪-IP-canon-v1.x` 文档包迁入 30 份(超canon + 5 纪元 + 归档历史版本)
- **第 2 轮(2026-05-24)**:领域层合并 — `Mnemosyne-IP/` + `银河-{5纪元}纪/` + `3-资源/银河遗纪-超canon/` 整合为本目录 + 双轨去重 11 份 + 反向链接全局更新 ~170 处

详见 [[4-归档 Archives/平台改造-已完成/TODO-银河遗纪-超canon拆分-v1.0|TODO 拆分文档]] 顶部完成纪要。

---

## 📌 关键约定速查(完整版见 [[Mnemosyne银河遗纪-IP/_admin/CLAUDE-MNM|CLAUDE-MNM]])

- **lessons 二分**:`创作lessons-X.md`(给创作者 · meta 层)≠ `史内训诫-X.md`(给读者 · in-world 层);
- **纪元名只内部用**:摇篮纪 / 大探索 / 大繁荣 / 大衰退 / 熵烬纪 不出现在作品标题与对外宣推;
- **永久不解释清单刹车**:当前 5 条 / 上限 30,达 30 立即评审;
- **超 canon 不可贬值**:超 canon 任一条款被违反 = 立即停笔。

---

*Mnemosyne · 银河遗纪 · IP 总导航 v1.0 · 2026-05-24*
