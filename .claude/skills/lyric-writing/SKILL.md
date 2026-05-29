---
name: lyric-writing
description: Use this skill for songwriting lyric craft — writing new lyrics, revising drafts, prosody diagnosis (English word-stress AND Chinese tonal alignment / 字调对位 / 倒字), rhyme craft (incl. Chinese 中华新韵 18 部), hook design, vocal melody / topline contour planning, vocal direction (breathing, dynamics, belt vs head voice, melisma placement), imagery, and point of view. Bilingual (English + Chinese / 中文). When the user asks for a complete song (词+曲) in either language, INVOKE THIS SKILL ALONGSIDE `music-composition` — this skill owns the lyric / vocal / 字调 / 演唱 layer, music-composition owns harmony / form / arrangement. For Chinese-language songs the user almost always wants 字调对位 + 中华新韵 + vocal direction, which ONLY this skill provides. Triggers include — English:"write a song" / "write lyrics for ..." / "give me lyrics that ride this melody" / "fix the prosody" / "rhyme scheme" / "hook" / "topline" / "vocal melody" / "vocal direction" / "belt vs head voice" / "melisma" / "verse-chorus structure";中文整曲:"写一首歌" / "帮我写一首歌" / "写一首中文歌" / "主题曲" / "影视主题曲" / "片尾曲" / "片头曲" / "插曲" / "整曲" / "词+曲";中文歌词:"帮我写歌词" / "改这段歌词" / "中文歌词" / "歌词改稿" / "押韵" / "中华新韵" / "韵部" / "字调对位" / "倒字" / "平仄";中文人声:"演唱指导" / "换气点" / "气口" / "belt 还是 head" / "副歌的词不对" / "副歌记忆点" / "hook 怎么写" / "副歌冲不起来";诊断式问法:"the lyrics don't sit on the beat" / "this verse sounds awkward to sing" / "副歌不抓人"。Do NOT use for pure poetry without melodic intent, for rap-specific flow design (multisyllabic / triplet flow — use a dedicated rap skill if any), or for audio production / DAW operation. TRIGGER-PHRASES-ANCHOR: [写一首歌|主题曲|片尾曲|片头曲|插曲|帮我写歌词|中华新韵|韵部|字调对位|倒字|演唱指导|换气点|hook|topline|vocal melody|verse-chorus structure|write a song|write lyrics|fix the prosody|rhyme scheme|belt vs head voice|melisma]
owner: marx (vault team)
version: 0.1.1
license: MIT
---

# Lyric Writing — 中英双语歌词工艺

> Sibling skill to `music-composition`. That skill knows harmony / melody / form / orchestration.
> This skill knows **lyrics** (words sung over those melodies) and **vocal direction** (how the singer delivers them).
> When the user wants a complete song, **invoke both** and synthesize.

## Core philosophy

歌词不是诗。三个事实驱动一切判断:

1. **歌词的声音要先于意义被听到。** 听众第一次听歌时听到的是「元音密度 + 辅音节奏 + 押韵期待」,意义是第二轮才解析的。歌词写得「漂亮但唱不顺」就是失败。
2. **歌词必须骑在旋律上,不能跟旋律打架。** 英文里这是 prosody(word stress vs beat stress);中文里这是「字调 vs 旋律走向」(避免"倒字")。两套规则完全不同,但都是物理约束,不是审美选择。
3. **vocal direction 跟歌词同样重要。** 同一句歌词配不同的换气点 / 力度 / belt 选择,情绪差三档。skill 必须连同演唱指引一起产出。

## When to read which reference

- 英文歌词 → `references/en/`(prosody / rhyme / imagery / POV)
- 中文歌词 → `references/zh/`(声调对位 / 押韵分类 / 字数与句法)
- 任何语言的演唱指引 → `references/vocal-direction.md`
- Hook 设计、副歌记忆点 → `references/hook-craft.md`
- 立意 → 词 / 曲 → 词 / 词曲同步 三种工作流 → `references/workflow.md`

**不要一次加载所有 reference。** 用户问的是中文歌词改稿,就只读 `zh/`;问 vocal direction 就只读 `vocal-direction.md`。

## Top-level structure

```
references/
├── en/
│   ├── prosody.md             # English word stress vs beat stress
│   ├── rhyme-techniques.md    # perfect / slant / internal / multisyllabic
│   └── imagery-and-pov.md     # show don't tell, narrator choices
├── zh/
│   ├── 声调对位.md             # 普通话四声 vs 旋律走向(避免倒字)★ 中文最重要的一环
│   ├── 押韵分类.md             # 中华新韵 18 部 + 各韵的情绪色 + 通押边界
│   └── 字数与句法.md           # 长短句、断句、虚词、虚实搭配
├── vocal-direction.md         # 换气 / 力度 / belt vs head / falsetto / melisma
├── hook-craft.md              # title placement, ear-worm 机制, 副歌反复策略
└── workflow.md                # 立意 → 词 / 曲 → 词 / 词曲同步 三种工作流

assets/
├── rhyme-cheatsheet-en.md     # 英文常用韵尾分组(perfect rhyme buckets)
├── 中华新韵-18部.md             # 普通话韵母分 18 部 + 例字
└── vocal-direction-glossary.md # 演唱术语简表(belt / mix / head / falsetto / etc.)
```

