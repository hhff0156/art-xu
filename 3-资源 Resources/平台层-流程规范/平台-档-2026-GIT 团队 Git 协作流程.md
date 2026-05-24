---
文档编号: 平台-档-2026-GIT
文档类型: 平台层 · 流程规范 · 团队 Git 协作流程
上游: "[[平台-档-2026-16STAGE 16 阶段流水线]]"
版本: v1.1
状态: v1.1 · 2026-05-24 升级 · 对齐 13STAGE→16STAGE / 2GATE→3GATE 平台层升级
最后更新: 2026-05-24
maintainer: ["@marx"]
ACCESS LEVEL: PLATFORM
aliases: [GIT, Git 工作流, 团队协作流程, 平台-档-2026-GIT]
tags: [团队协作, git, workflow, 平台规范]
---

# 平台-档-2026-GIT · 团队 Git 协作流程

> 文档编号:平台-档-2026-GIT
> 文档类型:平台层流程规范 · 团队 Git 协作流程
> ACCESS LEVEL:PLATFORM

---

## 0. 这份文档是什么

定义 **company-brain vault** 的团队 Git 协作流程:每个成员如何提交内容、PR 由谁审、main 分支如何保护、应急情况怎么处理。

> [!important] 一句话铁律
> **永远不要直接 push 到 main。所有改动都走自己的分支 + PR + review。**
> 服务端有 ruleset 强制拦截,即使你忘了也 push 不上去。

---

## 1. 适用对象与权限矩阵

| 角色 | GitHub 用户名 | 仓库权限 | 能不能直接 push main | 适用此文档 |
|---|---|---|---|---|
| Vault Owner | `@nbswgn100k-boop`(marx) | admin | ✅(bypass) | 应急时直接 push;日常仍建议走 PR |
| Member | `@dingan323424-dev` | write | ❌(被 ruleset 拒) | ✅ 必读 |
| Member | `@xingyuwu717` | write | ❌(被 ruleset 拒) | ✅ 必读 |
| 后续 member | (未来加入) | write(org base 默认) | ❌ | ✅ 必读 |

---

## 2. 整体工作流总览

```
[本机 vault]
    ↓ 1. git checkout main && git pull       ← 同步最新
    ↓ 2. git checkout -b feat/xxx            ← 开自己的分支
    ↓ 3. 在 Obsidian 里写笔记 / 改文件
    ↓ 4. git add . && git commit -m "..."    ← 本地提交
    ↓ 5. git push -u origin feat/xxx         ← 推自己的分支
       ↓
[GitHub 远程]
    ↓ 6. 开 PR:feat/xxx → main
    ↓ 7. CODEOWNERS 自动 request review:
       ├─ 改 IDB/、银河遗纪/、IDB-IP/(非 _canon、_admin) → request 对方 member
       └─ 改其他路径 → request marx
    ↓ 8. 通过 review(对方批准 或 marx 批准)
    ↓ 9. Merge to main
       ↓
[本机 vault]
    ↓ 10. git checkout main && git pull      ← 拉回合并后的 main
    ↓ 11. git branch -d feat/xxx             ← 清掉本地分支
```

---

## 3. 一次性环境配置(每台机器只做一次)

### 3.1 克隆仓库

```bash
git clone https://github.com/swgn100k/company-brain.git "Company Brain"
cd "Company Brain"
```

### 3.2 在 Obsidian 里打开 vault

`File → Open vault → Open folder as vault → 选 "Company Brain"`

### 3.3 配置 git 身份

```bash
git config user.name "Your Name"           # 改成自己的名字
git config user.email "you@example.com"    # 改成自己邮箱(最好跟 GitHub 一致)
```

### 3.4 配置 GitHub 认证(三选一)

| 方式 | 适用 | 优劣 |
|---|---|---|
| **HTTPS + Personal Access Token** | 不熟命令行的同事(推荐入门) | 简单;token 要妥善保管 |
| **HTTPS + GitHub CLI** (`gh auth login`) | 想要自动续签 | 一次配置长期免输密码 |
| **SSH key** | 老牌 git 用户 | 安全;首次配置稍复杂 |

