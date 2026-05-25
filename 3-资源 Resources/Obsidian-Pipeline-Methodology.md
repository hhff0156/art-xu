---
date: 2026-05-20
type: methodology
tags:
  - methodology
  - obsidian-pipeline
  - ai-pipeline
related:
  - "[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]"
  - "[[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]]"
  - "[[3-资源 Resources/AI Digest wiki/概念/概念_PARA]]"
  - "[[3-资源 Resources/AI Digest wiki/概念/概念_Skills]]"
  - "[[3-资源 Resources/AI Digest wiki/概念/概念_MCP]]"
  - "[[团队-Obsidian-Git-接入SOP]]"
source_project: "[[1-项目 Projects/follow builders pipeline/todo|follow-builders]]"
---

# Obsidian 信息管道项目方法论

## 这份文档的来源

来自 2026 年 5 月 20 日一次完整项目的流程整理 ——「follow-builders → AI Builders Digest → Obsidian PARA vault」的端到端搭建。从看到 GitHub 仓库到全自动每日运行,大约 6 小时。

适用于:**任何"定时抓取外部内容 + 用 AI 处理重组 + 写入 Obsidian 知识库"的项目**。

下一个适用场景(本文档以此为对照案例):**AI 电影知识点提取** —— 从影评、letterboxd、电影播客等源,自动提取「电影 → 主题 → 关键洞察」,写入 vault 形成可累积的电影知识图谱。

---

## 一、可复用的核心架构

```
┌─────────────────────────────────────────────────────────┐
│ 1. 数据采集层(可选择中心化 or 本地化)                       │
│    - 中心化:订阅别人维护的 feed                            │
│    - 本地化:自己用 GitHub Actions / 本地脚本抓             │
└────────────────────┬────────────────────────────────────┘
                     ↓ JSON / 结构化数据
┌─────────────────────────────────────────────────────────┐
│ 2. 触发层                                                  │
│    - launchd (macOS) / cron (Linux)                       │
│    - pmset 自动唤醒(Mac 合盖场景)                         │
└────────────────────┬────────────────────────────────────┘
                     ↓ 定时调用
┌─────────────────────────────────────────────────────────┐
│ 3. 包装脚本层(run-*.sh)                                    │
│    - 处理 PATH / shell 环境                                │
│    - 调用 Claude Code (claude -p)                          │
│    - 失败通知 + 日志                                       │
└────────────────────┬────────────────────────────────────┘
                     ↓ 提示词 + 数据
┌─────────────────────────────────────────────────────────┐
│ 4. AI 处理层(Claude Code + SKILL.md)                      │
│    - SKILL.md:剧本,告诉 Claude 怎么做                     │
│    - prompts/*.md:各种摘要风格规则                        │
│    - 命名规范:跟你 vault 的 PARA 结构对齐                 │
└────────────────────┬────────────────────────────────────┘
                     ↓ markdown 输出
┌─────────────────────────────────────────────────────────┐
│ 5. 投递层(deliver-obsidian.cjs)                           │
│    - 写主文档(总览/日报/索引)                            │
│    - 拆分独立内容 note                                     │
│    - 自动建立反向链接图                                   │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│ 6. Obsidian vault(已有 PARA 结构)                         │
│    - 自动反链到现有 entity hub(人物 / 公司 / ...)         │
│    - 时间累积形成知识图谱                                  │
└─────────────────────────────────────────────────────────┘
```

---

## 二、5 个核心决策(每个新项目都要回答)

### 决策 1:数据源在哪?谁来抓?

| 选项 | 适合场景 | 代价 |
|---|---|---|
| 用别人维护的中心 feed | 主题已有现成 skill(如 follow-builders) | 受限于别人选的源 |
| 自己用 GitHub Actions 抓 | 想完全自主选源 | 需要 API key + 维护 |
| 本地脚本抓 | 不想暴露 key 到 GitHub | Mac 必须开机才抓 |

