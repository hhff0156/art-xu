---
tags: [skill, songwriting, lyric, vocal, workstation, marx, product-overview]
created: 2026-05-28
owner: marx
status: v0.1.1 已上线
related:
  - "[[CLAUDE]]"
  - "[[工具栈 README]]"
  - "[[songwriting-skills-shortlist]]"
  - "[[songwriting-skill-integration-proposal]]"
  - "[[lyric-vocal-upgrade-proposal]]"
---

# 🎵 主题曲大师 · Theme Song Master

> 端到端歌曲创作工作台。
> 立意 → 中英文歌词 → 和弦 + 旋律 + 编曲 → vocal direction(换气/力度/belt/melisma)。

---

## 是什么

「主题曲大师」是基于 Claude Code 搭的**整曲创作系统**,不是单个 skill,是 3 个组件协同:

| 组件 | 角色 | 位置 |
|---|---|---|
| **`music-composition` skill** | 底座 — 和声/旋律/对位/编曲/24+ genre | `.claude/skills/music-composition/` |
| **`lyric-writing` skill** | 姐妹 skill — 中英文歌词工艺 + vocal direction | `.claude/skills/lyric-writing/` |
| **song-master 工作台** | 浏览器 chat UI,定制起步 prompt | `~/work/song-master/`,跑在 `localhost:3001` |
| **(辅助) prompt 速查表** | 单文件 HTML,20 张 prompt 卡片复制即用 | `20_Members/marx/Drafts/music-composition-tryout.html` |

两个 skill 自动协同:用户问"写一首中文歌",**两个 skill 同时触发**,各负责自己擅长的层。

---

## 怎么用(3 种入口)

### 入口 ① · song-master 工作台(推荐)
```bash
# 起服务(首次)
cd ~/work/song-master && npx next dev -p 3001
# 之后打开
open http://localhost:3001
```
首屏 6 个起步 prompt(🎤 中文整曲 / 改稿 / Vocal direction / 副歌诊断 / Genre 对比 / 和弦进行),点按钮自动填进输入框。

### 入口 ② · Obsidian 内的 Claudian 面板
直接用,2 个 skill 自动加载。问任何整曲 / 歌词 / vocal 类问题即触发。

### 入口 ③ · 任意 Claude Code CLI 会话
在 vault 根目录起 `claude`,问对应 prompt 即可。

---

## 能力清单

### ✅ 擅长

| 类别 | 能力 | 主责 skill |
|---|---|---|
| **整曲创作** | 中/英文完整 verse-pre-chorus-chorus-bridge,词曲同诊 | 两个 skill 协同 |
| **中文歌词** | 字调对位(避免倒字)、中华新韵 18 部、字数与句法、留白技巧 | `lyric-writing` ★ 独有 |
| **英文歌词** | prosody(word-stress vs beat)、押韵 7 种类型、imagery、POV | `lyric-writing` |
| **作曲** | 和弦进行、reharmonization、modulation、对位、形式设计 | `music-composition` |
| **旋律设计** | topline contour、动机发展、音域规划 | `music-composition` |
| **编曲** | 配器、织体、密度、动态曲线、24+ genre 调性 | `music-composition` |
| **Vocal direction** | 换气标注(`/` `//`)、力度(`p`-`ff`)、belt vs head vs falsetto、melisma 5 种用法 | `lyric-writing` ★ 独有 |
| **Hook 设计** | 5 物理特征 + ear-worm 机制 + 副歌反复变化 | 两 skill 都有(主推 `lyric-writing/hook-craft.md`) |
| **诊断** | "副歌弱 / 转场怪 / 太俗气 / 字调打架 / 副歌不抓人" 等模糊问题→可行动方案 | 两 skill 协同 |

### ❌ 不擅长 / 不做

- **Rap 复杂 flow**(多押三押 / triplet flow)— 现有 skill 只覆盖一般 rap 词,不替代专业 rap skill
- **音频工程**(EQ / 压缩 / 混音 / 母带)— 那是后期,不是创作
- **DAW 操作**(Ableton / Logic / Cubase 快捷键 / 插件参数)
- **MIDI 文件生成**(skill 输出文字方案,不生成 .mid 文件)
- **直接出音频**(skill 不接 Suno / Udio,你拿方案自己跑生成器)
- **粤语歌**(9 声协音规则跟普通话完全不同,目前 `zh/声调对位.md` 只覆盖普通话)

---

## 起步 prompt(实战常用 6 条)

