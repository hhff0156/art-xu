---
tags: [vault治理, SOP, 团队协作, Obsidian-Git]
type: SOP
created: 2026-05-23
last_updated: 2026-05-24
audience: 团队全员(尤其是新 members)
maintainer: ["@marx"]
预计耗时: 15 分钟
---

> [!important] 2026-05-24 更新
> 配合 main 分支保护 + CODEOWNERS 上线,做了以下调整:
> 1. 仓库 URL 改为新的 org 路径 `swgn100k/company-brain`
> 2. §4 Obsidian Git 配置改为 team-member 专用模板(关闭自动 push)
> 3. 完整的 PR 工作流改为引用 [[平台-档-2026-GIT 团队 Git 协作流程]] 作为权威源

# 🔧 团队 Obsidian + Git 接入 SOP

> **目标**:让所有 members 能在自己的电脑上同步 marx 的 vault,并通过 PR 提交 lessons / 笔记。
> **预计耗时**:15 分钟(首次配置 10 分钟 + 第一次 PR 演练 5 分钟)

---

## 0. 前提清单

完成以下 3 项才能开工:

- [ ] 你已经被 marx 邀请加入 GitHub org(收件箱里有邀请邮件)
- [ ] 已经在 GitHub 接受邀请,可以访问 `nbswgn100k-boop/company-brain` 仓库
- [ ] 本地已安装:
  - [Obsidian](https://obsidian.md/) 桌面版
  - [Git](https://git-scm.com/) (`git --version` 应能输出版本号)

---

## 1. 生成 GitHub Personal Access Token (PAT)

Obsidian Git 通过 PAT 而不是密码做认证。**5 分钟搞定**。

1. 去 https://github.com/settings/tokens?type=beta
2. 点击 **Generate new token** → **Fine-grained tokens**
3. 配置:
   - **Token name**:`obsidian-vault-{你的名字}`
   - **Expiration**:90 天(到期再来续)
   - **Repository access** → **Only select repositories** → 选 `company-brain`
   - **Repository permissions**:
     - Contents · **Read and write**
     - Metadata · **Read-only**(自动勾)
     - Pull requests · **Read and write**
4. 点 **Generate token** → **立即复制保存**(只显示一次!)

> [!warning] PAT 安全
> - PAT = 你的 GitHub 密码替代品,**绝不能发群、发文档、写进 README**
> - 用密码管理器保存(1Password / Bitwarden / Apple 钥匙串)
> - 离职 / 怀疑泄露时立即 revoke

---

## 2. Clone vault 到本地

打开终端:

```bash
# 选一个你喜欢的目录,例如 ~/Documents
cd ~/Documents

# Clone(注意:仓库已迁到 org,URL 是 swgn100k/company-brain)
git clone https://github.com/swgn100k/company-brain.git

cd company-brain
```

首次推送时会提示输入:
- Username:你的 GitHub 用户名
- Password:**粘贴上一步的 PAT(不是 GitHub 密码)**

> 💡 macOS 会自动存到钥匙串,以后不用再输。Windows 用 Credential Manager。

---

## 3. 在 Obsidian 里打开 vault

1. 启动 Obsidian → **Open another vault** → **Open folder as vault**
2. 选刚才 clone 的 `company-brain` 文件夹
3. Obsidian 会问"信任此 vault 中的插件吗?" → **Trust author**(因为是 marx 的官方 vault)

第一次打开时会自动加载团队配置好的插件(Dataview / Obsidian Git / Templater 等)。

---

## 4. 配置 Obsidian Git 插件(team-member 专用配置)

> [!warning] 2026-05-24 后必读
> main 分支已启用服务端保护,**自动 push 一定会被拒**。所以 team member 的 obsidian-git 必须关掉自动 push,只保留自动 pull。
> 详细解释见 [[平台-档-2026-GIT 团队 Git 协作流程#5.3 团队成员的 obsidian-git 配置 data.json 模板|GIT §5.3]]。

打开 **Settings → Community plugins → Obsidian Git → Options**,**严格**按下表设置:

| 设置项 | 团队成员必须 | 含义 |
|--------|-------|------|
| **Vault backup interval (minutes)** | `0`(关闭) | 关掉自动 commit。改完手动 commit 才入库 |
| **Auto pull interval (minutes)** | `5` | 每 5 分钟从 main 拉最新,跟上团队 |
| **Pull updates on startup** | ✅ 开 | 开 Obsidian 时先 pull |
| **Commit message template** | `auto: {{date}}` | 简洁即可 |
| **Disable notifications** | ❌ 不开 | 让你看到同步状态 |
| **Disable push** | ✅ **必须开** | 关键!避免反复被 ruleset 拒绝 |
| **Pull before push** | ✅ 开 | 手动 push 前先 pull,降低冲突 |
| **Sync method** | `merge` | 比 rebase 安全,默认就行 |

> [!important] 为啥关自动 commit?
> 自动 commit 会让你「不知道自己在哪个分支上」就把改动提交了。
> 强制手动 commit = 强制你每次都意识到「我要切到自己的分支」,避免误 commit 到 main 后再补救。

> [!tip] 也可以直接写 data.json
> 如果你嫌 GUI 麻烦,直接编辑 `.obsidian/plugins/obsidian-git/data.json`,完整模板见 [[平台-档-2026-GIT 团队 Git 协作流程#5.3 团队成员的 obsidian-git 配置 data.json 模板|GIT §5.3]]。

---

## 5. 提交第一条 lesson(演练)

走完一次完整流程,以后就熟了。

### 5.1 切到自己的分支

Obsidian 右下角状态栏点 Git 图标(或 Cmd+P 搜 "Obsidian Git: Create new branch"):
- 分支名:`lesson/{你名}-{日期}`,例:`lesson/zhang-2026-05-23`

### 5.2 复制模板

文件浏览器找到 `2-领域 Areas/团队 lessons/_模板/lesson-模板.md`,复制一份到 `2-领域 Areas/团队 lessons/待审核/` 下。

命名规则:`{阶段编号}-{简短主题}-{你名}.md`
- 例:`6-作家漂移-zhang.md`(第 6 阶段「写作执行」相关的"作家漂移"踩坑)

### 5.3 填写

按模板填:
- 必填 frontmatter:`status` / `阶段` / `submitter` / `submit_date` / `severity`
- 必有章节:TL;DR · 背景 · 现象 · 根因 · 解法 · 适用边界 · 给未来自己的话

阶段标签从 14 选 1,完整列表见 [[2-领域 Areas/团队 lessons/README|README §13STAGE 阶段标签]]。

### 5.4 提交 + 开 PR

写完后:
- Obsidian Git 插件 10 分钟内会自动 push,**或者**手动:Cmd+P → "Obsidian Git: Push"
- 去 GitHub web 端 `swgn100k/company-brain`
- 顶部会自动弹 banner:"Your branch had recent pushes. Compare & pull request"
- 点 **Compare & pull request**
- 填 PR 描述(模板会自动加载),勾选 "📚 提交新的 team lesson"
- **Create pull request**

CODEOWNERS 会自动 @marx,你不用手动指定 reviewer。

### 5.5 等审核(2-3 工作日内)

marx 会:
- ✅ 通过 → merge,你的 lesson 进入 `已发布/`
- ❌ 拒绝 → close PR + 评论说明,你看评论决定改不改

---

## 6. 日常工作流

```
每天开 Obsidian → 自动 pull 最新 main → 看新东西
要改 / 提交 → 切自己 branch → 改完 → 自动 push → GitHub 开 PR
等 review → merge or close
```

> [!important] 千万别做的事
> - ❌ 直接在 main 分支上改文件(就算技术上能,分支保护会拦,但还是别试)
> - ❌ 改 `.obsidian/workspace.json`、`.gitignore`、`CLAUDE.md`(都被 ignore 或受 CODEOWNERS 保护)
> - ❌ 改别人的 IP 核心 _canon(同上)
> - ❌ 在公开渠道贴 PAT
> - ❌ force push 任何分支(`git push --force`)

---

## 7. 常见问题 FAQ

### Q1:Pull 报错 "merge conflict"
**原因**:你本地有改动,远程也有改动,Git 不知道选哪个。
**解决**:
1. Obsidian 关掉
2. 终端:`cd <vault>`,运行 `git status` 看冲突文件
3. 打开冲突文件,搜 `<<<<<<<`,手动决定保留哪部分,删掉冲突标记
4. `git add .` → `git commit -m "fix merge conflict"`
5. 实在搞不定 → 在团队群 @marx,**不要硬 push**

### Q2:Push 报错 "authentication failed"
**原因**:PAT 过期或没输入正确。
**解决**:重新生成 PAT(步骤 1),清掉钥匙串/Credential Manager 里旧的,重新 push 时输入新 PAT。

### Q3:我装了别的 Obsidian 插件,会被覆盖吗?
**原因**:`.obsidian/plugins/*` 是团队共享的,但 `.obsidian/plugins/*/data.json` 是 per-user 的(已 ignore)。
**解决**:你的插件配置不会被覆盖。但是**你自己装的额外插件可能会被覆盖**——团队插件清单由 marx 在 `.obsidian/community-plugins.json` 维护。要装新插件先和 marx 商量。

### Q4:我能不能改 marx 的笔记 typo?
**可以**,走标准流程:
- 切 branch:`typo/{文件名}`
- 改
- 开 PR,在 PR 模板里勾 "🐛 修笔记错误"
- 等 merge

### Q5:Obsidian Git 卡死 / 报奇怪错误
**解决**:
1. Obsidian 重启
2. 还不行 → 关 Obsidian,用终端 `git status` 看仓库状态
3. 还不行 → 群里 @marx,贴报错截图

---

## 8. Members 的硬约束(必读)

> [!warning] 这些是 PROJECT LAW 级,违反 = 立即回退 + 警告
> 1. **绝不直推 main**(分支保护会拦,但你也别试)
> 2. **绝不 force push** 任何分支
> 3. **绝不修改** `.obsidian/`、`.claude/`、`.claudian/` 隐藏目录
> 4. **绝不修改** CODEOWNERS 保护的目录(团队 lessons 已发布区、平台层规范、IP _canon 等)
> 5. **绝不在公开渠道贴 PAT**
> 6. **绝不绕过 PR 流程**(包括"我就改一个 typo")

---

## 9. 升级路径(以后再说)

| 现在 | 未来 |
|------|------|
| 手动开 PR | GitHub Actions 自动化:lesson 通过自动 mv 到 `已发布/` |
| 手动按阶段归类 | frontmatter `阶段` 字段 + Actions 自动 mv 到子目录 |
| Dataview 静态聚合 | Bases (`.base`) 视图 + 自动通知 |
| PAT 手动续期 | SSH key 替代 |

---

## 🔗 关联

- **完整 Git 工作流(权威源)**:[[平台-档-2026-GIT 团队 Git 协作流程|GIT]]
- 团队 lessons 体系:[[2-领域 Areas/团队 lessons/README|团队 lessons README]]
- lesson 模板:[[lesson-模板]]
- 索引面板:[[_索引]]
- 工作约定总章:[[CLAUDE]]
- 平台流水线:[[平台-档-2026-13STAGE 13 阶段流水线|13STAGE]] / [[平台-档-2026-16STAGE 16 阶段流水线|16STAGE]]
- vault 治理 lessons:[[lessons-vault治理]]
- 敏感内容治理:[[平台-档-2026-SEC 敏感内容治理|SEC]]
- 插件治理:[[平台-档-2026-OPLG Obsidian 插件与主题治理|OPLG]]
