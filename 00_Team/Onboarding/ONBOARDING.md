---
date: 2026-05-22
updated: 2026-05-25
version: v1.1
supersedes: v1.0 (2026-05-22)
type: onboarding
status: active
tags:
  - onboarding
  - team
  - vault治理
audience: 新加入团队的成员(编剧 / 导演 + 协作 AI)
estimated_time: 30 分钟
aliases: [Onboarding, 团队接入, team-onboarding]
---

# 团队 Onboarding · company-brain

> 你好,欢迎加入 marx-film-co 团队 👋
>
> 这份文档教你**在自己电脑上跑起来这套"公司大脑"**(vault + AI 助手),30 分钟可以走完。

> [!important] v1.1 升级速记(2026-05-25)
> 上一版基于"单机 + API key + 直推 main"。这一版加入了:
> 1. **登录 Claude 三种路径**(API key 不再是唯一选项,推荐 Team OAuth)· §1.4
> 2. **GitHub org 已迁移** → `swgn100k/company-brain`(旧 URL 会 404)· §2
> 3. **main 分支保护上线** → 收工必须走 branch + PR,不能直推 · §4.2
> 4. **团队三级写权目录**(`00_Team` / `10_Submissions` / `20_Members`)· §0.2 / §4.3 / §5
> 5. **命名规范上线**(6 个实体前缀)· §4.5
>
> 老成员只看 §1.4 / §2 / §4.2 / §4.5 / §5 五节即可补齐差异。

---

## 🗺️ 速查 4 张卡

> [!tip] 卡 1 · 团队结构(7 个一级目录)
> ```
> 00_Team/           👀 团队公共区(Guidelines / Onboarding) — 默认禁写
> 10_Submissions/    ⚠️  提案审核区(Writers / Directors)   — 写前确认
> 20_Members/{你}/   ✅ 你的私区                            — 自由写
> 1-项目 Projects/   ⚠️  有目标有截止                       — 写前确认
> 2-领域 Areas/      👀 长期责任(IP / 治理 / lessons)      — 默认禁写
> 3-资源 Resources/  👀 参考资料(LLMWiki / AI Digest)     — 默认禁写
> 4-归档 Archives/   👀 已归档                              — 默认禁写
> ```

> [!tip] 卡 2 · AI 写盘四档边界(来自 CLAUDE.md 头部)
> | 档 | 范围 | 谁能动 |
> |---|---|---|
> | ✅ 自由写 | `20_Members/{当前用户}/**` | AI 直接动 |
> | ⚠️ 写前确认 | `10_Submissions/{当前用户}/**`、`1-项目 Projects/**` | AI 提议 → 人 OK → 才动 |
> | ❌ 默认禁写 | `00_Team/**`、`2-领域 Areas/**`、`3-资源 Resources/**`、`4-归档 Archives/**`、`_templates/**`、其他人的 `20_Members/{他人}/**` | 走"草稿 → review → 人工 Move file"流程 |
> | 🚫 一次 >5 团队区文件 | 任何团队区批量写 | AI 停下,分批请求确认 |
>
> 这套边界对所有 AI 助手(Claudian / Copilot / Smart Connections)都生效。

> [!tip] 卡 3 · 命名规范(新建实体笔记必看)
> 6 个实体前缀,`frontmatter` 必填 `type`:
> ```
> 人物_Andrej_Karpathy     type: person
> 产品_Claude_Code         type: product
> 公司_Anthropic           type: company
> 模型_Claude_Opus_4.5     type: model
> 概念_RAG                 type: concept
> 主题_LLM安全_综述         type: topic
> ```
> **建笔记前 60 秒**:① 搜过同义吗?② 选对前缀了吗?③ 填了 `type` 吗?
> 完整规范:[[00_Team/Guidelines/命名规范]]

