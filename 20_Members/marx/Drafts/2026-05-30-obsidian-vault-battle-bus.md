---
type: battle-bus
tags:
  - 治理
  - vault审查
  - battle-bus
  - 待审
status: 草稿待 marx 审核 · Round 1 完成等回合
scope: vault-wide
created: 2026-05-30
updated: 2026-05-30
aliases:
  - Vault Battle-Bus 2026-05-30
  - Obsidian Vault 审查 Round 1
placeholder_links: true
---

# Obsidian Vault · Battle-Bus 审查 · 2026-05-30

> 角色：本回合主审 = **Claudian**（功能层主力 + 汇聚路由），按 [[AI 协作分工]] 的回路出意见。**不执行任何整改**——所有结论仅作为草案，等 marx 拍板，再由 Claude 系（Claudian / Claude Code）落地。

## 0. 元信息（请先看清边界）

| 项 | 内容 |
|---|---|
| **目的** | 给整个 vault 做一次系统体检 + 高低优议题辩论，**不动手** |
| **审查范围** | `/Users/marx13738460375/Documents/Obsidian Vault`（含 PARA 四区 + 治理文档 + `.claudian` sessions） |
| **不在范围内** | `canon/` / `超canon/` / `_canon-*` / 任意 IP 下 `task/lessons/` / `方法论银行/`（CLAUDE.md 红区，连建议 diff 都不给） |
| **本回合产出** | 8 条 finding × {Pro 立即整治 / Con 保持现状 / Judge 中庸} + 给 marx 的开放问题 |
| **本回合不产出** | 任何对治理类、共享配置的实际 Edit/Write；任何 `git add`/`commit`/`push` |
| **下一回合触发** | marx 在「Round 2 区域」写下意见 / 决策 / 反驳后，Claudian 再开一回合 |
| **配套 HTML** | `20_Members/marx/Drafts/2026-05-30-obsidian-vault-battle-review.html`（只读 review 页，不代表授权） |

> [!warning] battle text ≠ 授权
> 即使本文件出现「建议改成 X」「diff 是 Y」，也只是辩论桌上的提案。任何对治理类 / 共享配置 / canon 的实际改动，仍走 [[CLAUDE.md]] §「治理三权分离」：marx 拍板 → 对应 Claude 系入口执行。

---

## 1. 整体观察（数字先行）

| 维度 | 现状 | 备注 |
|---|---|---|
| Vault 体积 | `20_Members/marx` 134 M · `3-资源 Resources` 85 M · `2-领域 Areas` 34 M · `1-项目 Projects` 2.1 M · `4-归档 Archives` 2.0 M | 体积重心在个人区 + 资源区 |
| `.git` | 234 M | 历史媒体堆积（CLAUDE.md 媒体止血在 .gitignore 行 121-128 已生效，但历史 ~222 M 未 filter-repo） |
| 媒体文件计数 | 293 个 `.png/.jpg/.mp4/.webp` | 未来不再增长（gitignore 拦截），存量在历史 |
| Git 工作区 | 12 modified + 9 untracked | 含治理类草稿（治理升级 P1P2）、`.claudian/sessions/` 8 个新会话、多个 Drafts |
| 最近 commit 节奏 | 高频 feat/chore，最近 24h 内 5+ workstation 相关 | 「工作台 / 工作站」线在快速迭代 |
| 治理类草稿挂起 | `治理升级-P1P2-20260530/` 已有 P3 暂缓决策（2026-06-30 复盘）但 7 个文件 modified 未 commit | 流程长尾 |
| `20_Members/marx/` 根直接散列 `.md` | 10+ 个（银河遗纪 / 拉普拉斯 / 主题曲大师 / 工具栈 README / 讨论纪要） | PARA 子目录没起到归类作用 |

