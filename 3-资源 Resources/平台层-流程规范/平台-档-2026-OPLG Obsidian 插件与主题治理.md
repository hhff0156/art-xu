---
文档编号: 平台-档-2026-OPLG
文档类型: 平台层 · 流程规范 · Obsidian 插件与主题治理
上游: "[[平台-档-2026-GIT 团队 Git 协作流程]]"
版本: v1.0
状态: v1.0 · 2026-05-24 落地
最后更新: 2026-05-24
maintainer: ["@marx"]
ACCESS LEVEL: PLATFORM
aliases: [OPLG, 插件治理, 平台-档-2026-OPLG]
tags: [obsidian, 插件, 主题, 治理, 平台规范]
---

# 平台-档-2026-OPLG · Obsidian 插件与主题治理

> 文档编号:平台-档-2026-OPLG
> 文档类型:平台层流程规范 · Obsidian 插件与主题治理
> ACCESS LEVEL:PLATFORM

---

## 0. 这份文档是什么

定义 **company-brain vault 的插件 / 主题 / CSS snippet 治理机制**:谁能装、装了入不入 git、版本谁来锁、装新插件怎么走流程。

> [!important] 核心原则
> 团队 vault 是**共享渲染环境**。一个人装错插件,可能导致其他人的 dataview 报错、笔记渲染异常。
> **所有共享插件经 marx 审核进 main**,本机临时插件不入 git。

---

## 1. 当前已批准的插件清单(v1.0 baseline)

### 1.1 Community Plugins(`.obsidian/community-plugins.json`)

```json
[
  "realclaudian",
  "obsidian-git"
]
```

| 插件 | 用途 | 批准日期 |
|---|---|---|
| `realclaudian` | Claudian Obsidian 集成 · 在 Obsidian 内调用 Claude / Claudian 工作流 | 2026-05-20 |
| `obsidian-git` | git 集成 · 团队同步、PR 工作流 | 2026-05-22 |

### 1.2 Core Plugins(Obsidian 内置)

启用的核心插件(摘要,完整状态见 `.obsidian/core-plugins.json`):

| 插件 | 状态 | 用途 |
|---|---|---|
| file-explorer | ✅ | 左侧文件树 |
| global-search | ✅ | 全局搜索 |
| switcher | ✅ | 快速切笔记 |
| graph | ✅ | 关系图谱 |
| backlink | ✅ | 反向链接面板(治理关键) |
| canvas | ✅ | 可视画布 |
| outgoing-link | ✅ | 出向链接 |
| tag-pane | ✅ | 标签面板 |
| properties | ✅ | frontmatter 编辑 |
| page-preview | ✅ | hover 预览 |
| templates | ✅ | 模板插入(配合 `_templates/`) |
| daily-notes | ✅ | 日记 |
| outline | ✅ | 大纲 |
| bookmarks | ✅ | 书签 |
| sync | ✅ | Obsidian 官方 sync(目前未付费,占位)|

### 1.3 主题 / Snippets

| 项 | 当前 | 说明 |
|---|---|---|
| `.obsidian/appearance.json` | `{}` 空 | 使用 Obsidian **默认主题** |
| `.obsidian/themes/` | 无 | 未启用任何社区主题 |
| `.obsidian/snippets/` | 无 | 暂无自定义 CSS snippet |

---

## 2. 团队同步模式(谁同步、谁不同步)

### 2.1 入 git(团队共享 → 所有人渲染一致)

| 路径 | 说明 |
|---|---|
| `.obsidian/community-plugins.json` | **白名单**:列谁是被批准的插件 |
| `.obsidian/core-plugins.json` | core 插件开关状态 |
| `.obsidian/app.json` | 应用级偏好 |
| `.obsidian/appearance.json` | 主题、字号 |
| `.obsidian/plugins/{plugin}/main.js` | 插件代码(锁版本) |
| `.obsidian/plugins/{plugin}/manifest.json` | 插件元数据 |
| `.obsidian/plugins/{plugin}/styles.css` | 插件样式 |
| `.obsidian/themes/` | 团队统一主题(若有) |
| `.obsidian/snippets/` | 团队统一 CSS snippet |

### 2.2 不入 git(per-machine,各自不同)

> 这些在 `.gitignore` 已配置

| 路径 | 不入原因 |
|---|---|
| `.obsidian/workspace.json` | 工作区布局,各人喜好不同 |
| `.obsidian/workspace-mobile.json` | 同上,移动端 |
| `.obsidian/graph.json` | 关系图配置,各人偏好 |
| `.obsidian/hotkeys.json` | 快捷键,各人偏好 |
| `.obsidian/plugins/*/data.json` | **插件设置**,关键差异:marx vs team member 的 obsidian-git 设置不同 |
| `.obsidian/cache` | 本地索引缓存 |
| `.obsidian/canvas.json` | canvas 偏好 |

