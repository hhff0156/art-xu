---
文档编号: IDB-档-2026-LES
文档类型: IDB IP · 教训与优秀实践库(P/L)
版本: v1.0
状态: 活跃 · 持续生长
最后更新: 2026-05-21
maintainer: ["@marx"]
ACCESS LEVEL: CREATOR
---

# IDB · 教训库 & 优秀实践

> 文档类型:踩坑日志 + 优秀实践锚点
> P 编号:Practice(优秀实践)· L 编号:Lesson(教训)

---

### ✅ P-001 · IDB memory.md 三分拆 v1.0 → v2.0 状态迁移 · 2026-05-21

**事件**:IDB memory.md 从 v1.0 单文件结构(IDB-档-2026-MEM)三分拆为:
- 跨 IP 作者品味 → [[作者品味-跨IP]](平台-档-2026-MEM)
- IDB IP 衍生品味 → 本目录 memory.md v2.0
- Mnemosyne IP 占位 → [[Mnemosyne-银河遗纪/task/memory]](MNM-档-2026-MEM v0.1)

**v1.0 永久备份位置**:[[4-归档 Archives/memory备份/IDB-memory-v1.0-pre三分拆-2026-05-21]]
**v1.0 另一份归档拷贝**:[[4-归档 Archives/IDB-旧打包副本-2026-05/task-idb-marx根版/memory]](12 月内有效)

**思考类比**:文档拆分时,旧版本必须有**至少一份永久备份**——副本类归档会降级,不能依赖。

**复用触发器**:
- 当我下一次遇到"重大文档结构重构(单文件→多文件 / 多文件→单文件)"时
- 我应该先拷一份永久备份到 4-归档 Archives/[类别]备份/[文档名]-v[旧版]-[变更标识]-YYYY-MM-DD.md
- 再开始迁移

**关联文档**:
- [[归档移交包规范]] §7 保留策略
- [[作者品味-跨IP]]
- 本目录 memory.md v2.0

---

### ❌ L-002 · Obsidian wikilink resolver 不消费 frontmatter aliases(本 vault 实测)· 2026-05-21

**用户原话(等价)**:[[跨IP修改广播协议-10人轻量版|跨IP修改广播协议]] 在 UI 渲染为真红链,虽然 aliases 块风格已正进 metadataCache。

**我做了什么**:
在 2026-05-21 平台层文件交付中,对 3 个文件加了 frontmatter aliases(先内联、后块风格),
依赖 Obsidian 的 alias 解析机制让简称 wikilink 命中长文件名。

**错在哪里**:
我假设"aliases 进 frontmatter cache + 出现在 getLinkSuggestions"就等于 wikilink 可解析。
**这个等式在本 vault 中不成立**。Obsidian wikilink resolver 路径不查 alias map,
只走 filename + path-based fuzzy match。aliases 字段在本 vault 里**只服务于** autocomplete /
Quick Switcher 搜索,**不服务于** [[X]] wikilink 解析。

**正确做法应该是**:
1. 任何需要"简称引用长文件名"的场景,**用 Obsidian 原生 pipe syntax**:
   `[[完整文件名|想显示的简称]]`
2. aliases 字段可以保留作为 metadata 和 autocomplete 助手,但**永不**依赖它做 link resolution
3. 验证 wikilink 是否真解析,**唯一 ground truth 是 UI 渲染**:
   - DOM 查 `<a class="internal-link is-unresolved">` → 红链
   - 或 markdown preview 视觉上是绿色可点 → 蓝链
   - 不能信:unresolvedLinks 表(滞后)、getFirstLinkpathDest API(本 vault 不查 alias)、
            getLinkSuggestions(只服务 autocomplete)、frontmatter.aliases(只是 metadata)

**未来检查点**(触发器):
- 当我下一次"需要简称引用长名"时
- 我应该用 `[[长名|简称]]` pipe syntax
- 而不是给目标文件加 alias

- 当我验证 wikilink 是否解析时
- 我应该直接 DOM 查渲染后的 a.internal-link.is-unresolved
- 而不是查 metadataCache 的派生表