总评（Claudian 视角）：**vault 工程化程度高（CLAUDE.md / AGENTS.md / SOUL.md 三层治理 + skill 化 + COS 媒体外迁 + skills-board 看板），但「散稿堆积 + git 脏」与「治理草稿挂太久」两块抵消了一部分整洁度。** 详见下方议题。

---

## 2. 议题清单（Round 1 主体）

> 每条格式：**Finding（事实） → Pro（立即整治派论点） → Con（保持现状派论点） → Judge（中庸建议）→ marx 决策点**。Pro 与 Con 不代表 Claudian 立场，是为了把视角拉满。

### 议题 1 · `.claudian/sessions/` 元数据「无限增长 + 无归档策略」

**Finding**
- `.gitignore` 行 19-20 明确「sessions 是团队共享会话索引，**不 ignore**」
- 本次 git status 一口气出来 8 个 untracked + 4 个 modified `*.meta.json`
- 历史 commit 没看到对 sessions/ 的清理 / 归档操作，目录只增不减
- 这些文件每个虽小（< 几 KB），但「全员共享 vault」语义下，一个成员开会话另一个 pull → noise commit 持续叠加

**Pro（立即整治派）**
- 这是治理缺口：sessions 元数据从设计上就是 per-machine、per-conversation 的，把它当「团队共享」是误判
- 治理 = 加规则：sessions 应该 ignore 掉，或仅归档活跃 N 天的（脚本 + cron）
- 现在每次 pull 都看到一堆别人会话索引，噪音掩盖真信号

**Con（保持现状派）**
- 共享 sessions 是有意为之：让 Claudian-bridge / 跨设备查会话历史成为可能
- 元数据小，git 压缩友好，本身不撑大库
- 改 .gitignore = 治理类 = 需要重新走 PR，成本不一定回本

**Judge（中庸提案）**
- 不动 .gitignore；但加一份「**sessions 卫生政策**」放 `20_Members/marx/Drafts/`：
  - 每月 1 日 archive 60 天以上的 meta.json 到 `.claudian/sessions/_archive/YYYY-MM/`
  - 跨平台 Python 脚本，归档而非删除
  - 由 marx 本机 cron 跑（或 skills-board 加一栏「待整理」）

**marx 决策点**
- [ ] A：sessions/ 改成 ignore（治理类，需 PR；最干净）
- [ ] B：保持共享，加归档脚本（中庸；不动治理）
- [ ] C：完全保持现状（最低成本，未来再说）

---

### 议题 2 · 治理升级 P1P2 草稿「挂起 11 天，状态待定」

**Finding**
- `Drafts/治理升级-P1P2-20260530/` 现有完整设计 + 决策收口（2026-05-30 已定 5 条决策）
- 但 7 个文件还在 modified 状态没 commit，新增 P3 暂缓清单（2026-06-30 复盘）
- README §「marx review 的重点」4 条问题里至少 2 条已在「决策收口」表里有答案，文档内部一致性已开始漂移
- 落地操作清单存在，但无 ETA / owner

**Pro（立即整治派）**
- 治理草案越拖越偏，今天的决策一周后未必记得
- P1/P2 一个月 audit log 才能判 P3，时钟应该立刻起跑；先把 P1/P2 落到 `~/.openclaw/scripts/` + `.claude/settings.json`
- README 文档与「决策收口」表的内部漂移本身就是质量信号——要么固化要么放弃

**Con（保持现状派）**
- 治理改动按 CLAUDE.md「优先走 PR」，marx 还在权衡摩擦感（每次改 CLAUDE.md 都签名 vs canon-only），别催
- codex CLI 现在还没装，没装就跑 P1 等于跑空壳
- 一个月窗口本来就是给 P1/P2 慢慢试，不急

