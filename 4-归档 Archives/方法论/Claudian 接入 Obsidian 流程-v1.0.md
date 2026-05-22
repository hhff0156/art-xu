---
date: 2026-05-21
type: methodology
status: archived
archived_date: 2026-05-21
tags:
  - methodology
  - claudian
  - obsidian
  - 接入流程
  - 已归档
related:
  - "[[Obsidian-Pipeline-Methodology]]"
  - "[[学习 Obsidian]]"
  - "[[obsidian 从 0 到熟悉]]"
ACCESS_LEVEL: CREATOR
---

# Claudian 接入 Obsidian 流程 · v1.0

> 文档类型:**流程方法论 / 一次性接入指南**
> 创建:@marx + @claude · 2026-05-21
> 状态:**已归档**(参考用,接入完成后不再活动维护)
> 适用对象:任何想把 Claudian(Obsidian AI 助手)接入自己 vault 的人

---

## 0. 它是什么 · 三句话讲清

1. **Claudian** = 一个 Obsidian 社区插件,把 Claude Code(命令行 AI Agent)接到 Obsidian 侧边栏里,直接读写你的 vault。
2. **不是** Claude 网页版的套壳,**是**真正的 Agent —— 它能跑 bash、读多个文件、改文件、批量重构、调 MCP。
3. **vault = 工作目录**:Claudian 把整个 Obsidian vault 当成 Claude Code 的项目根目录,所以"对话上下文"和"文件系统"是同一个。

---

## 一、前置准备(15 分钟)

### 1.1 环境要求

| 项目 | 最低 | 推荐 |
|---|---|---|
| 操作系统 | macOS / Windows / Linux | macOS(我用这个) |
| Obsidian | 1.5+ | 最新版 |
| Node.js | 18+ | 20 LTS |
| 终端 | 任意 | zsh + iTerm2 |
| Anthropic API Key | 必须 | Pro / Max 订阅 或 API 余额 |

### 1.2 安装 Claude Code CLI

```bash
# macOS / Linux(npm 全局)
npm install -g @anthropic-ai/claude-code

# 验证
which claude
claude --version
```

记下 `which claude` 的输出路径(例如 `/Users/你/.local/bin/claude`),后面 Claudian 设置里要填。

### 1.3 设置 API Key

```bash
# 临时(单 shell)
export ANTHROPIC_API_KEY="sk-ant-xxx"

# 永久(zsh)
echo 'export ANTHROPIC_API_KEY="sk-ant-xxx"' >> ~/.zshrc
source ~/.zshrc

# 或者用 Claude Code 自带的登录
claude login
```

### 1.4 准备一个 vault

- 新建空 vault,或者直接用已有 vault。
- **强烈建议**:接入前先做一份 zip 备份 → `~/Desktop/vault-backup-YYYY-MM-DD.zip`。Claudian 在 `permissionMode: yolo` 下是会改文件的,改之前先有"硬底"。

---

## 二、装 Claudian 插件(5 分钟)

### 2.1 通过社区市场

1. Obsidian → 设置 → **第三方插件** → 关闭"安全模式"
2. **浏览** → 搜 `Claudian` → 安装 → 启用
3. 看到右侧栏出现 Claudian 图标,即装好

### 2.2 通过手动方式(适用于市场未上架时)

```bash
cd "你的vault绝对路径/.obsidian/plugins/"
git clone https://github.com/<官方仓库>/claudian.git
cd claudian
npm install && npm run build
```

然后 Obsidian → 设置 → 已安装插件 → 刷新 → 启用 Claudian。

---

## 三、首次配置(10 分钟)

### 3.1 在 Claudian 设置面板里填

| 配置项 | 推荐值 | 说明 |
|---|---|---|
| `userName` | 你的名字(英文) | 给 AI 自报家门用,例如 `marx` |
| `permissionMode` | **`acceptEdits`**(新手) / `yolo`(熟手) | yolo = 不再每次确认改文件 |
| `model` | `sonnet`(性价比) / `opus`(复杂任务) | 4.5 起 opus 很强但贵 |
| `cliPath` / `cliPathsByHost` | `which claude` 的路径 | 必填,否则发不出请求 |
| `mediaFolder` | `attachments` | 图片下载默认存放位置 |
| `locale` | `zh-CN` | 中文界面 |
| `chatViewPlacement` | `right-sidebar` | 右侧栏 |
| `thinkingBudget` | `medium` / `high` | 思考预算,high 适合长链推理 |

> [!tip] 我的实际配置参考
> 见 vault `.claudian/claudian-settings.json` —— 那是已经在跑的真实样本(@marx 2026-05-21)。

### 3.2 写一份 CLAUDE.md(vault 根目录)

这是**最重要的一步**。它是 Claudian 每次唤起时的"系统设定"。

最小可用模板:

```markdown
# CLAUDE.md — 我的 vault 工作约定

## 0. 仓库性质
- 这是一个 Obsidian Vault
- 所有 .md 按 Obsidian Flavored Markdown 处理

## 1. 工作规范
- 优先使用 [[wiki-link]] 而非普通 markdown 链接
- 不要破坏已有反向链接
- 移动 / 重命名前必须先列受影响清单,征求我确认

## 2. 安全规则
- 默认不动 .obsidian / .claudian / .claude
- 默认不动附件(.png/.jpg/.mp4 等)和 .canvas / .base 文件
- 批量操作前先列计划

## 3. 我的偏好
- step-by-step,不跳步
- 关键决策让我挑,不替我决定
- 简洁结构化中文输出
```

把这份文件放在 vault 根 `CLAUDE.md`。Claudian 启动时会自动读它。

参考样本:vault 根 `/CLAUDE.md`(@marx 实际在用)。

### 3.3 启动一次对话验证

1. 点右侧栏 Claudian 图标
2. 在输入框打:`你好,请用一句话总结一下你看到的 vault 结构`
3. 如果它能列出你的目录(说明读到了 CLAUDE.md + 能跑 ls)→ ✅ 接入成功

---

## 四、目录结构与三个隐藏目录

接入完成后,vault 根会出现 / 用到三个隐藏目录:

```
vault/
├── .obsidian/        ← Obsidian 自己的配置(主题/插件/快捷键),Claudian 默认不动
├── .claudian/        ← Claudian 自己的配置和会话历史
│   ├── claudian-settings.json    ← §3.1 配的所有项落地处
│   └── sessions/                 ← 历史对话存档
└── .claude/          ← Claude Code CLI 的项目配置
    ├── agents/                   ← 自定义 sub-agents 定义
    ├── commands/                 ← 自定义 slash commands(/xxx)
    ├── skills/                   ← 自定义 skills(SKILL.md)
    └── settings.local.json       ← 本机覆盖配置(MCP / hooks)
```

| 目录 | 谁在管 | 你日常会改什么 |
|---|---|---|
| `.obsidian/` | Obsidian | 装插件 / 改主题(用 Obsidian 设置面板) |
| `.claudian/` | Claudian | 改 §3.1 的设置(用 Claudian 设置面板) |
| `.claude/` | Claude Code CLI | 写自定义 skills / commands / agents / MCP |

**关键:三个目录都不建议手改 JSON,优先走 UI / 文档化写法。**

---

## 五、PARA 组织 + Claudian 协同(推荐架构)

vault 用 PARA(Projects / Areas / Resources / Archives)四目录组织:

```
vault/
├── 1-项目 Projects/      ← 有截止时间的事
├── 2-领域 Areas/         ← 长期责任(健康 / 财务 / IP)
├── 3-资源 Resources/     ← 参考资料(教程 / 方法论)
├── 4-归档 Archives/      ← 已完成 / 不再活动
├── 9-Inbox/              ← 待分类
└── CLAUDE.md             ← Claudian 系统约定
```

**Claudian 在 PARA 下的工作模式**:

| 我说什么 | Claudian 应该做什么 |
|---|---|
| "给我做一份 X 流程文档" | 写到 `3-资源 Resources/` 或 `4-归档 Archives/方法论/` |
| "把 Y 项目落地" | 在 `1-项目 Projects/` 下建子目录 |
| "归档 Z" | 移动到 `4-归档 Archives/` 对应子目录 |
| "记录一条教训" | 追加到 `2-领域 Areas/<领域>/lessons.md` |

---

## 六、日常使用流程(5 个最常见动作)

### 6.1 打开 / 切换会话

- **新会话**:Claudian 面板顶部 `+` 按钮
- **多 tab 并行**:配置里 `maxTabs: 4`(可改),不同任务用不同 tab
- **接力上次会话**:对话历史在 `.claudian/sessions/`,但通常用"接力文档"模式更稳(见 §6.5)

### 6.2 给 Claudian 喂上下文

四种方式从简到繁:

1. **当前笔记**:打开某个 note,Claudian 会自动捕获 `<current_note>` 标签
2. **选中文本**:在编辑器选中文字 → `<editor_selection>` 自动传入
3. **@提及**:在输入框打 `@文件名`,Claudian 会去读这份文件
4. **持久路径**:配置 `persistentExternalContextPaths`,每次会话自动带

### 6.3 让它改文件

```text
你打:把 [[我的笔记]] 里所有"知識"改成"知识"
Claudian:
  1. Read 文件
  2. 列出准备改的 diff
  3. (acceptEdits 模式)请你确认 / (yolo 模式)直接改
  4. 输出 ✅
```

> [!warning] 关于 yolo 模式
> `permissionMode: yolo` 是"不再问,直接干"。**只有在你完全信任 prompt 质量 + 有备份 + CLAUDE.md 写得严谨**时才用。否则用 `acceptEdits`,每次让你看 diff 再敲回车。

### 6.4 让它跑命令

Claudian 可以直接跑 bash(因为底层是 Claude Code):

```text
你打:扫一下 vault 里所有空白的 .md
Claudian:跑 find / wc → 列结果
```

> [!important] 沙箱
> 默认有沙箱限制:不能 sudo / 不能改 ~/.zshrc / 不能下载外部代码包(npm/pip 等需放行)。如需放行,改 `.claude/settings.local.json` 里的 `permissions.allow`。

