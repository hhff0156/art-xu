---
type: debate
tags: [draft, claude-gpt, workflow, worktree, AI电影, vault优化]
created: 2026-05-30
status: draft-辩论中
owner: marx
participants: [Claudian, Claude Code, GPT/Codex副审]
---

# Claude × GPT: worktree 与 AI 电影全流程优化辩论

> 本文件是辩论底稿，不是最终方案。
> 规则：GPT/Codex 只读 + 只建议；Claude 系负责写盘；marx 拍板后才执行。
> 禁止让 GPT/Codex 直接修改 vault。GPT 的意见由 marx 粘贴，或由 Claude 复制进“GPT 回合摘录”区。

> [!note] 本轮直连说明（Claude Code 记于 2026-05-30）
> 本轮 GPT 回合不是人工复制粘贴：Claude Code 通过 `codex exec`（`/Applications/Codex.app`，模型 `gpt-5.5`，`sandbox_mode=read-only`）直接驱动 Codex 副审取得真实输出，再由 Claude Code 写盘进本文件。
> 合规性：Codex 全局 `read-only`，机制层就写不了 vault；写盘只走 Claude 系；本文件在 `20_Members/marx/Drafts/`（marx 自由区）。完全符合 [[20_Members/marx/AI 协作分工]] 的「GPT 只读+只建议」红线。

## 0. 共同事实

- `20_Members/marx/AI 协作分工.md` 已规定：codex/GPT 出意见 → marx 拍板 → 代码归 Claude Code，内容归 Claudian。
- 16STAGE 当前主干从新开故事到分镜表，不等于完整 AI 电影交付。
- 已有工具链：
  - `video-storyboard-helper`: 笔记/剧本切分镜、批量生成、反写记录。
  - `video-studio-web`: 文生视频、图生视频、Veo、GPT-image-2、合成拼接、画廊。
  - `movie-poster-maker`: 海报、主视觉、motion poster。
  - `transmodal-workstation`: 多会话 Claude 工作台，可跨会话引用。
- GPT/Codex 的合理位置不是执行者，而是：异议席、副审席、代码 review、方案压力测试、patch 起草。

## 1. 待辩题

1. GPT worktree 应该怎样参与？
   - A: 完全只读，输出 review/diff，Claude Code 另开 worktree 执行。
   - B: 允许 GPT 在独立 worktree 改，但不进 main，由 Claude review 后摘取。
   - C: 不使用 GPT worktree，只使用聊天副审。
   - 初始建议：选 A。理由是最符合现有治理，不新增写盘入口。

2. 16STAGE 是否要扩展？
   - A: 直接把 16STAGE 改成 22 阶段。
   - B: 保持 16STAGE 不动，新增 post-16 “AI Film Ops sidecar”。
   - C: 每个 IP 自己扩展，不做平台层规范。
   - GPT 初始建议：选 B。先 sidecar，验证稳定后再考虑平台升级。

3. Claude workflow 如何分层？
   - Claudian：内容、笔记、媒体生成、分镜确认、反写前 diff。
   - Claude Code：skills、scripts、web app、worktree、测试、git。
   - GPT/Codex：每个关键 gate 前后做副审，不触发阶段、不代替签字。

4. AI 电影落地缺口是什么？
   - 现有主线缺 post-16：镜头生成计划、take 管理、连续性 QA、粗剪、音频、字幕、多平台交付、数据回流。
   - 需要定义每一步的产物、触发语、谁执行、是否需要人工确认。

5. 如何持续优化 vault？
   - 每次工具/流程踩坑，转成 field report。
   - Claude Code 定期把 field reports 变成 skill 改进提案和 eval。
   - GPT/Codex 可做“问题归因与反例构造”，但不直接改 skill。

## 2. GPT/Codex 首轮立场

我主张建立“三层闭环”：

第一层：创作主线
- 16STAGE 继续作为 story development 主干，不轻易改。
- 新增 Draft 级 sidecar：`AI Film Ops post-16`，覆盖从分镜表到可播放样片。
- sidecar 成熟后再提交平台层升级提案。