**Judge（中庸提案）**
- **不催落地，催「冻结」**：把 README §「决策收口」之上的 4 条 marx review 问题，明确划掉 1、3、4（已在决策表里），只留议题 2（副审拦截阈值）
- 在 README 顶部加一个 status box：「Frozen-design ✅ 2026-05-30 / Pending-install 🟡 codex CLI / Pending-audit 🟡 一个月后 2026-06-30」
- 这部分仍是治理类（在草稿区改自由，但实际是要进 `.claude/`），Claudian 只起草不执行

**marx 决策点**
- [ ] A：本周内让 Claude Code 把 P1/P2 装上，开始记 audit log
- [ ] B：先冻结文档，等 codex CLI 装完一起跑
- [ ] C：暂搁置，先做 vault 的其他清理（议题 3-8）

---

### 议题 3 · `20_Members/marx/` 根直接散列 10+ 个 IP / 平台文件

**Finding**
- 根目录直接存 `银河遗纪-*.md`（6 个）、`拉普拉斯-*.md`、`主题曲大师 README.md`、`工具栈 README.md`、`AI 协作分工.md`、`首页.md`、`README.md`、`push-log.md`、`概念_Evals.md` 等
- 这些文件主题跨度大：IP 资产（银河遗纪/拉普拉斯）、平台导航（工具栈/协作分工）、个人元（push-log）
- `Drafts/` 下又有 `银河遗纪-Logo库-§4b-...增补草稿-20260530.md`、`银河遗纪-名词索引-§VIII-...增补草稿-20260530.md`——IP 资产横跨 Drafts 与根目录
- 与 PARA 设计冲突：IP 资产严格上应该走 `2-领域 Areas/Mnemosyne银河遗纪-IP/` 而非个人区

**Pro（立即整治派）**
- 这是 PARA 体系破窗：个人区根目录变成「另一个 Inbox」，反向链接四散难追溯
- 银河遗纪 IP 资产应该是团队级，留在个人区会被未来其他成员误以为是「marx 私货」
- 散稿不归位 = 后人不知道哪份是 SSOT

**Con（保持现状派）**
- 这些是 marx 「直觉笔记 / 创作草图」，正在被孵化中，没必要立刻搬走
- 搬 IP 资产到 `2-领域 Areas/{IP}-IP/` 涉及目录结构判定（是 canon 还是 sub-unit？），AI 不该替 marx 拍
- 反向链接修复成本高，搬一次没把握就乱

**Judge（中庸提案）**
- **不搬，只「索引」**：在 `20_Members/marx/README.md` 加一个段「孵化中的 IP 资产」，列出当前 10+ 个文件 + 一句话「这些将来要进 `2-领域 Areas/{对应 IP}/`，未定阶段先停在这里」
- 给一个软 deadline（如 90 天）—— 到期 marx 决定每条「上架」还是「归档 Drafts」
- `push-log.md` / `首页.md` / `README.md` 这类元文件保留在根没问题

**marx 决策点**
- [ ] A：本周抽时间整理「上架」一批到 `2-领域 Areas/Mnemosyne银河遗纪-IP/`
- [ ] B：加索引段，软 deadline 90 天
- [ ] C：什么都不做，这就是工作流的自然态

---

### 议题 4 · `build_vault_skeleton.sh` 违反 CLAUDE.md §5.x 跨平台基线

**Finding**
- 仓库根有 `build_vault_skeleton.sh`（4.6 KB，已进 git）
- CLAUDE.md §5.x 明确：「团队共享路径发现 mac-only 片段，起草 Python/Node 等价实现走治理类 review」
- 此脚本是 vault 骨架初始化，未来其他成员（Windows）跑会失败
- CLAUDE.md §5.x 末尾「待整改」清单只列了「媒体 SOP bash/heredoc/`/tmp` 硬编码」，**没把这个 .sh 列进去**

**Pro（立即整治派）**
- 这是治理类自洽性问题：自己规则禁的东西自己仓库里留着
- 即使是「一次性初始化脚本」，存在 = 默认会被新人执行 = 暴雷点
- 起草等价 Python 版本不难（Python pathlib 几十行）

