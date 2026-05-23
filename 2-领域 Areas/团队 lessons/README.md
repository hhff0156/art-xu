---
tags: [团队lessons, 体系说明, MOC]
type: README
created: 2026-05-23
maintainer: ["@marx"]
ACCESS LEVEL: TEAM
---

# 📚 团队 lessons 体系

> **这是什么**:AI 电影创作流程中,各环节积累的可复用经验教训。
> **谁来用**:全员可读,全员可提交,**marx 审核 + 撤销**。

---

## 🆚 与现有 lessons 的区别

vault 已有 3 种 lessons,各司其职,**不要混**:

| 类型 | 位置 | 性质 | 谁维护 |
|------|------|------|--------|
| **平台层全局 lessons** | `3-资源 Resources/平台层-lessons-全局/` | 技术 / 工作流类(LES-OBS / LES-DUO / LES-DAN) | marx + Claude |
| **IP 级 lessons** | `2-领域 Areas/{IP}-IP/_canon/lessons-{IP}特定/` | 某个 IP 内部经验 | IP Lore Master |
| **项目级 lessons** | `1-项目 Projects/{IP}/task/lessons` | 单个故事 / 项目踩坑 | 项目执行人 |
| **团队 lessons(本目录)** | `2-领域 Areas/团队 lessons/` | **创作环节经验**(按 13STAGE 分类) | 全员提交 / marx 审核 |

> [!important] 本目录的核心定位
> 是创作流程中具体环节的可复用经验,**按 13 阶段流水线分类**。
> 跟"技术 lessons"的本质区别:这里关心的是**怎么把故事讲好**,不是"工具怎么用"。

---

## 📂 目录结构

```
团队 lessons/
├── README.md          ← 你在这
├── _索引.md           ← Dataview 自动聚合(待审 / 已发布 / 撤销 / 按阶段)
├── _模板/lesson-模板.md  ← 提交时复制此文件
├── 待审核/             ← members 提交位置
├── 已发布/             ← marx merge 后归位
└── 已撤销/             ← marx 撤销后归档(保留可追溯)
```

---

## 🎯 13STAGE 阶段标签(frontmatter `阶段` 字段)

完整定义见 [[平台-档-2026-13STAGE 13 阶段流水线|13STAGE]]。lesson 必须选一:

| 标签          | 阶段              | 典型 lesson        |
| ----------- | --------------- | ---------------- |
| `1-新开故事`    | 新开故事            | 立项时哪些信息必须先 clamp |
| `2-树状图`     | 树状图             | 树状图爆枝 / 主线漂移规律   |
| `3-方法论筛选`   | 方法论筛选           | 哪些方法论组合容易冲突      |
| `4-鱼骨图`     | 鱼骨图             | 鱼骨支线哪些值得保留       |
| `5-结构稿审稿`   | ★ 结构稿审稿 gate    | 自检表盲区 / 常被卡的硬伤   |
| `6-写作执行`    | 写作执行            | 作家上岗时常踩的坑        |
| `7-评论审稿`    | 评论审稿            | 评论家选错导致的方向偏移     |
| `8-视觉风格`    | 视觉风格            | 风格收敛失败模式         |
| `9-角色关系图`   | 角色关系图           | 角色关系图常见漏画        |
| `10-故事线`    | 故事线(时间线)        | 时间线 bug / 跨章节失忆  |
| `11-剧本`     | 剧本              | 剧本预读不全的代价        |
| `12-分镜表+小说` | 分镜表 + 小说        | 笔法 / 节奏失控        |
| `13-责编评分`   | ★★ 责编多维度评分 gate | 退回重写的高频原因        |
| `跨阶段`       | 跨阶段 / 元         | 不属于单一阶段的复合经验     |

---

## 🔄 工作流

### 提交一条 lesson(members)

```
1. Obsidian Git 自动 pull(或手动 pull)拿到最新 main
2. 切到自己的 branch:lesson/{你的名}-{日期}
   (Obsidian Git 插件 → Create new branch)
3. 复制 _模板/lesson-模板.md 到 待审核/ 下
   命名:{阶段编号}-{简短主题}-{你名}.md
   例:6-作家漂移-zhang.md
4. 填完保存,Obsidian Git 自动 commit + push
5. 去 GitHub 开 PR(标题:[lesson] 简短主题)
   → CODEOWNERS 自动 @marx
6. 等待审核(2-3 工作日内)
```

### 审核(marx)

```
1. GitHub 通知 PR → 看 diff
2. 走「审核记录」5 项 checklist
3a. 通过 → merge PR
    (可选)本地 mv 待审核/X → 已发布/X,push commit
3b. 拒绝 → close PR,留 review_note 说明原因
```

### 撤销已发布 lesson(marx)

```
1. 本地:mv 已发布/X.md → 已撤销/X.md
2. 修改 frontmatter:status: 已撤销,review_note 写撤销原因
3. git add + commit:"revoke lesson: ..."
4. git push
```

> [!warning] 撤销 ≠ 删除
> 已撤销的 lesson 保留在「已撤销/」目录 + Git 历史里。
> 这样未来 review 可追溯,避免争议。

---

## 🚨 内容规范

### 必填字段
- `status` · `阶段` · `submitter` · `submit_date` · `severity`

### 必有章节
- TL;DR 一句话
- 背景 / 现象 / 根因 / 解法 / 适用边界 / 给未来自己的话

### 反模式黑名单
- ❌ 只描述现象,不挖根因
- ❌ 给"经验"但没说什么时候**不**适用
- ❌ 跟现有 lesson 重复(提交前先搜)
- ❌ 用 AI 生成但没经过真实践验证
- ❌ 把单次踩坑写成普适规律(severity 过高)

---

## 🔗 关联

- 平台流水线规范:[[平台-档-2026-13STAGE 13 阶段流水线|13STAGE]]
- 平台全局 lessons:[[平台层-lessons-全局]]
- 团队接入 SOP:[[团队-Obsidian-Git-接入SOP]]
- 索引:[[_索引]]