GitHub CLI 推荐流程:
```bash
brew install gh           # 装 GitHub CLI
gh auth login             # 跟随提示,选 HTTPS + Login with web browser
```

---

## 4. 日常工作流 · CLI 版

> [!tip] 推荐对象
> 熟悉命令行的同事。一旦熟练,比 GUI 快很多。

### 4.1 标准 5 步

```bash
# 步骤 1:同步最新 main
git checkout main
git pull origin main

# 步骤 2:开自己的分支(分支命名见 §4.2)
git checkout -b feat/idb-充电宝-第3稿

# 步骤 3:用 Obsidian 修改笔记 ...
#         (笔记编辑后,文件自动写入磁盘)

# 步骤 4:暂存 + 提交
git add .
git commit -m "feat(IDB/充电宝): 第3稿 - 完成结构稿审稿"

# 步骤 5:推到 GitHub
git push -u origin feat/idb-充电宝-第3稿
#  → 终端会输出一个 PR 链接,点开填好就行
```

### 4.2 分支命名规范

`<类型前缀>/<简短描述-用 kebab 或下划线>`

| 类型前缀 | 用于 |
|---|---|
| `feat/` | 新增内容(新笔记、新章节、新角色) |
| `fix/` | 修订内容(改错字、补漏、统一术语) |
| `refactor/` | 整理结构(改目录、批量重命名、合并文件) |
| `docs/` | 元信息(README、模板、SOP) |
| `chore/` | 杂项维护(`.gitignore`、配置) |

**示例**:
- ✅ `feat/idb-充电宝-第3稿`
- ✅ `fix/银河遗纪-人物表-修正生日`
- ✅ `refactor/idb-ip-canon-按章节拆分`
- ❌ `test`(太笼统)
- ❌ `marx_dev`(用人名,不知道在改啥)

### 4.3 commit message 规范

格式:`<类型>(<范围>): <一句话>`

```
feat(IDB/充电宝): 第3稿完成结构稿审稿
fix(银河遗纪): 修正主角生日为 1998-03-15
refactor(IDB-IP): _canon 按章节拆分为 10 个子文件
docs(team): 新增 Git 协作流程文档
chore: 更新 .gitignore 排除大型素材
```

### 4.4 16STAGE / 3GATE 场景下的 commit / 分支建议

平台升级到 16STAGE + 3GATE 后,涉及到 gate 通过 / 退回的提交,建议在 scope 里带上 gate 编号或阶段编号,方便后续追溯:

| 场景 | 推荐分支名 | 推荐 commit |
|---|---|---|
| 阶段 5 ★ 结构稿审稿 通过 | `feat/idb-充电宝-gate1-通过` | `feat(IDB/充电宝/gate1): 结构稿审稿通过 v2` |
| 阶段 7 小说初稿 | `feat/idb-充电宝-stage7-小说初稿` | `feat(IDB/充电宝/stage7): 小说初稿 v1` |
| 阶段 8 ◇ 评论审稿(轻路径) | `feat/idb-充电宝-stage8-评论审稿建议` | `docs(IDB/充电宝/stage8): 评论审稿建议 by 王编` |
| 阶段 8 退回小说(重路径) | `fix/idb-充电宝-stage7-按评论重写` | `fix(IDB/充电宝/stage7): v2 按评论审稿退回意见重写` |
| 阶段 9 ★★ 小说定稿评分 通过 | `feat/idb-充电宝-gate2-通过` | `feat(IDB/充电宝/gate2): 小说责编 5DIM-小说版通过 综合8.4` |
| 阶段 14 ★★★ 剧本定稿评分 通过 | `feat/idb-充电宝-gate3-通过` | `feat(IDB/充电宝/gate3): 剧本责编 5DIM-剧本版通过 综合8.7` |
| 阶段 5/9/14 任一 退回 | `fix/idb-充电宝-gate2-退回-v3` | `fix(IDB/充电宝/gate2): v3 综合7.2 < 8 退回 重写 [角色刻画] 维度` |
| 阶段 16 分镜表(终交付) | `feat/idb-充电宝-stage16-分镜表` | `feat(IDB/充电宝/stage16): 分镜表 v1 定稿` |