**电影场景**:可能是「GitHub Actions 定时抓 letterboxd RSS + 几个影评博客 RSS + 用 yt-dlp 拿电影播客」的混合。

### 决策 2:用什么 AI 处理?

| 选项 | 月成本 | 易用度 |
|---|---|---|
| Claude Code + Pro/Max 订阅 (今天用的) | $20-200/月 | 最简单 |
| Anthropic API key (pay-as-you-go) | 按 token | 中等,可控 |
| OpenAI / 其他 | 视情况 | 取决于工具 |
| 本地 Ollama | 0 | 慢,质量低 |

**电影场景**:推荐还是 Claude Code,因为电影内容需要好的中文 + 文化理解。

### 决策 3:触发频率

- **每天一次**:适合信息流(本次)、新闻
- **每周一次**:适合深度内容(影评、长文)
- **手动触发**:适合"想看时再看"的场景
- **事件触发**:某 RSS 有新内容立即触发(更复杂)

**电影场景**:每周一次比较合理(影评不会每天产出大量),周日晚上跑一次总结这周看的电影。

### 决策 4:集成深度(关键!)

| 层次 | 投入 | 收益 |
|---|---|---|
| L1: 一个 markdown 落到 Inbox | 半天 | 看着方便,知识没沉淀 |
| L2: 拆分独立 note + 反链 (本次最终) | 1-2 天 | 与 PARA entity hub 联动 |
| L3: 反向喂回 AI(让历史笔记影响新摘要) | 1 周 | 个性化越来越强 |

**电影场景**:L2 起步。每个电影自动一个 note,与「导演_xx」「演员_xx」「类型_xx」反链。

### 决策 5:失败处理

- macOS 通知中心(短期可见)
- 写一个"❌ Failed" note 到 vault Inbox(长期可见,推荐)
- email / Telegram 推送(过度,除非真很关键)

**电影场景**:同今天的方案。

---

## 三、7 个步骤(对应今天的执行流)

每个新项目都按这个顺序走,跳步骤会踩坑。

### Step 1:Skill 主体(SKILL.md)

**今天**:用 zarazhangrui/follow-builders 现成的。

**新项目**:要么找现成 skill(在 ClawHub / GitHub 搜),要么自己写。

自己写的最小结构:
```
your-skill/
├── SKILL.md           # 剧本,告诉 Claude Code 怎么做
├── config/
│   └── sources.json   # 抓取源列表
├── prompts/
│   ├── summarize-*.md # 各种摘要风格
│   └── digest-intro.md
├── scripts/
│   ├── fetch-content.js   # 抓
│   ├── prepare-digest.js  # 整理
│   └── deliver-*.js       # 投递(关键改动点)
└── feed-*.json        # GitHub Actions 写入的数据
```

### Step 2:用户配置(~/.your-skill/config.json)

```json
{
  "frequency": "daily | weekly",
  "deliveryTime": "07:00",
  "timezone": "Asia/Shanghai",
  "language": "bilingual | en | zh",
  "delivery": {
    "method": "obsidian",
    "obsidian": {
      "vaultPath": "/path/to/vault",
      "subfolder": "Inbox/...",
      "itemsSubfolder": "Inbox/.../Items",
      "onConflict": "append",
      "addFrontmatter": true,
      "splitItems": true
    }
  }
}
```

**重点**:配置文件放在 `~/.your-skill/`,不要放在 skill 目录里 —— 这样 `git pull` 升级 skill 不会冲掉用户配置。

### Step 3:投递脚本(deliver-obsidian.cjs)

**最重要的可复用资产**。今天写的版本可以直接套用,只需要改这几个地方:

1. `parseSections()` 里 `detectSourceType()` 的正则 —— 改成你新项目的 section 关键字
2. `categorizeEntities()` —— 改成你的实体类型前缀

**电影场景的 categorize**:
```javascript
function categorizeEntities(wikilinks) {
  const movies = [];      // [[电影_xxx]]
  const directors = [];   // [[导演_xxx]]
  const actors = [];      // [[演员_xxx]]
  const genres = [];      // [[类型_xxx]]
  const themes = [];      // [[主题_xxx]]
  const decades = [];     // [[年代_xxx]]
  // ...
}
```

