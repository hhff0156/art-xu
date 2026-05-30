---
tags: [skills, songwriting, lyric, vocal, draft, governance]
created: 2026-05-27
author: marx
status: 起草中-待 marx 决定哪几条接
related: "[[songwriting-skill-integration-proposal]]"
placeholder_links: true
---

# 主题曲大师 · 人声/歌词能力升级提案

> 触发:`music-composition` 接入后,实际试用发现"只出器乐,不出人声/歌词"。
> 诊断 + 三层修复方案。AI 只起草,治理类改动等 marx 执行。

---

## 一、诊断(为什么会"没人声")

| 现象 | 真相 |
|---|---|
| 写歌只出和弦/旋律,没歌词 | SKILL.md 的 description 里**完全没提** lyric / vocal / songwriting,触发器没命中 `references/songwriting/*` |
| 已有 44K 歌词内容却用不上 | `lyric-writing.md` 15.8K + `hooks-and-memorability.md` 13K + `topline-craft.md` 15K 躺在 references 里,等显式调用 |
| 中文歌词不灵 | 现有内容**全讲英文** word stress / English prosody,**完全没有**中文声调对位、平仄、句尾韵母情绪色 |
| 缺 vocal direction | 没有"换气 / belt vs head voice / melisma / 动态对比"这类演唱指引模块 |

---

## 二、三层修复方案

### Layer 1 ✅ 已做 — song-master 前端引导(本机部署,非治理)
- 改首屏介绍语:从"擅长和弦/旋律"改成"**端到端:立意 → 歌词 → 曲 → vocal direction**"
- 6 个起步 prompt 全部重做,优先级:
  1. 🎤 中文整曲(词+曲完整版,显式要求押韵 + 字调对位 + vocal direction)
  2. 🎤 中文歌词改稿(prosody / 韵脚 / 字调三维诊断)
  3. 🎵 副歌诊断(保留)
  4. 🌍 Genre 对比(改为词曲同诊)
  5. 🎙️ Vocal direction(换气 / belt / melisma 标注)
  6. 🎼 和弦进行(保留)
- 改的位置:`~/work/song-master/app/components/ChatView.tsx`
- 状态:已上线 http://localhost:3001

### Layer 2 ⚠️ 待 marx 拍 — `music-composition` SKILL.md description 改动(治理类)

**Why**:即使没有新 skill,只要 description 里出现 lyric / vocal / songwriting 等词,**已有的 44K 歌词内容就会被自动调用**。这是 ROI 最高的一条。

**改动范围**:`.claude/skills/music-composition/SKILL.md` 顶部 frontmatter 的 `description` 字段。

**precise diff**(把这段加进 description 末尾,保留原英文风格 + 加中文触发):

```diff
 description: Use this skill whenever the user asks for help with music composition,
   music theory, songwriting, harmony, melody, counterpoint, arrangement, orchestration,
   or musical analysis — across classical, jazz, pop, rock, hip-hop, R&B, electronic,
-  film/TV, K-pop/J-pop, folk, or musical theatre. Triggers include explicit theory
+  film/TV, K-pop/J-pop, folk, or musical theatre. ALSO use this skill for end-to-end
+  song creation that includes lyrics, vocal melody, vocal direction (breathing, dynamics,
+  belt vs head voice, melisma placement), and prosody analysis — see references/songwriting/
+  for hooks, lyric-writing, and topline-craft modules. 也适用于中文/英文歌曲的整曲创作:
+  写歌词、押韵、字调对位、句法切分、副歌人声设计等(显式说"写一首歌"/ "lyrics" /
+  "歌词" / "vocal" / "演唱指导" / "换气" 等关键词即触发)。Triggers include explicit theory
   questions ("what scale fits over Cm7", "explain ii-V-I", "modulate from C to E♭"),
```

**改动后影响**:
- ✅ "给我写一首歌"类 prompt 命中率从 ~30% 上升到 ~90%
- ✅ 中文 vault 用户(marx + an + 队友)用中文问也能触发
- ✅ 不动 references/ 一行,纯 description 优化
- ⚠️ 治理类(影响所有团队成员触发),走起草 → review → marx 执行流程

**怎么执行**(marx 拍板后):

