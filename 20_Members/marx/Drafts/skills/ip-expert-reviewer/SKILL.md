---
name: ip-expert-reviewer
description: 跑 IDB 和银河遗纪 IP 的结构稿审稿,加载平台层「评论审稿大师」+「树状图+鱼骨图审稿标准 v1」,按 4 层 25 项满分门槛 + 6 层选择性门槛打分,产出审稿报告到 {故事}/.work/。触发关键词:「[故事名]结构稿提交审稿」「跑审稿大师」「[故事]开始审稿」。属于工作台 P1 阶段。
Platform: cross-platform
version: 0.1-draft
upstream:
  - "[[评论审稿大师]]"
  - "[[树状图+鱼骨图审稿标准-v1]]"
  - "[[故事结构稿自检表-v1]]"
parent_proposal: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
placeholder_links: true
---

# ip-expert-reviewer · 评论审稿大师 skill

## 0. 触发与目的

**触发语**(任一命中即激活本 skill):
- `[故事名]结构稿提交审稿`
- `跑审稿大师`
- `[故事名]开始审稿`

**目的**:对**已完成树状图 + 鱼骨图**的故事跑结构稿审稿,产出 4 层 25 项打分 + 6 层选择性意见,卡在 16STAGE 的 **gate 1**(阶段 [5])。

## 1. 加载顺序(按 Novel-OS 三层语言)

Claudian 收到触发语后,**必须按序 Read**,缺一不下笔:

### Layer 1 · STANDARDS(跨 IP 共享 · 只读)
```
[[3-资源 Resources/平台层-人才库/评论审稿大师]]
[[3-资源 Resources/平台层-审稿系统/树状图+鱼骨图审稿标准-v1]]
[[3-资源 Resources/平台层-审稿系统/故事结构稿自检表-v1]]
[[3-资源 Resources/平台层-方法论银行/审稿方法]]
```

### Layer 2 · NOVEL(IP canon · 只读)

按 `{IP}` 分流:
- 若 IP = IDB:
  ```
  [[2-领域 Areas/IDB-IP/canon/IDB世界观-主-v2.1]]
  [[2-领域 Areas/IDB-IP/canon/lessons-IDB特定]]
  [[2-领域 Areas/IDB-IP/canon/永久不解释清单-IDB-v1.1]]
  [[2-领域 Areas/IDB-IP/canon/名词索引-IDB-v1.1]]
  ```
- 若 IP = Mnemosyne:
  ```
  [[2-领域 Areas/Mnemosyne银河遗纪-IP/超canon/README]]
  [[2-领域 Areas/Mnemosyne银河遗纪-IP/方法论银行/跨纪元-创作lessons-v1.0]]
  [[2-领域 Areas/Mnemosyne银河遗纪-IP/方法论银行/银河遗纪-命名学-v1.2]]
  # 如果故事属某特定纪元,追加该纪元 _canon-X特定/* 全部
  ```

### Layer 3 · MANUSCRIPTS(本故事级 · 可读)
```
1-项目 Projects/{IP}/{故事}/{故事}树状图.md   # 必须存在
1-项目 Projects/{IP}/{故事}/{故事}鱼骨图.md   # 必须存在
1-项目 Projects/{IP}/{故事}/state/current.md  # 若存在,读当前阶段
```

## 2. 前置 gate(读 + 写 都要校验)

| 校验项 | 不通过的处置 |
|---|---|
| 树状图.md 存在 | 拒绝并报告"阶段 [3]/[4] 未完成" |
| 鱼骨图.md 存在 | 拒绝并报告"阶段 [4] 未完成" |
| `ip-canon-lint` 对所有写入目标返回 OK | 阻断写入 |
| `ip-experts-roster` 显示本故事**未用过**评论审稿大师(L-011) | 拒绝并报告"L-011 违规:同故事专家不复用" |

## 3. 产出

**写入路径**(经 ip-canon-lint 校验):
```
1-项目 Projects/{IP}/{故事}/.work/{故事}-审稿-{时间戳}.md
```

**产出文件结构**:
```markdown
---
date: <当前日期>
type: 审稿报告
stage: 5
gate: 1
expert: 评论审稿大师
story: <故事名>
ip: <IDB|Mnemosyne>
status: draft · 等 marx 决定通过/打回
---

# {故事}结构稿审稿 v1

## 一、4 层 25 项满分打分

| 层 | 项 | 满分 | 实得 | 备注 |
|---|---|---|---|---|
| L1 锚点 | ... | ... | ... | ... |
...(完整 25 项)

## 二、6 层选择性门槛意见

...(只在命中时填)

## 三、综合判定

- 总分:X / 100
- gate 1 判定:**通过 / 打回**
- 关键风险:
- 推荐下一步:

## 四、本次审稿采用的方法引用

(列出本次 Read 过的所有 STANDARDS / NOVEL 文档)
```

## 4. 通过 gate 1 之后

**Claudian 不自动 Move**——产出留在 `.work/`,等用户明确发出:
- `[故事]审稿通过` → marx 决定权;通过后 Claudian:
  1. 调 `ip-experts-roster` 追加 `{故事}` × 评论审稿大师
  2. 把 `.work/{故事}-审稿-{时间戳}.md` Move 到 `{故事}/{故事}审稿.md`
  3. 更新 `state/current.md` 把 stage 推到 [6],gate 1 标 "通过"

## 5. 风险 / 已知坑

- ⚠ Mnemosyne 现状是"审稿系统未独立实例化",本 skill 默认沿用平台 base 模板。Mnemosyne 第一次跑审稿时,可能要 marx 决定是否同步实例化 `MNM-审-2026-000.md`
- ⚠ 4 层 25 项里的具体打分细则可能随平台规范更新,本 skill 不固化分值,**每次都 re-Read** `[[树状图+鱼骨图审稿标准-v1]]`

## Changelog
- v0.1-draft · 2026-05-27 · 起草
