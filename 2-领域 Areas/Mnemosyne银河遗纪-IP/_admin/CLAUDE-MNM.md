---
编号: MNM-档-2026-CLD
类型: 配置
子类型描述: Claude Code / Claudian Mnemosyne IP 主配置
上游: "[[Mnemosyne-银河遗纪/README|MNM-档-2026-000 项目根 README]]"
配套:
  - "[[跨纪元-创作lessons-v1.0]]"
  - "[[作者品味-跨IP]]"
tags:
  - mnemosyne
  - mnemosyne/配置
  - mnemosyne/claude
ACCESS_LEVEL: CREATOR
生效时间: 宇宙纪元 001
---

# Project: Mnemosyne · 银河遗纪

5 个纪元跨亿万年的科幻 IP · 副轨(≤ 25 分钟 · 市场验证)+ 正片(~ 90 分钟 · 副轨通过后启动)双轨长篇结构。

> 文档编号:MNM-档-2026-CLD
> 文档类型:Mnemosyne IP 级 Claude 工作指令(活文档)
> 上游:`银河遗纪-超世界观.md`(待建)· `Mnemosyne-银河遗纪/README.md` · [[mnemosyne-vault-结构方案-v2.1]]
> 配套:`task/lessons.md` · `task/memory.md` · `银河遗纪-跨纪元lessons.md` · `lessons-[纪元]特定.md` · `作者品味-跨IP.md`
> ACCESS LEVEL:CREATOR

---

## 0. Claude.ai 项目语境使用须知

本项目与 IDB **平行 IP**,共享平台资产(方法论银行 / 人才库 / 审稿系统 / 16 阶段流水线 / 审美 DNA),不共享世界观与具体设定。

参照 [[CLAUDE-IDB|CLAUDE-IDB §0]] 同形使用须知:
- `.claude/commands/*.md` = 触发语剧本,触发命中时必须先 Read 再逐项执行
- `.claude/settings.md` = 自检硬法律
- PostWrite 自检 = 每次 Write/Edit 后强制清单
- **零号入口**:Claude.ai project 里应把 `CLAUDE-MNM.md` + `银河遗纪-超世界观.md`(待建)+ `Mnemosyne-银河遗纪/README.md` + `银河遗纪-跨纪元lessons.md` + `作者品味-跨IP.md` 五份核心文档**显式上传到 project knowledge**

---

## Creative Stack

- 世界观源:**`银河遗纪-超世界观.md`**(待建 · 跨纪元基础设定 · 永不改动)+ **`[纪元]世界观-切片.md`**(待建 · 本纪元独有)
- 母模板:**通用树状图(Mnemosyne)** + **通用鱼骨图-短篇(副轨)** + **通用鱼骨图-长篇(正片 · 新模板)**(全部待建)
- 方法论银行:[[平台层-方法论银行]]
- 审稿系统:[[平台层-审稿系统]]
- 人才库:[[平台层-人才库]]
- 单故事产物:14 份标准文档 / 编号块 `MNM-档-2026-[N×100+101 ~ +140]`(40 位 · 副轨 20 + 正片 20)
- 单集时长:副轨 ≤ 25 分钟 · 正片 ~ 90 分钟
- 触发语驱动:严禁自我触发 · 沿用 [[平台-档-2026-TRIG 触发语驱动协议|TRIG]] v1.1

## Development Workflow

任何"创作类"动作前,按这个顺序读,缺一不可。读完才允许下笔:

```
# 1. 世界观锚点(每次开工第一步)
Read 银河遗纪-超世界观.md            # 跨纪元基础设定(待建 · MVP 阶段先 Skip)
Read [纪元]世界观-切片.md            # 本纪元独有(待建 · 同上)

# 2. 教训外挂 + 审美 DNA(避免重犯 L-001 ~ 最新L编号 · 五份必读)
Read task/lessons.md                  # 项目级日志(v0.1 空壳)
Read task/memory.md                   # 项目级备忘(v0.1 占位)
Read 银河遗纪-跨纪元lessons.md        # Mnemosyne IP 跨纪元 lessons 主库(v0.1 空壳)
Read lessons-[纪元]特定.md            # 本纪元 lessons(v0.1 空壳 ×5 纪元)
Read 作者品味-跨IP.md                 # 跨 IP 审美 DNA(身体先于意识 / 留白>解释 / 改写习惯)

# 3. 流水线定位(确认在十六阶段的哪一阶段)
Read [[平台-档-2026-16STAGE 16 阶段流水线|16STAGE]]
Read Mnemosyne-银河遗纪/README.md §2

# 4. 阶段交付物(按本阶段索取最新版)
Read 剧/[纪元]/[剧名]/[剧名][对应文档].md

# 5. 写副轨/正片前升级:十五/二十一文件预读(L-038)
   副轨:全局 5 份 + 单故事 10 份 = 15 份
   正片:全局 5 份 + 副轨遗产 6 份 + 单故事 10 份 = 21 份
   gate 1(结构稿审稿)· gate 2(小说定稿评分 · 5DIM-小说版)· gate 3(剧本定稿评分 · 5DIM-剧本版)
```

