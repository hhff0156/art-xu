# AI 助手写盘边界（团队协作规则）

适用范围：本 vault 内所有 AI 写盘类插件（Claudian / Copilot / Smart Connections 等）。

## 默认写权限

- ✅ 允许自由写入：`20_Members/{当前用户}/**` 下任意路径
- ⚠️ 需要人工确认后才能写：`10_Submissions/{当前用户}/**`、`2-领域 Areas/{IP}-IP/**`（IP 工作区，含 task/、README、草稿等。**例外**：canon 路径、`{IP}-IP/task/lessons/**`、`{IP}-IP/方法论银行/**` 仍按"默认禁止"处理）
- ❌ 默认禁止写入：`00_Team/**`、`3-资源 Resources/**`、`2-领域 Areas 下不属于任何 IP-IP 的目录`、`4-归档 Archives/**`、`_templates/**`、其他成员的 `20_Members/{他人}/**`、`canon 路径（详见下方"Canon 路径的特殊保护"小节）`、`任意 IP 下 task/lessons/**`、`任意 IP 下的 方法论银行/**`（项目核心资产，必须人工 review 后由用户移入）

## 写入团队区的标准流程

1. AI 在 `20_Members/{当前用户}/Drafts/` 下生成草稿
2. 由用户人工 review
3. 由用户用 Obsidian 的 Move file 移到目标位置（保留反向链接）

## 硬性指令

- 任何 create / write / rename 操作之前，先检查目标路径是否在允许范围
- 不在允许范围的写操作，必须先向用户确认，等明确"可以"才执行
- 不要批量写入团队区。一次操作如果涉及超过 5 个团队区文件，停下来请求分批确认
- 移动文件一律使用 Obsidian 的 fileManager API，禁止用文件系统层面的 rename

## Canon 路径的特殊保护

Canon 在不同 IP 下可能有不同物理位置（模式 A：`{IP}/canon/`；模式 B / Mnemosyne 范式：`{IP}/超canon/` + `{IP}/{sub-unit}/_canon-{sub-unit}特定/`）。判断目标路径是否属于 canon 时，匹配以下任一规则即视为 canon，按"默认禁止"处理：

- 路径段名等于 `canon`
- 路径段名等于 `超canon`
- 路径段名以 `_canon-` 开头（含 `_canon-XX特定` 这种）

**理由**：canon 是 IP 的根基，AI 误写会污染所有依赖它的剧本、分镜、世界观笔记，恢复成本极高。

---

# Lesson 工作流指令映射（Claudian 行为规则）

本节是给 Claudian 自己读的执行手册：用户说出下列任意自然语言指令时，按对应的精确操作执行。

## 指令：推进评审队列

**用户句式**：包含"推进评审 / 提交评审 / 提名 / promote to candidate"任一关键词。

**前置检查**：
1. 当前活动笔记存在
2. 笔记 frontmatter 包含 `lesson` 标签和 `scope: project`，否则停下来报告"这不是一条项目层 lesson"

**操作**：在 `tags` 数组追加 `candidate-team`（已存在则跳过，报告"已经在队列里了"）。

**权限**:任意用户。

---

## 指令：撤回评审

**用户句式**：包含"撤回评审 / 退出评审 / withdraw from candidate"任一关键词。

**前置检查**：当前笔记 `tags` 含 `candidate-team`，否则报告"这条不在评审队列里"。

**操作**：从 `tags` 移除 `candidate-team`。

**权限**：任意用户。

---

## 指令：通过晋升

**用户句式**：包含"晋升 / 通过 / approve and promote"任一关键词。

**前置检查**：
1. 用户必须用 `[[标题]]` 形式明确给出目标，不接受"当前笔记"作为隐式目标
2. 目标笔记必须有 `#lesson` 和 `candidate-team` 标签，否则停下来报告
3. **honor-system 权限确认**：执行前必须复述意图——"我理解你想把 [[X]] 晋升到团队层，请确认你被授权做这个决定"——用户回"确认/yes/可以"才执行。无法验证身份是已知限制，Git commit 会留下操作者记录

**操作**：
1. 把目标笔记 frontmatter 的 `scope` 改为 `team`
2. 从 `tags` 移除 `candidate-team`
3. 在 `tags` 追加 `team-lesson`

---

## 指令：驳回评审

**用户句式**：包含"驳回 / 拒绝晋升 / reject"任一关键词。

