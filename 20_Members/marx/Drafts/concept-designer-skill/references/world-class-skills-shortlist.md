---
placeholder_links: true
---

# 全球 Top 5 Concept Designer Skills — 调研综述

> 本文档由 research agent 于 2026-05-28 调研产出，覆盖 GitHub / Anthropic 官方 skills / Midjourney 社区 / ComfyUI / civitai / claude-art-skill 等渠道。
> 用于 `concept-designer` skill 的设计依据，**不直接喂给模型**——是给维护者读的"为什么这么设计"参考。

---

## 1. Anthropic `frontend-design` skill — "anti-slop" art-direction-before-code

**来源**: [github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)

**强在哪**
- 唯一一个 Anthropic 第一方 skill 明确反对"AI slop"美学——硬规则禁止常见聚类("NEVER use generic AI-generated aesthetics like overused font families … cliched color schemes (particularly purple gradients on white backgrounds)")。
- 强制在产出前写**设计 brief**(Purpose / Tone / Constraints / Differentiation),模仿游戏工作室美术总监的简报。
- 把模型推向**某一个极端美学轴**,而不是安全的平均值:"Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic … brutalist/raw …"——这是 40k 风格(grimdark maximalism)需要的纪律。

**可复用的脚手架(原文)**
```
Purpose: What problem does this interface solve? Who uses it?
Tone:    Pick an extreme: brutally minimal | maximalist chaos | retro-futuristic |
         organic/natural | luxury/refined | playful/toy-like | editorial/magazine |
         brutalist/raw | art deco/geometric | soft/pastel | industrial/utilitarian
Constraints:     Technical requirements
Differentiation: What's the ONE thing someone will remember?
```

**对 40k 的弱点**
针对 Web UI 不是图像。没有 lighting / lens / 材质 PBR 词汇 / 派系图腾 / grimdark 质感。框架可迁移,但动词("typography pair", "CSS variables")要换成 concept-art 动词("silhouette read", "value structure", "rim light", "wet metallic specular")。

---

## 2. Anthropic `canvas-design` + `algorithmic-art` — "设计哲学 .md first" 范式

**来源**: [github.com/anthropics/skills/blob/main/skills/canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design) · [github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md)

**强在哪**
- 双步 gate:Claude 必须先写**命名的设计哲学**(1-2 词运动名 + 4-6 段阐述空间/颜色/构图/层级),**然后**才允许生成视觉。**这是任何 concept-design skill 最值得抄的范式**。
- 在 SKILL.md 里**反复 drill**"meticulously crafted","painstaking attention","master-level execution","absolute top of their field"。实证有效——能阻止 Claude 退回到平庸输出。
- algorithmic-art 用**种子可复现**(`randomSeed(seed); noiseSeed(seed);`)+ 滑动条参数化 UI 让用户迭代。这正是 concept 艺术家想要的循环:锁定哲学,变参数,重生成。

**可复用脚手架**
```
Step 1 — 设计哲学 (.md)
  • 命名运动 (1-2 词): "Brutalist Joy", "Organic Turbulence"
  • 4-6 段阐述:
      space and form | color and material | scale and rhythm
      composition and balance | visual hierarchy
  • **反复强调**工艺感
  • 嵌入一个"subtle, niche reference"——精致而不字面

Step 2 — 执行
  • 90% 视觉,10% 必要文字
  • 单一自洽的产物
  • 相同种子 → 相同输出
```

**对 40k 的弱点**
产出抽象/生成艺术(p5.js)或设计画布(PDF/PNG with typography)。对具象 concept art 无意见,没有解剖/材质词汇,没有派系传说,也没有 model-routing(不调图像生成,只渲染代码)。对 40k 它给的是**治理范式**(philosophy.md before output),不是**视觉引擎**。

---

## 3. Midjourney 逗号 prompt 公式 + concept-artist 风格引用

