---
type: spec-draft
tags: [draft, AI电影, post16, sidecar, ai-film-ops, workflow]
created: 2026-05-30
status: draft-v0.1-收口待marx拍板
owner: marx
执行方: Claude Code 起草
关联: ["[[Claude-GPT-worktree与AI电影全流程辩论-20260530]]"]
---

# AI Film Ops · post-16 sidecar · v0

> 本文件是 [[Claude-GPT-worktree与AI电影全流程辩论-20260530]] §6「下一步」的产物：Claude 起草的 sidecar v0 目录 + 产物表。
> **仍是 Draft，不是落地**。运行实例进 project 目录的部分一律待「结构授权包」拍板后才动；v0 阶段只在本 Draft 自由区存在。
> v0 设计目标：扛住 GPT 第二轮列的 **5 条验收红线** + **4 个风险**（见辩论稿 §4.5 / §4½）。

## 0. 定位（一句话）

post-16 sidecar = **接在 16STAGE「阶段16 分镜表」之后、把分镜表跑成多平台可播放样片的「编排 + 状态」薄层**。
它**不是** 16STAGE 的第 17–22 阶段（不动主干、不改 gate 语义），而是挂在主干旁边的 Ops sidecar；步骤编号用 `O1–O8`，刻意不接 `S17`，避免被误读成「22 阶段扩展」。

## 1. 不重写红线 → 现有工具能力映射表

> GPT 红线#2：已被现有工具覆盖的能力，sidecar 只能**编排**，不能平行造。下表是真实核对（已读 SKILL.md + `.video-studio/` 数据）。

| 能力 | 现状（谁已覆盖） | sidecar 该做什么 |
|---|---|---|
| 笔记/剧本→镜头切分 | `video-storyboard-helper`（切镜头 + 角色卡 `characters.json`） | **复用**，sidecar 只登记「这批镜头来自哪份分镜表」 |
| 镜头计划保存 | `video-studio-web` 的 `.video-studio/workflows/*.json`（已存在，如 `赛博雨夜分镜.json`） | **复用**为 O1 的产物载体，不另造格式 |
| 出图 / 文图生视频 / Veo 音轨 | `video-studio-web`（Seedance 2.0 + Veo 3.1 + GPT-image-2，落 COS + `gallery.jsonl`） | **复用**，每个 take = `gallery.jsonl` 一行 |
| take 日志 | `gallery.jsonl`（append-only，含 COS url/model/prompt/ts） | **复用为 take 真相源**；sidecar 只加「选定/弃用」决策位 |
| 批量并发 + 失败重试 | `video-storyboard-helper` | **复用** |
| 反写 URL 回笔记 | `video-storyboard-helper` | **复用** |
| 粗剪（拼接） | `video-studio-web` 的 `compose`（ffmpeg concat）**但当前输出本地 `/composed/*.mp4`，未上 COS**（实测 gallery 里 compose 行 url=`/composed/...`） | **编排 + 补缺**：调用 compose，但要求成片上 COS（这是现存 media-红线缺口，O4 必须堵） |
| 海报 / 一稿四出比例 | `movie-poster-maker`（2:3 / 16:9 / 1:1 / 9:16） | **复用**于交付物的「图」部分 |
| 主题曲 | `jingle-master`（suno 出片头/片尾曲） | **复用**于 O5 音频 |
| 预算护栏 | `.video-studio/budget/*.json`（已存在） | **复用**，sidecar 不另立计费 |
| 数据回流 / skill 进化 | `skill进化-Hermes`（collect_report → evolve → eval） | **复用**为 O8 |
| **连续性 QA** | ❌ 无工具覆盖 | **sidecar 新增（这是真缺口，但只做「文本结论」不做媒体落盘，见 §4）** |
| **字幕** | ❌ 无工具覆盖 | **sidecar 新增编排（O6）** |
| **视频多平台比例/交付** | ❌ 视频侧无（poster 侧有） | **sidecar 新增编排（O7）** |

结论：sidecar 真正**新增**的只有 连续性 QA / 字幕 / 视频多平台交付 三件 + 一个状态层；其余全是编排既有工具。

