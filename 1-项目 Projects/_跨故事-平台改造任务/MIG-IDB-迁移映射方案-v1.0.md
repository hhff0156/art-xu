---
编号: MIG-IDB-2026-001
类型: 流程
子类型描述: 一次性迁移方案(执行完归档)
上游: "[[IDB世界观-主-v2.1]]"
配套:
  - "[[名词索引-IDB-v1.1]]"
  - "[[永久不解释清单-IDB-v1.1]]"
关联:
  - "[[接力文档-步骤5启动-2026-05-21]]"
  - "[[TODO-idb-marx源清理-2026-06-20]]"
  - "[[mnemosyne-vault-结构方案-v2.0]]"
tags:
  - idb
  - idb/流程
  - idb/跨故事
ACCESS_LEVEL: CREATOR
生效时间: 宇宙纪元 001
---

# IDB 迁移到 mnemosyne-vault v2.1 · 映射方案 v1.0

> 文档编号:MIG-IDB-2026-001
> 文档类型:一次性迁移方案(执行完归档)
> 上游:mnemosyne-vault-结构方案-v2.1
> 责任人:@marx
> 适用范围:本次 IDB 项目完整迁移 · 非银河

---

## 0. 用户决策记录

| 决策                                      | 选项                       | 用户选定                                      |
| --------------------------------------- | ------------------------ | ----------------------------------------- |
| 1. 跑鞋 4 备份处理                            | A保留 / B归档 / C作校准候选       | **C**:Projects 完整保留 + 同时作校准基准集候选          |
| 2. 重复文件真身                               | `idb-marx/`根 / `idb-流程/` | **`idb-流程/`**                             |
| 3. 大师库版本                                | A当前散 / B模板 / C散+作家风格     | **C**:用当前 6 份散文件(含作家风格大师)                 |
| 4. generic-screenplay-workflow-template | A迁出 / B归档 / C不动          | **A**:整个迁移到 `3-资源 Resources/`,从 idb-流程 移除 |

---

## 1. 迁移总原则

1. **`idb-流程/` 下的文件视为真身**,`idb-marx/` 根目录的同名副本视为旧打包残留 → 不进 vault,转入 `4-归档/IDB-打包副本-2026-XX/`
2. **平台层抽象一律放 `3-资源 Resources/`**(generic-screenplay-workflow-template + 当前散文件版大师库)
3. **IDB IP 特定内容放 `2-领域 Areas/IDB-IP/`**(世界观、母模板、IDB lessons、IDB CLAUDE.md 等)
4. **6 个故事全部进 `1-项目 Projects/IDB/`**(暂时按"在制"对待,稍后由 @marx 标注哪些已交付 → 移 Archives)
5. **跑鞋 4 备份完整保留**于其原故事目录,同时**复制一份**到 `2-领域 Areas/IDB-IP/校准基准集-候选/` 备用
6. **平台层散文件大师(6 份)优先于模板版**,模板版 5 份大师只作内容参考,不进 vault
7. **`.claude/` 目录暂保留在原位置**(因为 Cowork 使用语境下它是约定文件,后续可考虑迁到 `2-领域/AI 工作流治理/`)

---

## 2. 完整迁移映射表

### 2.1 平台层 → `3-资源 Resources/`

**所有来源是 `idb-流程/generic-screenplay-workflow-template/` 的内容,整体上升为平台层**(决策 4)。

