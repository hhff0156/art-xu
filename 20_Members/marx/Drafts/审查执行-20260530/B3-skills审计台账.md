---
type: governance-audit
batch: Batch-3
target_file: .claude/skills/README.md
created: 2026-05-30
status: draft-for-marx-review
placeholder_links: true
---

# B3 · `.claude/skills` 审计台账草稿

> 起草草稿，**未执行**。marx review 后由 Claude Code 把审计表追加进 `.claude/skills/README.md` 末尾（不动现有 §当前清单 表）。

## 0. 审计方法

Phase 0 自动扫描 41 个 skill 目录：
1. 是否有 `LICENSE` / `LICENSE.md` 文件
2. 是否有 `UPSTREAM` / `UPSTREAM.md` 文件
3. SKILL.md frontmatter `allowed-tools:` 字段
4. SKILL.md description 是否含 "macOS only"
5. 目录总大小

## 1. 审计台账（按 owner 分组）

> Risk 评级（L=低 / M=中 / H=高）：
> - L = 纯文档/纯设计/纯 prompt，无脚本，不写盘
> - M = 含脚本但不写 vault；或有 LICENSE 但写盘范围未明示
> - H = 含可执行脚本 + 写 vault / 写本机配置 / 写他人区，且 LICENSE 缺失

### 1.1 marx 批次（27 个，全部 MIT）