**Con（保持现状派）**
- 实际只跑过一次（vault 初始化），后人不会再跑
- 改它需要先 `git rm` 旧 `.sh` 再加 `.py` —— 治理类，要 PR
- 优先级低：能干活就行

**Judge（中庸提案）**
- 在 CLAUDE.md §5.x「待整改」清单**补一行**「`build_vault_skeleton.sh` → Python 等价（次低优）」，明确记录在案 = 已知问题
- 不实际整改；保持 `.sh` 不动，避免现在搬运
- 这个**补行**本身是治理类——Claudian 只起草 diff，marx 拍板

**marx 决策点**（这是治理类，AI 只能给「建议 diff / 风险 / 回滚」）
- 建议 diff（CLAUDE.md 末尾「待整改」清单）：
  ```diff
   > 待整改：① ✅ 2026-05-27 媒体工作流 `sips` 压图已换 Python(Pillow) 跨平台实现；② 媒体 SOP（已抽离至 [[平台层-MCP操作SOP]]）剩余 bash/heredoc/`/tmp` 硬编码路径待整改，需单独提案。
  +> 待整改 ③：根目录 `build_vault_skeleton.sh` 违反 §5.x 团队共享脚本基线，需起草 Python 等价并 `git rm` 旧 .sh；优先级次低（实际无人再跑），但需录案。
  ```
- 风险：补一行不改任何行为，零回滚风险（撤回即 `git revert` 该 commit）
- 回滚方案：删本行
- 决策：[ ] 通过 / [ ] 改写 / [ ] 不补（保持沉默）

---

### 议题 5 · 历史媒体 ~222 M 在 `.git` 里未清理

**Finding**
- CLAUDE.md `.gitignore` 注释（行 119）自己承认：「历史里已堆积的 ~222M 媒体需另走 filter-repo 清理（治理操作，本次未做）」
- 现 `.git` 总 234 M，估算瘦身潜力 ~ 95%
- 团队成员 clone vault 要拉 234 M，慢
- 没有「**何时清**」的时间锚

**Pro（立即整治派）**
- 团队人数增长（现 22 人），每个人都吃这 234 M
- filter-repo 早做早干净，越晚做包袱越大
- 工具成熟（`git-filter-repo`），跨平台、Python 3 实现，符合 §5.x

**Con（保持现状派）**
- `filter-repo` 会改写历史 = 所有人本地分支要重建 = 跨团队广播 + 协调窗口
- 22 人协调 = 高摩擦事件，要在「绝对清闲窗口」做
- 现在 workstation 线 + 治理升级 P1P2 + IP 创作都活跃，没窗口
- 已 .gitignore 止血，新增不增长，「凑合」是合理选择

**Judge（中庸提案）**
- 不做 filter-repo；但给一个**触发条件**写进 `20_Members/marx/Drafts/` 备忘：
  - 触发 1：新成员 clone 抱怨 > 5 分钟 → 做
  - 触发 2：`.git` 突破 500 M → 做
  - 触发 3：年度技术债 sprint 排进去（如 2026 年底）
- 在条件出现前不动

**marx 决策点**
- [ ] A：找空窗（如 2026-06 端午前后？）做 filter-repo
- [ ] B：定触发条件备忘，等条件出现
- [ ] C：永远不做，让 .git 自然增长（赌新成员速度）

---

### 议题 6 · `Drafts/` 体积大 + 内部命名不一致

**Finding**
- `20_Members/marx/Drafts/` 下 70+ 文件 / 子目录，跨越：治理草稿、IP 增补、技术提案、对话纪要、Codex 报告、PoC 设计...
- 命名规律不统一：
  - 日期前缀：`2026-05-28 讨论纪要-...`
  - 后缀日期：`...-20260526.md`
  - 无日期：`Hermes Step B 中文检索增强 PoC-20260526.md`（中混后缀日期）
  - 子目录：`治理升级-P1P2-20260530/`、`comfyui-mcp-mvp/`、`agent-setup-templates/`