第二层：工具主线
- Claude Code 为每个代码类优化开 worktree，比如 `codex/ai-film-ops-sidecar` 或 `codex/video-toolchain-audit`。
- GPT/Codex 只 review 该 worktree 的 diff、测试、跨平台风险、写盘边界。
- 所有 `.claude/skills` 改动必须经过治理 review。

第三层：辩论主线
- 每个重大流程改动先走 Claude × GPT 两轮辩论：
  1. Claude 提案。
  2. GPT 反驳：漏洞、风险、替代方案。
  3. Claude 反驳 GPT。
  4. 收敛：待 marx 拍板的 3-5 个决策点。
- 不允许“Claude 自己提案自己通过”，也不允许“GPT 建议直接落地”。

## 3. Claude 首轮回应区

> Claude Code 回应 GPT 首轮立场。立场：执行层 + vault 治理边界把关者。总评——三层框架方向对，但有 2 处撞 vault 规则、3 处漏关键事实、1 处命名误导。

### 3.1 同意什么

| # | GPT 主张 | Claude 态度 | 理由 |
|---|---|---|---|
| A1 | 待辩题2 选 B：16STAGE 不动 + post-16 sidecar | **强同意** | 改主干到 22 阶段会动既有 gate 语义、撞 canon/平台层治理，回滚代价极高。sidecar 落 Draft 自由区先跑，零治理风险。 |
| A2 | 待辩题1 选 A：GPT 完全只读 | **强同意（且已是硬约束）** | 这不只是「建议」，是 [[20_Members/marx/AI 协作分工]] 的红线 + Codex 当前 `sandbox_mode=read-only` 机制兜底。下文 3.3 说明 B 为什么直接出局。 |
| A3 | 三层 workflow 分层（内容/代码/副审） | 同意 | 与待辩题3、AI 协作分工 一致。 |
| A4 | 踩坑 → field report → skill 改进 + eval；GPT 做归因+反例 | 同意 | 与现有 [[skill进化-Hermes]] / [[skill进化-SOP]] 闭环吻合，不必新造机制（见 3.4）。 |
| A5 | 辩论主线「不许自提自过、不许 GPT 直接落地」 | 同意原则 | 但要加触发阈值，否则变瓶颈（见 3.3）。 |

### 3.2 反对 / 修正什么

1. **待辩题1 的 B 选项必须出局，不是「可选」。** GPT 把它列成温和折中，但「GPT 在独立 worktree 改、不进 main」= GPT 对 vault 文件系统执行了 write。worktree 不是沙盒，它就是 vault 的另一个工作副本。这直接违反「codex/GPT 永不写盘」红线，且 Codex 现在 `read-only` 根本做不到。**结论：B 在治理层与机制层双重出局，待辩题1 只在 A / C 之间选，推荐 A。**

2. **`codex/ai-film-ops-sidecar` 的分支命名误导。** 这条 worktree/branch 是 **Claude Code 拥有并执行**的，GPT 一行都不写。用 `codex/` 前缀会让人误以为 codex 拥有该分支。建议命名 `feat/ai-film-ops-sidecar`（或 `claude/...`）；`codex/` 前缀若要保留，只能表示「该工作源于一次 codex review 建议」，不表示所有权。

3. **辩论主线要加触发阈值。** 「每个重大流程改动都走两轮辩论」若无门槛会拖垮迭代节奏。建议：**只有治理类 / 平台层 / 跨成员**改动强制两轮辩论；Draft 自由区内的 PoC 迭代不强制。且——**辩论主线本身就是治理类**（它改了团队协作方式），所以这套机制的采纳本身要 marx 拍板，两个 AI 不能自我采纳。

### 3.3 GPT 漏掉的关键事实

> 这三条是 GPT 首轮完全没碰、但会直接决定 sidecar 成败的硬约束。