理由:gate 通过 / 退回是流水线的关键节点,scope 带 `gate1/2/3` 后,以后看 git log 就能扫到「这个故事在哪个 gate 卡住过 / 重写过几次」。这是 IDB lessons L-038 推动 16STAGE 升级的核心信息。

---

## 5. 日常工作流 · Obsidian-git GUI 版

> [!tip] 推荐对象
> 不熟命令行的同事。完全在 Obsidian 界面里完成。

### 5.1 找到 Source Control 面板

`Cmd/Ctrl + P` → 输入 `Git: Open source control view` → 回车
(或左侧栏点 Git 图标)

### 5.2 标准操作流

| 操作 | 在 Obsidian 里做什么 |
|---|---|
| 切到自己分支 | Source Control 面板顶部分支图标 → **Create new branch** → 输入名字 |
| 看待提交的改动 | Source Control 面板会显示一个 changes 列表 |
| 暂存 + 提交 | 把要提交的文件勾选(或全选)→ 输入 commit message → 点 **Commit** |
| Push | Source Control 面板的 **Push** 按钮 |
| 开 PR | Push 完成后浏览器打开 `https://github.com/swgn100k/company-brain/pulls` → New pull request |
| Pull 最新 main | 先切到 main 分支 → 点 **Pull** |

### 5.3 团队成员的 obsidian-git 配置(`data.json` 模板)

> [!warning] 不要照搬 marx 的配置
> marx 用 admin bypass,自动 push 会通;member 没 bypass,自动 push 一定被拒。**team member 必须关掉自动 push**。

保存到本机 `.obsidian/plugins/obsidian-git/data.json`:

```json
{
  "commitMessage": "auto: {{date}}",
  "commitDateFormat": "YYYY-MM-DD HH:mm:ss",
  "autoSaveInterval": 0,
  "autoPushInterval": 0,
  "autoPullInterval": 5,
  "autoPullOnBoot": true,
  "disablePush": true,
  "pullBeforePush": true,
  "disablePopups": true,
  "showStatusBar": true,
  "syncMethod": "merge",
  "treeStructure": false,
  "refreshSourceControl": true
}
```

关键字段说明:

| 字段 | 值 | 含义 |
|---|---|---|
| `autoSaveInterval` | `0` | **关闭自动 commit**,强制手动 |
| `disablePush` | `true` | **关闭自动 push**,避免反复被拒 |
| `autoPullInterval` | `5` | 每 5 分钟自动拉 main,跟上团队 |
| `autoPullOnBoot` | `true` | 启动 Obsidian 时立即同步 |
| `pullBeforePush` | `true` | 手动 push 前先 pull,降低冲突 |

> [!note] 关于自动 commit 关掉
> 这是有意为之——**强迫你意识到"我现在在哪个分支上"**。否则容易边写边自动 commit 到 main,等回过神来发现 push 不上去,还要 reset。

---

## 6. PR Review 自动路由(CODEOWNERS)

GitHub 会**根据你改的路径,自动找对应的审核人**,不用你想。

| 你改的路径 | GitHub 自动 request 谁 review | 谁能批准合入 |
|---|---|---|
| `1-项目 Projects/IDB/**` | dingan323424-dev + xingyuwu717 | 两人任一 |
| `1-项目 Projects/银河遗纪/**` | dingan323424-dev + xingyuwu717 | 两人任一 |
| `2-领域 Areas/IDB-IP/**`(非 _canon、_admin) | dingan323424-dev + xingyuwu717 | 两人任一 |
| `2-领域 Areas/IDB-IP/_canon/**` | **marx** | 只能 marx |
| `2-领域 Areas/IDB-IP/_admin/**` | **marx** | 只能 marx |
| `CLAUDE.md` / `首页.md` / `.gitignore` / `.github/` | **marx** | 只能 marx |
| `_templates/` | **marx** | 只能 marx |
| `2-领域 Areas/团队 lessons/**` | **marx** | 只能 marx |
| `3-资源 Resources/平台层-*` / `方法论/` | **marx** | 只能 marx |
| 其他所有路径 | **marx**(默认) | 只能 marx |