## 2. 目录结构（运行实例，**待结构授权包拍板后才创建**）

每个故事一个 sidecar 实例，落该故事 project 目录下新增 `post16/`：

```
1-项目 Projects/{IP}/{故事}/post16/         ← 需人工确认区，待授权
├── ops-manifest.jsonl     # append-only 事件日志（真相源，机器追加）
├── ops-index.md           # 由脚本从 jsonl 派生的只读人读视图（禁手改）
├── shot-plan.json         # O1 产物 = 复用 .video-studio/workflows 同格式
├── qa-notes.md            # O3 连续性 QA 文本结论（take id + 时间码 + 结论）
├── delivery.md            # O7 交付清单：每平台一行 COS url（不自带矩阵副本）
└── README.md              # 本实例怎么读、single-writer 约定、回滚方式
```

- **媒体零进 git**：上面没有任何 `.mp4/.png/.wav`。take 全在 COS（`gallery.jsonl` 已登记），sidecar 只存 url + 元数据 + 决策。
- `post16/` 之外不碰故事其他文件，不动 16STAGE 任何产物，不碰 canon。

## 3. 状态机红线 → manifest 并发设计

> GPT 风险#1：中心化 manifest 会成冲突热点。v0 方案：

| 维度 | 规则 |
|---|---|
| 形态 | `ops-manifest.jsonl` **append-only 事件日志**（与 `gallery.jsonl` 同构，仓库已有先例、已在 git） |
| 派生 | `ops-index.md` 是**只读派生视图**，脚本从 jsonl 重算生成，**永不手改**（手改即被下次派生覆盖） |
| single-writer | 工具态事件（take 生成/拼接/上字幕）→ **只有 Claude Code 追加**；内容态（剧情备注）→ Claudian 追加；**两者都只 append 不改历史行** |
| final-take 决策 | **只有人工**（marx）能写 `kind:"select"` 事件；工具不得自动选 final |
| 冲突 | append-only ⇒ 两个 writer 各加一行，git 合并几乎不冲突；真冲突时「时间戳晚者为准」+ 保留两行可追溯 |
| auto-commit 打断 | Obsidian Git 30min auto-commit 只会打包「已写好的 jsonl 行」，不破坏 append 语义；恢复 = 重跑派生脚本 |
| 事件 schema | `{id, ts, step:"O1..O8", kind:"plan/take/select/qa/cut/audio/sub/deliver/reflow", actor:"claude-code/claudian/marx", ref:{gallery_id, cos_url, timecode}, note}` |

## 4. 连续性 QA 红线 → 「只存 URL」下怎么做帧级核对

> GPT 风险#2：QA 要看帧，但媒体不落 vault。v0 定调：

1. QA 触发后，工具**只允许把待查 take 下载到非 vault 临时目录**（`/tmp` 等），跑完即弃，**绝不落 vault**。
2. 若要关键帧 / 缩略图 / 感知 hash 做对比，**这些衍生物也只能回 COS**（走 vault-media `upload_image`），manifest 只记其 COS url。
3. 分析结论**以纯文本回写** `qa-notes.md` + 一条 `kind:"qa"` 事件：`take id + 时间码 + 维度（角色脸/服装/光线/方向/物件）+ 通过/存疑 + 文本说明`。
4. v0 不承诺「自动帧级 AI 判定」；v0 只承诺「人工看 COS 播放器 + 可选 AI 辅助、但产物边界如上」。自动判定留 v1。

## 5. 人工确认红线 + 产物表（核心）

> 步骤 O1–O8。触发语驱动（沿用 16STAGE 铁律：无触发语不跳步）。「需人工确认」沿用 gate 仅 marx 签字。
> ⚠️ 经 GPT 攻击（§11）→ v0.1 修订（§12）：**O4、O7 当前为 BLOCKED**；**O1 改名「分镜执行计划」**（只做格式转换+执行计划，不回改阶段16分镜）。下表为 v0 原文，BLOCKED/改名以 §12 为准。