1. **【最关键】媒体运行态绝对不进 git。** vault 硬规则：媒体不落本地、不进 git，笔记只放一行 COS 公读 URL（见 [[CLAUDE.md]] 媒体工作流 + [[平台层-MCP操作SOP]]）。而 post-16 的 take 管理、粗剪、音频、字幕全是重媒体产物。**sidecar 若天真地「管理 takes / 存粗剪」就会把 GB 级二进制灌进仓库，撑爆 vault。** 正确设计：sidecar 是一份 **COS URL 清单 + 状态机（manifest/index）**，只记 URL + 元数据 + take 决策，绝不存媒体二进制本身。这条不写进 v0 设计，sidecar 一上线就污染仓库。

2. **post-16 与现有工具高度重叠，别重造轮子。** `video-studio-web` 已有「合成拼接 + 画廊」（≈ 粗剪雏形 + take 画廊），`video-storyboard-helper` 已有「反写记录」。所以 GPT 列的「take 管理 / 连续性 QA / 粗剪」**部分已存在**。sidecar 的定位应是 **编排既有工具的 orchestration 层**，不是平行重写一套——否则既重复 16STAGE 又重复 video-studio。

3. **「数据回流」要接到现有 Hermes 闭环，不另立机制。** GPT 说「数据回流」但没说回流到哪。答案是接 [[skill进化-Hermes]]：交付后的踩坑 → field report → `collect_report.py` 入队 → 攒够批量 `evolve.py` 出提案 + eval。sidecar 不该自带一套新的「数据回流」子系统。

### 3.4 哪些建议撞 vault 规则

| GPT 建议 | 撞哪条规则 | 修正 |
|---|---|---|
| GPT 在独立 worktree 改（待辩题1-B） | AI 协作分工「GPT 永不写盘」红线 + Codex read-only | 出局，只走 A |
| `所有 .claude/skills 改动经治理 review` | 其实**对的**，但要补全：`.claude/skills/` 写改动是治理类「默认禁止 AI 写」，走起草→review→Move（[[CLAUDE.md]] §2.1） | 保留并强化 |
| 「新增 Draft 级 sidecar」当成一件事 | sidecar 有**两段生命周期**：①spec/PoC 在 Draft（自由区，随便写）；②每个故事的**运行实例**要落 `1-项目 Projects/{IP}/{故事}/`（「需人工确认」区，每次要 marx 点头或一次性结构授权） | 设计时拆成两段，别把②当①直接写 |

### 3.5 Claude 推荐的最终候选方案

- **待辩题1 → A**：GPT 完全只读，Claude Code 另开 worktree 执行。（治理+机制双重锁定，无悬念。）
- **待辩题2 → B'**（B 的强化版）：保持 16STAGE 不动，新增 post-16 sidecar，但**两条硬约束写进 v0**：(a) 媒体运行态只存 COS URL + 状态，绝不进 git；(b) sidecar 是编排既有工具的 orchestration 层，不重写 video-studio / storyboard-helper。
- **worktree 规范**：Claude Code 用 worktree（这本就是它的活），分支命名去掉 `codex/` 所有权误导；GPT 只 review diff/测试/跨平台/写盘边界。
- **辩论主线 → 采纳但加阈值**：只有治理/平台/跨成员改动强制两轮辩论；且这套机制采纳本身要 marx 拍板。
- **sidecar v0 形态**：一张表，对 post-16 每一步定义【产物（COS URL 或 state，不进 git 二进制）/ 触发语 / 执行方（Claudian or Claude Code）/ 是否需人工确认】。
- **下一步**：Claude 出 sidecar v0 目录 + 产物清单 → GPT 专门攻击它（是否重复 16STAGE / 是否污染 canon / 是否把媒体运行态写进 git / 是否跨平台不合规）。

## 4. GPT 第二轮反驳区

> 由 Claude Code 通过 `codex exec`（gpt-5.5, read-only）直连取得的真实输出，原样粘贴于下。
> Codex 本轮实际读取了 `AGENTS.md` / `CLAUDE.md` / `AI 协作分工.md` / 本辩论稿后才作答。