> [!important] 不能审自己的 PR
> GitHub 不允许 PR 作者批准自己的 PR。所以哪怕你是 code owner,你开的 PR 也要找另一个 reviewer。
> 实际操作:阿丁改 IDB → 找阿星;阿星改 IDB → 找阿丁。

---

## 7. 分支保护机制(Ruleset)

main 分支由 **ruleset `main-protection`** 保护,以下行为会被服务端直接拒绝:

| 被拒行为 | 表现 |
|---|---|
| 直接 push 到 main(非 PR 路径) | `remote rejected: push declined due to repository rule violations` |
| 强制 push(force push) | 同上 |
| 删除 main 分支 | 同上 |
| 不经 review 直接合并 PR | merge 按钮置灰 |

**Bypass list**:仅 `Repository admin`(即 marx)。

> [!tip] 看到这条提示别慌
> ```
> remote: Bypassed rule violations for refs/heads/main:
> remote: - Cannot update this protected ref.
> ```
> 这是 marx push 时正常输出,意思是「我注意到违规但 admin 在 bypass 里,放行」。不是错误。

---

## 8. 常见坑 & 应急

### 8.1 五大日常坑

| 坑 | 症状 | 怎么避 / 怎么修 |
|---|---|---|
| 直接在 main 上改 | push 被拒,笔记白写 | **每次开始干活前 `git checkout -b feat/xxx`**;已经写了的,把 commit 移到新分支:`git branch feat/xxx && git reset --hard origin/main` |
| 长期不 pull,本地 main 过时 | PR merge 时大量冲突 | 每天上工先 `git checkout main && git pull` |
| PR 没人理 | 卡几天 | 在飞书/微信群 @ 对应 reviewer;紧急的 @ marx |
| 两个人同时改一个文件 | 后开 PR 的人遇到冲突 | obsidian-git 已设 `pullBeforePush`,大部分能自动 merge;遇到冲突在 Obsidian 里手动解(打开冲突文件,搜 `<<<<<<<` 标记) |
| 改完没切回 main 就开新工作 | 多个 feature 揉一起 | 每个 PR 合并后立即 `git checkout main && git pull` |

### 8.2 应急情况手册

#### 情况 A:误删笔记并 push 了

```bash
# 找到删除前的 commit
git log --oneline --diff-filter=D -- "笔记路径.md"
# 假设找到 abc1234 是删除那个 commit
git checkout abc1234^ -- "笔记路径.md"  # 恢复
git add . && git commit -m "fix: 恢复误删的 xxx"
# 然后按常规走 PR
```

#### 情况 B:commit message 写错了(还没 push)

```bash
git commit --amend -m "新的正确 message"
```

#### 情况 C:commit 到了错的分支(例如不小心 commit 到 main)

```bash
# 假设你在 main 上,误 commit 了 1 个,想搬到 feat/xxx
git branch feat/xxx               # 把当前位置打个新分支标记
git reset --hard origin/main      # main 回到远程状态
git checkout feat/xxx             # 切到新分支,改动还在
```

#### 情况 D:PR 提了想撤回

GitHub PR 页面右侧 `Close pull request` 按钮(不会删除分支,只是关闭 PR)。本地分支保留可继续改。

#### 情况 E:合并冲突解不出来

把冲突文件用 Obsidian 打开,找 `<<<<<<<` / `=======` / `>>>>>>>` 三段标记:
- `<<<<<<< HEAD` 到 `=======` 之间是你的版本
- `=======` 到 `>>>>>>>` 之间是对方的版本

手动选择保留哪段(或两段都保留),删掉所有 `<` `=` `>` 标记。保存后 `git add . && git commit`。

实在搞不定,**直接 @ marx**。

---

## 9. 与其他平台层规范的关系

```
平台-档-2026-16STAGE        ← 16 阶段流水线(创作流程,v3.0,2026-05-23 升级)
        ↓ 每个 stage 的产物需要被版本管理
平台-档-2026-GIT(本文档)   ← 版本管理 / 团队协作规范
        ↓ 触发归档的具体动作由触发语驱动
平台-档-2026-TRIG           ← 触发语驱动协议 v1.1
        ↓ 关键节点(3 硬 + 1 软)的质量门
平台-档-2026-3GATE          ← 三 PROJECT LAW gate + 1 软 gate 标准
```