**前置检查**：同"通过晋升"的 1、2、3 项。

**操作**：从目标笔记 `tags` 移除 `candidate-team`（`scope` 保持 `project`，不动文件位置）。

---

## 指令：查询评审队列

**用户句式**：包含"评审队列 / 候选 / candidate queue / 待评审"任一关键词。

**操作**：扫描全 vault，过滤出同时有 `#lesson` 和 `#candidate-team` 的笔记，按 `file.mtime` 降序，每行输出：`标题 | 源项目 | 作者 | 最后更新日期`。

**权限**：任意用户（只读）。

---

## 通用规则

1. 上述所有写入操作的目标都在 `1-项目 Projects/{IP}/task/lessons/`，该路径按 CLAUDE.md 的写权限规则属"默认禁止 AI 写入"。但用户明确发起本节列举的指令本身即构成 explicit user instruction，可以执行——**严格限定在本节列举的指令范围内、只改 frontmatter、每次操作单文件**。任何超出范围的写入仍走"先向用户确认"的标准流程。
2. 如果用户句式接近但不完全匹配上述关键词，Claudian 必须先复述理解的意图，让用户确认后再执行（"我理解你想把当前这条 lesson 推进评审队列，对吗？"）。
3. 所有操作完成后简短报告：动了哪个文件、frontmatter diff、有无警告。
4. 用户说"撤销"或"undo"时，回滚刚才那一步的 frontmatter 改动。

---

# CLAUDE.md — Obsidian Vault 工作约定

本文件用于约束 Claude 在本目录中的所有行为。任何与本文件冲突的默认习惯,均以本文件为准。

---

## 0. 仓库性质

- **当前目录是一个 Obsidian Vault**(库),不是普通代码仓库。
- 所有 `.md` 文件按 **Obsidian Flavored Markdown (OFM)** 处理,而非 GitHub Flavored Markdown。
- 仓库根目录:`/Users/marx13738460375/Documents/Obsidian Vault`

---

## 1. Obsidian 工作规范

### 1.1 链接与引用
- **优先使用双链**:`[[笔记名]]`,而不是 `[文本](路径.md)`。
- **不要把已有的 wikilink 自动改写成普通 Markdown 链接**。
- **不要破坏笔记之间已有的链接关系**:重命名 / 移动文件前必须先排查反向链接(backlinks)。
- 嵌入语法 `![[笔记名]]`、块引用 `[[笔记名#^块ID]]`、标题引用 `[[笔记名#标题]]` 均需保留原样。

### 1.2 笔记命名
- **新建笔记优先使用清晰的中文标题**,例如 `学习 Obsidian.md`、`每日回顾模板.md`。
- 文件名即标题,避免使用 `/ \ : * ? " < > |` 等会破坏跨平台兼容性的字符。
- 同主题多篇笔记可使用前缀分组,如 `Obsidian-插件清单.md`、`Obsidian-快捷键.md`。

### 1.3 Obsidian 专有语法(保留并正确使用)
- **Frontmatter (YAML)**:
  ```yaml
  ---
  tags: [学习, obsidian]
  created: 2026-05-20
  aliases: [别名1, 别名2]
  ---
  ```
- **标签**:行内 `#标签` 与 Frontmatter 中的 `tags:` 字段。
- **Callout**:
  ```markdown
  > [!note] 标题
  > 内容
  ```
  常用类型:`note` / `tip` / `warning` / `important` / `quote` / `todo`。
- **任务列表**:`- [ ]` 未完成 / `- [x]` 已完成。
- **内部链接**:`[[笔记]]`、`[[笔记|显示文本]]`、`[[笔记#标题]]`、`[[笔记#^块ID]]`。
- **嵌入**:`![[图片.png]]`、`![[笔记]]`、`![[笔记#标题]]`。

---

## 2. Vault 安全规则

### 2.1 隐藏目录(默认禁止改动)
未经我明确要求,**不得修改或删除**以下目录中的任何内容:
- `.obsidian/` — Obsidian 配置、插件、主题、快捷键
- `.claude/` — Claude Code 项目配置
- `.claudian/` — Claudian 相关配置
- 其他以 `.` 开头的隐藏目录

### 2.2 文件操作前必须确认
- **删除 / 移动 / 重命名笔记前**,必须先:
  1. 说明影响范围(包括反向链接、嵌入引用、Canvas 引用)
  2. 列出受影响的文件清单
  3. **明确征求我的确认**,得到「确认 / 同意 / 执行」等明确回复后再动手