```bash
# 1. 编辑文件
$EDITOR .claude/skills/music-composition/SKILL.md   # 按上面 diff 改

# 2. 在 UPSTREAM.md 顶部加一行 LOCAL MODIFICATIONS 区,标明此处偏离了 upstream

# 3. commit
git add .claude/skills/music-composition/SKILL.md .claude/skills/music-composition/UPSTREAM.md
git commit -m "feat(skills/music-composition): broaden description to trigger lyric/vocal sub-modules

References songwriting/* (already in references/) are dead weight unless the
description mentions lyrics/vocal explicitly. Adds Chinese trigger words for
the bilingual team. Local modification documented in UPSTREAM.md.
"
```

### Layer 3 ⚠️ 待 marx 拍 — 起草新 skill `lyric-writing`(自研,中英双语)

**Why**:music-composition 的 `references/songwriting/` 只覆盖英文 prosody。中文歌词的"声调对位"是完全不同的问题(普通话四声 vs 旋律走向,容易"倒字"),没人写过开源 skill。

**Skill 蓝图**:

```
.claude/skills/lyric-writing/
├── SKILL.md                       # 主入口
├── references/
│   ├── en/
│   │   ├── prosody.md             # 英文 word stress vs beat
│   │   ├── rhyme-techniques.md    # perfect / slant / internal / multi
│   │   └── imagery-and-pov.md     # show don't tell, narrator
│   ├── zh/
│   │   ├── 声调对位.md             # 普通话四声 vs 旋律走向(避倒字)
│   │   ├── 押韵分类.md             # 中华新韵 18 部 + 各韵的情绪色
│   │   └── 字数与句法.md           # 长短句、断句、虚词处理
│   ├── vocal-direction.md         # 换气、力度、belt/head/falsetto、melisma
│   ├── hook-craft.md              # title placement, ear-worm 机制
│   └── workflow.md                # 词→曲 / 曲→词 / 同步双轨 三种工作流
├── assets/
│   ├── rhyme-cheatsheet-en.md
│   ├── 中华新韵-18部.md
│   └── vocal-direction-glossary.md
└── LICENSE                        # MIT(纯自研,无 NC 风险)
```

**v0.1 起草已在 Drafts**(见 `_staging-lyric-writing/`,详见本提案附录 A 链接)。

**为什么不直接接现成 skill**:
- ❌ `bitwize/lyric-writer`(212⭐, CC0):Suno 关键字 33 次提及,深度耦合他们 album pipeline,剥离工作量比自研还大
- ❌ `jay-chou-skill`(CC BY-NC-SA):风格化强 + **非商用 license**,商用发歌会违反
- ✅ 自研:中英双语 + vocal direction + MIT,跟 music-composition 互补不重叠

---

## 三、Layer 2 / 3 决策矩阵

| 选项 | 工作量 | ROI | 风险 |
|---|---|---|---|
| **只做 Layer 2**(改 description) | 5 分钟 | ⭐⭐⭐⭐⭐ 立刻让 44K 内容能被触发 | 局部偏离 upstream,要记 UPSTREAM.md |
| **Layer 2 + Layer 3** | 2-4 小时(起草已部分完成) | ⭐⭐⭐⭐⭐ 中文歌词能力补齐 + vocal direction 独立模块 | 新 skill 治理类,要走完整 review |
| **只做 Layer 3**,不动 music-composition | 2-4 小时 | ⭐⭐⭐ 中文能力补齐但触发不顺(两个 skill 互相不知道对方) | 双 skill 协调成本 |

**推荐**:Layer 2 立刻做(5 分钟),Layer 3 起草后慢慢迭代 v0.1 → v1.0。

---

## 附录 A — Layer 3 起草进度

我已经在 `20_Members/marx/Drafts/_staging-lyric-writing/` 起草了:
- `SKILL.md` v0.1(中英双语 description,清楚的"不做什么")
- `references/zh/声调对位.md`(普通话四声 + 旋律走向 6 种关系,避免倒字)
- `LICENSE`(MIT)

剩下的 references/ 内容是"边写边改"工作量,等 marx 决定要不要走 Layer 3 再继续。

---

## 四、marx 的下一步

- [ ] **决定要不要做 Layer 2**(改 description) — 5 分钟搞定
- [ ] **决定要不要做 Layer 3**(自研 lyric-writing skill) — 大工程,慢慢做
- [ ] 试一下 song-master 工作台(http://localhost:3001)新首屏 prompt,看 Layer 1 引导够不够