- **16STAGE** 规定「该做什么」(16 阶段,3 个硬 gate · 1 个软 gate · 5DIM 拆 2 套)
- **GIT(本文档)** 规定「做的东西怎么进 vault」(分支 + PR + review,gate 节点对应 §4.4 的 commit 规范)
- **TRIG v1.1** 规定「什么时候触发归档」(每阶段都由触发语切入)
- **3GATE** 规定「归档前必须过哪些质量关」(gate 1 结构稿 / gate 2 小说定稿 / gate 3 剧本定稿 / 软 gate 评论审稿)

### 9.2 平台规范升级后的「残留壳」治理规则(2026-05-24 立)

平台层规范升级(13STAGE→16STAGE / 2GATE→3GATE 等)时,**旧文件采用「残留壳」哲学**:
- 文件名保留 · 内容改为 pointer + 升级映射表 · 引用新版文档
- 0 wikilink 反链需要改动
- 同时在 `4-归档 Archives/平台层-流程规范-v1备份/` 留完整 v1.0 永久备份

**残留壳的生命周期默认 6 个月**:
1. 升级当日:残留壳上线 + 永久备份归档
2. 6 个月后:走「残留壳处置复盘日」,跑 link-check 看是否还有活跃引用残留壳
   - 无引用 → 把残留壳 `git mv` 到归档
   - 有引用 → 找出引用源,先转引用到新版,再归档
3. 长期:任何平台规范升级都按此节奏 · 不需要每次重新决策

详见 [[2-领域 Areas/vault治理/残留壳处置建议-13STAGE-2GATE|残留壳处置建议 · 13STAGE 案例]]。

### 9.1 关键 gate 与 PR / 分支的对应关系

| 流水线节点 | 在 vault 里的痕迹 | 在 git 里的痕迹 |
|---|---|---|
| 阶段 5 ★ gate 1 通过 | `[名]结构稿审稿.md`(+09) | `feat(IP/故事/gate1)` PR · 必经 review |
| 阶段 8 ◇ 评论审稿(轻路径) | `[名]评论审稿.md`(+04) | `docs(IP/故事/stage8)` PR · 默认推进 |
| 阶段 8 ◇ 评论审稿(退回) | 同上 + v+1 小说 | `fix(IP/故事/stage7)` PR · 小说重写 |
| 阶段 9 ★★ gate 2 通过 | `[名]小说责编.md`(+11) | `feat(IP/故事/gate2)` PR · 5DIM-小说版通过 |
| 阶段 14 ★★★ gate 3 通过 | `[名]剧本责编.md`(+12) | `feat(IP/故事/gate3)` PR · 5DIM-剧本版通过 |
| 阶段 16 终交付 | `[名]分镜表.md`(+14) | `feat(IP/故事/stage16)` PR · 终交付里程碑 |

> [!important] gate 通过证就是「这个 PR」
> 16STAGE / 3GATE 里要求「gate 通过后必须写入产物形成 gate 通过证」。在团队协作里,**承载这条铁律的就是 PR 本身** —— PR 描述里清楚写明哪个 gate 通过、综合分多少、reviewer 是谁,合入 main 后即视为「gate 通过签字落地」。所以 §4.4 的命名规范不只是好看,而是为了让 PR = gate 通过证。

---

## 10. 版本记录

| 版本 | 日期 | 改动 | 维护人 |
|---|---|---|---|
| v1.0 | 2026-05-23 | 落地版,配合 main 分支保护 + CODEOWNERS 同期上线 | @marx |
| v1.1 | 2026-05-24 | 对齐平台升级:上游 13STAGE→16STAGE / 关联 2GATE→3GATE;新增 §4.4 16STAGE / 3GATE 场景 commit 规范;§9 关系图重画 + §9.1 gate↔PR 对应表 | @marx |

---

> [!quote] 反馈
> 本文档维护人 @marx。改进建议:在 [[首页]] 或团队群里直接说,或开 PR 改本文档(改本文件需 marx review)。