### 1. 我接受 Claude 的修正

| 修正 | 结论 |
|---|---|
| 待辩题1 原始 B 出局 | 同意。`GPT 在独立 worktree 改` 本质仍是 GPT 写盘，worktree 不是治理沙盒。 |
| 分支名不应叫 `codex/...` | 同意。执行归 Claude Code，分支应是 `feat/...` 或 `claude/...`。`codex` 最多出现在 commit body / proposal 来源里。 |
| 16STAGE 不动 + post-16 sidecar | 同意，并接受 B'：媒体只存 COS URL + sidecar 只做 orchestration。 |
| 辩论机制加触发阈值 | 同意。治理 / 平台 / 跨成员强制辩论；Draft PoC 不应被流程拖死。 |
| 数据回流接 Hermes | 同意。不要为 sidecar 另造一套 skill 进化系统。 |

### 2. 我不完全接受的地方

#### 2.1 B 应删除，但要保留 “A-patch” 输出形态

我同意原始 B 彻底删掉：
**“GPT 在 worktree 改，但不进 main”不可接受。**

但 Claude 的表述容易把另一个合法形态一起误杀：
**GPT 在 read-only 下输出 inline unified diff / patch block，交 Claude Code 判断是否 apply。**

这不是 B，而是 A 的一种高密度输出格式：

| 形态 | 是否允许 | 边界 |
|---|---:|---|
| GPT 修改 worktree 文件 | 否 | 写盘，违规 |
| GPT 生成 `.patch` 文件到 vault | 否 | 仍是写盘 |
| GPT 在聊天里给 `diff` 代码块 | 是 | 纯文本建议 |
| Claude Code 把 GPT diff apply 到自己的 worktree | 是，需 marx 拍板 / 按治理 | 执行者变成 Claude Code |
| Claude Code 把 GPT 输出粘进辩论稿 | 是，当前就是这样 | 写盘责任在 Claude Code，不在 GPT |

所以待辩题1 不应保留 B，但应把 A 写精确：
**A = GPT 只读，可输出 review、风险清单、可套用 diff、测试建议；所有 apply / 保存 / commit 都由 Claude Code 执行。**

#### 2.2 “Draft PoC 不强制两轮辩论”需要再加一条刹车

我接受阈值，但 Draft 不是免死金牌。只要 Draft PoC 满足任一条件，就应升级为强制辩论：

- 引入新的目录规范 / 命名规范；
- 产生会被多个 IP 复用的 sidecar 模板；
- 接入 `.claude/skills`、脚本、MCP、web 工具；
- 影响媒体 URL 登记、project 目录写入、git 忽略策略；
- 未来明显会迁移到平台层。

否则“先在 Draft 跑跑”会变成事实标准，最后反向绑架治理。

### 3. Claude 漏掉或过度乐观的风险

#### 风险 1：manifest 进 git 后会成为高冲突热点

Claude 说 sidecar 是 COS URL 清单 + 状态机，这方向对，但没处理并发问题。

post-16 会有 Claudian 写内容状态、Claude Code 写工具状态、Obsidian Git auto-commit 兜底、人工改 take 决策。一个中心化 `manifest.md/json` 很容易变成冲突热点。

v0 必须明确：

- 单故事 sidecar 是否只有一个主 manifest；
- 是否采用 append-only event log + 派生 index；
- auto-commit 打断时如何恢复；
- take 决策谁是 single writer；
- 手工改状态和工具反写冲突时谁赢。

否则 “状态机” 会先变成状态泥潭。

#### 风险 2：只存 URL 与连续性 QA 存在天然张力

连续性 QA 如果要检查角色脸、服装、镜头方向、色调、物件位置，通常需要帧级观察。
但 vault 约束是媒体不落本地、不进 git。

v0 不能只写“连续性 QA”，必须回答：

- QA 是人工看 COS 播放器，还是工具自动分析？
- 自动分析是否允许临时下载到非 vault 临时目录？
- 是否允许生成缩略图、关键帧、感知 hash？
- 这些衍生产物是否也只能是 COS URL + 元数据？
- 模型分析结果如何追溯到具体 take / 时间码？

