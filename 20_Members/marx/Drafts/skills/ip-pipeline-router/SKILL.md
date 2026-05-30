---
name: ip-pipeline-router
description: 触发语 → IP × 故事 × phase × agent 的路由中枢(只读)。收到任意触发语时第一个被调用,负责定位"当前在哪个 IP 的哪个故事的哪个阶段",然后选对应的 ip-expert-* skill。本 skill 自己不写盘。
Platform: cross-platform
version: 0.1-draft
upstream:
  - "[[平台-档-2026-TRIG 触发语驱动协议]]"
  - "[[平台-档-2026-16STAGE 16 阶段流水线]]"
parent_proposal: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
placeholder_links: true
---

# ip-pipeline-router · 触发语路由中枢

## 0. 用途

把用户的自然语言触发语(如「杯水结构稿提交审稿」「让蓟泉跑责编」)解析成:
- **IP**:IDB | Mnemosyne
- **故事**:杯水 | 充电宝 | 化妆镜 | ...
- **Phase**:P1 规划 | P2 执行 | P3 审稿 | P4 视觉
- **路由到的 skill**:ip-expert-reviewer | ip-expert-writer | ip-expert-editor | ...

并**只读地**校验前置条件(state/current.md、产物文件存在性)。本 skill 本身**不产出任何文件**,只决定调谁。

## 1. 路由表

| 触发语关键词 | Phase | 路由到 | 必读前置 |
|---|---|---|---|
| `结构稿提交审稿` / `开始审稿` | P1 | ip-expert-reviewer | 树状图.md + 鱼骨图.md 存在 |
| `开始写作执行` / `跑写执` | P2 | ip-expert-writer | state.gate1 = "通过" |
| `进入责编` / `跑责编` | P3 | ip-expert-editor | 小说.md 存在 |
| `查 .* 状态` / `状态` | * | (本 skill 直接输出) | 只读 |

## 2. IP 判定优先级

1. 用户在触发语里显式指定 → 直接采用
2. 用户当前打开的笔记的路径含 `IDB-IP/` 或 `IDB/` → IDB
3. 用户当前打开的笔记的路径含 `Mnemosyne` → Mnemosyne
4. 都不匹配 → 反问用户

## 3. 故事判定优先级

1. 触发语里 `[故事名]` 或 「让 X 跑...」中的 X → 直接采用
2. 用户当前打开的笔记在 `1-项目 Projects/{IP}/{故事}/` 下 → 取 {故事}
3. 都不匹配 → 列出该 IP 下所有有 state/current.md 的故事让用户选

## 4. 状态查询输出格式

`查 [故事] 状态` 时,本 skill 输出:

```markdown
# {故事} 状态(只读快照,生成于 <时间>)

- IP:<IDB | Mnemosyne>
- 当前 stage:[N]
- 当前 phase:<P1 | P2 | P3 | P4>
- gate 历史:
  - gate 1(阶段 [5]):<通过 / 未跑 / 不通过>
  - gate 2(阶段 [12]):<...>
  - gate 3(阶段 [14]):<...>
- 已用专家(L-011):
  - 评论审稿大师 · stage 5 · 2026-05-27
  - 写作执行大师 · stage 6 · 2026-05-28
- 待办下一步(根据 stage):...
- .work/ 暂存文件数:<N>
```

## 5. 不做的事(边界)

- ❌ 本 skill **不调用任何 expert**,只决定**该调谁**
- ❌ 不写入 state/current.md(写由各 expert skill 通过 gate 后自己写)
- ❌ 不修改 used-experts.md(由 ip-experts-roster 写)
- ❌ 不解释专家职责(去读 `[[平台层-人才库]]`)

## Changelog
- v0.1-draft · 2026-05-27 · 起草