文件命名规则、frontmatter 字段、反链格式都可以照搬。

### Step 4:包装脚本(run-*.sh)

这个**几乎不用改**。今天踩的坑都已经填好:

```bash
#!/bin/zsh -l                                # 关键!load .zshrc
export PATH="$HOME/.local/bin:...:$PATH"     # 兜底
# ... 日志、调 claude -p、失败处理 ...
```

可以直接复制 `~/.follow-builders/run-digest.sh` 改个项目名。

### Step 5:launchd plist

也几乎不用改,改 Label / Path / Hour / Minute 就行。文件:
```
~/Library/LaunchAgents/com.user.{你的项目}.plist
```

记得 `launchctl bootstrap` 加载。

### Step 6:测试

**严格按这个顺序**(今天的血泪经验):

1. 直接跑 `~/.your-skill/run-*.sh` —— 验证脚本本身
   - 第一次大概率失败 → 看 digest.error.log → 99% 是 PATH 问题
2. 跑通后,用 `launchctl kickstart -k gui/$(id -u)/com.user.xxx` —— 验证 launchd 触发
3. 跑通后,等下一个真实定时点 —— 验证 pmset 唤醒

**不要跳到 launchd 之前就配 pmset / cron**。会让 debug 复杂 10 倍。

### Step 7:升级(拆分 + 命名规范 + 反链)

L1 跑通(单文件落地)之后再做 L2 升级。今天的顺序:
- 改 config.json:`onConflict: "append"`
- 追加 SKILL.md:命名规范段
- 重写 deliver-*.cjs:拆分 + frontmatter + 反链

**关键提示**:这步用 Claude.ai 网页对话(像今天我们做的)生成所需文件 → 下载到桌面 → 一行 `cat` 命令追加/覆盖。不要在终端粘贴大段 heredoc(会被截断)。

---

## 四、新项目快速适配清单(以 AI 电影为例)

| 组件 | follow-builders 怎么写的 | AI 电影怎么改 |
|---|---|---|
| 数据源 | X 推文 / YouTube / 博客 | letterboxd / IMDB / 影评博客 / 电影播客 |
| 实体类型 | 人物/公司/产品/模型/概念 | 电影/导演/演员/类型/主题/年代 |
| 文件夹结构 | Inbox/AI Digest/ + Items/ | Inbox/电影笔记/ + Films/ |
| 主文档 | 每日 digest | 每周观影记录 |
| 内容 note | 每个 builder 一篇 | 每部电影一篇 |
| 时间触发 | 每天 7:00 | 每周日 21:00 |
| 反链对象 | 人物_xx 公司_xx | 导演_xx 演员_xx 类型_xx |
| SKILL.md 风格指引 | "Follow builders, not influencers" | "提取核心电影哲学,不是剧透梗概" |
| 摘要 prompts | summarize-podcast/tweets/blogs | summarize-review/podcast/letterboxd |

---

## 五、已知的坑(每个新项目都可能踩)

### 环境类
1. **fnm / nvm 动态 PATH** → 必须用 `#!/bin/zsh -l` 让 .zshrc 加载
2. **launchd 默认 PATH 极少** → 包装脚本里 `export PATH=...` 显式补全
3. **claude 命令位置** → `which claude` 找绝对路径
4. **heredoc 粘贴被截断** → 长内容用「下载文件 + cat 一行追加」

### 文件类
5. **package.json type=module 时 require 失败** → 用 `.cjs` 扩展名
6. **路径里有空格** → `path.join` 而不是字符串拼接
7. **路径里有中文** → UTF-8 编码,Node fs 支持
8. **iCloud 同步 vault 的冲突文件** → onConflict: timestamp 模式天然避免

### 权限类
9. **Claude Code 在 -p 模式问权限** → `--dangerously-skip-permissions`(可控环境下 OK)
10. **pmset 需要 sudo** → 输密码时不显示星号,正常