| 步 | 名称 | 触发语 | 产物（边界：URL/文本/state，零二进制进 git） | 执行方 | 需人工确认 |
|---|---|---|---|---|---|
| O1 | 镜头生成计划 | 「出镜头计划」 | `shot-plan.json`（复用 workflows 格式）：每镜 prompt/参考图 URL/角色卡 id/时长/比例 | Claude Code（建文件）+ Claudian（填内容） | 否（计划稿，可改） |
| O2 | take 生成 + 管理 | 「生成 takes」/「选定 take」 | take 全进 `gallery.jsonl`（COS）；sidecar 加 `kind:"take"` 引用；选定加 `kind:"select"` | 生成=Claudian/工具；**选定=marx** | **是（选 final take）** |
| O3 | 连续性 QA | 「连续性核对」 | `qa-notes.md` + `kind:"qa"` 事件（见 §4，纯文本+时间码，衍生帧回 COS） | Claude Code 起草 + 人工/GPT 副审 | 否（结论供决策） |
| O4 | 粗剪 | 「粗剪」 | 调 `video-studio` compose；**成片必须上 COS**（堵现存本地输出缺口）；manifest 记 `kind:"cut"` + COS url | Claude Code（编排 compose） | 否 |
| O5 | 音频 | 「配音/配乐」 | 主题曲走 `jingle-master`（suno→COS）；对白/SFX/混音 v0 标「外部工具（CapCut/DAW），只登记成品 COS url」 | Claudian（编排）+ 人工外部 | 否 |
| O6 | 字幕 | 「上字幕」 | 字幕文本 `.srt/.vtt` 文本可进 git（**纯文本非媒体**）；烧录版视频回 COS | Claude Code | 否 |
| O7 | 多平台交付 | 「出交付版」 | `delivery.md`：每平台一行（比例/字幕安全区/片头尾/水印/署名 → 成品 COS url）；矩阵**引用平台层规范**不自带副本（见 §6） | Claude Code 编排 + Claudian 出图比例 | **是（对外发布版）** |
| O8 | 数据回流 | 「回流」 | 踩坑→`field-report`→`collect_report.py` 入队（接 [[skill进化-Hermes]]，不另造） | Claude Code | **是（采纳进 skill 提案）** |

## 6. 多平台交付矩阵（GPT 风险#4）

- v0 取向：**平台层单一规范 + sidecar 只引用**，不每故事各存副本（避免漂移）。
- 但「平台层交付规范」本身是**治理类资产**（影响多 IP / 多成员），须 marx 拍板后由 Claude 系起草落地；v0 阶段 `delivery.md` 先以「TODO: 引用 [[平台层-交付矩阵]]（待建）」占位，不在 sidecar 内写死矩阵内容。
- 矩阵内容范围（待平台层规范定义）：比例 16:9/9:16/1:1/4:5 · 字幕安全区 · 片头尾 · 音乐/字体/角色素材授权 · 水印/logo/署名 · 各平台尺度与版权风险。

## 7. 结构授权包（GPT 风险#3，待 marx 拍板）

运行实例要写 `1-项目 Projects/{IP}/{故事}/post16/`（需人工确认区）。v0 请求一次性结构授权，**范围严格如下**：

| 项 | 授权内容 |
|---|---|
| 允许目录 | 仅 `{故事}/post16/`，且仅当该故事已过 16STAGE「阶段16 分镜表」 |
| 允许创建文件 | 仅 §2 列的 6 个固定文件，不得在 post16/ 外新建 |
| 工具可更新字段 | manifest 的 append 事件、index 派生、shot-plan 内容、qa/delivery 文本 |
| 必须人工确认字段 | `kind:"select"`（final take）、`kind:"deliver"`（对外版）、O8 采纳 |
| 媒体 | 任何 `.mp4/.png/.wav` 等二进制一律不得进 post16/ |
| 回滚 | 删 `post16/` 整目录即回滚（媒体在 COS 不受影响）；迁移走 Obsidian fileManager |

## 8. 跨平台红线（GPT 红线#5）

- sidecar 涉及的任何脚本（派生 index、调 compose、上传 COS）一律 **Python 3 标准库 / Node.js**；
- 禁 mac-only 命令（`sips/pbcopy/open/osascript/afplay/launchctl/bash heredoc`）、禁硬编码绝对路径（用 `pathlib` + `{当前用户}` 占位）、入口写 `python`、行尾 LF；
- QA 临时下载用跨平台临时目录 API（`tempfile`），不写死 `/tmp`。