每完成一份产物,必须过对应 gate 才能进下一阶段:

| 阶段 | 入口 gate | 出口 gate |
| --- | --- | --- |
| 鱼骨图 → 小说创作 | **gate 1 · 结构稿审稿** | 满分通过 |
| 小说 → 视觉风格 | **gate 2 · 小说定稿评分**(5DIM-小说版 · Mnemosyne 阈值待 marx 拍板) | 综合 ≥ 8.0(待定) |
| 评论审稿(软 gate) | 评论家审 写执 + 小说 · 三选一判定 | "通过"→ 进 gate 2;"退回"→ 小循环 +1 |
| 剧本 → 分集分场 | **gate 3 · 剧本定稿评分**(5DIM-剧本版 · 待 marx 拍板) | 综合 ≥ 8.0(待定) |
| 副轨 → 正片晋升(IP-specific) | **副轨发布 + 市场验证** | 通过 → 启动正片;否决 → 归档 |

## Plan Mode Is the Default

对任何"动笔写文件 / 跨阶段提案 / 替用户拍板"的动作:**默认进 Plan Mode**,先列出文件清单 + 预期变更,得到一句明确确认后再执行。参照 [[CLAUDE-IDB|CLAUDE-IDB §Plan Mode]] 同形。

## Conventions

- 每阶段动笔前必须 Read 所有上游已锁文档,显式引用已锁项(L-008 / L-009 上游继承)
- 用户没明确"采用"的方法论,绝不写"我已经用了 X"
- 任何"破坏性"操作执行前必须先得到明确确认
- 默认中文回复,命名 / 编号块 / 文件路径保持英文或既定中文

## Project Lessons

> 命令式硬规则。一行一条。新 L / P 条目细则见 `银河遗纪-跨纪元lessons.md`(跨纪元主体)+ `lessons-[纪元]特定.md`(本纪元)+ `task/lessons.md`(项目级日志)。本节只放"高频踩雷 + 最高优先级铁律"提要。

- **永远** 先 Read `银河遗纪-超世界观.md`(待建)再动笔
- **永远** 在开新对话第一时间读完五份必读:`task/lessons.md` / `task/memory.md` / `银河遗纪-跨纪元lessons.md` / `lessons-[纪元]特定.md` / `作者品味-跨IP.md`
- **永远** 把"跨纪元因果链"当作锁项 · 修改超 canon = 重大版本(走 [[4-归档 Archives/平台改造-已完成/TODO-银河遗纪-超canon拆分-v1.0]] 阶段 5.2)
- **永远** 把 Mnemosyne 跨纪元一致性当作 PROJECT LAW
- **永远** 在跨纪元创作时显式标"上游引用:超 canon ___ / 纪元 canon ___"
- **禁止** 把 IDB 的题材特定品味(都市女性议题 / 不可再遇 / 等不忙了)套到 Mnemosyne
- **禁止** 让纪元特定 canon 覆盖超 canon 已锁项
- **禁止** 在副轨未通过市场验证 gate 前启动正片
- **禁止** 用模糊语气写规则 — 只写"永远 / 必须 / 禁止"

## Three Principles

1. **跨纪元一致性(Cross-Era Coherence)** — 5 纪元因果链是 IP 灵魂。任何单纪元改动都要回到"这一改在 5 纪元链上的位置"问一遍
2. **副轨小步验证(Iterative Pilots)** — 正片必须从副轨长出 · 禁止直接跳到正片
3. **超 canon 不可贬值(Super Canon Sanctity)** — 超 canon 任何条款被违反 = 立即停笔,不接受任何"创作自由度"理由

---

## §路径对照表(2026-05-24 初版)

> [!info] 残留壳哲学
> 正文 inline code / code block / 表格内的"短路径"形式由本表映射到现行 vault 实测路径。参照 [[CLAUDE-IDB|CLAUDE-IDB §路径对照表]] 同源哲学。