- 跟 PARA 设计：Drafts 应该是「孵化中」的，但很多明显已经完成（如 `OpenClaw 完工纪实-20260526.md` 是纪实文档，应该归档）

**Pro（立即整治派）**
- Drafts 是 marx 个人区，整理纯靠自律
- 70+ 散稿 = 检索困难 = AI 加载 Drafts 上下文也变慢
- 完工的归档 / 仍在跑的留下，清出来一目了然

**Con（保持现状派）**
- Drafts 内东西完全是 marx 私域，整理价值仅对 marx 自己
- 「孵化 vs 完工」边界模糊，搬错比不搬更糟
- 命名风格不一致是历史负债，统一改名会破坏反向链接

**Judge（中庸提案）**
- **不动文件**，只生成一份 `20_Members/marx/Drafts/_INDEX-2026-05-30.md` 索引：
  - 按主题分组列出当前 70+ 文件
  - 每项加标签：🟢 仍在跑 / 🟡 等决策 / ⚪ 完工待归档 / ⚫ 已死
  - 由 Claudian 一次性生成，marx 标记后再决定哪些搬到 `archives/` 或 `4-归档 Archives/`
- 这是个人区，不涉及治理

**marx 决策点**
- [ ] A：让 Claudian 下回合直接生成索引草稿（不动文件本身）
- [ ] B：marx 自己周末整理，不要索引
- [ ] C：不管，Drafts 就是垃圾抽屉，能跑就行

---

### 议题 7 · `首页.md` vs `README.md` vs `20_Members/marx/README.md` 三入口模糊

**Finding**
- vault 根有 `首页.md`（6.6 KB）和（CLAUDE.md 是规则）但没有顶级 `README.md`
- `20_Members/marx/README.md` 存在
- 「首页」是 Obsidian 习惯（默认开打第一个笔记）；README 是 git/工程习惯
- 团队成员 clone vault 后会先看哪个？是「git 仓库」还是「Obsidian vault」入口？

**Pro（立即整治派）**
- 22 人团队，入口模糊 = 新人体验差
- 应该明确：根目录 README.md（git 入口）→ 链到 `首页.md`（Obsidian 入口）
- 或合并，二选一

**Con（保持现状派）**
- 已经跑 1 年没人迷路过，问题可能不存在
- 新增根 README.md = 团队共享文件 = 治理类 = 又一个 PR
- 「首页」中文 + obsidian 第一笔记的语义已足够

**Judge（中庸提案）**
- 不新增根 README.md
- 在 `首页.md` 顶部 callout 加一句「git clone 进来的同学：本仓库是 Obsidian Vault，详见 [[CLAUDE.md]]、[[AGENTS.md]]」
- 改 `首页.md` 不属于治理类（marx 自己的笔记），但内容涉及团队导航——属于「边界擦边」，Claudian 起草，marx 决定

**marx 决策点**
- [ ] A：新建根 README.md（治理类，PR 走起）
- [ ] B：在 `首页.md` 加导航 callout（marx 决定即可，非治理）
- [ ] C：什么都不动

---

### 议题 8 · `vault治理` 与 `AI 工作流治理` 双子领域，可能重叠

**Finding**
- `2-领域 Areas/` 下并列 `vault治理` 和 `AI 工作流治理` 两个 Area
- 二者主题高度交叠：vault 治理 = AI 写盘边界 = AI 工作流治理
- CLAUDE.md §「治理类改动的执行边界」其实横跨两者
- 未审两个目录的具体内容（Round 1 只看名字）—— Round 2 可下钻

**Pro（立即整治派）**
- 双重领域 = 资料分两摊 = 检索 / 维护成本
- 合并到一个 Area 更清晰