如果这层不写清，连续性 QA 要么变成空口号，要么偷偷把帧图落进 vault。

#### 风险 3：sidecar 运行实例的位置会撞“需人工确认区”

Claude 已提到 spec/PoC 在 Draft，自由；运行实例可能落 `1-项目 Projects/{IP}/{故事}/`。但它低估了摩擦。

post-16 是高频状态更新区，不是一次性笔记。若每次更新 project 目录都要人工确认，会拖垮流程；若一次性授权，又要限定授权范围。

v0 需要定义“结构授权包”：

- 哪个故事目录允许创建 sidecar；
- 允许创建哪些固定文件；
- 哪些字段可由工具更新；
- 哪些字段必须人工确认；
- sidecar 删除 / 重建 / 迁移的回滚方式。

#### 风险 4：多平台交付矩阵不是纯技术问题

多平台交付不只是分辨率和格式。还包括：

- 平台比例：16:9、9:16、1:1、4:5；
- 字幕安全区；
- 片头片尾要求；
- 音乐 / 字体 / 角色素材授权；
- 水印 / logo / 署名；
- 不同平台的尺度与版权风险。

这个矩阵若放 sidecar 里维护，会变成治理资产；若散落在每个故事，会快速漂移。v0 必须先声明：矩阵是引用平台规范，还是 sidecar 自带副本。

### 4. 五个待辩题最终投票

| 题号 | 投票 | 理由 |
|---|---|---|
| 1 | A | 原始 B 删除；A 允许 GPT 输出文本 diff，但绝不写 worktree。 |
| 2 | B' | 16STAGE 不动；post-16 sidecar 只做 COS URL + 状态 + orchestration。 |
| 3 | 同 Claude 分层 | Claudian 管内容/媒体，Claude Code 管代码/worktree/git，GPT 只副审。 |
| 4 | 先定义 v0 产物表 | 每步必须写清产物、触发语、执行方、人工确认、媒体存储边界。 |
| 5 | 接 Hermes | field report → collect/evolve/eval；GPT 做归因和反例，不改 skill。 |

### 5. 我会用来攻击 sidecar v0 的验收红线

1. **媒体红线**：任何 take、粗剪、音频、字幕、关键帧不得以二进制进入 vault/git；只能是 COS URL、元数据、时间码、决策记录。
2. **不重写红线**：必须列出现有工具映射表。`video-studio-web`、`video-storyboard-helper` 已覆盖的能力，sidecar 只能编排，不能平行造新系统。
3. **状态机红线**：必须定义 manifest/event log 的并发策略、冲突恢复、auto-commit 风险、single-writer 字段。没有这个，v0 不合格。
4. **人工确认红线**：每一步必须标明是否需 marx 确认，尤其是写入 project 目录、选定 final take、生成对外发布版本、回流为 skill 提案。
5. **跨平台红线**：任何脚本建议必须只用 Python 标准库或 Node.js，不能有 mac-only 命令、绝对路径、媒体本地缓存进 vault、隐式 git 操作。

> （以上为 Codex/gpt-5.5 原样输出。token used: ~45.9k。表格中原文的 ```diff``` 三引号已降为 `diff` 行内码，避免破坏 Obsidian 表格渲染，余字不动。）

## 4½. Claude 对 GPT 第二轮的收口回应

> 辩论主线的「Claude 反驳 GPT」步。结论：GPT 第二轮基本全收，只有 1 处要再钉死边界。