---

## 3. 装新插件的流程(标准 SOP)

### 3.1 团队成员想装新插件

**不要直接装**。先走以下流程:

1. **提 Issue** · 用 `✨ 功能 / 流程改进` 模板(GitHub 仓库 `.github/ISSUE_TEMPLATE/feature.md`)
   - 说明:插件名、官网链接、要解决什么问题、有无替代方案、license 是否兼容
2. **marx 评估**:
   - ✅ 批准 → 跳到 3.2
   - ❌ 拒绝 → close issue,留作回顾
   - 🟡 让你先本机试用一周 → 提供试用反馈再决策
3. **决议入 vault**(由 marx 操作,见 §3.2)

### 3.2 marx 批准后的入仓步骤

1. 本机 Obsidian 装插件
2. 验证插件版本、确认没有反常行为
3. 开分支 `chore/plugin-{plugin-id}-v{version}`
4. 把以下文件加入 commit:
   - `.obsidian/community-plugins.json`(数组里加新条目)
   - `.obsidian/plugins/{plugin-id}/main.js`
   - `.obsidian/plugins/{plugin-id}/manifest.json`
   - `.obsidian/plugins/{plugin-id}/styles.css`(若有)
5. 开 PR,标题:`chore(plugin): 接入 {plugin-id} v{version} · 用于 xxx`
6. PR 描述里附 §3.1 Issue 编号
7. merge 后,通知团队:**重启 Obsidian 加载新插件**

### 3.3 团队成员同步操作(marx merge 后)

```bash
git checkout main
git pull origin main
# 重启 Obsidian
```

启动时 Obsidian 会自动加载新插件,无需手动装。

---

## 4. 移除 / 升级插件

### 4.1 升级(同名插件,新版本)

走 §3.2,commit message 用 `chore(plugin): 升级 {plugin-id} v{old} → v{new}`,在 PR 描述里说明:
- changelog 关键变化
- 是否需要清空缓存 / 数据迁移
- 回滚方法

### 4.2 移除(不再用某插件)

1. marx 评估:有人还在用吗?功能是否被替代?
2. 开分支 `chore/plugin-remove-{plugin-id}`
3. 改动:
   - `.obsidian/community-plugins.json` 数组里**删**该条目
   - `.obsidian/plugins/{plugin-id}/` 目录**整个删除**
4. 开 PR,描述里说明被替代方案 / 退役理由

---

## 5. 主题 / Snippet 治理

### 5.1 启用社区主题

- 改 `.obsidian/appearance.json` 增加 `"cssTheme": "主题名"`
- 装主题文件到 `.obsidian/themes/{主题名}/theme.css`
- 提 PR 入 main

### 5.2 自定义 CSS Snippet

- 放到 `.obsidian/snippets/{snippet 名}.css`
- 在 `.obsidian/appearance.json` `"enabledCssSnippets"` 数组里加 snippet 名
- 提 PR 入 main

---

## 6. 常见情景应对

| 情景 | 决策 | 备注 |
|---|---|---|
| 阿丁想装 Dataview | 走 §3.1 流程提 issue | 高概率批,因为团队 lessons _索引 已规划用 dataview |
| 阿星本机装了 Templater 没提 issue | 他自己用没问题,但**不要 commit 进 vault**;`data.json` 已 ignore | 等他真要用到团队共享 template 再走流程 |
| marx 想试个实验性插件 | marx 本机直接装,**不 commit** | 试到稳定再走 §3 入仓 |
| 某插件在阿丁机器上报错 | 先 `git pull` 确认是不是版本不同步导致 | 不同步 → 重启 Obsidian;同步了还报错 → 提 bug issue |
| 想用最新 v2.x 的 obsidian-git,目前是 v2.38.3 | 走 §4.1 升级流程 | 不要本机手动升级,会和 git 里版本冲突 |

---

## 7. 与其他治理文档的关系

```
平台-档-2026-OPLG(本文)         ← 插件 / 主题 / Snippet 治理
        ↓ 装好的插件,数据怎么共享
平台-档-2026-GIT                 ← Git 同步机制
        ↓ 哪些插件配置不能进 git
平台-档-2026-SEC                 ← 凭据 / 敏感内容拦截
```

---

## 8. 版本记录

| 版本 | 日期 | 改动 | 维护人 |
|---|---|---|---|
| v1.0 | 2026-05-24 | 落地版,baseline 含 realclaudian + obsidian-git | @marx |

---

## 🔗 关联

- [[平台-档-2026-GIT 团队 Git 协作流程]]
- [[平台-档-2026-SEC 敏感内容治理]]
- [[团队-Obsidian-Git-接入SOP]]
- `.obsidian/community-plugins.json` 文件本体
- [[CLAUDE]] §2.1 隐藏目录规则