**附:.template 文件不进索引**
Obsidian 不把 `.md.template` 后缀文件当 markdown 索引(template_in_md_list: false)。
模板内的 wikilink 永远不会被 unresolvedLinks 报告,无论对错。
模板设计时,wikilink **必须**用 pipe syntax(因为实例化前无法验证),不能依赖任何 alias 机制。

**附:Obsidian preview 缓存的陷阱**
即便源文件已改、grep 0 命中旧形式,Obsidian preview view 的 HTML cache 可能仍保留旧渲染。
表现:DOM 抓出"幽灵 anchor",data-href 指向源文件里已不存在的字面。
解法:`previewMode.rerender(true)` 或 detach leaf 后用新 leaf openFile。
诊断脚手架(reload / app:reload / sleep)对这层 cache 无效——它是 view 级 cache,不是 metadataCache。

未来检查点:wikilink 验证流程必须以"force-rerender 后的 DOM"为 ground truth,
不能信第一次 probe 的结果(可能是缓存)。

**关联文档**:
- [[反链待办工作法]] §4 自动化辅助 — 改 spec:用 DOM 查询,弃用 unresolvedLinks
- [[_canon-YAML-schema]] §10 — 补一条:"aliases 字段不保证 wikilink 解析能用,
  设计 _canon 引用关系时用 pipe syntax"
- `[[followup-平台层索引追加-2026-05-21]]` (已删除) "alias 失效" 节

---

### ❌ L-003 · dual-Claude 协同中,无文件读权的 Claude 推测 vault 状态时不标"未实测"导致 false premise · 2026-05-21

> [!note] 提层提醒
> 本 lesson 是 **dual-Claude 工作法**类教训,不是 IDB 特有。
> Phase 2 平台 lessons-全局 落地时**迁出**到 `3-资源 Resources/平台层-lessons-全局/`,本目录保留指针。

**事件**:A1 三审 B2 校核,Claude(web) 给出推荐:
> "校核协议是否定义 ack;**若无**:路径甲改协议 / 路径乙改三联 §5.2 'ack 不强制'"

marx 选乙。claude-code 落地时,**先 Read 协议全文**,发现 [[跨IP修改广播协议-10人轻量版|跨IP修改广播协议]] §4 实际**已定义完整 ACK 机制**(§4.1 窗口 / §4.2 形式 / §4.3 超时默认 / §4.4 异议处理)。web Claude 推荐前提"若无 ack"**不成立**。

**错在哪里**:web Claude 不能直接读取 vault 文件,只能基于 marx 提供的描述 + 自己的推理推测。**推测时未显式标注"假设未实测"**,导致推荐里把"若无 ack"作为可能性之一,但口径上没强调"我没看过协议正文,这是基于现有信息的推断"。

claude-code 这一头**没有立即 push back**——本来在 Read 协议后就该说"premise 翻了",但因为 marx 已经基于乙拍板了,差点直接执行 marx 的字面指令(改三联 §5.2 软化 ack)。最后是落地时再次 grep 协议才发现 ack 早已定义。

**结果上没出事**:乙仍走得对——三联 §5.2 原文"必须 ack"比协议 §4.3"超时默认通过"更严,本质就是**一致性 bug**,乙的措辞软化把不一致消除。所以**结果对**,但**路径上的 premise 是错的**,记下来防止下次 premise 真错时直接撞墙。

**正确做法应该是**(双向):

1. **web Claude(无文件读权一侧)**:涉及具体文件内容、字段存在性、协议条款定义时,**必须**显式标:
   - `(假设未实测 · 需 claude-code 校核 [文件名] [字段])`
   - 或推荐里写双分支:"**若有**:动作 A / **若无**:动作 B / **请先校核**"
2. **claude-code(有文件读权一侧)**:接到 web Claude 转来的推荐时:
   - 先读对应文件验证 premise,**再**执行 marx 的拍板
   - 若 premise 翻了,先报回 marx,不要因为"marx 已拍乙"就闷头执行
   - 这是对 L-002 ground truth 原则的延伸:**间接证据 → 直接验证 → 才动手**

