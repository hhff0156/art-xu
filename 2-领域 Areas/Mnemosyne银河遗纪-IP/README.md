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
> 两者可互换;vault 中目录命名因历史原因出现 4 种写法(`Mnemosyne-IP`、`Mnemosyne-银河遗纪`、`银河遗纪-超canon`、`银河-XX纪`),**均指向同一 IP**,本页负责把它们串起来。

---

## 🗺 vault 内分布速查

| 层级 | 路径 | 作用 | 主入口文件 |
|---|---|---|---|
| **🟦 项目层(Projects)** | [[1-项目 Projects/Mnemosyne-银河遗纪]] | 具体作品落地:副轨 / 正片 / task | `README.md`、`task/lessons.md`、`task/memory.md` |
| **🟩 领域层 admin** | [[2-领域 Areas/Mnemosyne银河遗纪-IP]](本目录) | IP 主配置 / 协作规则 | [[Mnemosyne银河遗纪-IP/_admin/CLAUDE-MNM\|CLAUDE-MNM.md]] |
| **🟩 领域层 纪元 canon** | `2-领域 Areas/银河-{摇篮/大探索/大繁荣/大衰退/熵烬}纪/_canon-X纪特定/` | 5 个纪元各自独有的 canon 切片 | 每纪元 4 份:世界观切片-v1.1 / 创作lessons / 史内训诫 / lessons-X纪特定 |
| **🟨 资源层 超canon** | [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon]] | IP 顶层规范(跨 5 纪元共享) | [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/README\|README]] · [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/银河遗纪-超世界观-v1.1\|超世界观 v1.1]] · [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/_银河遗纪-超canon-说明-v1.0\|超canon 说明]] |
| **🟥 归档层** | [[4-归档 Archives/银河遗纪-canon-历史版本-v1.0]] | 被 v1.1 超越的 v1.0 切片 | 7 份历史版本 |

---

## 🚀 新协作者建议阅读顺序

1. **本页**(你正在看的)— 全局结构;
2. [[Mnemosyne银河遗纪-IP/_admin/CLAUDE-MNM|CLAUDE-MNM.md]] — IP 主配置 + 路径对照表;
3. [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/_银河遗纪-超canon-说明-v1.0|_超canon 说明]] — 元约定 + 协作规则;
4. [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/银河遗纪-超世界观-v1.1|超世界观 v1.1]] — IP 顶层规范;
5. [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/永久不解释清单-超级版-v1.1|永久不解释清单 v1.1]] — 知道什么不能写;
6. **你负责的纪元切片**(在 `2-领域 Areas/银河-X纪/` 下);
7. [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/跨纪元-创作lessons-v1.0|跨纪元创作 lessons]] — 前人的坑;
8. 写作期间随时查:[[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/跨纪元-名词索引-v1.0|跨纪元名词索引]]。

---

## ⚠ 已知的 vault 内不一致(待后续统一)

| 项 | 现状 | 影响 |
|---|---|---|
| 双轨文件并存 | 超canon 目录下同时有 `XX-v1.x.md`(新)与 `XX.md`(旧占位) | 详见 [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/README\|超canon README §双轨说明]] |
| 4 种目录命名 | `Mnemosyne-IP` / `Mnemosyne-银河遗纪` / `银河遗纪-超canon` / `银河-XX纪` | 反向链接未统一前不动 |
| `CLAUDE-MNM.md §路径对照表` | 部分项标 ⏳ 待建,实际本次拆分已落地 | 待 marx 拍板后回写更新 |

> **统一时机**:等 Mnemosyne 第一部副轨开稿前,做一次集中校准(参见 [[4-归档 Archives/平台改造-已完成/TODO-银河遗纪-超canon拆分-v1.0|TODO 拆分文档]] 的成果)。

---

## 📌 关键约定速查(完整版见 [[Mnemosyne银河遗纪-IP/_admin/CLAUDE-MNM|CLAUDE-MNM]])

- **lessons 二分**:`创作lessons-X.md`(给创作者 · meta 层)≠ `史内训诫-X.md`(给读者 · in-world 层);
- **纪元名只内部用**:摇篮纪 / 大探索 / 大繁荣 / 大衰退 / 熵烬纪 不出现在作品标题与对外宣推;
- **永久不解释清单刹车**:当前 5 条 / 上限 30,达 30 立即评审;
- **超 canon 不可贬值**:超 canon 任一条款被违反 = 立即停笔。

---

*Mnemosyne · 银河遗纪 · IP 总导航 v1.0 · 2026-05-24*
