---
tags: [skills, songwriting, draft, shortlist]
created: 2026-05-27
author: marx
status: 起草中-待 review
placeholder_links: true
---

# 全球写歌类 Claude Code Skills — 候选评估

> 来源:GitHub topic 搜索 + awesome-claude-skills curated list + mcpmarket / lobehub 检索。截至 2026-05-27。
> 用途:为本 vault `.claude/skills/` 团队共享区挑选写歌方向的 skill。
> 决策权:marx。AI 只起草,不写入 `.claude/skills/`。

---

## 评估维度

| 维度 | 说明 |
|---|---|
| **Skill 形态** | 是单文件 `SKILL.md` / 多文件 skill 包 / 还是要拉整个 repo |
| **依赖** | 是否依赖外部服务(Suno / SuperCollider / MCP server)。依赖越重,移植成本越高 |
| **License** | CC0 / MIT / Apache:可直接接入。CC BY-NC-SA:商用受限 |
| **跨平台** | 见 CLAUDE.md §5.x — bash/sips/pbcopy 等 mac-only 命令 = 不能进团队共享区 |
| **活跃度** | star + 最后更新时间 |
| **本 vault 适配** | 接入 `.claude/skills/` 的工作量(直接 copy vs 需要适配) |

---

## 候选总表

| # | 仓库 | 方向 | Star | License | 依赖 | 适配评级 |
|---|---|---|---|---|---|---|
| 1 | `aimonj0729-ai/jay-chou-skill` | **中文歌词 + 旋律 + 编曲** | 2 | CC BY-NC-SA 4.0 | 无 | ⭐⭐⭐ 推荐 |
| 2 | `bitwize-music-studio/claude-ai-music-skills` | **英文 lyric + 全流程** | 212 | CC0-1.0 | Suno(深度耦合) | ⭐⭐⭐⭐ 推荐 |
| 3 | `SJY051/music-composition` | **作曲/编曲(24+ genre)** | 48 | CC BY 4.0 + MIT | 无 | ⭐⭐⭐⭐⭐ 强推 |
| 4 | `jeremyruppel/claude-collider` | 作曲 + 实时合成 | 35 | MIT | **SuperCollider 必装** | ⭐ 不推荐(强依赖) |
| 5 | `nwp/suno-song-creator-plugin` | Suno prompt 工程 | — | — | Suno | ⭐⭐ 备选(场景窄) |
| 6 | `ace-step/ace-step-skills` (acestep skill) | 全流程 | — | — | ACE-Step 平台 | ⭐⭐ 备选 |
| 7 | `laolaoshiren/claude-code-skills-zh` | 中文 skills 合集(非专写歌) | — | — | 无 | ⭐ 可挖矿 |

---

## TOP 3 深度评估

### 🥇 #3 `SJY051/music-composition` — 作曲/编曲方向首选

**仓库**:https://github.com/SJY051/music-composition

**为什么强推**:
- 单一 `SKILL.md` + 结构化参考文件(harmony / melody / rhythm-groove / form 等子目录)→ **完全符合 Claude Code Skills 规范,直接 plug-and-play**
- 24+ genre 跨流行/爵士/古典/游戏配乐/媒体/民族 → 不绑死单一风格
- 解决"把模糊创作请求 → 具体音乐决策(和弦/旋律/groove/编排)"的核心痛点
- **License 分割合规**:文档 CC BY 4.0 + 脚本 MIT,可商用、可二改
- v1.0 正式发布(2026-04-27),带快照日期标注(明示哪些信息可能过时,这是认真做 skill 的人才会有的设计)
- 不绑 Suno、不绑 SuperCollider → **无外部依赖**

**风险**:
- star 数中等(48),不算爆款,但够新够认真
- 需要核对:脚本部分是否纯 Python 标准库(满足 CLAUDE.md §5.x 跨平台基线)。**待 marx 决定接入前 AI 二次扫描确认**

**对应你的需求**:✅ 作曲/编曲、✅ 全流程(段落+和弦+旋律)

---

### 🥈 #1 `aimonj0729-ai/jay-chou-skill` — 中文歌词方向首选

**仓库**:https://github.com/aimonj0729-ai/jay-chou-skill

**为什么推荐**:
- **唯一专门做中文流行歌词的成熟 skill**,基于 148 首周杰伦歌曲数据蒸馏
- 6 个清晰子模块:Song Analyzer / Melody Designer / **Lyric Builder(押韵 + 意象 + 词人风格)** / Arrangement Planner / **Similarity Guard(原创性检查,8 项 PASS/WARN/BLOCK)** / Style Fusion
- 带 `test_runner.py` 回归框架(6 用例 18 项检查)→ 工程化程度高
- 带 `input_schema.json` / `output_schema.json` → 结构化 IO,易复用
- 完整中文文档(README + SKILL.md + system_prompt + examples)
- 最后更新 2026-05-22(本月!)

**风险 + 必须解决的问题**:
- ⚠️ **License = CC BY-NC-SA 4.0(非商用 + 署名 + 相同方式分享)** → 如果团队要把它产出的内容用于商业项目,**有版权风险**。要么:
  - (A) 只用于个人/学习
  - (B) 联系作者协商商用授权
  - (C) 借鉴方法论,自己重写一个无 license 限制的版本(更费力但更干净)