**未来检查点**(触发器):
- 当我下一次"作为 web Claude 角色给 dual-claude 推荐时"
- 我应该显式标 `(假设未实测)` 或写双分支推荐

- 当我下一次"作为 claude-code 接到 web Claude 推荐 + marx 拍板"时
- 我应该先 Read 验证 premise,**再**执行

**关联文档**:
- **L-002** *(待建)* · UI 渲染才是 ground truth(同样是"间接证据 vs 直接验证"的家族问题)
- [[三联枢纽规范]] §7 Changelog v1.0 同日修订 [B2]
- [[跨IP修改广播协议-10人轻量版|跨IP修改广播协议]] §4 ACK 机制
- A1 三审快照:`[[2026-05-21]]` (已删除 daily note) §A1 三审闭合

---

### ❌ L-003 v2 · 接力卡 vs vault 实际口径分叉(四子模式) · 2026-05-21

**事件**:Phase 2 B1+B2 启动时,Claudian delta 分析发现接力卡(`接力卡-2026-05-21-Phase1`)描述与 vault 实际有多处分叉。

**子模式 1 · 接力卡是 snapshot,vault 在产出后继续演化,接力卡不会自动刷新**

- 例:接力卡 §3.1 A1/A2 标"v0.1 推测稿 · 待校核",实测 [[三联枢纽规范]] v1.0 / [[_canon-YAML-schema]] v1.1 已闭合
- 例:接力卡 §3.2 B3 标"待 Phase 2 物理迁移",实测 [[平台层-方法论银行]] 8 md / [[平台层-人才库]] 6 md / [[平台层-审稿系统]] 4 md 已就位
- 例:接力卡 §1.2 只列 9-Inbox 2 份配套,实测 9-Inbox 有 4 份(_IDB反链待办 / followup-Q1边界 是接力卡时点后产出)

**子模式 2 · 同一 marx 在不同会话/文档给出口径偏差,执行者需对照所有相关 snapshot**

- 例:接力卡 §3.2 B2 列 **4 份**平台版含 5DIM,9-Inbox/`交付清单.md` 只列 **3 份**(不含 5DIM)
- 例:三联实例命名 接力卡说 "IDB-档-2026-001-A/B/C",vault 实际是 [[IDB世界观-主-v2.1]] / [[名词索引-IDB-v1.1]] / [[永久不解释清单-IDB-v1.1]]
- 例:接力卡 §3.2 B1 描述路径 `1-项目 Projects/IDB/README.md`,vault 实际是 `2-领域 Areas/IDB-IP/_admin/README-IDB.md`

**子模式 3 · 接力卡列出的"红链白名单"可能漏列实际新增 wikilink**

- 例:接力卡 §4 说 12 条预期红链,实测 metadataCache.unresolvedLinks 有 **14 条 active**(13STAGE×2 + 2GATE / TRIG / 5DIM + IDB-000 + IDB-SCR×2 + 平台层目录×4 + Mnemosyne 通用鱼骨图 + 提案模板)
- 例:[[README-IDB]] 双份编号 bug(frontmatter `IDB-档-2026-107` / 正文 banner `IDB-档-2026-000`)web Claude 在 zip 里没看到 — 接力卡完全未提

**子模式 4 · 接力卡列的"预期红链"可能包含非真红链(false positive 过滤)**