| 来源 | 目标 | 动作 | 备注 |
|---|---|---|---|
| `generic-screenplay-workflow-template/方法论银行/` 8 份 .md | `3-资源 Resources/平台层-方法论银行/` | 整目录搬 | 8 份完整保留(结构/人物/冲突/节奏/审稿/视觉/项目治理/AI协作) |
| `generic-screenplay-workflow-template/审稿系统/README.md` | `3-资源 Resources/平台层-审稿系统/README.md` | 与 idb-流程 版本 diff 取新 | ↓见 2.2 |
| `generic-screenplay-workflow-template/.claude/` | `3-资源 Resources/平台层-工作流文档/_claude模板/` | 整目录搬 | 作"通用模板"留底,IDB 现役 .claude 见 2.2 |
| `generic-screenplay-workflow-template/CLAUDE.md` | `3-资源 Resources/平台层-工作流文档/CLAUDE-base.md` | 改名搬 | 平台层基础模板 |
| `generic-screenplay-workflow-template/项目流程与关键节点.md` | `3-资源 Resources/平台层-工作流文档/项目流程与关键节点-base.md` | 改名搬 | 平台基线 |
| `generic-screenplay-workflow-template/创作工作流配置指南.md` | `3-资源 Resources/平台层-工作流文档/创作工作流配置指南-base.md` | 改名搬 | 同上 |
| `generic-screenplay-workflow-template/协作对齐清单.md` | `3-资源 Resources/平台层-工作流文档/协作对齐清单-base.md` | 改名搬 | 同上 |
| `generic-screenplay-workflow-template/README.md` | `3-资源 Resources/平台层-工作流文档/README-base.md` | 改名搬 | 模板入口 |
| `generic-screenplay-workflow-template/task/` 整目录 | `3-资源 Resources/平台层-工作流文档/_task模板/` | 整目录搬 | 含 lessons / memory / README 三份模板版 |
| `generic-screenplay-workflow-template/剧本/_示例故事/` | `3-资源 Resources/平台层-工作流文档/_示例故事模板/` | 整目录搬 | 新故事一键初始化的源 |
| `generic-screenplay-workflow-template/人才库/` 5 份 | **不迁**(用 idb-流程 散文件版,决策 3) | 弃 | 在 `4-归档/模板-旧版人才库/` 留底 |
| `generic-screenplay-workflow-template.zip` 文件 | `4-归档 Archives/IDB-旧打包/` | 归档留底 | 不进任何活跃位置 |

### 2.2 现役大师库(决策 3 选 C)→ `3-资源 Resources/`

**6 份散文件版优先**:

| 来源(idb-流程/ 根下散文件) | 目标 | 动作 |
|---|---|---|
| `作家风格大师.md` | `3-资源 Resources/平台层-人才库/作家风格大师.md` | 搬 |
| `写作执行大师.md` | `3-资源 Resources/平台层-人才库/写作执行大师.md` | 搬 |
| `编剧大师.md` | `3-资源 Resources/平台层-人才库/编剧大师.md` | 搬 |
| `视觉风格大师.md` | `3-资源 Resources/平台层-人才库/视觉风格大师.md` | 搬 |
| `评论审稿大师.md` | `3-资源 Resources/平台层-人才库/评论审稿大师.md` | 搬 |
| `责编大师.md` | `3-资源 Resources/平台层-人才库/责编大师.md` | 搬 |

### 2.3 IDB 现役审稿系统 → `3-资源 Resources/`

| 来源 | 目标 | 动作 |
|---|---|---|
| `idb-流程/审稿系统/README.md` | `3-资源 Resources/平台层-审稿系统/README.md` | 与模板版 diff,取新版 |
| `idb-流程/审稿系统/故事结构稿自检表 v1.md` | `3-资源 Resources/平台层-审稿系统/故事结构稿自检表-v1.md` | 搬(原文件名空格替换为 -) |
| `idb-流程/审稿系统/树状图+鱼骨图审稿标准 v1.md` | `3-资源 Resources/平台层-审稿系统/树状图+鱼骨图审稿标准-v1.md` | 搬 |

### 2.4 IDB IP 特定内容 → `2-领域 Areas/IDB-IP/`

#### 2.4.1 canon