## 9. 自检：对照 GPT 5 条红线

| GPT 红线 | v0 应对 | 自评 |
|---|---|---|
| 媒体红线 | §2 目录无二进制 + §4 QA 衍生回 COS + O4 成片上 COS | ✅ |
| 不重写红线 | §1 完整映射表，仅新增 QA/字幕/视频多平台 | ✅ |
| 状态机红线 | §3 append-only jsonl + single-writer + 冲突/auto-commit | ✅ |
| 人工确认红线 | §5 表 + §7 授权包，select/deliver/reflow 三处人工 | ✅ |
| 跨平台红线 | §8 | ✅ |

## 10. 已知缺口 / 留给 v1

- compose 成片上 COS 是现存缺口，需 Claude Code 改 `video-studio` compose 流程（代码类，走 worktree + GPT review）。
- 自动帧级连续性判定（v0 只做人工+文本）。
- 对白/SFX/混音目前依赖外部 DAW，sidecar 只登记成品 url。

## 11. GPT 攻击区

> Claude Code 通过 `codex exec`（gpt-5.5, read-only）请 GPT 攻击，原样粘贴于此。Codex 自述「只读完成：我只读了两个指定 Draft，没有写盘。」

**1. 五条验收红线复核**

| 红线 | 结论 | 依据 |
|---|---|---|
| 媒体红线 | **FAIL** | v0 已承认 compose 当前产出本地 `/composed/*.mp4`，只写"必须上 COS"，但没有禁止本地 URL 入 manifest 的机制；且 §10 又把修 compose 流程列为已知缺口。见 v0 §1 / O4 / §10。 |
| 不重写红线 | **PASS** | §1 明确列出现有工具映射，新增范围收窄到连续性 QA / 字幕 / 视频多平台交付 + 状态层。 |
| 状态机红线 | **FAIL** | §3 有 append-only/jsonl/single-writer 的文字，但"Claudian + Claude Code 同 append 同一文件"仍是双 writer；未定义原子写、锁、partial line 恢复、event id 唯一性、派生 index 幂等规则。 |
| 人工确认红线 | **PASS / 弱 PASS** | final take、deliver、O8 采纳都标人工，结构授权包也列了必须人工字段；但 `actor:"marx"` 只是字段，不是确认机制。 |
| 跨平台红线 | **存疑** | §8 写了 Python/Node/tempfile，但 §4 仍举 `/tmp`，O4 依赖 compose/ffmpeg，O5 依赖 CapCut/DAW，未定义跨平台运行基线。 |

**2. 按辩论稿 §6 四个攻击向量**

| 攻击向量 | 结论 | 依据 |
|---|---|---|
| 是否重复 16STAGE | **基本 PASS，O1 存疑** | §0 明确不接 S17、不改 gate；但 O1"镜头生成计划"与阶段16分镜表边界还要钉死为"格式转换/执行计划"，不能回头改故事分镜。 |
| 是否污染 canon | **PASS** | v0 明说 Draft 阶段不落运行实例，运行目录只在故事 `post16/`，且不碰 canon。 |
| 是否把媒体运行态写进 git | **FAIL / 存疑** | 二进制"不进 git"的意图清楚，但 compose 本地输出、QA 临时下载、音频外部成品都缺硬性校验；一旦 manifest 接受 `/composed/...`，红线就破。 |
| 是否跨平台不合规 | **存疑** | 规范口号合规，实际依赖和测试矩阵缺失；`/tmp` 与 `tempfile` 还存在文本层冲突。 |

**3. 仍然过度乐观 / 含糊 / 自相矛盾**