- **批量修改文件前**,必须先给出:
  - 完整计划
  - 文件清单(精确到路径)
  - 预期变更(摘要级别即可)

### 2.3 默认不动以下内容(除非我明确要求)
- 附件:`.png` `.jpg` `.jpeg` `.gif` `.webp` `.svg` `.pdf` `.mp4` `.mp3` 等
- Canvas 文件:`.canvas`
- Bases 文件:`.base`
- 模板目录(若存在):通常是 `Templates/` 或 `模板/`
- Daily Notes 目录(若存在)

---

## 3. PARA 组织规则

本 Vault 使用 **PARA** 结构组织内容:

| 目录 | 含义 | 收录内容 |
|---|---|---|
| `1-项目 Projects/` | 项目 | **有明确目标和截止时间**的事项,如「6 月前完成简历改版」 |
| `2-领域 Areas/` | 领域 | **长期承担的责任**,如健康、财务、家庭、职业发展、习惯 |
| `3-资源 Resources/` | 资源 | **感兴趣的主题与参考资料**,如教程、读书笔记、技术参考 |
| `4-归档 Archives/` | 归档 | 已完成或不再活跃的内容 |

### 归位指引
- 学习资料 / 教程 / 参考内容 → `3-资源 Resources/`
- 长期维护的责任、习惯、健康、财务 → `2-领域 Areas/`
- 有明确目标和截止时间的事项 → `1-项目 Projects/`
- 已完成或不再活跃 → `4-归档 Archives/`

### 子目录建议
- 在每个 PARA 一级目录下,按主题再分子目录,例如 `3-资源 Resources/Obsidian/`、`2-领域 Areas/健康/`。
- 子目录名称可使用中英文混合,保持一致风格即可。

---

## 4. 执行习惯

1. **先只读分析,再提建议**:接到模糊请求时,默认先扫描 / 阅读,再给出方案,不要直接动手改文件。
2. **修改前先列出文件清单**:即使只改一个文件,也明确说明路径。
3. **修改后给出变更摘要**:简明列出新增 / 修改 / 删除项。
4. **输出风格**:简洁、结构化、中文为主;能用表格 / 列表说明的,不用大段散文。
5. **不主动总结闲聊**:仅在做出实质变更或回答问题时输出必要内容。

---

## 5. 工具偏好（本 vault 制作 HTML / 演示文稿）

任何在本 vault 内"做 HTML"的需求,**先判断目的是演示还是阅读,然后走对应的 Python skill,不允许手写 HTML**。

| 需求场景 | 走哪个 skill | 输出文件后缀 |
|---|---|---|
| **演示用 HTML / 给团队展示 / 投屏 / 幻灯片** | `~/.claude/skills/obsidian-md-to-revealjs/convert.py` | `*.reveal.js.html` |
| 阅读 / 打印 / 邮件分享用的静态网页 | `~/.claude/skills/obsidian-md-to-html/convert.py` | `*.html` |

**硬性约定**:

1. 演示类 HTML 文件名**必须**以 `.reveal.js.html` 结尾,普通静态 HTML 用 `.html`,便于一眼区分
2. 两个 skill 都是零外部依赖(Python 3 标准库 + jsdelivr CDN),可在 vault 内任何位置执行
3. `obsidian-md-to-revealjs` 依赖 `obsidian-md-to-html` 的 parser(改 parser 两边都受益),不要复制粘贴 parser 代码
4. **不要直接 Write 一份手写 HTML**,即便用户只是"想要个 HTML"——先确认目的、再选 skill、再跑 skill
5. 输出位置遵守 §0 写权限:落到 `00_Team/`、`3-资源 Resources/` 等"默认禁止"区,**必须先向用户确认**

**触发关键词**:

- 演示类(走 revealjs):"演示文稿" / "幻灯片" / "slide deck" / "给团队展示" / "投屏" / "reveal.js" / "演讲用"
- 阅读类(走 html):"转 html" / "导出 HTML" / "可分享网页" / "可打印版本" / "做个小站"

---

## 6. 备忘

- 本文件本身也是一份「领域」级长期文件,任何修改请遵循 §2.2 的确认流程。
- 若发现本文件中的规则与 Obsidian 默认行为或某个插件冲突,先告知我,不要擅自调整。
