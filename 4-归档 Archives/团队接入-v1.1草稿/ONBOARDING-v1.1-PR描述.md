---
date: 2026-05-25
type: pr-draft
status: ready-to-copy
tags:
  - pr-draft
  - onboarding
  - vault治理
related:
  - "[[ONBOARDING-v1.1]]"
  - "[[团队-Obsidian-Git-接入SOP]]"
---

# PR 草稿 · ONBOARDING.md v1.0 → v1.1

> [!tip] 用法
> 在 Obsidian 中**渲染模式**(右上角切到 reading view)打开本文件 →
> 鼠标移到下方代码块右上角 → 点 **Copy** 按钮 → 粘到 GitHub PR body 输入框即可。

---

## 🌿 建议分支名

```
feat/onboarding-v1.1
```

> SOP §5.1 规范要求 `{类型}/{你名}-{日期}`,严格版可用 `feat/onboarding-v1.1-marx`。你是 owner,简版直观即可。

---

## 🏷️ 建议 PR 标题(≤70 字)

```
docs(00_Team): 升级 ONBOARDING.md v1.0 → v1.1(对齐近期 5 项治理调整)
```

---

## 📝 PR Body(复制以下代码块整段)

````markdown
# PR 类型

- [ ] 📚 提交新的 team lesson
- [ ] 📝 修订已发布 lesson
- [x] 🔧 vault 治理 / 工作流改动
- [ ] 🎬 创作内容(具体 IP)
- [ ] 🐛 修笔记错误(typo / 链接断了 / frontmatter)
- [ ] 其他:

---

## 改了什么

把 `00_Team/Onboarding/ONBOARDING.md` 从 v1.0 升级到 v1.1,对齐 2026-05-22 → 05-25 期间上线的 5 项治理调整,新增 4 张速查卡 + 命名规范速查 + 团队 lessons 提交流程。

## 为什么

v1.0(2026-05-22)出版后一周内,vault 治理层连续上线 5 项重要变化,导致 v1.0 的接入指南出现 4 个 🔴 致命错误,新人按它走会直接踩坑:

1. **§1.4 登录方式**:只写了 API key,实际可走 Claude Team / Pro OAuth(无需任何 key)
2. **§2 clone URL**:`nbswgn100k-boop/company-brain` 已迁移到 `swgn100k/company-brain`,旧 URL 会 404
3. **§4.2 收工 push**:main 分支保护 + CODEOWNERS 上线后,直推会被服务端拒,必须 branch + PR
4. **§4.3 PARA 表**:完全缺少新上线的 `00_Team/` `10_Submissions/` `20_Members/` 三级写权目录
5. **全文**:命名规范(6 个实体前缀)上线后新人会随手污染 vault,但 v1.0 没提

## 影响范围

- **改动文件数**:1 个(`00_Team/Onboarding/ONBOARDING.md`)
- **影响哪些笔记**:仅本文件覆盖升级
- **影响哪些 IP**:无(纯治理文档)
- **是否涉及 wikilink 重命名 / 移动**:[ ] 是 / [x] 否
  - 文件名 + 路径完全不变(`00_Team/Onboarding/ONBOARDING.md`)
- **反向链接扫描结果**:**0 个活反向链接**(已用 6 种搜索方式确认:`[[*ONBOARDING*]]` / `[[*团队 Onboarding*]]` / `[[*团队接入*]]` / `[[*team-onboarding*]]` / `00_Team/Onboarding` 路径 / 纯文本提及。唯一提及是 `dangling-清理路线图-v1.2.md` L291 的叙述性回顾,非链接,无需处理)

## 主要变更明细(对比 v1.0)