| 来源 | 目标 | 动作 |
|---|---|---|
| `idb-流程/idb 世界观.md` | `2-领域 Areas/IDB-IP/_canon/IDB世界观.md` | 搬(原文件名空格替换) |
| `idb-流程/IDB 故事核心树状图.md` | `2-领域 Areas/IDB-IP/_canon/IDB-故事核心树状图.md` | 搬(母模板) |
| `idb-流程/IDB 故事鱼骨图（三段·不归点结构）.md` | `2-领域 Areas/IDB-IP/_canon/IDB-故事鱼骨图（三段·不归点结构）.md` | 搬(母模板) |
| `idb-流程/task/lessons.md` | `2-领域 Areas/IDB-IP/_canon/lessons-IDB特定.md` | 搬 + 改名 |
| `idb-流程/task/memory.md` | `2-领域 Areas/IDB-IP/_canon/memory-IDB特定.md` | 搬 + 改名 |
| `idb-流程/工具+思维结构+方法论.md` | `2-领域 Areas/IDB-IP/_canon/IDB-工具+思维结构+方法论.md` | 搬(这份是 IDB 在实战中沉淀的,留 IP 层) |

> ⚠️ **永久不解释清单 / 名词索引**:目前文件结构里**没有独立文件**,可能内嵌在 idb 世界观.md 里。这两份需要后续从世界观.md 拆出来作为独立文件。**记入步骤 9 待办**。

#### 2.4.2 IDB 工作流文档

| 来源 | 目标 | 动作 |
|---|---|---|
| `idb-流程/CLAUDE.md` | `2-领域 Areas/IDB-IP/_admin/CLAUDE-IDB.md` | 搬 + 改名(避免与平台层 CLAUDE-base.md 混淆) |
| `idb-流程/CLAUDE.local.md` | `2-领域 Areas/IDB-IP/_admin/CLAUDE-IDB-local.md` | 搬(注意 .gitignore) |
| `idb-流程/创作工作流配置指南.md` | `2-领域 Areas/IDB-IP/_admin/创作工作流配置指南-IDB.md` | 搬 |
| `idb-流程/协作对齐清单.md` | `2-领域 Areas/IDB-IP/_admin/协作对齐清单-IDB.md` | 搬 |
| `idb-流程/项目流程与关键节点.md` | `2-领域 Areas/IDB-IP/_admin/项目流程与关键节点-IDB.md` | 搬 |
| `idb-流程/README.md` | `2-领域 Areas/IDB-IP/_admin/README-IDB.md` | 搬 |
| `idb-流程/剧本/README.md` | `2-领域 Areas/IDB-IP/_admin/剧本-README-IDB.md` | 搬 |
| `idb-流程/skills.md` | `2-领域 Areas/IDB-IP/_admin/skills-IDB.md` | 搬(IDB 项目级 skills 文档) |

#### 2.4.3 .claude/ 目录(暂保留在 IDB IP 下)

| 来源 | 目标 | 动作 |
|---|---|---|
| `idb-流程/.claude/settings.md` | `2-领域 Areas/IDB-IP/_admin/_claude/settings.md` | 整目录搬 |
| `idb-流程/.claude/commands/*` | `2-领域 Areas/IDB-IP/_admin/_claude/commands/` | 整目录搬 |
| `idb-流程/.claude/rules/*` | `2-领域 Areas/IDB-IP/_admin/_claude/rules/` | 整目录搬 |

> 注:`.claude/` 在 Claude.ai / Cowork 语境下是"约定文档"·迁到 IDB IP 下因为这套配置是 IDB 特定的。如果未来需要 IDB / 银河共享同一套,再迁到 `2-领域 Areas/AI 工作流治理/`。

#### 2.4.4 IDB 校准基准集(初始填充)

