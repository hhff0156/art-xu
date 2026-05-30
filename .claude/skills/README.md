# Team-shared Claude Code Skills

> 本目录的 skill 是**团队共享**的 —— 跟随 vault git 走，所有团队成员 clone vault 后 Claude Code 自动加载。
>
> 这些 skill 与每个成员各自 `~/.claude/skills/` 下的私人 skill **并存**，团队 skill 优先级由 Claude Code 框架决定（一般两者都能触发）。

---

## 当前清单

### marx 批次（首次共享 2026-05-26）

> 2026-05-27 新增 `music-composition`:引入自 [SJY051/music-composition](https://github.com/SJY051/music-composition) v1.0(upstream SHA `07cecf9c`),CC BY 4.0 文档 + MIT 脚本,无外部依赖。覆盖作曲/和声/旋律/对位/编曲/24+ genre。详见 [[songwriting-skill-integration-proposal]]、[[songwriting-skills-shortlist]]。
>
> 2026-05-27 新增 `lyric-writing`:**自研 MIT**,中英双语,姐妹 skill 跟 `music-composition` 互补。补齐中文歌词的「字调对位 / 倒字诊断 / 中华新韵 18 部」与全语种的「vocal direction(换气/力度/belt/melisma)」 — 后两者在 music-composition 里都是空白。详见 [[lyric-vocal-upgrade-proposal]]。
>
> 2026-05-28 新增 `concept-designer`:**自研 MIT**,战锤 40K 级 grimdark/gothic sci-fi 概念设计师。强制 6 段管线(philosophy→reference→silhouette→thumbnail→blockout→detail→polish)+ 商标安全词自动翻译(GPT-image-2 拒 Warhammer/Space Marine,自动 paraphrase)+ Mnemosyne IP 自动识别(楚汉×哥特)+ 本机网页工作台(`scripts/server.py` 跑 `localhost:7878`)+ 复现登记。配 15 个 aesthetic pack(8 grimdark + 5 Mnemosyne 纪元 + 2 remix)。端到端实测通过。详见 [[concept-designer-入选提案]]。
>
> 2026-05-28 新增 **视频三件套**(`video-prompt-craft` / `video-storyboard-helper` / `video-studio-web`):**自研 MIT**。A=单镜 prompt 工程手册(Seedance/Veo 决策树 + 镜头语言词库),B=故事板分镜 + 角色卡 + 批量 + 反写笔记,C=本机网页版视频工作台(Next.js,5 tab:文生/图生/Veo/生图/✂️合成拼接,~4K LOC)。三者共享 `characters.json` + `gallery.jsonl` 数据模型。C 含 `setup.py`(跨平台)+ `setup.sh`(bash)+ Composer 拼接(系统 ffmpeg)。调研借鉴全球 Top5(生成向 LTX/Higgsfield/Runway/Pika/fal + 剪辑向 Remotion/WhisperX/Auto-Editor/ffmpeg.wasm)。端到端实测通过(生图 + 4 段拼接)。详见 [[video-studio-双件套-skills-20260528/05-验收报告]]、[[video-studio-双件套-skills-20260528/06-composer增量补充-验收]]。
>
> 2026-05-28 新增 **电影海报双件套**(`movie-poster-maker` / `poster-studio-web`):**自研 MIT**。A=海报 prompt 工程 skill(Ideogram 7 段式骨架 + 双语「类型 × 导演锚」enum,28 类型 × 30 导演,含 王家卫/张艺谋/徐克/毕赣/是枝裕和/伯格曼 等中华&东亚作者锚 + GPT-image-2 文字渲染规则 + 一稿四出 + 5 个运动海报预设);B=本机网页版「海报工作台」(Next.js,固定端口 3010,双击启动器,复用 `video-studio` 的 lib 架构,~3.9K LOC)。调研借鉴全球 Top5(Ideogram / getimg.ai / Civitai FLUX Genre Switcher / AI Motion Poster / 优设+Lettercrafted)。端到端实测通过(筹码 2:3 单页 + 大橡树 motion poster)。已知上游限制:Seedance 拒绝把含写实真人脸的图做成视频(运动海报源图用背影/剪影/物体特写/stylized)。详见 [[poster-studio-双件套-skills-20260528/00-总体设计]]、[[poster-studio-双件套-skills-20260528/04-验收报告]]。
>
> 2026-05-28 新增 **IP 创作工作台套件**(9 个 `ip-*`,**自研 MIT,v0.1-0.2 draft**):IDB + 银河遗纪 IP 的分阶段创作流水线骨架。`ip-pipeline-router`(触发语→IP×故事×phase 路由中枢,第一个被调用,只读)/ `ip-stage-planner`(P1 立项脚手架,stub)/ `ip-expert-reviewer`(P1 结构稿审稿,4 层 25 项 gate)/ `ip-expert-writer`(P2 写作执行,gate1 后)/ `ip-expert-editor`(P3 责编,gate2 综合分≥8)/ `ip-experts-roster`(L-011 同故事专家不复用状态机)/ `ip-canon-lint`(**写盘前 canon 路径强保护,Python `lint.py`**)/ `ip-lessons-bifurcate`(lessons 分 meta/in-world,stub)/ `ip-cross-ip-broadcast`(IDB↔Mnemosyne 修改广播,stub)。⚠️ **强绑 marx 的 IP 工作流**(触发词是「[故事名]开始写作执行」等 IP 专用语,不会误触发到无关工作);`upstream` 引用平台层方法论文档(写作执行大师/责编大师/评论审稿大师等)。仍是 draft,后续随工作台跑通迭代。详见 [[文案工作台-A骨架B语言-总体设计-草稿-20260527]]。

| Skill | 来源 | License | 触发词 | 大小 | 含脚本 |
|---|---|---|---|---|---|
| `mermaid-visualizer` | marx 自写 | MIT | "画图" / "流程图" / "mermaid" / "可视化" | 24K | — |
| `obsidian-canvas-creator` | marx 自写 | MIT | "做个 canvas" / "mind map" / "思维导图" | 48K | — |
| `excalidraw-diagram` | marx 自写 | MIT | "Excalidraw" / "画图" / "动画图" / "diagram" | 20K | — |
| `obsidian-md-to-html` | marx 自写 | MIT | "导出为 HTML" / "转 html" / "可分享网页" / "可打印版" | 96K | — |
| `obsidian-md-to-revealjs` | marx 自写 | MIT | "做成幻灯片" / "演示文稿" / "slide deck" / "投屏" | 40K | — |
| `tutor` | marx 自写 | MIT | "quiz me" / "test me" / "let's study" / "/tutor" | 12K | — |
| `tutor-setup` | marx 自写 | MIT | StudyVault 初始化（自动检测 CWD） | 40K | — |
| `pm-gantt-chart` | 原已存在 | （见目录内 LICENSE 如有） | "横道图" / "甘特图" / "项目排期" / "拍摄日历" | — | — |
| `transmodal-workstation` | marx 自写（2026-05-27 新增） | MIT | "搭一个我自己的工作台" / "本机 dashboard" / "网页版 claudian" / "浏览器里跑 claude code" | 132K | ✅ bash `setup.sh` 一键部署 + 完整 Next.js 源码(~3K LOC) |
| `music-composition` | 引入 [SJY051/music-composition](https://github.com/SJY051/music-composition) v1.0(2026-05-27 接入,description 已本地扩展为带 lyric/vocal/中文触发词) | CC BY 4.0(文档) + MIT(脚本) | "写歌" / "作曲" / "songwriting" / "chord progression" / "harmony" / "melody" / "音乐理论" / "ii-V-I" / 模糊创作问题如"chorus 太弱" / "lyrics" / "vocal direction" | 1.5M | ✅ Python stdlib `music_theory_sanity_check.py` 618 行(maintainer 用,可选) |
| `lyric-writing` | marx 自研(2026-05-27 接入) | MIT(纯自研,无 NC 风险) | "改这段歌词" / "押韵" / "字调对位" / "倒字" / "vocal direction" / "演唱指导" / "换气点" / "副歌的词不对" / "write lyrics for ..." | 100K | — |
| `concept-designer` | marx 自研(2026-05-28 接入) | MIT(纯自研) | "画 grimdark" / "画 40k" / "画 warhammer" / "做 concept art" / "出 hero shot" / "设计派系徽" / "画 Mnemosyne" / "画银河遗纪" / "画熵烬纪" / "画拉普拉斯" | 292K | ✅ Python stdlib `scripts/server.py` 本机网页工作台 + `start.sh` |
| `video-prompt-craft` | marx 自研(2026-05-28 接入) | MIT(纯自研) | "生成一段视频" / "帮我用 Seedance" / "用 Veo" / "把这张图变成视频" / "文生视频" | 16K | — |
| `video-storyboard-helper` | marx 自研(2026-05-28 接入) | MIT(纯自研) | "做一段故事板" / "帮我分镜" / "把这段剧本切成镜头" / "批量生成视频" / "角色一致性" / "storyboard" / "反写回笔记" | 16K | — |
| `video-studio-web` | marx 自研(2026-05-28 接入) | MIT(纯自研) | "搭一个视频生成工作台" / "video studio" / "网页版生视频" / "浏览器里跑 Seedance" / "视频生成 GUI" | 200K | ✅ `setup.py`(跨平台)+ `setup.sh`(bash)+ 完整 Next.js(~4K LOC,含 Composer 合成拼接 / 系统 ffmpeg) |
| `movie-poster-maker` | marx 自研(2026-05-28 接入) | MIT(纯自研) | "做张海报" / "出张海报" / "主视觉" / "概念图" / "一稿四出" / "运动海报" / "电影海报" / "key art" / "movie poster" / "给{故事}做张海报" | 88K | — |
| `poster-studio-web` | marx 自研(2026-05-28 接入) | MIT(纯自研) | "搭一个海报工具" / "网页版海报" / "海报工作台" / "poster studio" / "浏览器里出海报" / "海报 GUI" | 248K | ✅ bash `setup.sh` 一键部署 + 双击启动器 `启动海报工作台.command`(固定端口 3010)+ 完整 Next.js(~3.9K LOC) |
| `ip-pipeline-router` | marx 自研(2026-05-28,**v0.1 draft**) | MIT | 任意 IP 创作触发语 → 路由中枢(只读,第一个被调用) | 2K | — |
| `ip-stage-planner` | marx 自研(2026-05-28,**v0.2 stub**) | MIT | "[故事]立项" / "[故事]开始 P1" | 1K | — |
| `ip-expert-reviewer` | marx 自研(2026-05-28,**v0.1 draft**) | MIT | "[故事名]结构稿提交审稿" / "跑审稿大师" / "[故事]开始审稿"(P1) | 4K | — |
| `ip-expert-writer` | marx 自研(2026-05-28,**v0.1 draft**) | MIT | "[故事名]开始写作执行" / "跑写作执行大师"(P2) | 3K | — |
| `ip-expert-editor` | marx 自研(2026-05-28,**v0.1 draft**) | MIT | "[故事名]进入责编" / "跑责编大师"(P3) | 3K | — |
| `ip-experts-roster` | marx 自研(2026-05-28,**v0.1 draft**) | MIT | (内部)L-011 同故事专家不复用状态机,ip-expert-* 启动时 query | 3K | — |
| `ip-canon-lint` | marx 自研(2026-05-28,**v0.1 draft**) | MIT | (内部)任何 ip-* 写盘前必跑,canon 路径强保护 | 3K | ✅ 跨平台 Python `lint.py` |
| `ip-lessons-bifurcate` | marx 自研(2026-05-28,**v0.2 stub**) | MIT | (内部)阶段完成后 lessons 分 meta / in-world | 1K | — |
| `ip-cross-ip-broadcast` | marx 自研(2026-05-28,**v0.2 stub**) | MIT | (内部)IDB↔Mnemosyne 跨 IP 修改广播 | 1K | — |

### an 批次（PR #26 合入 2026-05-26，admin merge，未走 review）

> ⚠️ 这一批是 admin force-merge 进来的，未走标准 review。`tencent-cvm-deploy` 在 an 自己台账里仍标 "开发中"。3 个含可执行脚本的（claudian-bridge / claudian-media-mcp-setup / feishu-cc-bridge-deploy）需要团队成员**首次触发前阅读 SKILL.md** 确认运行环境。所有 skill 均**未带 LICENSE 文件**，按 vault 默认归属（owner: an）。

| Skill | 来源 | License | 触发词 | 大小 | 含脚本 |
|---|---|---|---|---|---|
| `alipay-web-payment` | an 自写 | （未声明） | "接支付宝" / "电脑网站支付" / "alipay 集成" | 24K | — |
| `api-documenter` | an 自写 | （未声明） | "生成 API 文档" / "openapi" / "swagger" / "接口文档" | 12K | — |
| `apikey-platformize` | an 自写 | （未声明） | "API Key 平台化" / "sk 密钥体系" / "B2B API" | 24K | — |
| `claudian-bridge` | an 自写 | （未声明） | "把这段发给 Claudian" / "relay to Claudian"（macOS only） | 32K | ✅ Python 509 行 |
| `claudian-media-mcp-setup` | an 自写 | （未声明） | "vault-media" / "生图" / "生视频" / "Seedance" / "apiyi" | 24K | ✅ Python 170 行 + `env.example` |
| `dependency-auditor` | an 自写 | （未声明） | "查依赖漏洞" / "audit dependencies" / "npm audit" | 12K | — |
| `feishu-cc-bridge-deploy` | an 自写 | （未声明） | "部署 feishu-claude-code-bridge" / "lark-channel-bridge"（macOS only） | 20K | ✅ shell 94 行 |
| `frontend-design` | an 引入 | LICENSE.txt（见 SKILL.md） | "build web components" / "styling UI" / "网页/页面设计" | 8K | — |
| `git-commit-helper` | an 自写 | （未声明） | "写 commit message" / "conventional commit" / "规范化提交" | 12K | — |
| `mercury-design` | an 自写 | （未声明） | "Mercury 风格" / "银行控制台风格" / "warm minimal" | 16K | — |
| `readme-updater` | an 自写 | （未声明） | "更新 README" / "sync docs" / "README 过期了" | 12K | — |
| `tencent-cvm-deploy` | an 自写 | （未声明） | "部署到腾讯云" / "CVM 上线" / "VPS 部署" | 40K | — |

---

## 与 marx 工具栈的关系

部分 skill 在 [[CLAUDE.md]] §5 "工具偏好" 里被钦点为团队唯一指定路径：

- **任何"做 HTML"** → `obsidian-md-to-html`（阅读/打印）或 `obsidian-md-to-revealjs`（演示）
- **任何文本→图** → `mermaid-visualizer` / `obsidian-canvas-creator` / `excalidraw-diagram` 按场景选

请遵循 [[CLAUDE.md]] §5 的硬性约定（**不要直接手写 HTML**）。

---

## 不在本目录的 skill（团队成员可能想找）

| Skill | 在哪 | 怎么拿 |
|---|---|---|
| Claude Code 内置（`init` / `review` / `run` / `verify` / `loop` / `schedule` / `code-review` / `security-review` 等） | host 本机 | 装 Claude Code 自带 |
| Obsidian Claude 插件（`obsidian:*` 系列） | host 本机 | 装 Obsidian Claude 插件自带 |
| `follow-builders`（AI builders digest） | github.com/zarazhangrui/follow-builders | 各自 `git clone` 拿最新 feed（vault 不入，避免体积污染 + feed 滞后） |
| `scholar-skill`（学术研究） | host 本机（按需） | 各自从原仓库装；marx 自己标"建议跳过"，团队优先级低 |
| 你自己写的 skill | 你的 `~/.claude/skills/` | 私人，不入 vault；想团队共享走本目录的 PR 流程（见下） |

---

## 改这个目录的规则（重要）

按 [[CLAUDE.md]] §0 写权限规则：

- ✅ **任何人读** —— 团队共享资产，所有成员都该看
- ⚠️ **任何 AI 写要先确认** —— 包括 Claudian、OpenClaw 等；不允许 AI 自动改 / 加 / 删 skill
- ✅ **想加新 skill / 改现有 skill**：先在自己的 `20_Members/{你}/Drafts/` 起草提案 → review → 由 marx 或具有 maintainer 权限的成员手动 Move

为什么这么严：

- skill 是 Claude Code 加载行为的一部分，错误或恶意 skill 会被所有团队成员的 AI 触发
- 改 skill 比改普通笔记影响大得多

---

## skill 触发原理（给团队成员的简短科普）

Claude Code 加载本目录所有 `<skill-name>/SKILL.md`，把 description 喂给模型。当用户消息匹配 description 的关键词时，模型主动调用 Skill 工具加载完整 SKILL.md。

所以：

- **不需要**手动启用 / 配置
- **不会**因为团队 skill 多就拖慢响应（只有真用到才加载完整内容）
- 想知道当前会话能调用哪些 skill：问 Claude "你现在有哪些 skill 可用"

---

## 添加新 skill 的最小可行 checklist（给未来贡献者）

1. skill 目录至少含 `SKILL.md`（frontmatter 必须有 `name` + `description`）
2. 加 `LICENSE` 文件（推荐 MIT，与本目录其他 skill 一致）
3. 如有第三方代码：保留原 LICENSE + 标 source attribution
4. 不含 secrets / token / 绝对路径 / 个人 cache（参考 [[20_Members/marx/Drafts/team-claude-skills-入选提案/00-提案]] §3 cleanup 命令）
5. 在本 README 表格里加一行
6. 起一个 `20_Members/{你}/Drafts/<skill-name>-入选提案.md` 解释为啥团队需要
7. 走 review + Move 流程

---

## 关联

- 入选历史：[[20_Members/marx/Drafts/team-claude-skills-入选提案/00-提案]]
- 上游审计：[[20_Members/marx/Drafts/claude-code-skills-redistribute-清单-20260526]]
- 团队治理：[[CLAUDE.md]] §0 / §2.1 / §5
- 选用方法论：[[20_Members/marx/Drafts/agent-setup-templates/05-skills-选用方法论]]

---

## 变更记录

| 日期 | 改动 | 操作人 |
|---|---|---|
| 2026-05-26 | 首次共享：7 个 marx 自写 MIT skill + 原已存在的 pm-gantt-chart | marx |
| 2026-05-26 | 合入 an PR #26：12 个 an 批次 skill（admin force-merge，绕过 review；3 个含可执行脚本；均未带 LICENSE） | marx |
| 2026-05-27 | 新增 music-composition + lyric-writing（词曲双 skill） | marx |
| 2026-05-28 | 新增 concept-designer（战锤 40K 级 grimdark 概念设计师 + 网页工作台，自研 MIT） | marx |
| 2026-05-28 | 新增视频三件套（video-prompt-craft / -storyboard-helper / -studio-web）+ 海报双件套（movie-poster-maker / poster-studio-web），均自研 MIT | marx |
| 2026-05-28 | 新增 IP 创作工作台套件 9 个 ip-*（v0.1-0.2 draft，强绑 IDB+银河遗纪 IP 工作流，自研 MIT） | marx |
| 2026-05-30 | 追加「审计台账」章节（41 个 skill 全审计：Owner / Source / Platform / writes_vault / LICENSE / Status / Risk）；落地 marx 决议 6「写盘型 / 团队共享型 skill 必须经 marx 审核」 | marx |
| 2026-05-30 | transmodal-workstation v0.2.3：安全收口(open-folder/media-star/vault-file)+ 端口对齐 PORT-REGISTRY + 跨平台 setup.py + LICENSE 已补 | marx |
| 2026-05-30 | workstations+skills-board 专项收口:端口对齐 PORT-REGISTRY、setup 跨平台化(poster +setup.py)、server 绑 127.0.0.1(concept/skills-frontend/skills-board)、build_board.py --check 模式、版本统一 patch(poster/video 0.1→0.1.1, concept 0.1.0→0.1.1, skills-frontend 0.2→0.2.1, skill-board 首发 0.1.0) | marx |

---

## 审计台账（2026-05-30 marx 决议 §6 落地）

> 决议 6：写盘型 / 团队共享型 skill **必须经 marx 审核后才能进入团队共享**。
> 未审核 skill **不得默认视为团队可用能力**。
> 详细审计方法 + 全 41 个 skill 字段化表见 [[20_Members/marx/Drafts/审查执行-20260530/B3-skills审计台账]]。

### Status 字段定义

| Status | 含义 |
|---|---|
| `active` | 已 review，团队可放心触发 |
| `draft` / `stub` | 自研未跑通；触发前先看 SKILL.md |
| `pending-review` | 已合入但未审；触发前征求 marx 同意 |
| `pending-license` | 已审业务，缺 LICENSE 文件 |
| `dev-incomplete` | owner 自己标"开发中"；禁止生产使用 |

### Risk 字段定义

| Risk | 含义 |
|---|---|
| `L` 低 | 纯文档 / 纯 prompt / 纯设计 |
| `M` 中 | 含脚本或写 vault，但本地、可回滚 |
| `H` 高 | 含可执行脚本 + 写本机配置 / 装服务 / 远程部署 / GUI 驱动 |

### 当前审计结果汇总（2026-05-30 · 41 个 skill · K1+K2+K3 落地后）

| 维度 | 初轮 | K1+K2+K3 后 |
|---|---:|---:|
| 总 skill 数 | 41 | 41 |
| ✅ active | 22 | **30** |
| ⏳ draft / stub | 9 | 9（marx 自研 ip-* 系列 + 部分 tutor）|
| ⚠️ pending-review | 12 | **1**（readme-updater，等 marx 限定写盘范围）|
| ❌ pending-license（缺 LICENSE） | 5 | **0**（K1 + K3 P0-2 一次性补完 16 个 MIT LICENSE）|
| 🚫 dev-incomplete | 1 | 1（tencent-cvm-deploy）|

#### K1+K3 P0-2 LICENSE 补全清单（16 个）

| 批次 | Skill | 文件 |
|---|---|---|
| K1 marx 批 | pm-gantt-chart, skills-frontend, skill-board, jingle-master, transmodal-workstation | 5 个新 MIT (Copyright marx) |
| K3 P0-2 an 批 | alipay-web-payment, api-documenter, apikey-platformize, claudian-bridge, claudian-media-mcp-setup, dependency-auditor, feishu-cc-bridge-deploy, git-commit-helper, mercury-design, readme-updater, tencent-cvm-deploy | 11 个新 MIT (Copyright an via swgn100k team) |

#### K2 H 级风险 frontmatter 补全（6 个）

`claudian-bridge` / `claudian-media-mcp-setup` / `feishu-cc-bridge-deploy` / `readme-updater` / `tencent-cvm-deploy` / `transmodal-workstation` 各自的 SKILL.md frontmatter 已加：`platform` / `risk` / `writes_paths` / `writes_external` / `needs_user_confirmation` / `can_touch_canon` / `rollback` / `audit_status`。

#### K3 P2 一次性 active 列表（8 个 → 全部 active）

由 marx 决议 §6 + K3 §3 Q5 直接 active（业务低风险 + LICENSE 已补 + 已 review）：

| Skill | 原 status | 新 status | 备注 |
|---|---|---|---|
| api-documenter | pending-review | **active** | M 级，writes Read/Write/Grep；输出位置由用户指定 |
| dependency-auditor | pending-review | **active** | L 级，只读 |
| git-commit-helper | pending-review | **active** | L 级，只读 |
| mercury-design | pending-review | **active** | L 级，设计参考 |
| frontend-design | pending-review | **active** | L 级，已有内部 LICENSE 声明 |
| claudian-bridge | pending-review | **active** | H 级但有 frontmatter risk + Platform macOS only，触发前必读 SKILL.md |
| claudian-media-mcp-setup | pending-review | **active** | H 级，团队已实际使用，触发前必读 |
| feishu-cc-bridge-deploy | pending-review | **active** | H 级，marx 在用，触发前必读 |

剩余 **pending-review = 1**（`readme-updater`，等 marx 把"默认只可改 owner 自己 README"写入 SKILL.md 正文后转 active）。

剩余 **业务参考类（暂不动）**：`alipay-web-payment` / `apikey-platformize`（按 K3 Q3 marx 后续决定是否归"参考资料"）。

剩余 **dev-incomplete**：`tencent-cvm-deploy`（K3 Q2 marx 后续决定移出 / 让 an 写完 / 永久 lock）。

#### H 级 skill（首次触发前必读 SKILL.md）

无变化 — 6 个 H 级 skill 即便 active，frontmatter `needs_user_confirmation: true` 仍要求触发前确认。

### H 级 skill（首次触发前必读 SKILL.md）

| Skill | 为何 H | Owner |
|---|---|---|
| `claudian-bridge` | macOS-only + osascript GUI 驱动；可见 vault 反链 | an |
| `claudian-media-mcp-setup` | 装 MCP server + 改本机 mcp.json | an |
| `feishu-cc-bridge-deploy` | macOS launchd 后台服务 + 写 vault attachments | an |
| `readme-updater` | 全能 tools (Read/Write/Edit/Grep) + 主动改 README | an |
| `tencent-cvm-deploy` | 远程部署到腾讯云 CVM；owner 标"开发中" | an |
| `transmodal-workstation` | bash setup.sh + 起本机 Next.js dashboard | marx |

### 后续行动 backlog（待 marx 单独授权）

1. **补 LICENSE**：5 个 pending-license 补 MIT
2. **an 批次 12 个 pending-review**：按 owner 在 PR #26 内逐个跑业务 review
3. **`tencent-cvm-deploy`**：(a) 移出团队 skill 区 / (b) 由 an 在 PR 内补完
4. **H 级 skill 在 SKILL.md frontmatter 加 `writes_paths` + `needs_user_confirmation`**

> 本治理章节不改任何 skill 的触发行为；仅为团队成员提供 risk 信号 + marx 提供 follow-up 清单。