**Con（保持现状派）**
- 「AI 工作流治理」可能广，包含 skill / agent / cron 治理，不只是 vault
- 「vault 治理」聚焦 .obsidian / .claude / .gitignore / canon 保护
- 双轨各自清晰，合并反而模糊

**Judge（中庸提案）**
- Round 1 只标记「需要 Round 2 深审」，不下结论
- Round 2 让 Claudian 抽两个目录的实际文件清单 + 主题归类，再判断「合并 / 拆分 / 保留」

**marx 决策点**
- [ ] A：Round 2 时下钻深审
- [ ] B：不深审，承认双轨设计
- [ ] C：跳过这个议题

---

## 3. Claudian 自评（坦白）

| 我可能漏的 | 怎么补 |
|---|---|
| 没读 `2-领域 Areas/vault治理/`、`2-领域 Areas/AI 工作流治理/` 内具体文件 | 议题 8 推到 Round 2 |
| 没读各 IP 下 `素材/`、`_admin/`、IP 内部结构 | 红区（canon/超canon/方法论银行）原则不动；非红区可 Round 2 抽检 |
| 没读 `_templates/`、`.github/`（CI 工作流） | Round 2 补 |
| 没估「最近 1 周 Claudian 自己写的笔记质量」 | 元任务，估了也容易自夸 |
| `.claudian/sessions/` 我只数了 modified+untracked，没看 sessions/ 总数 / 增长趋势 | Round 2 补 |
| 议题 4 我给了精确 diff 但严格上「治理类只起草不执行」——边界 OK，但要请 marx 注意「拍板 = 我打勾」≠「Claudian 自动执行」 | 已显式提醒 |

---

## 4. Round 1 总结给 marx

| 议题 | 紧迫度 | 治理类？ | Claudian 推荐 |
|---|---|---|---|
| 1. `.claudian/sessions/` 卫生 | 中 | 是（动 gitignore） | B 加归档脚本 |
| 2. 治理升级 P1P2 挂起 | 高 | 是（动 .claude/） | B 冻结文档先 |
| 3. marx 根散稿 | 中 | 否（个人区） | B 加索引 + 90 天软 deadline |
| 4. `build_vault_skeleton.sh` 违 §5.x | 低 | 是（改 CLAUDE.md） | 补「待整改 ③」 |
| 5. `.git` 222M 历史媒体 | 中长 | 是（改写历史） | B 定触发条件 |
| 6. Drafts 散乱 | 中 | 否（个人区） | A 让 Claudian 生成索引 |
| 7. 首页 vs README | 低 | 半治理 | B 在首页加导航 |
| 8. 双子治理领域 | 待定 | 否（结构判定） | 推 Round 2 |

**Claudian 一句话立场**：vault 整体健康，但 **治理草稿挂太久（议题 2）** 和 **个人区散稿 + Drafts 散乱（议题 3+6）** 是当下最值得动的两块。其余建议「定锚 / 备忘 / 推下回合」即可，不必本周全办。

---

## 5. Round 2 待办（等 marx 反馈后我做）

> 这一段 marx 别填，只是 Claudian 给自己留的下回合任务。

- 对议题 8 下钻：读两个治理 Area 的目录
- 对议题 6 下钻：生成 Drafts INDEX 草稿
- 抽检 `_templates/` 与 `.github/`
- 把 marx 在「决策点」打勾的项整理成「下一步执行清单」（交 Claude Code 或 Claudian 落地）

---

## 6. marx 回合区域（请在这里写）

> [!important] 决策格式
> 直接在上面议题 1-8 的「marx 决策点」勾选；或在本节写自由文字反馈/反驳/追问。Claudian 收到 → 开 Round 2。

```
[ 请 marx 在此填写 ]


```

---

## 更新日志

| 日期 | 改动 | by |
|---|---|---|
| 2026-05-30 | Round 1 草稿初始化 · 8 议题 + 跨观察 | Claudian |