| 来源 | 目标 | 动作 | 备注 |
|---|---|---|---|
| `idb-流程/剧本/跑鞋/_v1.1_backup/跑鞋剧本.md` | `2-领域 Areas/IDB-IP/校准基准集-候选/跑鞋-v1.1-剧本.md` | **复制**(原版仍留在 Projects) | 候选失败/边界锚 |
| `idb-流程/剧本/跑鞋/_v2.0_backup/跑鞋剧本.md` | `2-领域 Areas/IDB-IP/校准基准集-候选/跑鞋-v2.0-剧本.md` | 复制 | 候选中档锚 |
| `idb-流程/剧本/跑鞋/_v3.1_backup/跑鞋剧本.md` | `2-领域 Areas/IDB-IP/校准基准集-候选/跑鞋-v3.1-剧本.md` | 复制 | 候选合格线锚 |
| `idb-流程/剧本/跑鞋/_v3.2_backup/跑鞋剧本.md` | `2-领域 Areas/IDB-IP/校准基准集-候选/跑鞋-v3.2-剧本.md` | 复制 | 候选合格线锚 |
| `idb-流程/剧本/跑鞋/跑鞋剧本.md`(最新版) | `2-领域 Areas/IDB-IP/校准基准集-候选/跑鞋-最终-剧本.md` | 复制 | 候选天花板锚 |
| `idb-流程/剧本/站台/站台剧本.md`(最完整) | `2-领域 Areas/IDB-IP/校准基准集-候选/站台-剧本.md` | 复制 | 候选天花板锚备选 |

> 🔑 **跑鞋 v1.1 → v3.2 → 最终 的 5 个版本就是天然的质量梯度样本**——评分会议直接对这 5 份打分,**几乎不用再做 deliberate failure sample**。

### 2.5 6 个故事 → `1-项目 Projects/IDB/`

#### 2.5.1 整目录搬(决策 1 选 C · 保留所有版本)

| 来源 | 目标 | 动作 | 备注 |
|---|---|---|---|
| `idb-流程/剧本/充电宝/` | `1-项目 Projects/IDB/充电宝/` | 整目录搬 | 13 份产物 |
| `idb-流程/剧本/化妆镜/` | `1-项目 Projects/IDB/化妆镜/` | 整目录搬 | 13 份产物 |
| `idb-流程/剧本/夹层/` | `1-项目 Projects/IDB/夹层/` | 整目录搬 | 12 份产物 |
| `idb-流程/剧本/站台/` | `1-项目 Projects/IDB/站台/` | 整目录搬 | 13 份产物(最完整) |
| `idb-流程/剧本/筹码/` | `1-项目 Projects/IDB/筹码/` | 整目录搬 | 12 份产物 |
| `idb-流程/剧本/跑鞋/` | `1-项目 Projects/IDB/跑鞋/` | 整目录搬 | 12 + 4×12 = 60 份(含 4 backup 子目录完整保留) |

#### 2.5.2 各故事产物文件名(逐目录核对)

每个故事目录下应该有 ≤13 份 .md 产物 + 接力卡/ 子目录(如有)。具体到每份产物的命名:**逐目录由 @marx 在 §5 验证步骤里抽查**——本表不展开。

> ⚠️ 待 @marx 标注:**哪些故事已交付**(可移 `4-归档 Archives/IDB-已交付/`)。默认全部入 Projects 在制。

### 2.6 旧打包副本 / 历史残留 → `4-归档 Archives/`

| 来源 | 目标 | 动作 |
|---|---|---|
| `idb-marx/` 根 5 份重复文档(世界观 / 树状图 / 鱼骨图 / 工具+思维 / README) | `4-归档 Archives/IDB-旧打包副本-2026-MM/` | 整批搬 + 不再用 |
| `idb-marx/task/` 整目录(根版本) | `4-归档 Archives/IDB-旧打包副本-2026-MM/task-根版/` | 搬 |
| `idb-marx/剧本/站台/` (根版本 · 仅 2 份) | `4-归档 Archives/IDB-旧打包副本-2026-MM/剧本-站台-根版/` | 搬 |
| `idb-marx/skills.md` (根版本) | `4-归档 Archives/IDB-旧打包副本-2026-MM/skills-根版.md` | 搬 |
| `idb-marx/工具+思维结构+方法论.md`(根版本) | 同上 | 搬 |
| `idb-marx/idb-流程/archive/idb-workbench-移交包/` | `4-归档 Archives/IDB-历史移交包/` | 整目录搬 |
| `idb-流程/generic-screenplay-workflow-template.zip` | `4-归档 Archives/IDB-旧打包/` | 搬 |