| Skill | Source | Platform | allowed-tools | writes_vault | LICENSE | UPSTREAM | Status | Risk | 备注 |
|---|---|---|---|---|---|---|---|---|---|
| mermaid-visualizer | self | any | — | no | ✅ | — | active | L | |
| obsidian-canvas-creator | self | any | — | yes (canvas) | ✅ | — | active | L | |
| excalidraw-diagram | self | any | — | yes (excalidraw) | ✅ | — | active | L | |
| obsidian-md-to-html | self | any (Python3) | — | yes (html 输出) | ✅ | — | active | L | 团队钦点 |
| obsidian-md-to-revealjs | self | any (Python3) | — | yes (reveal.html) | ✅ | — | active | L | 团队钦点 |
| tutor | self | any | — | yes (StudyVault) | ✅ | — | active | M | 写 StudyVault 区，但本地 |
| tutor-setup | self | any | Read,Write,Edit,Glob,Grep,Bash,WebFetch | yes (StudyVault init) | ✅ | — | active | M | 全能 tools，需 review 写入范围 |
| pm-gantt-chart | 原已存在 | unknown | — | yes (html/png) | ❌ MISSING | — | pending-review | M | 大小 296K，LICENSE 缺 |
| music-composition | upstream [SJY051/music-composition](https://github.com/SJY051/music-composition) v1.0 | any (Python3) | — | no | ✅ LICENSE.md | ✅ UPSTREAM.md | active | L | 唯一规范引入第三方 |
| lyric-writing | self | any | — | no | ✅ | — | active | L | |
| concept-designer | self | any (Python3 server) | — | yes (本机服务) | ✅ | — | active | M | 起本机 7878 端口 |
| video-prompt-craft | self | any | — | no | ✅ | — | active | L | |
| video-storyboard-helper | self | any | — | yes (反写笔记) | ✅ | — | active | M | 反写 vault 笔记，写入路径需明示 |
| video-studio-web | self | macOS+Linux (bash setup) | — | yes (本机 Next.js + COS) | ✅ | — | active | H | 244K，bash setup.sh + Next.js |
| movie-poster-maker | self | any | — | no | ✅ | — | active | L | |
| poster-studio-web | self | macOS+Linux (bash setup) | — | yes (本机 Next.js + COS) | ✅ | — | active | H | 248K，bash setup.sh + 双击启动器 |
| skills-frontend | self | any (Python3 stdlib) | — | yes (Drafts) | ❌ MISSING | — | pending-license | M | 120K，写盘范围需明示 |
| skill-board | self | any | — | yes (skills board MD) | ❌ MISSING | — | pending-license | M | 8K |
| jingle-master | self | depends on suno MCP | — | yes (写笔记 + COS) | ❌ MISSING | — | pending-license | M | |
| transmodal-workstation | self | macOS+Linux (bash setup) | — | yes (本机 dashboard) | ❌ MISSING | — | pending-license | H | 344K，最大；bash setup.sh |
| ip-pipeline-router | self (v0.1 draft) | any | — | no (only-read 路由) | ✅ | — | draft | L | |
| ip-stage-planner | self (v0.2 stub) | any | — | yes ({故事}/state) | ✅ | — | stub | M | |
| ip-expert-reviewer | self (v0.1 draft) | any | — | yes ({故事}/.work/) | ✅ | — | draft | M | |
| ip-expert-writer | self (v0.1 draft) | any | — | yes ({故事}/.work/) | ✅ | — | draft | M | |
| ip-expert-editor | self (v0.1 draft) | any | — | yes ({故事}/.work/) | ✅ | — | draft | M | |
| ip-experts-roster | self (v0.1 draft) | any | — | yes ({故事}/state) | ✅ | — | draft | M | |
| ip-canon-lint | self (v0.1 draft) | any (Python3) | — | no (写盘前 lint) | ✅ | — | draft | L | 重要：canon 写保护 |
| ip-lessons-bifurcate | self (v0.2 stub) | any | — | yes ({故事}/timeline) | ✅ | — | stub | M | |
| ip-cross-ip-broadcast | self (v0.2 stub) | any | — | yes ({IP}/广播日志) | ✅ | — | stub | M | |

### 1.2 an 批次（12 个，全部 ❌ MISSING LICENSE）

> ⚠️ 由 PR #26 admin force-merge，**未走标准 review**。已强制合入但需补审。

| Skill | Source | Platform | allowed-tools | writes_vault | LICENSE | Status | Risk | 备注 |
|---|---|---|---|---|---|---|---|---|
| alipay-web-payment | self | any (Node) | — | no | ❌ MISSING | pending-review | M | |
| api-documenter | self | any | Read,Write,Grep | yes (生成 API 文档) | ❌ MISSING | pending-review | M | |
| apikey-platformize | self | any | — | no | ❌ MISSING | pending-review | M | |
| claudian-bridge | self | **macOS only** | Bash,Read | yes (osascript GUI 驱动) | ❌ MISSING | pending-review | **H** | 32K，含 Python 509 行；操作 Obsidian GUI |
| claudian-media-mcp-setup | self | macOS+Linux | — | yes (装 MCP server) | ❌ MISSING | pending-review | **H** | 24K + Python 170 行 + env.example |
| dependency-auditor | self | any (Node/pip) | Bash,Read | no | ❌ MISSING | pending-review | M | |
| feishu-cc-bridge-deploy | self | **macOS only** (launchd) | — | yes (装 launchd 服务 + 写 vault) | ❌ MISSING | pending-review | **H** | 20K + shell 94 行 |
| frontend-design | upstream（含 LICENSE.txt 引用，但根目录无 LICENSE 文件） | any | — | no | ⚠️ 内部声明 | pending-review | L | |
| git-commit-helper | self | any (git) | Bash,Read | no | ❌ MISSING | pending-review | L | |
| mercury-design | self | any | — | no | ❌ MISSING | pending-review | L | |
| readme-updater | self | any | Read,Write,Edit,Grep | **yes (改 README)** | ❌ MISSING | pending-review | **H** | 写盘型，全能 tools |
| tencent-cvm-deploy | self（"开发中"） | macOS+Linux (shell) | — | yes (远端部署) | ❌ MISSING | **dev-incomplete** | **H** | 40K |

## 2. 高优先级行动项（按 Risk 排序）

### 2.1 H 级（6 个，必须 marx 审）

| Skill | 缺什么 | 建议动作 |
|---|---|---|
| claudian-bridge | LICENSE + 平台声明 + GUI 驱动安全说明 | 补 MIT + SKILL.md 顶部加 `Platform: macOS only`（已在 description 内说，但未规范化）+ 写明哪些情况触发 |
| claudian-media-mcp-setup | LICENSE + 网络/安全说明（装 MCP server） | 补 MIT + 列出会创建/修改的本机文件清单 |
| feishu-cc-bridge-deploy | LICENSE + `Platform: macOS only` + launchd 卸载说明 | 补 MIT + SKILL.md frontmatter |
| readme-updater | LICENSE + 写盘范围（哪些 README 算"可改"？） | 补 MIT + 限定为 `20_Members/{user}/**` + `1-项目 Projects/**` |
| tencent-cvm-deploy | LICENSE + 把 dev-incomplete 状态标到 README | 补 MIT + 在 README 标 ⚠️ status=dev |
| transmodal-workstation | LICENSE + bash setup 与 §5.x 跨平台基线差距 | 补 MIT + setup.sh 标 `Platform: macOS+Linux`，Windows 走 Python 等价 |

### 2.2 M 级 LICENSE 缺失（5 个）

补 MIT 即可，按团队默认归属：
- pm-gantt-chart（marx？an？需 marx 拍板归属）
- skills-frontend（marx）
- skill-board（marx）
- jingle-master（marx）

### 2.3 写盘范围声明（按决议 6"未审核 skill 不得默认视为团队可用"）

所有 `writes_vault=yes` 的 skill 在 SKILL.md frontmatter 加：

```yaml
writes_vault: true
writes_paths:
  - "20_Members/{user}/Drafts/**"   # 示例
  - "1-项目 Projects/{IP}/{故事}/.work/**"
needs_user_confirmation: true       # 写盘前是否要再问一句
can_touch_canon: false              # 是否可能写到 canon/超canon/_canon-*
rollback: "..."                     # 一句话回滚指引
```

## 3. README 追加章节草稿

在 `.claude/skills/README.md` 末尾追加（不动现有 §当前清单 表）：

```markdown
---

## 审计台账（2026-05-30 marx 决议 6 落地）

> 决议 6：写盘型 / 团队共享型 skill 必须经 marx 审核后才能进入团队共享。
> 未审核 skill **不得默认视为团队可用能力**。

### Status 字段定义

- `active` — 已 review，团队可放心触发
- `draft` / `stub` — 自研未跑通；触发前先看 SKILL.md
- `pending-review` — 已合入但未审；触发前征求 marx 同意
- `pending-license` — 已审业务，缺 LICENSE 占位文件
- `dev-incomplete` — 在 owner 自己台账里仍标"开发中"，禁止生产使用

### Risk 字段定义

- `L` — 纯文档/纯 prompt
- `M` — 含脚本或写 vault，但本地、可回滚
- `H` — 含可执行脚本 + 写本机配置 / 装服务 / 远程部署 / GUI 驱动

### 当前审计结果

总计 41 skill：
- ✅ active = 27
- ⏳ draft/stub = 9（marx 自研 ip-* 系列 + tutor 系列待跑通）
- ⚠️ pending-review = 12（an 批次全部）
- ❌ pending-license = 4
- 🚫 dev-incomplete = 1（tencent-cvm-deploy）

H 级风险 skill（6 个）：claudian-bridge / claudian-media-mcp-setup / feishu-cc-bridge-deploy / readme-updater / tencent-cvm-deploy / transmodal-workstation。**首次触发前必读 SKILL.md。**

详细审计表见 [[20_Members/marx/Drafts/审查执行-20260530/B3-skills审计台账]]。
```

## 4. 待 marx 拍板

| Q | 选项 |
|---|---|
| Q1 | pm-gantt-chart 归属 owner 谁？（"原已存在"） |
| Q2 | an 批次 12 个 skill：(a) 全部按 `pending-review` 标 / (b) 先无声运行直到出问题再标 |
| Q3 | tencent-cvm-deploy "开发中" 状态：(a) 设 `dev-incomplete` 锁死 / (b) 转给 an 在 PR 里补完 / (c) 移出团队 skill 区到 an 个人 |
| Q4 | "writes_paths" frontmatter 字段是 (a) 强制所有写盘型补 / (b) 仅 H 级补 |

## 5. 影响范围 + 回滚

| 维度 | 评估 |
|---|---|
| 是否影响 skill 触发行为 | 否（只加 README 文档 + 后续可加 SKILL.md frontmatter） |
| 是否影响 CI | 否 |
| 回滚 | revert README diff |

## 6. 执行触发语

> "执行 B3"

独立 commit：

```
chore(skills): add audit ledger and risk classification
```
