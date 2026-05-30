---
name: ip-expert-writer
description: 跑 IDB 和银河遗纪 IP 的写作执行阶段,加载平台层「写作执行大师」+「作家风格大师」(只读引用),产出写作执行文档(作家组合 + 写作思路)到 {故事}/.work/。前置:gate 1 必须已通过。触发关键词:「[故事名]开始写作执行」「跑写作执行大师」。属于工作台 P2 阶段。
Platform: cross-platform
version: 0.1-draft
upstream:
  - "[[写作执行大师]]"
  - "[[作家风格大师]]"
parent_proposal: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
placeholder_links: true
---

# ip-expert-writer · 写作执行大师 skill

## 0. 触发与目的

**触发语**:
- `[故事名]开始写作执行`
- `跑写作执行大师`
- `[故事名]进入阶段 [6]`

**目的**:在 gate 1 通过的基础上,产出**写作执行文档**(确定作家组合 + 写作思路),作为后续阶段 [7] 小说创作的方向锚。

## 1. 加载顺序

### Layer 1 · STANDARDS
```
[[3-资源 Resources/平台层-人才库/写作执行大师]]
[[3-资源 Resources/平台层-人才库/作家风格大师]]   # 只读,本 skill 不调用
[[3-资源 Resources/平台层-方法论银行/人物方法]]
[[3-资源 Resources/平台层-方法论银行/冲突方法]]
[[3-资源 Resources/平台层-方法论银行/结构方法]]
```

### Layer 2 · NOVEL
- IDB:同 ip-expert-reviewer Layer 2 IDB 清单
- Mnemosyne:同 ip-expert-reviewer Layer 2 Mnemosyne 清单
- **额外必读**:`[[作者品味-跨IP]]`(改写习惯 / 留白 > 解释 / 身体先于意识)

### Layer 3 · MANUSCRIPTS
```
1-项目 Projects/{IP}/{故事}/{故事}树状图.md
1-项目 Projects/{IP}/{故事}/{故事}鱼骨图.md
1-项目 Projects/{IP}/{故事}/{故事}审稿.md          # 必须存在(gate 1 通过的产物)
1-项目 Projects/{IP}/{故事}/state/current.md
```

## 2. 前置 gate

| 校验项 | 不通过的处置 |
|---|---|
| `state/current.md` 显示 gate 1 已通过 | 拒绝并报告"gate 1 未过,不许进 [6]" |
| `{故事}审稿.md` 存在 | 拒绝并报告"审稿产物缺失" |
| `ip-experts-roster` L-011 校验 | 拒绝并报告 |
| `ip-canon-lint` 写入目标 OK | 阻断 |

## 3. 产出

**写入路径**:
```
1-项目 Projects/{IP}/{故事}/.work/{故事}写作执行文档-{版本}.md
```

**文件结构**:
```markdown
---
date: <当前日期>
type: 写作执行文档
stage: 6
expert: 写作执行大师
story: <故事名>
ip: <IDB|Mnemosyne>
status: draft
---

# {故事}写作执行文档 v1

## 一、作家组合(候选 3-5 位,等 marx 拍板)

| 候选 | 风格特征 | 适配本故事的理由 | 风险 |
|---|---|---|---|
...

## 二、写作思路

- 视角策略:
- 节奏锚点:
- 关键场景着色:
- 与 canon 的合规性核对:

## 三、本次执行采用的方法引用
```

## 4. 写执轻 gate(参 [[16STAGE-微调提案-20260526]])

[6]→[7] 之间存在一个**软 gate**(16STAGE 微调提案中提出):
- 写执文档定方向错了,[7] 小说要跑 5-10 万字才被 [8] 评论家发现
- 本 skill 产出后**先停**,等用户「[故事]写执通过」才推进到 [7]

## 5. 风险

- ⚠ 作家组合 L-011:同一故事**不允许复用之前用过的作家组合**——本 skill 跑 `ip-experts-roster` 校验作家维度(独立于专家维度)
- ⚠ Mnemosyne 跨纪元故事的写执,作者品味要叠加纪元美学约束,**比 IDB 复杂**;Mnemosyne 第一次跑时建议 marx 在场

## Changelog
- v0.1-draft · 2026-05-27 · 起草