- markdown 代码块(` ```yaml...``` `)内的 wikilink 字符串 → Obsidian wikilink 系统**不解析**
- inline code(反引号)内的 wikilink 字符串 → 不解析
- `.template` 后缀文件 → L-002 附 1 实测,Obsidian 不算它(`template_in_md_list: false`)
- **实测 3 条 false positive**:
  - `[[回响会]]` 在 [[三联枢纽规范]] L61 → 在 ```yaml 代码块内(作为反例展示),`unresolvedLinks` 0 命中
  - `[[反链档案]]` 在 [[反链待办工作法]] L119 → 在 inline code `` `...` `` 反引号内,`unresolvedLinks` 0 命中
  - `[[共享角色档案]]` 在 `_剧元数据.md.template` L180 → .template 文件不进索引,`unresolvedLinks` 0 命中
- **应对**:**不能纯 grep `\[\[.*\]\]` 字符串匹配验红链**;必须用 `app.metadataCache.unresolvedLinks` 实测过滤 false positive,或 DOM probe 四步法(L-002 附 3)真实渲染验证

**正确做法应该是**(双向):

1. **web Claude(无文件读权一侧 · 接力卡产出方)**:
   - 接力卡产出后**立即标 "snapshot 截止时点"**(典型:UTC 时间或 marx 会话 ID)
   - 涉及"红链白名单 / 文件路径 / 编号"等具体 vault state 时,**显式标** `(基于截止时点 zip · 需 Claudian 落地时刷新)`
2. **Claudian(有文件读权一侧)**:
   - 接到接力卡 + marx 拍板后,**先做 delta 分析**(接力卡 vs vault 实际),不动文件
   - 把"接力卡过时项"(已完成 / 已演化 / 命名漂移)报回 marx
   - 把"false positive 红链"(代码块 / inline code / .template)用 metadataCache 实测过滤,不要把接力卡 §4 当 ground truth
   - 这是对 L-002 + L-003 ground truth 原则的延伸:**接力卡 = 间接证据 → 实测 = 直接验证 → 才执行**

**未来检查点**(触发器):

- 当我下一次"web Claude 给 Claudian 接力卡 + marx 拍板"时
- 我应该先做 delta 分析,逐项 grep/view 验证接力卡描述 vs vault 实际
- 把分叉点报回 marx,不要把接力卡当 ground truth 直接执行

**关联文档**:

- **L-002** *(待建)* 五大诊断 · UI 渲染才是 ground truth(本 lesson 的家族同源:"间接证据 vs 直接验证")
- L-003(本目录上一条) · web Claude 假设 vault 内某条款不存在/未定义
- [[反链待办工作法]] §2 决策判据
- `[[2026-05-21]]` (已删除 daily note) §A1 三审闭合 + Phase 2 B1+B2 delta 报告
- [[平台-档-2026-13STAGE 13 阶段流水线|13STAGE]] / [[平台-档-2026-2GATE 双 PROJECT LAW gate 标准|2GATE]] / [[平台-档-2026-TRIG 触发语驱动协议|TRIG]] (本 lesson 产出场景)

---

**子模式 5 · vault 迁移后 ground truth 出现 gap · 旧路径引用仍存活但目标文件已消失**(2026-05-21 Phase 2 B4 发现 · marx 拍板加入)

- **实例 1**:`_admin/_claude/settings.md` permissions.allow **13 条中 3 条 dangling**(`IDB 故事核心树状图` / `IDB 故事鱼骨图` / `工具+思维结构+方法论`)→ 权限失效不报错 · Claude Code 静默退化为"每次问"
- **实例 2**:`_admin/_claude/commands/*.md` !Read 路径**含 3 条 gap**(同上 · marx 已批 g-α 删除引用 + `<!-- TODO -->` 注释保留 anchor)
- **实例 3**:[[剧本-README-IDB]] §3 / §6.2 等 21 条 `../` 引用中 **3 条 gap + 2 条 gap-extra**(`../角色关系图.md` / `../故事线（时间线）.md` IDB 通用模板,本 B4 实测发现,marx 未点名)
- **实例 4**:[[CLAUDE-IDB]] §Conventions L149-172 file tree code block 完整展示 `idb-流程/` 伪根布局,与 vault 现行 PARA 物理布局**整段不一致**(B4 用 "callout 引导 + 文末对照表" 双层保留语义不冲突)

**应对**:任何 PARA / 大重构后,**必须跑 3 类 dangling reference 实测**:

| 类别 | 失效后果 | 检测命令 |
|------|---------|---------|
| (i) `_claude/settings.md` permissions.allow | 权限 dangling 不报错但失效 · Claude Code 静默退化 | grep `Read\(` 后逐个 ls 验文件存在 |
| (ii) `_claude/commands/*.md` !Read 路径 | 执行 !Read 失败时会提示但仍继续 · 易被忽略 | grep `!Read` 后逐个 ls 验 |
| (iii) 散文 / inline code 中的 `../` 路径 | 用户读 spec 时看似有 ground truth,实际指空 | grep `\.\./` + `\` ` 包裹形式 |

**关联**:L-003 v2 子模式 1(snapshot 演化)+ 子模式 5(dangling references)**互补** — 1 关注"接力卡时间晚于 vault 演化",5 关注"vault 重构后 spec 文档仍指旧位置"

**复用触发器**(子模式 5 专属):

- 当我下一次"vault 做 PARA 大重构 / 文件 mv 提层"时
- 我应该立即跑 3 类 dangling reference 实测(settings allow / commands !Read / 散文 ../ 引用)
- 把发现的 dangling 列入"残留壳改写清单 + gap 待补清单 + 对照表覆盖"三层处理
- 而不是"反正源文件还在归档,文档 spec 暂时不改也无所谓"(等到下次 Claude 跑流程会撞墙)

**关联文档**(子模式 5):

- 子模式 1-4(本 L-003 v2 上文 4 子模式)
- [[CLAUDE-IDB|CLAUDE-IDB §路径对照表]](2026-05-21 B4 应用样本 · 24 行)
- [[剧本-README-IDB|剧本-README-IDB §8 路径对照表]](2026-05-21 B4 应用样本 · 14 行)
- [[settings|_admin/_claude/settings.md permissions.allow]](2026-05-21 B4 改写 · 6 精确 + 3 glob + 3 gap TODO)
- [[剧本初稿|_admin/_claude/commands/剧本初稿]] / [[剧本债务扫描|_admin/_claude/commands/剧本债务扫描]] / [[接力卡|_admin/_claude/commands/接力卡]](2026-05-21 B4 改写)

---

**子模式 6 · Obsidian wikilink 是 filename-based · 不 fallback 到 `directory/_index.md`**(2026-05-21 Phase 2 B5 发现 · marx 拍板单独立 · 不合并子模式 5)

- **实例 1**:`[[平台层-方法论银行]]` 在 5+ 处文件出现 · 创建 `平台层-方法论银行/_index.md` 后**仍全红**(`getFirstLinkpathDest` 实测 NULL)。原因:Obsidian wikilink resolver 是 filename-based fuzzy match,**不 fallback 到 `<目录名>/_index.md`**
- **实例 2**:`[[2-领域 Areas/AI 工作流治理/Lore Master 岗位手册]]` 目录完整路径 wikilink · 即使有目录内 `Lore Master 岗位手册.md` 也**不解析**(path-based 解析要求 `[[A/B]]` 完全匹配 `A/B.md` 文件,**不 fallback 到 `A/B/B.md`**)

**应对**(两种真解法):

| 解法 | 操作 | 优劣 |
|------|------|------|
| **(i) wikilink 改 pipe syntax** | `[[X]]` → `[[X/_index\|X]]`(显示文字一致 · 解析到具体文件) | 不动文件名 · 需改 N 处 wikilink |
| **(ii) `_index.md` rename 同目录内同名 md** | `X/_index.md` → `X/X.md`(filename fuzzy match 命中) | wikilink 0 改 · `_index` 命名约定丢失(小代价) |

**关联**:与 L-002(aliases 不消费)同模式 — "**Obsidian wikilink resolver 比假设的更严格**"。L-002 / L-003 v2 子模式 6 共同形成 vault 治理级 **Obsidian 静态行为约束** lessons。

**复用触发器**(子模式 6):

- 当我下一次"想用目录入口文件(`_index.md` / `README.md`)消除目录路径 wikilink"时
- 我应该**先用 `getFirstLinkpathDest` 实测验证**再下手
- 而不是凭"目录有 _index 就能解析"的假设(SSG / Folder Notes 插件 / 其他工具有这种 fallback,**Obsidian 原生 vault 没有**)

> ✅ **应对 (ii) 已在 2026-05-21 Phase 2 B5 实测验证有效**:
> 5 个 `_index.md` rename 为目录同名 md(`平台层-方法论银行.md` / `平台层-人才库.md` / `平台层-审稿系统.md` / `平台层-lessons-全局.md` / `Lore Master 岗位手册.md`)+ 1 处 Mnemosyne README L90 完整路径 wikilink 改短形(`[[2-领域 Areas/AI 工作流治理/Lore Master 岗位手册]]` → `[[Lore Master 岗位手册]]`)
> = 共 **19 处目录路径红链全消**(metadataCache `平台层-XXX × 4` + `Lore Master 岗位手册 × 1` + `2-领域 Areas/.../Lore Master 岗位手册 × 1` 全 0;另 2 处 inline code 内 wikilink 是 false positive,L-002 子模式 4 已覆盖)
> 解法 (ii) 工作量 5 rename + 5 内部互链 Edit + 1 外部 wikilink Edit = 11 个动作,5-10 分钟完成。

**关联文档**(子模式 6):

- 子模式 1-5(本 L-003 v2 上文 5 子模式)
- **L-002** *(待建)* 五大诊断 · UI 渲染才是 ground truth(共同体现 Obsidian resolver 严格性)
- [[平台层-方法论银行]] / [[平台层-人才库]] / [[平台层-审稿系统]] / [[平台层-lessons-全局]] / [[Lore Master 岗位手册]](2026-05-21 B5 解法 ii 应用样本 · 5 个文件 rename 后 wikilink 短形直接命中)

---

## 已提层平台版指针(2026-05-21 Phase 2 收尾段 follow-up 3)

本文件中以下 lessons 已**提层为平台版**(source of truth 转移):

| lesson | 平台版 | 性质 |
|---|---|---|
| L-002(五大诊断) | [[平台-档-2026-LES-OBS Obsidian wikilink + DOM probe\|LES-OBS]] | Obsidian 静态行为 |
| L-003 v2 子模式 4(false positive) | [[平台-档-2026-LES-OBS Obsidian wikilink + DOM probe\|LES-OBS]] §2 | Obsidian 静态行为 |
| L-003 v2 子模式 6(filename-based 不 fallback) | [[平台-档-2026-LES-OBS Obsidian wikilink + DOM probe\|LES-OBS]] §3 | Obsidian 静态行为 |
| L-003(dual-Claude false premise) | [[平台-档-2026-LES-DUO dual-Claude 协同工作法\|LES-DUO]] | dual-Claude 工作法 |
| L-003 v2 子模式 1(接力卡 snapshot 演化) | [[平台-档-2026-LES-DUO dual-Claude 协同工作法\|LES-DUO]] §2 | dual-Claude 工作法 |
| L-003 v2 子模式 2(口径偏差) | [[平台-档-2026-LES-DUO dual-Claude 协同工作法\|LES-DUO]] §3 | dual-Claude 工作法 |
| L-003 v2 子模式 3(白名单漏列) | [[平台-档-2026-LES-DUO dual-Claude 协同工作法\|LES-DUO]] §4 | dual-Claude 工作法 |
| L-003 v2 子模式 5(PARA dangling) | [[平台-档-2026-LES-DAN PARA 重构 dangling references\|LES-DAN]] | vault 治理 + 重构 |

**source of truth 关系**(提层后):

- **平台版** = 索引 + key takeaway + util + SOP(其他 IP / 跨 IP 场景**优先引用**)
- **本文(IDB lessons.md)** = 完整事件 + 历史 anchor(保留作历史 + IDB-internal 细节)
- 未来更新某 lesson 时,**先在平台版改**,再回写本文一行 "同步:见 [[平台-档-2026-LES-XXX]]"
- **IDB-internal 衍生 lessons**(如 P-001 memory 三分拆 / L-001 IDB 不入镜 / L-004 单 PONR / L-010 奥卡姆剃刀 / L-012 / L-025 等)**留本文不提层**(IDB 题材特定纪律 / 创作管线纪律,非 vault 治理级)