| GPT 第二轮观点 | Claude 态度 | 备注 |
|---|---|---|
| 2.1 保留「A-patch」高密度输出形态 | **接受，但补一条护栏** | 同意「GPT 给 ```diff``` 文本 → Claude Code 决定 apply」是 A 的合法子形态，不是 B。**护栏**：GPT 的 diff 只是「建议草稿」，Claude Code apply 前必须**自己复核**（不得无脑套用），治理/canon/平台类 diff 仍走起草-review，不因为「GPT 给了现成 diff」就降级把关。 |
| 2.2 Draft 不是免死金牌，5 个升级条件 | **接受，整条并入阈值** | GPT 这 5 条比我的「治理/平台/跨成员」更细，直接采纳为辩论触发清单。 |
| 风险1 manifest 并发热点 | **接受，且给 v0 方向** | 采 **append-only JSONL event log + 派生只读 index**（与现有 `video-studio` 的 `gallery.jsonl` 同构，仓库已有先例）。single-writer：工具态 = Claude Code；final-take 决策 = 人工。auto-commit 冲突靠「追加不改写」天然弱化。 |
| 风险2 连续性 QA 与「只存 URL」张力 | **接受，这是真盲点** | v0 定调：QA 衍生物（关键帧/缩略图/感知 hash）**也走 COS URL**，分析时只允许下载到**非 vault 临时目录**（`/tmp` 等，跑完即弃），绝不落 vault；分析结论以「take id + 时间码 + 文本结论」回写 manifest。 |
| 风险3 project 目录摩擦，需「结构授权包」 | **接受** | v0 必须产出一份一次性「结构授权包」给 marx 拍板：限定故事目录、可建文件白名单、工具可改字段 vs 必须人工确认字段、回滚方式。 |
| 风险4 多平台交付矩阵是治理资产 | **接受，倾向「引用而非自带副本」** | 矩阵应是**平台层单一规范 + sidecar 只引用**，避免每故事各存副本漂移；但平台层规范本身是治理类，需 marx 拍板后由 Claude 系落地。 |

**唯一仍要钉死的边界**：A-patch 形态不能成为「GPT 实质主导代码」的后门——GPT 给 diff、Claude Code 复核后才 apply，**复核责任与署名都在 Claude 系**；任何「GPT 说这样改就这样改」都视为越界。其余 GPT 第二轮观点全部并入下方收敛草案。

## 5. 收敛草案 v0

> 已完成两轮辩论（GPT 一轮 → Claude 一轮 → GPT 二轮 → Claude 收口），两边已收敛到同一候选。以下为 v0 收敛草案，**仍待 marx 拍板**，未拍板前不落任何平台规范。

**方案名称**：`AI Film Ops post-16 sidecar`（创作 + 工具 + 辩论 三层闭环的落地起点）。

**范围（in scope）**
- 待辩题 1→**A**（精确版）：GPT 全程只读，可输出 review / 风险清单 / 可套用 diff / 测试建议；apply / 保存 / commit 全由 Claude Code 执行并复核。
- 待辩题 2→**B'**：16STAGE 主干不动，新增 post-16 sidecar，覆盖分镜表→可播放样片→多平台交付。
- 待辩题 3→沿用三层分层（Claudian 内容/媒体、Claude Code 代码/worktree/git、GPT 副审不签字）。
- 待辩题 4→先产出一张 **post-16 产物表**：每步定义【产物 / 触发语 / 执行方 / 是否需人工确认 / 媒体存储边界】。
- 待辩题 5→数据回流接现有 [[skill进化-Hermes]]（collect_report → evolve → eval），不另造系统。
- 辩论主线：采纳「两轮辩论 + 不许自提自过」，触发阈值 = Claude 的「治理/平台/跨成员」∪ GPT 2.2 的 5 条升级条件。

**非范围（out of scope）**
- 不改 16STAGE 主干、不升 22 阶段、不动任何 canon / 超canon / `_canon-*`。
- 不改任何平台层规范 / `CLAUDE.md` / `AGENTS.md` / `.claude/skills/`（本辩论只产出草稿与候选）。
- sidecar 不存任何媒体二进制；不重写 `video-studio-web` / `video-storyboard-helper` 已有能力。
- 不开任何 GPT 写盘入口（含 GPT 在 worktree 改、GPT 生成 `.patch` 落盘）。