### 2.7 之前我们生成的 6 份文件 → 对应位置

| 文件 | 目标 | 动作 |
|---|---|---|
| `mnemosyne-vault-结构方案-v2.1.md` | `2-领域 Areas/AI 工作流治理/` | 搬 |
| `mnemosyne-vault-结构方案-v2.0.md` | `4-归档 Archives/平台改造-历史方案/` | 搬(被 v2.1 取代) |
| `IDB-校准基准集-行动方案-v1.0.md` | `2-领域 Areas/IDB-IP/_admin/` | 搬 |
| `TODO-IDB-评审委员会与校准基准集-v1.0.md` | `1-项目 Projects/_跨故事-平台改造任务/` | 搬 |
| `TODO-银河遗纪-超canon拆分-v1.0.md` | `1-项目 Projects/_跨故事-平台改造任务/` | 搬(🔴 待触发) |
| `评审委员会-IDB-CLAUDE-v1.0.md` | `2-领域 Areas/IDB-IP/_admin/` | 搬 + 后续上传到 Cowork |

### 2.8 本方案文件本身

| 文件 | 目标 | 动作 |
|---|---|---|
| `MIG-IDB-迁移映射方案-v1.0.md`(本文件) | `1-项目 Projects/_跨故事-平台改造任务/` | 迁移过程中活文档,迁完归档 |

---

## 3. 银河遗纪现状(本次不动)

`idb-marx/` 里**没有银河遗纪的内容**。你之前提到的"银河有 1 个半成品"应该在另外的位置(本次没上传)。

本次迁移**只处理 IDB**。银河迁移单独立一份 MIG-GALAXY-XXX.md 方案,等你提供银河相关内容时再做。

---

## 4. 迁移执行顺序(分批,降低风险)

| 批次 | 内容 | 风险 | 验收 |
|---|---|---|---|
| 批 1 | vault 骨架文件夹创建(零内容) | 🟢 极低 | 文件夹结构对照 v2.1 完整 |
| 批 2 | 平台层(2.1 + 2.2 + 2.3 + 2.7)| 🟡 低 | 可读但暂不被引用 |
| 批 3 | IDB IP 层(2.4) | 🟡 中 | canon / lessons 等到位 |
| 批 4 | 校准基准集候选(2.4.4 · **复制不剪切**) | 🟢 低 | 跑鞋 5 个版本 + 站台 1 个到位 |
| 批 5 | 6 个故事(2.5) | 🔴 高 | 必须确认每个故事完整搬入 + 无丢失 |
| 批 6 | 归档(2.6) | 🟢 低 | 旧副本归档,不影响主线 |
| 批 7 | diff 验证 + 清理 | 🟡 中 | 见 §5 |

---

## 5. 验证清单(每批完成后跑一次)

### 通用验证

- [ ] 目标位置文件数 = 源位置文件数(没有遗漏)
- [ ] 抽查 1-2 份大文件:大小一致,首末段内容一致
- [ ] 路径里没有意外的空格 / 全角字符 / 中英标点混淆

### 批 5 专项(6 故事)

- [ ] 充电宝 / 化妆镜 / 夹层 / 站台 / 筹码 / 跑鞋 6 个文件夹都在 `1-项目 Projects/IDB/` 下
- [ ] 跑鞋下 `_v1.1_backup / _v2.0_backup / _v3.1_backup / _v3.2_backup` 4 个子文件夹完整
- [ ] 站台有「站台完整故事」+「站台分场拍摄要点」(最完整故事的标志)
- [ ] 抽查 1 个故事的 13 份产物文件名都对得上母模板的 +01~+11 编号位

### 批 4 专项(校准基准集)

- [ ] `2-领域 Areas/IDB-IP/校准基准集-候选/` 下有 5 份跑鞋版本 + 1 份站台 = 6 份候选
- [ ] **原始位置(Projects/IDB/跑鞋/)的 4 个 backup 没被删**(是复制不是剪切)

### 批 3 专项(IDB IP)