- ⚠️ Star 只有 2 — 但质量从结构看不像水货,可能只是没传播开
- ⚠️ "周杰伦风格"是双刃剑:风格化强但**不够通用**。如果你想要的是通用中文歌词 skill,可能要 fork 后剥离风格层

**对应你的需求**:✅ 中文歌词创作(押韵/意象/段落)

---

### 🥉 #2 `bitwize-music-studio/claude-ai-music-skills` — 英文 lyric + 全流程方向首选

**仓库**:https://github.com/bitwize-music-studio/claude-ai-music-skills

**为什么推荐**:
- **51 个 skills 的大套件**,目标是"把一次对话变成一张完整专辑的制作流水线":立意 → 歌词 → Suno prompt → 音频母带 → 发行
- 重点 skill `lyric-writer`:prosody 规则、押韵方案分析、Suno 发音陷阱、13 点质量检查
- 212 star,v0.91.0 (2026-05-12),最活跃的英文方向项目
- **License = CC0-1.0(公共领域)** → 想怎么用怎么用,**完全无版权束缚**
- 分了 Opus/Sonnet/Haiku 三档模型策略,工程考虑到位

**风险**:
- ⚠️ **深度耦合 Suno**(整个 pipeline 都以 Suno V5 输出为目标)。如果团队不用 Suno,要做大量剥离
- ⚠️ 还有个 MCP server(80+ 工具)→ 完整体验需要部署,纯 skill 移植会丢功能
- ⚠️ 没有现成的"独立可移植 lyric skill"路径,需要从 51 个 skill 里挑出依赖最少的几个手工抽取

**对应你的需求**:✅ 英文 lyric writing、✅ 全流程(但绑 Suno)

---

## 备选(暂不推荐 / 待观察)

- **`jeremyruppel/claude-collider`**:作曲 + 实时合成很酷,但**强依赖 SuperCollider**(每个队友本机都要装),违反"低接入成本"原则。除非团队明确要做生成式音乐,否则不接。
- **`nwp/suno-song-creator-plugin`**:只解决 Suno prompt 一个点,场景窄。如果团队主要用 Suno,可作为 #2 的轻量替代。
- **`ace-step/ace-step-skills`**:绑 ACE-Step 平台,平台知名度低,生态薄,暂不接。
- **`laolaoshiren/claude-code-skills-zh`**:中文 skills 合集(100+),非专做写歌,但里面可能挖到中文创作辅助类小工具,后续单独提案。

---

## 推荐组合方案(给 marx 抓主线用)

> 三条路线,看你团队主用场景。

### 方案 A:轻量起步(强推 ⭐)
- **接 #3 `music-composition`**:负责作曲/编曲/段落结构(无依赖、license 干净、24+ genre 通用)
- 中文歌词需求暂时人工补 / 走 Claudian 内置能力

**优点**:license 最干净、依赖最少、跨语言通用
**工作量**:低

### 方案 B:中文创作主线
- **接 #3 `music-composition`**(作曲层)
- **接 #1 `jay-chou-skill`**(中文歌词层)— 但只用于非商业 / 学习用途,或先跟作者谈商用授权
- 配对使用:music-composition 出和弦走向 + 段落 → jay-chou-skill 填中文歌词

**优点**:中文创作能力最强
**风险**:license 复杂度↑,商用前要清产权

### 方案 C:英文产业链
- **接 #3 `music-composition`**(通用底座)
- **从 #2 `bitwize-music-studio`** 里挑出 lyric-writer 这一个 skill 单独移植(license CC0 没风险,只是要剥离 Suno 依赖,工作量中等)

**优点**:CC0 最自由
**工作量**:中(需要剥离 Suno 依赖)

---

## 下一步动作建议

1. **marx review 本文档**,选定方案 A / B / C
2. AI 起草接入 diff(包括 `.claude/skills/README.md` 索引更新)→ 仍放 Drafts 区
3. AI 二次扫描候选 skill 的脚本,确认满足 CLAUDE.md §5.x 跨平台基线
4. marx 用 Obsidian Move file 把最终 skill 包从 Drafts 移到 `.claude/skills/`
5. git add → 团队 pull 后自动按 skill name 加载

---

## 信源

- [aimonj0729-ai/jay-chou-skill](https://github.com/aimonj0729-ai/jay-chou-skill)
- [bitwize-music-studio/claude-ai-music-skills](https://github.com/bitwize-music-studio/claude-ai-music-skills)
- [SJY051/music-composition](https://github.com/SJY051/music-composition)
- [jeremyruppel/claude-collider](https://github.com/jeremyruppel/claude-collider)
- [nwp/suno-song-creator-plugin](https://github.com/nwp/suno-song-creator-plugin)
- [BehiSecc/awesome-claude-skills](https://github.com/BehiSecc/awesome-claude-skills)
- [laolaoshiren/claude-code-skills-zh](https://github.com/laolaoshiren/claude-code-skills-zh)
- [ace-step-skills/skills/acestep/SKILL.md](https://github.com/ace-step/ace-step-skills/blob/main/skills/acestep/SKILL.md)