1. **O4 是阻塞矛盾，不是 v1 小缺口。** §5 把"粗剪"列为核心 O4，要求成片上 COS；§10 又说 compose 上 COS 需后续改 `video-studio`。这意味着 v0 实际跑不了合规 O4。必须补：`kind:"cut"` 事件禁止非 COS URL；compose wrapper 必须上传 COS 后才写 manifest；检测到 `/composed/` 直接 fail。
2. **append-only 不等于并发安全。** §3 的"两个 writer 各加一行，git 合并几乎不冲突"过度乐观。文件 append 可能出现 partial line、重复 event、乱序 select、auto-commit 抓到半写状态；"时间戳晚者为准"也会破坏事件日志的可追溯语义。必须补：原子写策略、锁或 per-actor log、UUID/seq、schema_version、deterministic reindex、冲突用例测试。
3. **QA 的"跑完即弃"没有执行保证。** §4 只说非 vault 临时目录、跑完即弃，但没定义 cleanup、失败中断、缓存残留、衍生帧命名、COS 回传校验；时间码也未绑定 fps/timebase/duration，后续很难对回具体 take。必须补：`TemporaryDirectory` / finally cleanup、artifact manifest、`gallery_id + fps + duration + frame/timecode` 绑定。
4. **O5 音频几乎是空步骤。** "对白/SFX/混音依赖外部 DAW，只登记成品 COS url"没有定义对白对齐、音画同步、stem、cue sheet、采样率、响度、版本锁定。这不是编排，是把最难部分移出系统边界。至少要定义最小音频产物契约。
5. **O7 被"待建平台规范"卡死。** §6 说平台层规范待建，`delivery.md` 先 TODO 引用；但 O7 要输出比例、安全区、署名、水印、版权等交付版。规范未建前，O7 没有可执行验收标准。这是治理类资产，**高风险·必须人工 review**。
6. **结构授权包还不够紧。** §7 允许工具更新 "shot-plan 内容、qa/delivery 文本"，范围太宽；同时 §1 提到复用"反写 URL 回笔记"，可能间接碰 `post16/` 之外文件，和 §2"不碰故事其他文件"冲突。必须补：sidecar 运行期不得调用会写原笔记的反写功能，除非另走人工授权。

**4. 总评**

结论：**不能进入实现。必须先补阻塞项后再动。** 现在 v0 是好方向，但还只是"治理承诺 + 目录草案"，不是可执行 spec。最大问题是：它把几个关键机制写成口号，尤其 compose 上 COS、并发 manifest、QA 临时媒体、O5/O7 产物契约。

**阻塞级 must-fix**

| must-fix | 执行方 |
|---|---|
| O4 compose COS 强制机制：禁止 `/composed/` URL 入 manifest，上传 COS 成功后才允许 `kind:"cut"` | Claude Code，marx 拍板 |
| manifest 并发方案：原子写 / 锁 / per-actor log 三选一，并定义 deterministic reindex | Claude Code |
| QA 临时媒体生命周期 + traceability：cleanup、COS 衍生物、fps/timecode/take 绑定 | Claude Code |
| O5 最小音频产物契约：对白对齐、stem/cue、同步基准、响度/采样率 | Claudian 起草，Claude Code 编排 |
| O7 平台矩阵：规范未建前 O7 标为 BLOCKED，或先起草平台层最小 v0 | Claudian/Claude Code 起草，**marx 人工 review** |
| 结构授权包收紧：白名单到字段/schema，禁止 sidecar 间接写 `post16/` 外 | Claude Code，marx 拍板 |

**非阻塞 nice-to-have**

- 给 O1 改名为"分镜执行计划 / shot execution plan"，避免像是在重做阶段16。
- 给 `ops-manifest.jsonl` 增加 `schema_version`、`artifact_type`、`source_hash`。
- `ops-index.md` 明确"派生视图不参与人工编辑"，并给重算 hash 校验。

**5. sidecar v1 我会继续盯的指标**

1. **媒体封闭性**：`post16/` 内零二进制、manifest 零 `/composed/` / 本地路径，所有 cut/audio/deliver 都是 COS URL。
2. **事件日志确定性**：同一 jsonl 重算 index 多次 hash 一致；双 writer / auto-commit 压测无 partial line、无丢事件。
3. **端到端可追溯**：任一交付版能追到 platform spec → cut → selected take → gallery_id → prompt/model/COS → QA 时间码。

> （以上为 Codex/gpt-5.5 原样输出。token used: ~67.2k。仅把行内 `路径:行号` 引用收敛为「v0 §X」表述，余字不动。）