### 6.5 接力文档(跨会话延续)

单次会话有 context 上限(通常 200k tokens)。长项目用**接力文档模式**:

```
1. 这次会话结束前,让 Claudian 写一份 接力文档-YYYY-MM-DD.md
   - 包含:项目背景 / 已锁定决策 / 今日完成 / 当前断点 / 下一步
2. 下次开新会话,第一句话:"读 接力文档-YYYY-MM-DD.md,继续"
3. Claudian 读完后,直接从断点继续
```

参考样本:[[接力文档-步骤5启动-2026-05-21]](@marx 实际用的接力文档)。

---

## 七、进阶能力(可选)

### 7.1 自定义 Skills(`.claude/skills/`)

Skill = 一份 SKILL.md + 配套资源,Claudian 看到匹配场景会自动调用。

例子:写一份"每日回顾 Skill",每次你打 `/daily`,它就按你的模板生成今日笔记。

### 7.2 自定义 Commands(`.claude/commands/`)

Slash command,例子:`/review` 触发"评审委员会评分"流程。

### 7.3 Sub-agents(`.claude/agents/`)

主 Claudian 可以 spawn 子 agent 做独立任务(并行 / 隔离上下文)。例子:`Explore` 子 agent 专门做代码搜索。

### 7.4 MCP Server(`.claude/settings.local.json`)

接入外部工具:Gmail / Chrome / Notion / 你自己的脚本。

例子(已配):`mcp__claude-in-chrome__*` 让 Claudian 能开 Chrome 标签页、读取页面、自动填表。

---

## 八、安全清单(接入前 + 接入后各过一遍)

接入**前**:

- [ ] vault 已 zip 备份到桌面(本机)
- [ ] vault 已 push 到 GitHub 私库(远端)
- [ ] `.obsidian/` 已纳入备份范围(主题/插件配置)
- [ ] CLAUDE.md 第一稿写好,§2 安全规则覆盖你最看重的几条

接入**后**(每次 yolo 模式批量操作前):

- [ ] Claudian 给出的"计划"已逐行看过
- [ ] 列出的"受影响文件清单"我认得
- [ ] 关键 canon / 模板文件不在被改名单里
- [ ] 准备好"Ctrl+C 中断 + git restore" 兜底

---

## 九、常见坑(踩过的)

| 现象 | 原因 | 解决 |
|---|---|---|
| Claudian 启动后无反应 | `cliPath` 没填 / 路径错 | 重新 `which claude` 然后填 |
| API 429 / quota | API Key 余额不足 / 触发速率 | 充值 / 等几分钟 / 切 sonnet |
| 改完文件 Obsidian 看不到 | 缓存,不重要 | Ctrl/Cmd+R 刷新 vault |
| 中文路径乱码 | shell 编码问题 | 路径用双引号包,zsh 改 `LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8` |
| Claudian 跑 bash 卡住 | 命令需要交互(`git rebase -i` 等) | 永远用非交互 flag(`-y`、`--no-edit`) |
| 误删文件 | yolo 模式 + 模糊指令 | 立刻 `git restore`;没 git 就用 `~/Desktop/vault-backup.zip` |

---

## 十、什么时候**不**用 Claudian

- **附件密集型**:大量图片 / 视频整理,Claudian 不擅长可视化处理
- **强保密笔记**:个人日记 / 财务 / 治疗记录,API 调用会上传文本到 Anthropic
- **极简纯写作**:你只是想纯写字,Claudian 反而打断节奏

→ 对这些场景,关掉插件,把 Obsidian 当纯笔记本用。

---

## 十一、推荐起步路径(给完全新手)

第 1 天(1 小时):
1. 备份 vault(zip)
2. 装 Claude Code CLI + 验证
3. 装 Claudian + 配 cliPath + model=sonnet
4. 写 CLAUDE.md 最小版(§3.2)
5. 发一句"你好",看到响应即 ✅

第 2-3 天(2 小时):
6. 用 Claudian 做 3 件小事:整理一份笔记 / 改一处错别字 / 总结一篇长文
7. 阅读它每次给的"计划",感受 acceptEdits 节奏

第 4-7 天(累计 4 小时):
8. 引入 PARA 结构(如果还没)
9. 学接力文档模式
10. 试 `/` slash command(如果有自带的)

第 2 周:
11. 慢慢从 acceptEdits 切到 yolo(只在重复性强的场景)
12. 写第一个自定义 skill 或 command
13. 装一个 MCP(推荐 claude-in-chrome,体感最强)

---

## Changelog

- **v1.0** · 2026-05-21 · @marx + @claude · 初版 · 接入完成后即归档

---

## 相关笔记
- 上游:[[Obsidian-Pipeline-Methodology]]
- 同级:[[学习 Obsidian]]、[[obsidian 从 0 到熟悉]]
- 下游/衍生:[[接力文档-步骤5启动-2026-05-21]](接力文档实战样本)
- 引用术语:(无 IDB 专属术语)