### 时序类
11. **Mac 休眠 cron 不跑** → pmset wakeorpoweron
12. **launchd 服务已加载报错** → 先 bootout 再 bootstrap

### 内容质量类
13. **AI 自由发挥编造内容** → SKILL.md 里强调 "No fabrication" 规则
14. **wikilink 命名跟 vault 不匹配** → 在 SKILL.md 加命名规范段

---

## 六、可直接复用的资产位置

今天产出的、可以直接复制改改就能用的文件:

| 资产 | 路径 |
|---|---|
| 配置文件模板 | `~/.follow-builders/config.json` |
| 包装脚本模板 | `~/.follow-builders/run-digest.sh` |
| 投递脚本(L1) | `~/.claude/skills/follow-builders/scripts/deliver-obsidian.cjs.bak` |
| 投递脚本(L2) | `~/.claude/skills/follow-builders/scripts/deliver-obsidian.cjs` |
| launchd plist | `~/Library/LaunchAgents/com.user.follow-builders.plist` |
| SKILL.md 命名规范段 | SKILL.md 末尾(`# Vault entity naming convention`) |

新项目开始时,把这些都复制一份,改对应字符串就能跑。

---

## 七、做新项目的时间预估

基于今天的经验:

| 阶段 | 时间 |
|---|---|
| 调研 + 决策(5 个决策点) | 1-2 小时 |
| Step 1-2(skill + config) | 1-2 小时 |
| Step 3(deliver 脚本) | 2-4 小时(复制改) |
| Step 4-5(包装 + launchd) | 30 分钟(复制改) |
| Step 6(测试) | 1-2 小时(包括踩坑) |
| Step 7(L2 升级) | 1-2 小时 |
| **合计** | **6-12 小时,分 2-3 天比较舒服** |

如果跟 Claude.ai 配合一步一步走(像今天这样),时间会显著缩短,因为大部分工程问题可以即时解决,不用绕弯。

---

## 八、跟 Claude.ai 协作做这类项目的最佳实践

来自今天的经验:

1. **一开始把项目目标讲清楚** —— 不只是"我想做 X",而是"我有 Y 这样的输入,想得到 Z 这样的结果,我用的工具是 W"
2. **让 Claude 一步一步走,完成一步再下一步** —— 避免一次给一大堆指令,中间出错难定位
3. **每一步都明确告诉 Claude 在哪个终端窗口操作** —— 多窗口时容易乱
4. **截图比文字描述更高效** —— 终端输出尤其推荐截图
5. **遇到失败不要慌不要急** —— 错误信息往往有线索(exit code 127 = command not found,等等)
6. **大段内容用"下载文件 + 一行 cat 命令"** —— 不要在终端粘贴 heredoc,会被截断
7. **测试用"假数据"先验证** —— 不要直接上真实定时器,先手动跑通

---

## 九、附:今天对话的搜索关键词

如果你要找今天具体某一步是怎么处理的,在 Claude.ai 历史会话里搜:

- "Exit code 127" → PATH 问题怎么修
- "heredoc" → 粘贴被截断怎么办
- "launchctl bootstrap" → launchd 加载命令
- "pmset repeat" → Mac 唤醒配置
- "deliver-obsidian.cjs" → 投递脚本完整代码
- "parseSections" → 拆分逻辑
- "categorizeEntities" → 实体归类逻辑
- "Vault entity naming convention" → SKILL.md 命名规范段

---

## 十、延伸阅读

- **[[团队-Obsidian-Git-接入SOP]]** —— 本方法论用 Claude Code CLI 做底层;如果你想在 Obsidian 里直接用 GUI 跑同样的 AI 管道(不写脚本),这份是接入步骤手册。配合本方法论看,即可从"项目级管道(launchd 定时跑)"过渡到"日常笔记 AI 助手(随时唤起)"。

---

*本文档由 2026-05-20 一次完整项目实施后整理而成。可随时回看、修订、扩展。*