## 12. Claude 对 GPT 攻击的收口 · v0.1 修订

> GPT 的 6 条 must-fix 全部成立，全收。下表给每条的**具体机制**（不是口号），v0.1 据此修订。治理/代码类的落地仍待 marx 拍板。

| # | GPT must-fix | Claude v0.1 具体解法 | 落地方/前置 |
|---|---|---|---|
| MF1 | O4 compose 上 COS 强制 | manifest 写入层加 **COS 域名白名单正则**（`^https://trbucket-.*\.myqcloud\.com/`），`take/cut/audio/deliver` 的 url 不匹配即 **reject**；O4 不直接用现有 compose，改用 **compose-wrapper**：ffmpeg concat → `vault-media upload` 上 COS → 拿到 url 才写 `kind:"cut"`；见 `/composed/` 或本地路径直接 fail。**wrapper 落地前 O4 = BLOCKED** | Claude Code 开 worktree `feat/compose-cos-upload` + GPT review + **marx 拍板** |
| MF2 | manifest 并发安全 | 采 **per-actor log**：拆成 `ops-manifest.{claude-code,claudian,human}.jsonl`，每 actor 只写自己那份 → 根除双 writer 撕裂；每事件加 `uuid` + per-actor 单调 `seq` + `schema_version`；写用 write-temp+rename 原子追加；派生 index = **纯函数 reindex**（读三份→按 ts/seq 归并→渲染），输出带 content hash，同输入多跑 hash 一致；auto-commit 最坏只漏末行，下次补、不撕别人 | Claude Code（脚本，跨平台 Python 标准库） |
| MF3 | QA 生命周期 + 可追溯 | 临时下载用 `tempfile.TemporaryDirectory()`（context manager，异常 finally 也删）；要留的衍生帧/缩略图/hash 一律 `upload_image` 回 COS，manifest 记 url；`kind:"qa"` 事件绑定 `{gallery_id, cos_url, fps, duration_s, timecode(HH:MM:SS.mmm), frame_idx}`，可反算帧 | Claude Code |
| MF4 | O5 最小音频契约 | 不甩锅：每条音频资产登记 `{type:dialogue/sfx/music/theme, cos_url, sample_rate, lufs, duration_s, sync_anchor:对齐到哪个 cut 的时间码, stems?:[url], cue_sheet?:url}`；theme/music 走 `jingle-master` 自动，dialogue/sfx/mix 可外部 DAW 但**必须回填这些字段** O5 才算 PASS；音画同步基准 = O4 cut 时间轴 | Claudian 起草契约 + Claude Code 编排校验 |
| MF5 | O7 平台矩阵 | O7 **直接标 BLOCKED**（规范未建前无可执行验收）；另起独立治理提案 Draft「平台层-交付矩阵-最小v0」交 marx 人工 review，**不在 sidecar 内写死矩阵** | Claudian/Claude Code 起草 + **marx 人工 review（治理类）** |
| MF6 | 结构授权包收紧 | 白名单细化到**字段/schema 级**：工具只能 append 事件 + 重算 index + 写 shot-plan/qa/delivery 的**指定字段**，不能自由写任意文本；**sidecar 运行期禁用 storyboard-helper 的「反写回原笔记」**（那会写 post16/ 外），除非单独人工授权——这同时解决 §1×§2 矛盾 | Claude Code + **marx 拍板** |

**nice-to-have 全收**：O1 改名「**分镜执行计划 / shot execution plan**」并钉死「只做格式转换 + 执行计划，不回改阶段16分镜」；manifest 加 `schema_version/artifact_type/source_hash`；`ops-index.md` 派生不参与人工编辑 + 重算 hash 校验。

**v0.1 状态结论**：O4、O7 **BLOCKED**；MF2/MF3/MF6 是可在 Draft 阶段先把 spec 写实的纯设计（已在上表给死）；MF1（compose 改代码）、MF5（平台矩阵治理提案）、MF6/结构授权包**都要 marx 拍板后才落地**。所以 **v0.1 仍停在「可实现 spec 草案」，未进入实现**——与 GPT 总评一致。
