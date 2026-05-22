---
date: 2026-05-22
type: onboarding
status: active
tags:
  - onboarding
  - team
  - vault治理
audience: 新加入团队的成员(编剧 / 导演)
estimated_time: 30 分钟
---

# 团队 Onboarding · company-brain

> 你好,欢迎加入 marx-film-co 团队 👋
>
> 这份文档教你**在自己电脑上跑起来这套"公司大脑"**(vault + AI 助手),30 分钟可以走完。

---

## 0. 这个仓库是什么

`company-brain` 是我们整个公司的"集体记忆":

- **所有 IP 的 canon**(IDB 世界观、人物、规则)
- **所有故事的工作文件**(剧本、分镜、视觉风格)
- **所有人的方法论**(怎么写故事、怎么跟 AI 协作、怎么开会)
- **所有教训**(L-VLT-xxx 教训库)
- **AI 助手的配置**(`.claude/skills/` `.claudian/`)

→ **你 clone 下来这个仓库,装上 Obsidian + Claudian,就能立刻和团队同步**。

---

## 1. 装环境(15 分钟)

### 1.1 macOS / Windows / Linux 都行

我们的工作机假设 macOS,但 Windows / Linux 也能用,部分命令换写法。

### 1.2 装 Obsidian(笔记容器)