```text
1. 帮我写一首关于深夜独自开车的中文流行歌:完整结构 + 押韵 +
   字调对位检查 + 和弦走向 + vocal melody contour + 演唱指导。

2. 这段中文歌词有没有倒字 / 字调对位问题:「我的梦想飞向远方」
   ,逐字诊断并给 2 种改稿。

3. 我的副歌听起来比主歌还弱。从 6 个维度(melodic range / harmonic
   surprise / dynamic contrast / arrangement density / rhythmic activity
   / syllable density)诊断,按影响力排序给 3 条修复。

4. 8 寒韵 我可以用哪些字尾?给我 3 个阴平 / 3 个阳平 / 3 个上声 / 3
   个去声,避免连续四个去声句尾。

5. Write a sad chord progression in C in 3 styles: classical chamber,
   neo-soul, K-pop ballad. Show voicing / rhythm / chromatic differences.

6. 这是我一段副歌的旋律和歌词,给完整演唱指导:换气点、力度、
   belt/head 选择、melisma 放哪、第二遍重复怎么变化避免单调。
```

20 张完整 prompt 速查表见 `Drafts/music-composition-tryout.html`（HTML 资产，浏览器打开）。

---

## 系统架构(协作图)

```
┌────────────────────────────────────────────────────────────┐
│              song-master 工作台 (localhost:3001)            │
│        定制首屏 · 6 起步 prompt · localStorage 对话历史      │
└─────────────────────────┬──────────────────────────────────┘
                          │ Claude Code CLI
                          ▼
            ┌──────────────────────────────┐
            │   Skill 自动协同(2 个)      │
            ├──────────────────────────────┤
            │                              │
            │  music-composition           │
            │  ─ 和弦 / 旋律 / 对位 / 形式   │
            │  ─ 编曲 / 24+ genre          │
            │  ─ 已扩 lyric/vocal 触发器    │
            │                              │
            │  ↕ pair-trigger              │
            │                              │
            │  lyric-writing               │
            │  ─ 中文字调对位 ★            │
            │  ─ 中华新韵 18 部 ★           │
            │  ─ 英文 prosody / rhyme      │
            │  ─ Vocal direction ★         │
            │  ─ Hook craft / workflow     │
            │                              │
            └──────────────────────────────┘
                  ★ = lyric-writing 独有,music-composition 没有
```

---

## 完整文件索引

### Skill 资产(进 git,团队共享)

```
.claude/skills/music-composition/        ← 1.5M,引入 SJY051/music-composition v1.0
├── SKILL.md                              · description 已本地扩展(commit dd015b3)
├── UPSTREAM.md                           · 记录 upstream SHA + local modifications
├── references/songwriting/               · 已有 44K(hooks / lyric / topline)
├── references/{harmony,melody,form,...}/ · 完整作曲层
└── assets/                               · 16 个 cheatsheet

.claude/skills/lyric-writing/            ← 100K,自研 MIT
├── SKILL.md                              · v0.1.1,中英双语 description
├── LICENSE                               · MIT
├── references/
│   ├── workflow.md                       · 立意→词 / 曲→词 / 同步 三流程
│   ├── hook-craft.md                     · 5 物理特征 + ear-worm 机制
│   ├── vocal-direction.md          ★    · 换气/力度/belt/melisma
│   ├── en/{prosody, rhyme-techniques, imagery-and-pov}.md
│   └── zh/
│       ├── 声调对位.md             ★    · 普通话 4 声 vs 旋律 6 走向
│       ├── 押韵分类.md                   · 中华新韵 18 部 + 各韵情绪色
│       └── 字数与句法.md                 · 长短句 / 虚实词比 / 留白
└── assets/
    ├── 中华新韵-18部.md                  · 18 部速查 + 字调分组
    ├── rhyme-cheatsheet-en.md            · 英文常用韵尾库
    └── vocal-direction-glossary.md       · 演唱术语简表 + 物理 checklist
```

### 工作台 / 前端(本机部署,不进 git 主线)

```
~/work/song-master/                      ← Next.js,fork from transmodal-workstation
├── .env.local                            · NEXT_PUBLIC_TITLE=🎵 主题曲大师
│                                          · NEXT_PUBLIC_PERSONA=song-master
└── app/components/ChatView.tsx           · 改了 empty state + 6 起步 prompt
```

### 文档与起草(marx 自由区)

```
20_Members/marx/
├── 主题曲大师 README.md                  ← 本文件(产品总览)
└── Drafts/
    ├── songwriting-skills-shortlist.md           · 7 个候选评估
    ├── songwriting-skill-integration-proposal.md · music-composition 接入方案
    ├── lyric-vocal-upgrade-proposal.md           · Layer 1-3 升级方案
    └── music-composition-tryout.html             · 20 张 prompt 卡片速查表
```

---

## 协作分工规则