| # | 节 | 动作 | 说明 |
|---|---|---|---|
| 1 | 顶部 | 新增 | 4 张速查卡(团队结构 / 写盘边界 / 命名规范 / PR 流程) |
| 2 | §0 | 改写 | 加 7 个一级目录速查 |
| 3 | §1.4 | **重写** | Claude 登录三选一(Team OAuth / Pro OAuth / API Key) |
| 4 | §1.7 | 新增 | GitHub PAT 前置步骤,链 SOP §1 |
| 5 | §2 | **修错** | clone URL → `swgn100k/company-brain` |
| 6 | §3.3 | 微调 | 测试 prompt 升级,验证 AI 是否读到写盘边界 |
| 7 | §4.2 | **重写** | "收工 push" → "切 branch + 开 PR" 5 步流程,链 SOP §5 |
| 8 | §4.3 | **重写** | PARA 表加 `00_Team` / `10_Submissions` / `20_Members` 三件套 + 写权列 |
| 9 | §4.5 | 新增 | 命名规范速查(6 前缀 + 60 秒检查清单) |
| 10 | §4.6 | 新增 | 团队 lessons 3 步提交速记 |
| 11 | §5 | 改写 | 四档写盘边界 callout(摘自 CLAUDE.md 头部) |
| 12 | §6 | 改写 | 自由写盘区改为 `20_Members/{你}/**`(原 `9-Inbox/` 已废) |
| 13 | §7 | 扩 | FAQ 加命名规范 / PR 报错 / 写盘边界三类 |
| 14 | §8 | 改写 | 必读清单加 `命名规范` + `团队-Obsidian-Git-接入SOP` + `GIT 工作流` |
| 15 | §9 | 改写 | Checklist 扩为 4 组(环境 / 配置 / Git 流程 / 认知)+ 首次 PR 里程碑(intro.md 按角色分到 `Writers/{你}/` 或 `Directors/{你}/`) |
| 16 | Changelog | 新增 | v1.1 升级条目 |

**净长度变化**:246 行 → 466 行(+89%),但删冗余加速查,**新人实际看的字数下降**(枢纽式定位,细节链出去给 SOP / GIT / 命名规范)。

## 自检

- [x] 不在 marx 明确禁动的目录(`.obsidian/`、`.claude/`、`.claudian/`、附件、`.canvas`、`.base`)
- [x] frontmatter 完整(`type` `status: active` `version: v1.1` `supersedes` `updated` 都补齐)
- [x] 与 `CLAUDE.md` §1 工作规范一致(全文用 wikilink、6 个实体前缀提及方式合规)
- [x] 没有破坏现有 wikilink 关系(0 backlink,Move 同名同路径,无副作用)
- [x] 大文件已走 Git LFS 或独立云存储(>50MB)— N/A,纯 markdown
- [x] CLAUDE.md §2.2 流程已走:草稿 → marx review → Move file → PR
- [x] 反向链接扫描:0 个活引用,Move 安全(详见上方影响范围)

## 给 reviewer 的话

@marx 这是你自己起的草稿,主要 3 个决策点需要你二次拍板:

1. **§1.4 Team 订阅价格** "$25/人/月起" 是 Claudian 给的数字,**实际 marx 你买的时候 Team plan 报价是多少?** 如果不符,merge 前改一下
2. **§9 首次里程碑** intro.md 必须按角色分到 `10_Submissions/{Writers,Directors}/{你}/intro.md`,这是 review 第二轮时你确认的,但实际部署后想想:5 编剧 + 5 导演 + 你 marx 自己,你是不是要单开一类(`10_Submissions/Admin/marx/` 或者直接在两类外)?
3. **顶部 v1.1 升级速记** 那段(老成员只看 5 节)是给现存 8 人的过渡说明,如果一个月后已无意义,可以在 v1.2 时删掉

review 流程:
- 已扫 backlink(0 个,Move 安全)
- 已改 frontmatter `status: active`(原草稿期是 `draft`)
- 待你 Move file 后 commit
````

---

## 🎯 操作顺序速记

| 步 | 动作 | 工具 |
|---|---|---|
| 1 | review 草稿(尤其 §1.4 价格 / §9 角色路径) | Obsidian 打开 [[ONBOARDING-v1.1]] |
| 2 | 切自己分支 | `Cmd+P` → "Obsidian Git: Create new branch" → `feat/onboarding-v1.1` |
| 3 | **Move file** 覆盖目标 | 右键 [[ONBOARDING-v1.1]] → Move file → `00_Team/Onboarding/ONBOARDING.md` → 确认覆盖 |
| 4 | commit | `Cmd+P` → "Obsidian Git: Commit" → 用上方"建议 PR 标题"作 commit message |
| 5 | push | `Cmd+P` → "Obsidian Git: Push"(首次会要 PAT) |
| 6 | 开 PR | GitHub web → Compare & pull request → 复制本文件的"PR Body"段 |
| 7 | self-merge(你 = CODEOWNERS) | 或自己 review 后 merge |

---

## 📁 完成后清理建议

PR merge 后,本 `20_Members/marx/Drafts/` 下两个文件已完成使命:

- [[ONBOARDING-v1.1]] — 已 Move 覆盖到 `00_Team/`,这里的原文件**已自动随 Move 消失**
- [[ONBOARDING-v1.1-PR描述]](本文件)— 可保留作历史档,或直接删除

> [!tip] 想保留作历史档?
> 移到 `20_Members/marx/Drafts/_done/ONBOARDING-v1.1-PR描述.md`,作为以后类似 PR 的模板参考。