| 短路径(正文出现) | 现行 vault 实测路径 | 状态 |
|---|---|---|
| `银河遗纪-超世界观.md` | [[银河遗纪-超世界观\|2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/银河遗纪-超世界观-v1.1]] | ✅ 占位已就位(2026-05-24 TODO §2.1) |
| `银河遗纪-纪元因果链.md` | [[银河遗纪-纪元因果链\|2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/跨纪元-纪元因果链-v1.0]] | ✅ 占位已就位(同上) |
| `永久不解释清单-超级版.md` | [[永久不解释清单-超级版\|2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/永久不解释清单-超级版-v1.1]] | ✅ 占位已就位(同上) |
| `银河遗纪-跨纪元名词索引.md` | [[银河遗纪-跨纪元名词索引\|2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/跨纪元-名词索引-v1.0]] | ✅ 占位已就位(同上) |
| `银河遗纪-命名学-v1.2.md` | [[银河遗纪-命名学-v1.2\|2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/银河遗纪-命名学-v1.2]] | ✅ 占位已就位(同上 · 内容待 marx 迁入) |
| `[纪元]-世界观切片-v1.1.md` | `2-领域 Areas/Mnemosyne银河遗纪-IP/纪元-[纪元]纪/_canon-[纪元]纪特定/[纪元]纪-世界观切片-v1.1.md` | ✅ 5 份 v1.1 已就位(2026-05-24) |
| `银河遗纪-跨纪元lessons.md` | [[跨纪元-创作lessons-v1.0\|2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/跨纪元-创作lessons-v1.0]] | ✅ v1.0 实质内容已就位 |
| `跨纪元-史内训诫-v1.0.md` 🆕 | [[跨纪元-史内训诫-v1.0\|2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/跨纪元-史内训诫-v1.0]] | ✅ v1.0(in-world 层 · lessons 二分新增) |
| `创作lessons-[纪元]纪特定-v1.0.md` | `2-领域 Areas/Mnemosyne银河遗纪-IP/纪元-[纪元]纪/_canon-[纪元]纪特定/创作lessons-[纪元]纪特定-v1.0.md` | ✅ 5 份已就位(meta 层) |
| `史内训诫-[纪元]纪特定-v1.0.md` 🆕 | `2-领域 Areas/Mnemosyne银河遗纪-IP/纪元-[纪元]纪/_canon-[纪元]纪特定/史内训诫-[纪元]纪特定-v1.0.md` | ✅ 5 份已就位(in-world 层) |
| `task/lessons.md` | `1-项目 Projects/Mnemosyne-银河遗纪/task/lessons.md` | ✅ 空壳已就位 |
| `task/memory.md` | [[Mnemosyne-银河遗纪/task/memory\|1-项目 Projects/Mnemosyne-银河遗纪/task/memory]] | ✅ v0.1 占位 |
| `作者品味-跨IP.md` | [[作者品味-跨IP\|2-领域 Areas/创作管线方法论/作者品味-跨IP]] | ✅ |
| `Mnemosyne-银河遗纪/README.md` | [[Mnemosyne-银河遗纪/README\|1-项目 Projects/Mnemosyne-银河遗纪/README]] | ✅ v0.1 骨架 |
| `CLAUDE-MNM.md` | `2-领域 Areas/Mnemosyne银河遗纪-IP/_admin/CLAUDE-MNM.md`(即本文件) | ✅ |
| `mnemosyne-vault-结构方案-v2.1.md` | [[mnemosyne-vault-结构方案-v2.1\|2-领域 Areas/AI 工作流治理/mnemosyne-vault-结构方案-v2.1]] | ✅ |
| `平台层-方法论银行` | [[平台层-方法论银行]] | ✅ |
| `平台层-人才库` | [[平台层-人才库]] | ✅ |
| `平台层-审稿系统` | [[平台层-审稿系统]] | ✅ |
| `16STAGE / 3GATE / TRIG` | [[平台-档-2026-16STAGE 16 阶段流水线\|16STAGE]] / [[平台-档-2026-3GATE 三 PROJECT LAW gate 标准\|3GATE]] / [[平台-档-2026-TRIG 触发语驱动协议\|TRIG]] | ✅ |

> **gap 全清单**(2026-05-24 update · 第 2 轮重组后):
> - ~~**超 canon 5 份占位**~~ · ✅ **2026-05-24 已完成容器 + v1.x 实质 canon 落地**(详见 [[Mnemosyne银河遗纪-IP/超canon/README|超canon README]])
> - ~~**5 个纪元 canon 切片各 3 份**~~ · ✅ **2026-05-24 已完成**(世界观切片-v1.1 + 创作lessons-v1.0 + 史内训诫-v1.0,各 5 份 = 15 份)
> - **5 个纪元 admin** · 等各纪元首部副轨上线时按需建
> - **CLAUDE-MNM 触发语剧本 `.claude/commands/*.md`** · 等 Mnemosyne 第一部启动时按 [[CLAUDE-IDB]] 同形建
> - **2026-05-24 重组归档**:5 纪元 lessons 空壳 + 超canon 无版本号占位共 11 份 → [[4-归档 Archives/Mnemosyne-双轨清理-2026-05-24/README|Mnemosyne-双轨清理-2026-05-24]];本次拆分 TODO → [[4-归档 Archives/平台改造-已完成/TODO-银河遗纪-超canon拆分-v1.0|平台改造-已完成]]

---

> 文档编号:MNM-档-2026-CLD
> 状态:v0.1 MVP · 2026-05-24 落地
> **Mnemosyne。**