| 场景 | 主责 skill | 协同 |
|---|---|---|
| 「写一首中文歌」 | 双 skill 协同 | lyric-writing 出词 + vocal direction;music-composition 出和弦 + 旋律 + 形式 |
| 「这段中文歌词有没有倒字」 | lyric-writing | 独立(zh/声调对位.md) |
| 「副歌冲不起来」 | 双 skill | lyric-writing 诊断词 / hook;music-composition 诊断旋律 / 织体 |
| 「这段英文 lyric 改稿」 | lyric-writing | 独立(en/) |
| 「写个 chord progression 给我」 | music-composition | 独立 |
| 「给我整段 vocal direction」 | lyric-writing | 独立(vocal-direction.md) |
| 「主题曲 / 片尾曲」整曲 | 双 skill 协同 | 同"写一首中文歌" |
| 「reharmonize this」 | music-composition | 独立 |

---

## 已知限制

1. **粤语歌**:9 声协音规则跟普通话完全不同,`zh/声调对位.md` 暂只覆盖普通话。粤语写词请先告知模型。
2. **Rap 高级 flow**:多押三押 / triplet flow / pocket 设计深度不足,只能写一般 rap 词。
3. **`lyric-writing` 是 v0.1.1**:实战验证不多,触发不准 / 文件没读到 / 内容写不对路 等情况欢迎反馈。
4. **不输出音频**:输出方案文字。要 demo 自己拿去 Suno / Udio / 真人录唱。
5. **song-master 工作台只跑 localhost**:没做 auth,不能对外开放。

---

## Roadmap(v0.2 待办,按优先级)

| 优先级 | 项 | 工作量 |
|---|---|---|
| ★★★ | 实战 5-10 首歌后回溯 → 修订 `zh/声调对位.md` 和 `vocal-direction.md` | 累积 |
| ★★ | 加 `references/zh/粤语九声.md` | 1-2 天 |
| ★★ | 加 `references/rap-flow.md`(多押 / pocket / triplet) | 1-2 天 |
| ★ | 加 `references/zh/古风词.md`(平仄 / 古韵 / 古风套语) | 1 天 |
| ★ | song-master 工作台加 launchd 守护,开机自启 3001 | 半天 |
| ★ | 加 `references/genres/K-pop conventions.md` 中英文桥接 | 1 天 |

---

## License / Attribution

| 组件 | License | 备注 |
|---|---|---|
| `music-composition` 文档 | CC BY 4.0 | 上游 [SJY051/music-composition](https://github.com/SJY051/music-composition) v1.0 |
| `music-composition` 脚本 | MIT | 上游同上 |
| `lyric-writing`(全) | MIT | marx 自研,纯净商用 |
| song-master 工作台 | MIT | fork from transmodal-workstation(marx 自写) |
| 辅助页 HTML | — | marx 个人草稿,未署明 license |

**CC BY 4.0 署名义务**:若把 `music-composition` 产出物对外发布,在元数据加一行:
> Composition guidance based on "Music Composition Agent Skill v1.0" by SJY051 and contributors, licensed under CC BY 4.0.

---

## 维护

### 改 description / 触发词
- 治理类改动,改 `.claude/skills/*/SKILL.md`,要 commit + 在 `UPSTREAM.md`(若是引入的 skill)记录 local modification

### 加新 references
- 在 `references/` 下放新 .md,在 SKILL.md 的 "Top-level structure" 区块加一行

### 升级上游 music-composition
- 见 `.claude/skills/music-composition/UPSTREAM.md` 末尾的「Updating from upstream」步骤

### 实战反馈回流
- 在 IDB / 项目工作区写歌时,把"哪个 prompt skill 触发不准 / 哪段方案不对路"记到 [[20_Members/marx/Lessons]] 或本文件末尾的 Roadmap

---

## Commit 历史(写歌方向)

```
810b342  fix(skills/lyric-writing): trigger coverage 56%→100% + 18 韵部数据清理
a572c71  feat(skills): add lyric-writing skill (bilingual ZH/EN, MIT, self-authored)
dd015b3  feat(skills/music-composition): broaden description to trigger lyric/vocal sub-modules
d19c9ba  feat(skills): document music-composition skill integration
+ vault auto-backup commits
```

---

## 维护者 · 联系

- **owner**:marx
- **创建日期**:2026-05-27(`music-composition` 接入)
- **当前版本**:v0.1.1(2026-05-28,触发覆盖修复)
- **下次重大版本**:v0.2 — 需积累 5-10 首歌实战数据后修订

> 反馈渠道:在 Claudian / song-master 聊"用主题曲大师试了 X,但 Y 不对",AI 会自动归档到 Roadmap。
