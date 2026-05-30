---
name: ip-experts-roster
description: 维护「同一故事内,每个专家最多用一次」的状态机(L-011 执行)。所有 ip-expert-* skill 启动时先 query,通过 gate 后才 append。state 文件落在 {故事}/state/used-experts.md(YAML frontmatter + Markdown 备注)。
Platform: cross-platform
version: 0.1-draft
upstream:
  - "[[评论审稿大师]] · L-011"
  - "[[IDB-方法论银行-MOC]] · 子代理纪律"
parent_proposal: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
placeholder_links: true
---

# ip-experts-roster · L-011 同故事不复用专家状态机

## 0. 用途

IDB-方法论银行-MOC 明文:"同一故事任何前阶段已用过的专家**不许复用**(L-011)。"
本 skill 是这条规则的**强制执行点**。

## 1. State 文件位置与格式

按 O3 = A,**YAML frontmatter on .md**:

```
1-项目 Projects/{IP}/{故事}/state/used-experts.md
```

**Schema**:

```markdown
---
story: <故事名>
ip: <IDB|Mnemosyne>
schema_version: 1
used:
  - expert: 评论审稿大师
    stage: 5
    skill: ip-expert-reviewer
    at: 2026-05-27T10:30:00Z
    work_file: ".work/{故事}-审稿-20260527-103000.md"
  - expert: 写作执行大师
    stage: 6
    skill: ip-expert-writer
    at: 2026-05-28T14:00:00Z
    work_file: ".work/{故事}写作执行文档-v1.md"
---

# {故事} 已用专家清单

(本文件由 ip-experts-roster skill 自动维护,人工编辑会被下次写入覆盖)

## 当前状态
- 已用专家数:2
- 距离全 6 大师上限:还剩 4

## 历史记录
| 时间 | 专家 | 阶段 | 触发的 skill | 产出文件 |
|---|---|---|---|---|
...
```

## 2. 操作 API

本 skill 暴露两个伪函数(Claudian 在对话内调用):

### 2.1 query(story, ip, expert) → "已用 | 未用"
- 启动时校验
- 已用即拒绝,报告"L-011 违规:{故事} × {expert} 已在 {时间} 用过"

### 2.2 append(story, ip, expert, stage, skill, work_file)
- **只在通过 gate 后调用**
- 把新一条追加到 frontmatter `used:` 数组
- 同时刷新 Markdown 部分的"当前状态"与"历史记录"

## 3. 与 ip-expert-* 的握手协议

```
ip-expert-X skill 启动
  ↓
[Step 1] query(story, ip, expert) → 已用?
  ├─ 已用 → 报告 "L-011 违规",停
  └─ 未用 → 继续
  ↓
[Step 2] 跑 ip-canon-lint 校验所有写入目标
  ↓
[Step 3] 加载 STANDARDS / NOVEL / MANUSCRIPTS 三层
  ↓
[Step 4] 产出到 {故事}/.work/
  ↓
[Step 5] 等用户「{故事}{阶段}通过」
  ↓
[Step 6] append(story, ip, expert, stage, skill, work_file)
  ↓
[Step 7] Move .work/* → {故事}/
  ↓
[Step 8] 更新 state/current.md 推进 stage
```

## 4. 维度扩展(作家组合)

`ip-expert-writer` 提到"作家组合也要 L-011"。本 skill 通过额外的 frontmatter 字段支持:

```yaml
used_writer_combos:
  - combo: ["杜鲁门·卡波蒂", "马克·吐温"]
    stage: 6
    at: 2026-05-28T14:00:00Z
```

ip-expert-writer 在选定作家组合后,既要追加 expert 维度,也要追加 combo 维度。

## 5. 风险 / 已知坑

- ⚠ 人工编辑 frontmatter 容易破坏 schema——本 skill 假设**任何 used-experts.md 的修改只能由本 skill 触发**;手改不在保证范围
- ⚠ 跨 IP 不强制:同一专家在 IDB 的 A 故事和 Mnemosyne 的 B 故事可以分别用——L-011 只管单故事

## Changelog
- v0.1-draft · 2026-05-27 · 起草