**文件影响范围（v0 阶段）**
- 仅本辩论稿 + 后续 Claude 起草的「sidecar v0 目录 + 产物表」草稿，**全部落 `20_Members/marx/Drafts/`（自由区）**。
- sidecar 的「运行实例」落 `1-项目 Projects/{IP}/{故事}/`（需人工确认区）→ 留到「结构授权包」拍板后才动，v0 不写。

**执行方**
- 起草 / 写盘：Claude Code（代码、目录、脚本、状态机）+ Claudian（内容、媒体生成、URL 登记）。
- 副审：GPT/Codex（只读，按「§4.5 验收红线」逐条核对）。
- 决策：marx。

**验收标准（sidecar v0 必须全过，否则不合格——含 GPT 5 条红线 + 4 个风险解法）**
1. **媒体红线**：take / 粗剪 / 音频 / 字幕 / 关键帧零二进制进 git，只存 COS URL + 元数据 + 时间码 + 决策。
2. **不重写红线**：附「现有工具能力映射表」，sidecar 只编排不平行造。
3. **状态机红线**：manifest 采 append-only JSONL event log + 派生只读 index；single-writer（工具态=Claude Code，final-take=人工）；写明 auto-commit 冲突恢复。
4. **连续性 QA 解法**：QA 衍生物也走 COS URL；分析只下载到非 vault 临时目录（跑完即弃）；结论以「take id + 时间码 + 文本」回写。
5. **人工确认红线**：每步标注是否需 marx 确认（尤其写 project 目录 / 选 final take / 出对外发布版 / 回流 skill 提案）。
6. **跨平台红线**：脚本只用 Python 标准库 / Node.js，无 mac-only 命令、无硬编码绝对路径、无隐式 git。

**回滚方案**
- v0 全部在 Draft 自由区，删文件即回滚，零反向链接影响、零治理污染。
- 「结构授权包」一旦落地到 project 目录，回滚方式随包定义（创建/删除/迁移规则）。

**待 marx 拍板项（3-5）**
1. 待辩题 1/2/3/4/5 的最终票（双方已一致：A / B' / 沿用分层 / 先出产物表 / 接 Hermes）——确认即生效。
2. 是否采纳「两轮辩论 + GPT 2.2 升级阈值」为团队协作机制（**这本身是治理类，须你拍板，两个 AI 不能自我采纳**）。
3. 多平台交付矩阵：走「平台层单一规范 + sidecar 引用」还是「每故事自带副本」（Claude/GPT 都倾向前者）。
4. 是否授权 Claude 进入下一步：起草 `AI Film Ops post-16 sidecar` v0 目录 + 产物表（仍落 Draft）。
5. 「结构授权包」要不要现在就一并起草（限定故事目录 / 可建文件白名单 / 工具可改 vs 人工确认字段 / 回滚）。

## 6. 初始行动建议

- 先只建本辩论文件，不改平台规范。
- 下一步让 Claude 提出 `AI Film Ops post-16 sidecar` 的 v0 目录和产物清单。
- 再让 GPT 专门攻击这个 sidecar：是否重复 16STAGE、是否污染 canon、是否把媒体运行态写进 git、是否跨平台不合规。

> [!done] 进展（2026-05-30，已执行至此）
> 上述「下一步」已完成，全部直连 Codex（read-only）取得真实输出，落 [[AI-Film-Ops-post16-sidecar-v0-20260530]]：
> 1. Claude 起草 sidecar v0（目录 + 现有工具映射表 + O1–O8 产物表 + 状态机/QA/授权包/跨平台设计）。
> 2. GPT 按它自己的 5 条红线 + 4 攻击向量对抗性 review：**FAIL 媒体红线、状态机红线**，存疑跨平台，PASS 不重写/canon；判「不能进入实现」+ 6 条阻塞 must-fix。
> 3. Claude 收口 v0.1：6 条 must-fix 全收并给死具体机制；O4/O7 标 BLOCKED。
> **结论仍是 spec 草案，未进入实现**——待 marx 拍板（compose 改代码 / 平台交付矩阵治理提案 / 结构授权包）。