下载:[https://obsidian.md](https://obsidian.md) → 安装到 Applications/

### 1.3 装 Claude Code CLI(AI 引擎)

```bash
# macOS / Linux:
npm install -g @anthropic-ai/claude-code

# 验证
claude --version
which claude   # 记下这个路径,后面要填
```

### 1.4 申请 / 拿 Claude API Key

两条路:
- **A**:跟 @marx 要"团队订阅"的子账号(推荐)
- **B**:自己去 [console.anthropic.com](https://console.anthropic.com) 充值 API 余额

拿到 key 后:

```bash
echo 'export ANTHROPIC_API_KEY="sk-ant-xxx"' >> ~/.zshrc
source ~/.zshrc
```

### 1.5 装 Git(如果没有)

```bash
git --version  # 检查
# 没有的话:
xcode-select --install  # macOS
```

### 1.6 装 gh CLI(可选但推荐)

[https://cli.github.com](https://cli.github.com) → `gh auth login`(用你被加进 marx-film-co 的 GitHub 账号)

---

## 2. 拉下 vault(5 分钟)

```bash
# 推荐位置:~/Documents/(跟 @marx 保持一致)
cd ~/Documents
git clone https://github.com/nbswgn100k-boop/company-brain.git "Obsidian Vault"
cd "Obsidian Vault"
```

### 2.1 在 Obsidian 打开它

Obsidian → Open another vault → 选 `~/Documents/Obsidian Vault/`

---

## 3. 配置 Claudian(10 分钟)

`.claudian/` 目录在 vault 里,但 `.claudian/claudian-settings.json` 是**本机配置**(每个人不同),没提交。你需要自己建一份。

### 3.1 装 Claudian 插件

Obsidian → 设置 → 第三方插件 → 关闭"安全模式" → **已安装插件**(因为 `.obsidian/plugins/claudian/` 已经被同步过来)→ 启用 Claudian

### 3.2 写自己的 `claudian-settings.json`

打开 Claudian 侧边栏 → 设置 → 按下面填:

| 字段 | 填什么 |
|---|---|
| `userName` | 你的英文名(给 AI 自报家门) |
| `cliPath` | 你之前 `which claude` 的路径 |
| `model` | `sonnet`(性价比) / `opus`(复杂任务) |
| `permissionMode` | **首选 `acceptEdits`**(熟悉后再切 yolo) |
| `mediaFolder` | `attachments` |
| `locale` | `zh-CN` |

→ 设置面板里也可以直接 import 一份模板,问 @marx 要 `claudian-settings.template.json`。

### 3.3 第一次跑通

Claudian 侧边栏:打"`你好,请用一句话总结一下你看到的 vault 结构`"

如果能列出目录(说明读到了 CLAUDE.md)→ ✅

---

## 4. 日常协作流程

### 4.1 开工前

```bash
cd ~/Documents/Obsidian\ Vault
git pull
```

或者用 Obsidian 内置的 obsidian-git 插件(已装):`Cmd+P` → "Obsidian Git: Pull"

### 4.2 收工前

```bash
git add -A
git commit -m "你的工作摘要"
git push
```

或者 obsidian-git 自动 commit(可在插件设置里开"auto-backup")。

### 4.3 写笔记的 PARA 归位

| 你要写什么 | 放在哪里 |
|---|---|
| 有截止日期的事 | `1-项目 Projects/` |
| 长期责任(IP / 健康 / 习惯) | `2-领域 Areas/` |
| 参考资料 / 教程 | `3-资源 Resources/` |
| 已完成 / 归档 | `4-归档 Archives/` |
| 想不清楚先扔 | `9-Inbox/` 或 `Inbox/` |

### 4.4 跟其他人不冲突

| 场景 | 做法 |
|---|---|
| 你负责"化妆镜"剧本 | 主写 `1-项目 Projects/IDB/化妆镜/` 下文件,别人不动 |
| 公共 canon(`_canon/`) | 改前先 @marx 同步 |
| 教训库 / 方法论 | append 自己一条,不删别人的 |
| 接力卡 | 写新文件,不改别人的 |

---

## 5. 不要做这些(会出事)

- ❌ **不要**改 `.obsidian/workspace.json`(per-user,会污染别人布局)—— `.gitignore` 已排除
- ⚠️ **`.claudian/sessions/` 是团队共享的会话索引**(只含 metadata:标题 / 时间 / token 用量,**不含对话正文**)—— 它会被 commit。所以你跟 Claudian 起过哪些会话(标题层),团队成员能看到;但具体对话内容只有你本机能拉到
- ❌ **不要**提交 API key / token 到任何文件(包括 markdown)
- ❌ **不要**用 yolo 模式让 AI 改 `_canon/` / `_admin/` —— 这些是公共契约,要 @marx 拍板
- ❌ **不要**改 `CLAUDE.md`(vault 工作约定,改之前 @marx 同意)
- ❌ **不要** force push / rebase main —— 8 个人都在用

## 6. 你可以放心做这些

- ✅ 在自己负责的故事目录里随便写 / 删 / 改
- ✅ 装 / 卸 Obsidian 插件(本地体验,不影响别人)
- ✅ 试 Claudian 的各种 prompt
- ✅ 改自己的 `claudian-settings.json`(本机,不会推上去)
- ✅ 在 `9-Inbox/` 写草稿
- ✅ 给 `2-领域 Areas/vault治理/lessons-vault治理.md` 追加教训

---

## 7. 出问题找谁 / 在哪里查

| 问题 | 去哪里 |
|---|---|
| **Obsidian 死链 / wikilink 不对** | 看 [[lessons-vault治理]] · L-VLT 教训库 |
| **Claudian 怎么用** | 看 [[Claudian 接入 Obsidian 流程-v1.0]] |
| **怎么跟 AI 协作** | 看 [[AI协作方法]] |
| **MCP / 工具设计** | 看 [[MCP-server设计与公司大脑工作流]] |
| **IDB 世界观问题** | 看 [[IDB世界观-主-v2.1]] / 问 @marx |
| **Git 冲突** | 先 `git stash` 自救,然后问 @marx |
| **其他** | @marx |

---

## 8. 重要文件速查

> 这些文件**新成员第一周内**至少看一遍

| 文件 | 作用 |
|---|---|
| `CLAUDE.md`(根) | vault 工作约定(给 AI 看,也给你看) |
| **本文件 ONBOARDING.md** | 接入流程(你正在看) |
| [[IDB-MOC]] | IDB IP 的总入口 |
| [[MCP-server设计与公司大脑工作流]] | 为什么我们这么做 |
| [[lessons-vault治理]] | 别人踩过的坑 |
| `首页.md`(根) | vault 总入口 |

---

## 9. Onboarding 完成检查清单

走到这里,你应该:

- [ ] Obsidian 能打开 vault
- [ ] Claudian 侧边栏能跑出响应
- [ ] `git pull` / `git push` 跑通
- [ ] 看完 `CLAUDE.md` + 本文件
- [ ] 找到自己负责的目录(问 @marx)
- [ ] 在 `9-Inbox/` 写一份"我是谁 + 我接手什么"的简短自介

完成第 6 步,就算接入成功 🎉

---

## Changelog

- **v1.0** · 2026-05-22 · @marx + @claude · 首版 · 8 人团队接入

---

## 相关笔记
- 上游:[[Claudian 接入 Obsidian 流程-v1.0]](个人接入)
- 同级:[[MCP-server设计与公司大脑工作流]](方法论来源)
- 下游/衍生:`首页.md`(vault 总入口)、[[CLAUDE]](AI 工作约定)
- 引用术语:[[lessons-vault治理]]