## Asset integrity contract(资产不变量 · 受 eval 锁保护)

`assets/中华新韵-18部.md` 是被回归测试保护的数据文件,不是普通文案。修改它的任何 PR 必须仍满足:

1. **恰好 18 个韵部**(缺一或多出非标准部即失败)。
2. **每个韵部行内例字唯一**(同一行不得出现重复字)。
3. **不含口语化注释**:例字区不得出现 `不算` / `!` / `(不算…)` 这类 side note。
4. **跨文件 header 命名统一**:本文件与 `references/zh/押韵分类.md` 的韵部一律用 `<字>韵` 全称(麻韵、波韵…),不得简写成「麻」「波」。

> 改数据先想清楚:它会被 `references/zh/押韵分类.md` 交叉引用,命名漂移会让 agent 跨文件检索时 mismatch。

## Self-test hooks(本 skill 与 eval 系统的契约)

`python3 run_eval.py lyric-writing` 期望校验:

- description 含 `TRIGGER-PHRASES-ANCHOR:` 行,且方括号内 phrase ≥ 22(防 trigger 清单被重构时悄悄删短)。
- `中华新韵-18部.md`:18 部齐全 / 行内例字无重复 / 无 `不算`、`!` 注释。
- 本文件与 `押韵分类.md` 韵部 header 集合一致。

## Typical response workflow

1. **识别用户的真实诉求**。"帮我改这段歌词" 可能是:
   - prosody / 字调 出问题(技术)
   - 押韵不工整(技术)
   - 意象太空、不具体(craft)
   - POV / 角色 飘忽(narrative)
   - 不知道哪里出问题,只是"感觉怪"(诊断)
2. **(硬步骤)先确认语言**。中文歌词跟英文歌词的诊断维度完全不同,**这一步不能跳过**:用户没明说就用例子里的语言判断;仍不确定**必须先问一句**,不准默认英文。
3. **加载最小 reference 集**。一般 1-2 个文件够。
4. **逐句诊断 + 给出改稿**。
   - 不要只说"这句不行",要说"这句第 X 个字字调跟旋律打架(去声接上行)"
   - 改稿要给 ≥ 2 个版本(保意保韵的安全版 / 大改的激进版),让用户选
5. **配 vocal direction**。除非用户明确只问词,否则连同换气点、力度、belt/head 选择一并产出。这是 skill 跟普通"写歌词工具"的核心区别。
6. **协同 music-composition**。如果用户问的是整曲创作(词+曲),显式说明哪部分调用 music-composition skill(和弦/旋律/形式)、哪部分调用本 skill(歌词/vocal),最后整合。

## Notation conventions

为了跨场景一致:

- **换气点**:`/`(轻换)`//`(深换 / 强切句)
- **力度**:`p / mp / mf / f / ff`(意大利古典 + 流行通用)
- **演唱手法**:`[belt]` `[head]` `[falsetto]` `[mix]` `[whisper]` 前置标注
- **延音**:`~`(短延)`~~`(长延 / melisma)
- **重音**:**粗体字** 表示该字需要演唱重音
- **中文声调**:阴平 `¯` 阳平 `´` 上声 `ˇ` 去声 `ˋ`(以诊断字调倒字时使用)

## What this skill does NOT cover

- **纯诗歌**(没有旋律意图)→ 用通用写作 skill
- **Rap flow 设计**(双押三押复杂 rhyme scheme / triplet flow 等)→ 如有专 skill 走那个,本 skill 给一般 rap 写词只是基础水平
- **音频工程 / DAW 操作**(EQ / 压缩 / 混音)→ 那是后期,不是写词阶段
- **音乐理论 / 和弦 / 旋律 / 形式**(verse-chorus-bridge 结构选择 / 调性运动 / 编曲)→ 用 `music-composition` skill
- **音乐发行 / 版权 / 商业策略** → 不属于创作

## Quality checklist(每次产出歌词前自查)

英文歌词:
- [ ] **[EN-1]** Prosody:strong beats 上没有 article / preposition
- [ ] **[EN-2]** Rhyme:同一对韵脚不重复同一个词
- [ ] **[EN-3]** Show don't tell:具体名词 ≥ 抽象形容词
- [ ] **[EN-4]** POV 一致:不要 verse 是 "I" chorus 突然变 "you"
- [ ] **[EN-5]** 副歌句子比主歌短或简单(可记)

中文歌词:
- [ ] **[ZH-1] 字调对位:逐字检查字调和旋律走向,标出倒字**(去声接上行 / 阴平接大跳下行 都是高风险)。从 assets 取例字时自动过滤重复字、忽略括号内非正式注释
- [ ] **[ZH-2]** 押韵:每段押同一韵部,且尽量错开声调(避免连续四个去声字结尾)
- [ ] **[ZH-3]** 字数:一句不超过 12 字(慢歌)/ 16 字(快歌),避免唱不出
- [ ] **[ZH-4]** 意象具体:用名词带画面,少用"心"/"爱"/"梦"等过度通用词
- [ ] **[ZH-5]** 副歌反复:hook 句必须可一遍记住,声韵都简单