**来源**: [docs.midjourney.com — Art of Prompting](https://docs.midjourney.com/hc/en-us/articles/32835253061645-Art-of-Prompting) · [Midlibrary — Sparth](https://midlibrary.io/styles/sparth) · [Midlibrary — Jama Jurabaev](https://midlibrary.io/styles/jama-jurabaev) · [PromptHero 40K prompts](https://prompthero.com/search?q=Warhammer+40K)

**强在哪**
- 社区采纳度最高的 prompt 语法。在 PromptHero/aituts/Midjourney docs 跨平台收敛到 **6 slot** 顺序:`[Subject] + [Environment] + [Medium] + [Lighting] + [Composition / camera] + [Mood / parameters]`。
- 把**艺术家作为风格 token**做成一等概念。对 40k 相关的 set 在 PromptHero top prompts 里逐字出现:*Adrian Smith, Karl Kopinski, Clint Langley*(universe canon)+ crossover painters *Craig Mullins, Sparth, Jama Jurabaev, James Jean*。
- Midjourney v6+ 加了 **`--sref`**(风格参考图)+ `--sv 4`,是主流工具里最接近正经"mood board"机制的。

**可复用脚手架(PromptHero top prompts 逐字)**
```
[Subject], [Environment/setting], [Medium], [Style descriptors],
[Specific artist references], [Lighting], [Quality tags] --ar X:Y --v N

例:
"A space marine from the Alpha Legion, inside a cavernous gothic spaceship,
 Warhammer 40k, shallow focus, adeptus astartes, blue-green armour,
 space marine, smoke, rain, scifi, military, war, in the style of
 Adrian Smith, Karl Kopinski, Clint Langley"
```

**对 40k 的弱点**
- 艺术家名字不可靠:Midjourney 在 deprecate 在世艺术家的直接引用;风格随版本漂移。
- 6 slot 公式太浅——没有 **pipeline stage**(silhouette → blockout → polish) 概念,没有 model routing,没有派系特定词汇("purity seals"、"icons of Khorne"、"Mechanicus cog-and-skull"),也没有可复现性(无 seed 纪律)。
- 一个只发 Midjourney 字符串的 skill 是 one-shot——它无法 refine。

---

## 4. ComfyUI 角色 turnaround sheet + Civitai 40K LoRA 栈

**来源**: [comfyui.org workflow](https://comfyui.org/en/high-quality-game-character-art-workflow) · [civitai — War and Diffusion 40K](https://civitai.com/models/525065/war-and-diffusion-warhammer-40k) · [Grimdark 40K LoRA on civitai](https://civitai.com/models/811320/necrons-grimdark-40000-flux)

**强在哪**
- **唯一一条真正带 40K 领域知识的路径**。War and Diffusion(`WnD-v1`)是个训练在 40k 概念上的 SDXL checkpoint;Grimdark 40,000 LoRA family 覆盖 Necrons, Servitors, Culexus Assassins, Chaos Warfleet, Sisters Repentia, Heavy Flamer, Hive City——每个都有 trigger words。
- 支持**三种 prompt 模式**——自然语言 / tag / hybrid——对应真实 concept art 简报的样子(意图段落 + 必要图腾 tag 列表)。
- ComfyUI turnaround workflow 提供**多视角并行生成**(front / side / 3-4 / back),用共享 LoRA + OpenPose ControlNet(strength 0.4-0.65) + IPAdapter Plus(Face),即一致性——角色作业里 40k skill 总会丢的东西。
- 视角模板:`"[character description], character design reference sheet, full body, [VIEW DIRECTION], neutral A-pose, white background"`——跨视角只换 direction token。

**可复用 prompt 指南(civitai WnD-v1 model card 逐字)**
```
• Start prompt with the medium: Digital Illustration | painting | photo
• Place artist tag at the very END of the prompt
• Composition details go toward the end
• Multi-character: 1st character token + tags, THEN 2nd character token + tags
• Known defect: "skull" overused in dataset → use [[skull]] to DECREASE weight
• Trigger words: weight 1.0-1.5
```

**对 40k 的弱点**
- 这是工具栈,不是 prompting 框架——Claude skill 不能直接跑 ComfyUI 节点。要么(a) 发 ComfyUI workflow JSON 要么(b) 只生成 prompt 字符串 + LoRA 列表,信任用户有这套栈。
- LoRA 老得快(Flux LoRA 已经在替 SDXL 的)。Skill 要被告知**优先**当前 model 而不是硬编码 checkpoint。
- 40K 是 trademarked IP——Games Workshop 有 litigious 史。商业产品 skill 不该不带 IP-safety rail 就把这个曝露出来。

---

## 5. `claude-art-skill`(Jim Christian)+ `awesome-claude-design`(rohitg00)

**来源**: [jimchristian.net — claude-art-skill](https://jimchristian.net/blog/2026/02/27/claude-art-skill-visual-content-system/) · [github.com/rohitg00/awesome-claude-design](https://github.com/rohitg00/awesome-claude-design)

**强在哪**
- `claude-art-skill` 是公开 Claude image skill 里**最 production-shaped**的。它把**品牌美学文件**存在 `~/.claude/skills/art/aesthetics/{name}.md`,加一个**base prompt prefix** lock 住每次生成——所以 IP/风格**编码一次,每次 prompt 继承**。这正是 40K skill 应有的架构(一个 `aesthetics/grimdark-40k.md`,每次 prompt 前缀都带这个 lock)。
- 它带 **16 个专用 workflow 模板**(editorial illustration, technical diagram, comic strip, timeline, framework visualization, stats graphic 等),40K skill 可以改编:character bust / full-figure turnaround / vehicle plan-elevation / environment establishing shot / key art / faction roster / weapon study / vignette。
- `awesome-claude-design` 加了"**anti-slop fingerprints**" 目录——八种 Claude 生成设计的常见 tell(teal `#16d5e6` accent / blinking-green status dot / 通用 serif+sans pair / 三栏 hero grid…)。40K skill 也需要同样的:grimdark **anti-tells** 清单(clean reflective armor / neon-pure colors / smiling faces / art-station-glossy lighting)。
- 它的 **remix recipes**("Linear × Claude"、"Warp × Sentry"、"Stripe × A24")给出可抄的范式:组合两个参考 IP 得到 off-axis 结果。对 40K:*"Adrian Smith × Beksinski"*, *"Sparth × Zdzisław Beksinski"*, *"40K × Tsutomu Nihei (Blame!)"*.

**可复用脚手架(`claude-art-skill` 原文)**
```
# Brand Aesthetic: [Your Brand Name]

## Visual Identity
- Style:      claymorphic 3D / hand-drawn sketch / flat vector / etc.
- Palette:    primary, accent, background
- Typography: font preferences for text in images
- Mood:       warm, technical, playful, editorial, etc.

## Recurring Elements
- props, motifs, elements that appear across images

## Composition Rules
- camera angle preferences
- negative space guidelines
- what to avoid

## Base Prompt Prefix
[locking string — every generation inherits this]
```

CLI 调用范式: `bun run generate-image.ts --aesthetic your-brand --workflow editorial-illustration "Scene description"`——即 **aesthetic + workflow + intent** 作为三个正交轴。

**对 40k 的弱点**
- 品牌美学文件是 generic 的——不知道 lighting 硬件 / lens 元数据 / 材料(oxidized brass vs ceramite white vs power-armor specular) / 解剖。40K skill 需要更丰富的美学文件 schema。
- 没有 model routing:它不决定**哪个**图像生成器(vault-media GPT-image-2 vs Seedance vs 假设的 Flux 端点)对**哪个**作业最好。
- "Remix recipe" 是好想法但文件只展示了两 IP recipes——对 40K 你想要三或四轴混合(era × faction × medium × painter)。

---

## 综合:一个真正好的 concept-designer skill 该长什么样

吸取各家精华,服从本 vault 在 vault-media MCP 下运行 + CLAUDE.md "不要 base64,永远 COS URL,登记 `图片URL.md`" 的规则:

### 1. 双文件美学地基(from `claude-art-skill` + `algorithmic-art`)
- 每个 IP 一份**持久美学文件**,比如 `aesthetics/grimdark-40k.md`,schema:
  `Visual Identity` (medium / palette / mood / lens / lighting model / material library) ·
  `Recurring Elements` (icons / props / fabrics / decals) ·
  `Composition Rules` (camera / framing / negative space) ·
  `Anti-Slop List` (具体 tells to avoid——clean armor / neon pure / smiling marines / anime eyes) ·
  `Base Prompt Prefix` (locking string)。
- 每次生成一份**临时哲学 .md**(from canvas-design):1-2 词运动名 + 4-6 段——**在图生成前**。强迫深思。

### 2. 六段管线,不是 single-shot(from ComfyUI + Krea/Magnific/Recraft)
```
1. Reference  — 收集来源、写下美学 lock
2. Silhouette — 强势剪影、高对比、零细节
3. Thumbnail  — 4-6 张小变体、低分辨率、快
4. Blockout   — 选 winner 扩展、锁相机 + 光照
5. Detail     — 材质 pass、道具、铭牌、风化、lore-correct 图腾
6. Polish     — 调色、rim light、大气深度、最终 read
```
每段独立出图——skill 不塌成一次 prompt。

### 3. 标准逗号槽 prompt 语法(from Midjourney + WnD-v1 conventions)
```
[Medium] , [Subject + faction + pose] , [Environment] ,
[Lighting + lens + materials] , [Composition + camera] ,
[Mood + painter references] , [Quality tags] , [Anti-tags = negatives]
```
带 WnD-v1 纪律:medium 在最前,artist tag 在最后,负权重在 overtrained tokens(`[[skull]]`)。tag 模式和自然语言模式都支持。

### 4. 精选 40K 参考集(from PromptHero/aituts)
- **In-universe**: Adrian Smith / Karl Kopinski / Clint Langley / John Blanche(grimdark 教父)。
- **Crossover painters(更安全的风格 cue)**: Craig Mullins(value/atmosphere)/ Sparth(monumental sci-fi scale)/ Jama Jurabaev(cinematic brushwork)/ Zdzisław Beksinski(dystopian dread)/ Tsutomu Nihei(mega-structure scale)。
- **Lighting/lens 词汇**: "rim light"、"underlit by plasma glow"、"atmospheric haze"、"value structure"、"bold silhouette"、"cathedral scale"、"bolter smoke"、"oil-stained ceramite"。

### 5. Anti-slop 目录(from frontend-design + awesome-claude-design)
硬编码 grimdark anti-tells 清单 skill 必须拒绝:
- 干净 / 光滑 / 反光的 armor
- 霓虹纯色(#00ffff cyan / magenta)
- 微笑的 marines / 萌系吉祥物
- ArtStation 色差 polish(over-rendered)
- 每次都对称居中 hero pose
- 现代轻武器轮廓 / sci-fi clean lines

### 6. 可复现性 + 治理(from algorithmic-art + CLAUDE.md)
- 永远登记 seed(当支持)/ prompt / 美学文件版本 / pipeline stage。
- 每个 COS URL append 到 `20_Members/{user}/attachments/图片URL.md`,符合 vault 既有规则——不要 base64,不要本地 attachments。
- 标 model(GPT-image-2 静图,Seedance 2.0 视频)。

### 7. IP-safety rail
- 40K 是 trademarked。Skill 必须**第一次**会话命名 Games Workshop IP 时浮出 warning,**默认 grimdark generic**,除非用户明确 opt-in 命名实体。In-universe 艺术家风格引用(Blanche / Adrian Smith)比命名 Space Marines / Chapters 安全——训 skill 优先 "armored crusader of a dark imperium" over "Ultramarines space marine" 除非明确告诉它。

### 8. Remix 轴(from awesome-claude-design)
暴露 `--remix` 旋钮:组合两个 references off-axis("Adrian Smith × Beksinski"、"Blanche × Sparth")。比 single-artist lock 出更独特的结果。

---

**底线**——5 个现有 artifact 没一个是完整的 concept-design skill。Anthropic skills 给你**治理范式**(philosophy-first / anti-slop / brief-before-output)。Midjourney/PromptHero 给你**prompt 语法和参考集**。ComfyUI + civitai 给你**领域知识和多视角一致性**。`claude-art-skill` 给你**持久美学文件架构**。一个伟大的 40K skill = 四者并集 + 六段管线 + 一条 IP-safety rail,而这后两条没人完整提供过。

---

## 完整 Sources

- [github.com/anthropics/skills](https://github.com/anthropics/skills) — Anthropic 官方 skill repo
- [Anthropic skills — frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)
- [Anthropic skills — algorithmic-art](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md)
- [Anthropic skills — canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design)
- [github.com/travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)
- [github.com/ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- [github.com/rohitg00/awesome-claude-design](https://github.com/rohitg00/awesome-claude-design)
- [jimchristian.net — claude-art-skill](https://jimchristian.net/blog/2026/02/27/claude-art-skill-visual-content-system/)
- [marieclairedean.substack.com — 63 design skills](https://marieclairedean.substack.com/p/i-built-63-design-skills-for-claude)
- [docs.midjourney.com — Art of Prompting](https://docs.midjourney.com/hc/en-us/articles/32835253061645-Art-of-Prompting)
- [midlibrary.io — Sparth](https://midlibrary.io/styles/sparth)
- [midlibrary.io — Jama Jurabaev](https://midlibrary.io/styles/jama-jurabaev)
- [aituts.com — Midjourney fantasy](https://aituts.com/midjourney-fantasy/)
- [PromptHero — Warhammer 40k prompts](https://prompthero.com/search?q=Warhammer+40K)
- [PromptHero — Concept art prompts](https://prompthero.com/concept-art-prompts)
- [civitai — War and Diffusion 40K WnD-v1](https://civitai.com/models/525065/war-and-diffusion-warhammer-40k)
- [civitai — Grimdark 40,000 Necrons LoRA (Flux)](https://civitai.com/models/811320/necrons-grimdark-40000-flux)
- [comfyui.org — game character workflow](https://comfyui.org/en/high-quality-game-character-art-workflow)
- [apatero.com — AI character turnaround guide 2026](https://apatero.com/blog/ai-character-turnaround-sheet-generation-guide-2026)