> [!tip] 卡 4 · 收工 PR 流程(main 已保护,不能直推)
> ```
> 切自己分支 → 改 → commit → push → 去 GitHub 开 PR → 等 @marx review → merge
> ```
> 完整步骤:[[团队-Obsidian-Git-接入SOP#5 提交第一条 lesson(演练)|SOP §5]] · 权威源:[[平台-档-2026-GIT 团队 Git 协作流程|GIT]]

---

## 0. 这个仓库是什么

### 0.1 内容

`company-brain` 是我们整个公司的"集体记忆":

- **所有 IP 的 canon**(IDB 世界观、Mnemosyne 银河遗纪 v0.1、人物、规则)
- **所有故事的工作文件**(剧本、分镜、视觉风格)
- **所有人的方法论**(怎么写故事、怎么跟 AI 协作、怎么开会)
- **所有教训**(团队 lessons + L-VLT-xxx vault 治理教训)
- **AI 助手的配置**(`.claude/` `.claudian/`)

→ **clone + 装 Obsidian + 装 Claudian**,就能立刻和团队同步。

### 0.2 7 个一级目录(详见速查卡 1)

- **团队治理三件套**:`00_Team/`(公共)+ `10_Submissions/`(审核)+ `20_Members/{你}/`(私区)
- **PARA 四件套**:`1-项目 Projects/` + `2-领域 Areas/` + `3-资源 Resources/` + `4-归档 Archives/`

入口导航:[[首页]]。

---

## 1. 装环境(15 分钟)

### 1.1 macOS / Windows / Linux 都行

工作机假设 macOS。Windows / Linux 也能用,部分命令换写法。

### 1.2 装 Obsidian(笔记容器)

下载:[https://obsidian.md](https://obsidian.md) → 装到 Applications/

### 1.3 装 Claude Code CLI(AI 引擎)

```bash
# macOS / Linux:
npm install -g @anthropic-ai/claude-code

# 验证
claude --version
which claude   # 记下这个路径,§3 要填进 Claudian
```

> 💡 `claude` 第一次运行会让你选**登录方式**(下面 §1.4),不要急,先看 §1.4 再跑。

### 1.4 登录 Claude(三选一,推荐 A)

> [!note] v1.1 更新
> 上一版只写了 API key,实际有三种登录方式,**Team / Pro 订阅完全不需要 API key**。

| 方式 | 谁付钱 / 怎么计费 | 怎么登录 | 适合 |
|---|---|---|---|
| **A. Claude Team 订阅** ✅ 推荐 | @marx 统一买团队席位($25/人/月起,带 Pro Max 额度) | `claude` 首次运行 → 浏览器 OAuth → 选**工作邮箱** | 8 人团队的标准方案 |
| **B. Claude Pro / Max 个人订阅** | 你自己买($20–$100/月,带 Code 额度) | `claude` → 浏览器登录自己 claude.ai | 不想走团队账号、灵活 |
| **C. API Key** | 按 token 充值 | 见下方 | 没订阅时兜底 |

**方案 A / B**:跑完 `claude --version` 后,在终端跑一次 `claude`,会自动开浏览器走 OAuth。**全程不碰 sk-ant-xxx**。

**方案 C**(只在没订阅时用):

```bash
# 1. 去 https://console.anthropic.com 充值,生成 API key
# 2. 写进 shell rc
echo 'export ANTHROPIC_API_KEY="sk-ant-xxx"' >> ~/.zshrc
source ~/.zshrc
```

> [!warning] API key 安全
> 不准把 `sk-ant-xxx` 提交到任何文件(包括 markdown / 注释)。`.gitignore` 已排除 `.env` `*.token` 等,但 markdown 不在排除范围。

> 切换账号:在 `claude` 里键入 `/login` / `/logout`。

### 1.5 装 Git(如果没有)

```bash
git --version  # 检查
# 没有:
xcode-select --install  # macOS
```

### 1.6 装 gh CLI(可选但推荐)

[https://cli.github.com](https://cli.github.com) → `gh auth login`(用你被加进 marx-film-co 的 GitHub 账号)。

### 1.7 生成 GitHub PAT(必做)

main 分支已经保护,push 会被要求 PAT 认证。**5 分钟搞定**,完整步骤见 [[团队-Obsidian-Git-接入SOP#1 生成 GitHub Personal Access Token PAT|SOP §1]]。

要点摘抄:
1. 去 https://github.com/settings/tokens?type=beta → Generate new token → Fine-grained
2. Repository access · **Only `company-brain`**
3. Repository permissions:Contents = **Read and write** / Pull requests = **Read and write**
4. 生成后**立即用密码管理器存好**(只显示一次)

---

## 2. 拉下 vault(5 分钟)

> [!warning] 仓库 URL 已迁移
> 旧 URL `nbswgn100k-boop/company-brain` **已 404**。当前 org:`swgn100k`。

```bash
# 推荐位置:~/Documents/(跟 @marx 保持一致)
cd ~/Documents
git clone https://github.com/swgn100k/company-brain.git "Obsidian Vault"
cd "Obsidian Vault"
```

首次推送时会提示:
- Username:你的 GitHub 用户名
- Password:**粘贴 §1.7 的 PAT**(不是 GitHub 密码)

> macOS 会自动存到钥匙串,以后不用再输。Windows 用 Credential Manager。

### 2.1 在 Obsidian 打开它

Obsidian → **Open another vault** → **Open folder as vault** → 选 `~/Documents/Obsidian Vault/`

第一次会问"信任此 vault 中的插件吗?" → **Trust author**(团队插件清单由 marx 维护)。

---

## 3. 配置 Claudian(10 分钟)

`.claudian/` 在 vault 里,但 `.claudian/claudian-settings.json` 是**本机配置**(已 ignore),需要你自己建。

### 3.1 装 Claudian 插件

Obsidian → 设置 → 第三方插件 → 关闭"安全模式" → **已安装插件**(`.obsidian/plugins/claudian/` 已被同步)→ 启用 Claudian。

### 3.2 写自己的 `claudian-settings.json`

打开 Claudian 侧边栏 → 设置 → 按下表填:

| 字段 | 填什么 |
|---|---|
| `userName` | 你的英文名(给 AI 自报家门,用作 `20_Members/{userName}/`) |
| `cliPath` | `which claude` 的路径 |
| `model` | `sonnet`(性价比) / `opus`(复杂任务) |
| `permissionMode` | **首选 `acceptEdits`**(熟悉后再切 yolo) |
| `mediaFolder` | `attachments` |
| `locale` | `zh-CN` |

> 设置面板可以 import 模板,问 @marx 要 `claudian-settings.template.json`。

### 3.3 第一次跑通(测一下边界)

Claudian 侧边栏问:

> 你好,请用一句话总结一下你看到的 vault 结构,然后告诉我我自己的自由写盘区在哪里。

如果它能:
1. ✅ 列出 7 个一级目录(说明读到了 [[CLAUDE]])
2. ✅ 答出 `20_Members/{你的英文名}/**`(说明读到了写盘边界)

→ 接入成功。

---

## 4. 日常协作流程

### 4.1 开工前

```bash
cd ~/Documents/Obsidian\ Vault
git pull
```

或者:`Cmd+P` → "Obsidian Git: Pull"(team-member 配置已开自动 pull,5 分钟一次)。

### 4.2 收工前(v1.1 重写 · main 已保护)

> [!important] 不能直接 push main
> main 分支已经保护 + CODEOWNERS。**任何直推 main 都会被服务端拒**,所以走 branch + PR。完整流程:[[团队-Obsidian-Git-接入SOP#5 提交第一条 lesson(演练)|SOP §5]]。

精简版 5 步:

```
1. 切自己的分支:Cmd+P → "Obsidian Git: Create new branch"(命名规范见下表)
2. 改你要改的(主写自己的 20_Members/{你}/ 或自己负责的项目目录)
3. commit: Cmd+P → "Obsidian Git: Commit"(填一句中文说人话)
4. push:  Cmd+P → "Obsidian Git: Push"
5. 去 GitHub web 端 swgn100k/company-brain
   顶部 banner "Compare & pull request" → 填 PR 描述 → Create
   CODEOWNERS 自动 @marx,不用手动指定 reviewer
```

**分支命名标准**(团队统一,任何 PR 都按这个走):

| 类型 | 命名 | 用途 |
|---|---|---|
| 首次入职 | `member/{handle}-init` | 走 [[一键接入提示词]] 自动建,只用一次 |
| 个人长期工作 | `member/{handle}/{topic}` | 自由区里需要 PR review 的工作 |
| Lesson 提交 | `lesson/{handle}-{YYYY-MM-DD}` | 团队 lesson(见 §4.6) |
| 功能 | `feat/{topic}-{handle}` | 项目层新增 |
| 修复 / 纠错 | `fix/{topic}-{handle}` | bug、typo |
| 文档 | `docs/{topic}-{handle}` | 团队文档更新 |

规则:全小写;词内 `-`,层级 `/`;`{handle}` 必须等于 `20_Members/` 下的目录名。

后续:等 @marx review(2-3 工作日)→ ✅ merge 或 ❌ close + 评论。

### 4.3 写笔记的归位(PARA + 团队三件套 · 含写权)

| 你要写什么 | 放在哪里 | AI 能直接动吗 |
|---|---|---|
| 你自己的草稿、笔记、试验 | `20_Members/{你的英文名}/` | ✅ 自由 |
| 你的提案(待 @marx 决策) | `10_Submissions/{Writers,Directors}/{你}/` | ⚠️ 写前确认 |
| 有截止日期的项目工作 | `1-项目 Projects/{IP}/{故事}/` | ⚠️ 写前确认 |
| 长期责任 / IP canon / 治理 | `2-领域 Areas/{IDB-IP / 创作管线方法论 / vault治理 / ...}` | ❌ 草稿后人工 Move |
| 参考资料 / wiki / digest | `3-资源 Resources/{LLMWiki / AI Digest wiki / ...}` | ❌ 草稿后人工 Move |
| 团队规范 / onboarding | `00_Team/{Guidelines / Onboarding}/` | ❌ 草稿后人工 Move |
| 已完成 / 不再活跃 | `4-归档 Archives/` | ❌ 走归档移交包 |

> [!note] 原 `9-Inbox/` 已不再使用
> 上一版让新人"在 `9-Inbox/` 写自介"——现在已不存在。你的自由草稿区是 `20_Members/{你}/Drafts/`。

### 4.4 跟其他人不冲突

| 场景 | 做法 |
|---|---|
| 你负责"化妆镜"剧本 | 主写 `1-项目 Projects/IDB/化妆镜/`,别人不动 |
| 公共 canon(`canon/`) | 改前先 @marx 同步(或走 [[跨IP修改广播协议-10人轻量版|跨 IP 广播]]) |
| 教训库 / 方法论 | append 自己一条,不删别人的 |
| 接力卡 | 写新文件,不改别人的 |
| 别人 `20_Members/{他人}/` | **绝不动** |

### 4.5 命名规范速查(v1.1 新增)

> [!important] 新建实体笔记前先看
> 完整规范:[[00_Team/Guidelines/命名规范]] · 反模式 4 条实测案例

| 前缀 | 实体类型 | `type` | 真实例子 |
|---|---|---|---|
| `人物_` | 人物 | `person` | `[[人物_Andrej_Karpathy]]` |
| `产品_` | 产品 / 工具 | `product` | `[[产品_Claude_Code]]` |
| `公司_` | 公司 / 组织 | `company` | `[[公司_Anthropic]]` |
| `模型_` | AI 模型 | `model` | `[[模型_Claude_Opus_4.5]]` |
| `概念_` | 抽象概念 / 术语 | `concept` | `[[概念_RAG]]` |
| `主题_` | 综述性长文 | `topic` | `[[主题_LLM安全_综述]]` |

**60 秒检查清单**:
- [ ] 搜过同义笔记没?(`Cmd+P` → 看 aliases)
- [ ] 用对前缀没?(对照上表)
- [ ] `frontmatter` 填了 `type` 没?

### 4.6 提交团队 lessons(v1.1 新增)

踩了一个值得团队知道的坑,3 步:

1. 复制 `2-领域 Areas/团队 lessons/_模板/lesson-模板.md` 到 `2-领域 Areas/团队 lessons/待审核/`
2. 命名:`{阶段编号}-{简短主题}-{你名}.md`,例 `6-作家漂移-zhang.md`
3. 走 §4.2 的 PR 流程(分支名 `lesson/{你名}-{日期}`)

详细:[[2-领域 Areas/团队 lessons/_索引|团队 lessons 索引]]、[[团队-Obsidian-Git-接入SOP#5 提交第一条 lesson(演练)|SOP §5]]。

---

## 5. 不要做这些(会出事)

> [!warning] 四档写盘边界(再贴一次,这是 PROJECT LAW 级)
> ```
> ✅ 自由写       20_Members/{当前用户}/**
> ⚠️ 写前确认     10_Submissions/{当前用户}/**、1-项目 Projects/**
> ❌ 默认禁写     00_Team/**、2-领域 Areas/**、3-资源 Resources/**、4-归档 Archives/**、_templates/**、20_Members/{他人}/**
> 🚫 批量上限     一次涉及 >5 个团队区文件 → AI 必须停下分批确认
> ```
> 团队区写法 = "AI 起草 → 人 review → 人用 Obsidian Move file 搬"(保留反向链接)。

硬约束清单(违反 = 立即回退 + 警告):

- ❌ **不要**改 `.obsidian/workspace.json`(per-user,会污染别人)— `.gitignore` 已排除
- ❌ **不要**改其他隐藏目录:`.claude/` `.claudian/` `.github/`(没 @marx 同意)
- ⚠️ **`.claudian/sessions/` 是团队共享会话索引**(只含 metadata:标题 / 时间 / token,**不含正文**)— 它会被 commit,所以你跟 Claudian 起过哪些会话团队可见
- ❌ **不要**提交 API key / PAT / token 到任何文件(包括 markdown)
- ❌ **不要**用 yolo 模式让 AI 改 `canon/` / `_admin/` — 这些是公共契约,要 @marx 拍板
- ❌ **不要**改 `CLAUDE.md`(vault 工作约定,改之前 @marx 同意)
- ❌ **不要**改其他人的 `20_Members/{他人}/`
- ❌ **不要** force push / rebase main — 8 个人都在用(且分支保护会拒)
- ❌ **不要**直推 main — 改走 §4.2 的 branch + PR

## 6. 你可以放心做这些

- ✅ 在 `20_Members/{你的英文名}/**` 下随便写 / 删 / 改(包括 `Drafts/`、`Notes/`、`Sandbox/`)
- ✅ 在自己负责的项目目录里写(`1-项目 Projects/{IP}/{故事}/`,但破坏性操作前 @marx)
- ✅ 装 / 卸 Obsidian 插件(本地体验,`data.json` 已 ignore)
- ✅ 试 Claudian 的各种 prompt
- ✅ 改自己的 `claudian-settings.json`(本机,已 ignore)
- ✅ 提案 → 放 `10_Submissions/{Writers,Directors}/{你}/`,@marx review
- ✅ 给 `2-领域 Areas/vault治理/lessons-vault治理.md` **append**(不删别人的)一条教训

---

## 7. 出问题找谁 / 在哪里查

| 问题 | 去哪里 |
|---|---|
| **Obsidian 死链 / wikilink 不对** | [[lessons-vault治理]] · L-VLT 教训库 |
| **PR 报错 / git push 被拒** | [[团队-Obsidian-Git-接入SOP#7 常见问题 FAQ|SOP §7 FAQ]] · 权威源 [[平台-档-2026-GIT 团队 Git 协作流程|GIT]] |
| **不知道笔记该叫啥** | [[00_Team/Guidelines/命名规范]] §2 + 反模式 |
| **不确定能不能写某个目录** | 速查卡 2 / §5 写盘边界 |
| **Claudian 怎么用 / 配 token** | [[团队-Obsidian-Git-接入SOP]] · 老问题问 @marx |
| **AI 协作方法** | [[AI协作方法]] |
| **MCP / 工具设计** | [[MCP-server设计与公司大脑工作流]] |
| **IDB 世界观问题** | [[IDB-MOC]] / 问 @marx |
| **Mnemosyne 银河遗纪问题** | [[Mnemosyne-银河遗纪/README]] / 问 @marx |
| **Git 冲突搞不定** | 先 `git stash` 自救,然后问 @marx,**不要硬 push** |
| **PAT 过期 / 泄露** | 重新生成,详 [[团队-Obsidian-Git-接入SOP#7 常见问题 FAQ|SOP FAQ Q2]] |
| **其他** | @marx |

---

## 8. 重要文件速查

> 新成员**第一周内**至少看一遍

| 优先级 | 文件 | 作用 |
|---|---|---|
| 🔴 必看 | `CLAUDE.md`(根) | vault 工作约定 + AI 写盘边界(给 AI 看,也给你看) |
| 🔴 必看 | **本文件 ONBOARDING.md** | 接入流程(你正在看) |
| 🔴 必看 | [[00_Team/Guidelines/命名规范]] | 6 个实体前缀 + aliases + 反模式 |
| 🔴 必看 | [[团队-Obsidian-Git-接入SOP]] | PAT + Obsidian Git 配置 + PR 演练 |
| 🟡 推荐 | [[平台-档-2026-GIT 团队 Git 协作流程]] | Git 工作流权威源(SOP 的上游) |
| 🟡 推荐 | [[首页]] | vault 总入口 + IP 矩阵 |
| 🟡 推荐 | [[IDB-MOC]] | IDB IP 的总入口(IDB 团队必看) |
| 🟡 推荐 | [[Mnemosyne-银河遗纪/README]] | Mnemosyne IP 入口(Mnemosyne 团队必看) |
| 🟢 选看 | [[MCP-server设计与公司大脑工作流]] | 我们为什么这么做 |
| 🟢 选看 | [[lessons-vault治理]] | 别人踩过的坑 |
| 🟢 选看 | [[2-领域 Areas/团队 lessons/_索引]] | 团队 lessons 入口 |

---

## 9. Onboarding 完成检查清单

走到这里,你应该:

**环境**
- [ ] Obsidian 能打开 vault
- [ ] `claude --version` 能输出版本号
- [ ] 选好了登录方式(Team OAuth / Pro OAuth / API key 三选一)
- [ ] 生成了 GitHub PAT 并存到密码管理器

**配置**
- [ ] Claudian 侧边栏能跑出响应
- [ ] Claudian 测试 prompt(§3.3)能答出"你的自由区在 `20_Members/{你}/`"
- [ ] `.claudian/claudian-settings.json` 里 `userName` = 你的英文名

**Git 流程**
- [ ] `git pull` 跑通
- [ ] 切过一次自己的 branch
- [ ] **开过一次 PR**(就算只是 typo 也算)

**认知**
- [ ] 看完 `CLAUDE.md` + 本文件 + [[00_Team/Guidelines/命名规范]]
- [ ] 能背出"四档写盘边界"(✅ 自由 / ⚠️ 确认 / ❌ 禁写 / 🚫 批量上限)
- [ ] 知道自己负责的目录在哪(问 @marx)
- [ ] 知道 6 个实体前缀(`人物_` `产品_` `公司_` `模型_` `概念_` `主题_`)

**首次提交(作为里程碑)**
- [ ] 在 `20_Members/{你的英文名}/Drafts/` 写一份"我是谁 + 我接手什么"的简短自介(自由区,先随便写)
- [ ] 走 §4.2 流程开 PR,把自介挪到对应的提案区:
  - 编剧 → `10_Submissions/Writers/{你的英文名}/intro.md`
  - 导演 → `10_Submissions/Directors/{你的英文名}/intro.md`
  - `{你的英文名}/` 子目录目前是**空的**,需要你自己 mkdir(在 Obsidian 里 = 新建文件时把路径打全,Obsidian 会自动建中间目录)
- [ ] PR merge 后,你就有了:① 团队公共可见的自介、② 跑通的 Git/PR 链路、③ 一个长期专属的 `10_Submissions/{角色}/{你}/` 提案目录

完成全部 = 接入成功 🎉

---

## Changelog

- **v1.1** · 2026-05-25 · @marx + Claudian · 五点升级
  - §1.4 改写:Claude 登录三选一(Team / Pro OAuth / API Key)
  - §2 改写:仓库 URL → `swgn100k/company-brain`、加 §1.7 PAT 前置
  - §4.2 改写:main 已保护,改 branch + PR 流程
  - §4.3 改写:PARA 表 + 团队三件套写权列
  - §4.5/4.6 新增:命名规范速查 + 团队 lessons 提交
  - §5 改写:四档写盘边界(来自 CLAUDE.md 头部)
  - §6 改写:自由写盘区 = `20_Members/{你}/**`
  - §8 改写:必读清单加 [[00_Team/Guidelines/命名规范]] + [[团队-Obsidian-Git-接入SOP]] + [[平台-档-2026-GIT 团队 Git 协作流程]]
  - §9 改写:checklist 扩成 4 组 + 首次 PR 里程碑
  - 顶部新增:4 张速查卡
- **v1.0** · 2026-05-22 · @marx + @claude · 首版 · 8 人团队接入

---

## 相关笔记

- 上游(权威源):[[CLAUDE]] · [[平台-档-2026-GIT 团队 Git 协作流程]]
- 同级(必看):[[00_Team/Guidelines/命名规范]] · [[团队-Obsidian-Git-接入SOP]]
- 下游 / 衍生:[[首页]](vault 总入口) · [[lessons-vault治理]]
- 方法论:[[MCP-server设计与公司大脑工作流]] · [[AI协作方法]]
- IP 入口:[[IDB-MOC]] · [[Mnemosyne-银河遗纪/README]]