- [ ] IDB世界观.md / lessons-IDB特定.md / memory-IDB特定.md 都在 `_canon/`
- [ ] CLAUDE-IDB.md / 创作工作流配置指南-IDB.md 等 7 份都在 `_admin/`
- [ ] `.claude/` 目录完整迁入 `_admin/_claude/`

---

## 6. 不要做的事(防错清单)

- ❌ **不要先删 `idb-marx/` 源目录**——验证完全通过前留底
- ❌ **不要在迁移途中修改任何文件内容**——只是搬运,内容不动(L-013)
- ❌ **不要用 macOS Finder 拖拽**(大文件夹拖拽容易丢文件)→ 用 `mv` 命令或 rsync
- ❌ **不要把 4.4 校准基准集做成软链接**——要的是独立复制,候选用,可改名,不影响 Projects 主线
- ❌ **不要忘了 `.claude/` 是隐藏目录**(Finder 默认看不到,容易漏)

---

## 7. 迁完后的 vault 检查(最终状态)

```
mnemosyne-vault/
├── 0-Home/                              (步骤后续设置)
├── 1-项目 Projects/
│   ├── IDB/
│   │   ├── 充电宝/ 化妆镜/ 夹层/ 站台/ 筹码/ 跑鞋/  (6 故事完整)
│   │   └── _IDB-在制总览.md             (Dataview · 后续设置)
│   ├── follow builders pipeline/        (你既有的 · 不动)
│   └── _跨故事-平台改造任务/
│       ├── TODO-IDB-评审委员会与校准基准集-v1.0.md
│       ├── TODO-银河遗纪-超canon拆分-v1.0.md
│       └── MIG-IDB-迁移映射方案-v1.0.md(本文件)
│
├── 2-领域 Areas/
│   ├── IDB-IP/
│   │   ├── _canon/                      (6 份)
│   │   ├── _admin/                      (7+ 份 + .claude/)
│   │   └── 校准基准集-候选/             (6 份候选 · 待评分锁定)
│   └── AI 工作流治理/
│       └── mnemosyne-vault-结构方案-v2.1.md
│
├── 3-资源 Resources/
│   ├── 平台层-方法论银行/                (8 份)
│   ├── 平台层-人才库/                    (6 份 · 含作家风格)
│   ├── 平台层-审稿系统/                  (3 份)
│   ├── 平台层-工作流文档/                (5 份 base + _claude模板 + _task模板 + _示例故事模板)
│   ├── Obsidian/                         (你既有的 · 不动)
│   └── LLM学习路线.md / CLAUDE.md       (你既有的 · 不动)
│
├── 4-归档 Archives/
│   ├── IDB-旧打包副本-2026-MM/
│   ├── IDB-历史移交包/
│   ├── IDB-旧打包/
│   ├── 平台改造-历史方案/                (v2.0)
│   ├── 模板-旧版人才库/                  (template 的 5 份)
│   ├── 方法论/                           (你既有的 · 不动)
│   └── BlinkLLMWiki-Release-v1.0/        (你既有的 · 不动)
│
├── 9-Inbox/                              (从既有 Inbox 改名)
│   └── AI Digest / AI Digest Items      (你既有的 · 不动)
│
├── _templates/                           (步骤后续设置)
├── _attachments/                         (Obsidian 自动)
│
└── 首页.md / CLAUDE.md / LLM学习路线.md  (这些散文件迁到 0-Home/ 在后续步骤)
```

---

## Changelog

- v1.0 · 2026-XX-XX · @marx · 初稿基线 · 基于用户 4 个决策(1-C / 2-`idb-流程/` / 3-C / 4-A)

---

## 相关笔记
- 上游：[[IDB世界观-主-v2.1]]
- 同级：[[接力文档-步骤5启动-2026-05-21]]、[[TODO-idb-marx源清理-2026-06-20]]
- 下游/衍生：[[mnemosyne-vault-结构方案-v2.0]]
- 引用术语：[[名词索引-IDB-v1.1]]
