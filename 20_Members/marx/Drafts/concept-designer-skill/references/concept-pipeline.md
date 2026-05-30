---
placeholder_links: true
---

# 6 段概念设计管线 — 从一句话到 hero shot

> 这是 `concept-designer` skill 的**操作流程**。任何 40k 级 concept art 作业**必须**走这条管线,不允许 single-shot。
> 灵感来自 ComfyUI character turnaround workflow + canvas-design philosophy-first 范式 + Magnific/Krea 多 stage 风。

---

## 整体流程图

```
用户一句话 ────────────────────────────────────────────────────────────────────────
                                                                                  │
                                                                                  ▼
┌────────────────────────────────────────────────────────────────────────────────┐
│ 0. 设计哲学 (.md, 不出图)                                                       │
│    强制 Claude 先写 1-2 词命名 + 4-6 段空间/色彩/构图/情绪/差异化阐述           │
│    输出: philosophy.md(用户可改可批)                                            │
└────────────────────────────────────────────────────────────────────────────────┘
                                                                                  │
                                                                                  ▼
┌─────────────────────────────────────────────────────┐                          
│ 1. Reference 收集(零生成)                          │                          
│    挑 aesthetic pack(grimdark-imperium / chaos /    │                          
│    mnemosyne / etc.)+ 商标→描述翻译 + remix 轴选   │                          
│    输出: 完整 8 槽 prompt 草稿 + 元数据             │                          
└─────────────────────────────────────────────────────┘                          
                                                                                  │
                                                                                  ▼
┌─────────────────────────────────────────────────────┐                          
│ 2. Silhouette 剪影(1 次出图,1024x1024,medium)    │                          
│    "high contrast values, no detail, against neutral │                          
│     grey backdrop, bold shape read"                  │                          
│    检验: silhouette 远距离能不能识别派系 / 身份      │                          
└─────────────────────────────────────────────────────┘                          
                                                                                  │
                                                              不过 → 改哲学 / 改剪影
                                                              过 ───────────────────┐
                                                                                  │
                                                                                  ▼
┌─────────────────────────────────────────────────────┐                          
│ 3. Thumbnail 批量探索(4-6 次,1024x1024,medium)   │                          
│    在 silhouette 基础上变 pose / camera / lighting   │                          
│    输出: 4-6 张小图变体,用户选最强的一张            │                          
└─────────────────────────────────────────────────────┘                          
                                                                                  │
                                                              选中 1 张 ─────────────┐
                                                                                  │
                                                                                  ▼
┌─────────────────────────────────────────────────────┐                          
│ 4. Blockout 锁定(1 次出图,1536x1024,high)         │                          
│    锁相机 / 光照 / 主配色,中等细节,完整构图        │                          
│    检验: value structure / palette / read / scale    │                          
└─────────────────────────────────────────────────────┘                          
                                                                                  │
                                                              过 ───────────────────┐
                                                                                  │
                                                                                  ▼
┌─────────────────────────────────────────────────────┐                          
│ 5. Detail Pass 细节(1 次 generate 或 edit_image)   │                          
│    全装饰密度 / 材质差异 / 边缘高光 / OSL / 风化     │                          
│    通常用 edit_image with prior blockout 作 base     │                          
└─────────────────────────────────────────────────────┘                          
                                                                                  │
                                                              过 ───────────────────┐
                                                                                  │
                                                                                  ▼
┌─────────────────────────────────────────────────────┐                          
│ 6. Polish 终修(1 次 edit_image)                    │                          
│    大气深度 / rim light / color grade / dust         │                          
│    输出: 最终 hero shot                              │                          
└─────────────────────────────────────────────────────┘                          
                                                                                  │
                                                                                  ▼
                                                                              交付 + 登记
```

---

## 阶段详解

### 0. 设计哲学(philosophy.md,不出图)

灵感来自 Anthropic `canvas-design` skill。**强制 Claude 在出图前先写一份命名的设计哲学**——这是最防 generic AI slop 的环节。

**格式(.md)**:

```markdown
# Movement Name: [1-2 词,粗体]
**示例**: "Sanctified Decay" / "Cathedral Wraith" / "Brass Sermon"

## Space and Form
4-6 句论述空间感、形态语言、比例。
比如: "Verticality dominates. The figure is small relative to architecture;
the world towers above the human."

## Color and Material
4-6 句论述配色 + 材料。
比如: "Limited Zorn palette: yellow ochre, vermillion, ivory black, flake white.
Brass tarnishes to brown-green; ceramite is matte until chipped. Blood is dark
arterial red, not bright."

## Scale and Rhythm
"Banners as compositional verticals. Skulls as masonry. Repetition of arches
creates rhythm. Density approaching maximalism on surfaces."

## Composition and Balance
"Asymmetric; figure occupies lower third; cathedral fills upper two thirds.
Single dominant warm backlight + cool fill. Banner-rhythm carries the eye."

## Visual Hierarchy
"First read: silhouette of figure against bright back-key. Second read:
chest aquila + chapter color. Third read: ornament, seals, weathering."

## Subtle Reference
**Niche pull**: e.g., "Caspar David Friedrich's Monk by the Sea — scale of
insignificance done with one figure and overwhelming environment."

## What This Is NOT
- not glossy
- not symmetric
- not cheerful
- not modern military
```

**触发**: 用户给 skill 一个一句话需求("我要一个 grimdark warrior 的 hero shot")时,Claude **先**写这份 .md(可放 `20_Members/{user}/.concept-designer/work/{date}-{slug}/philosophy.md`),让用户**点头或改**之后,再进入 Stage 1。

**关键**: 这不是 ceremony,是**纪律**。一旦没有这份 .md,Claude 会塌回平庸输出。

---

### 1. Reference 收集(零生成)

把哲学 .md 翻译成 8 槽 prompt 草稿。

**输入**:
- philosophy.md
- 选定 aesthetic pack(grimdark-imperium / grimdark-chaos / grimdark-xenos / mnemosyne-entropy-ember / mnemosyne-prosperity-laplace / mnemosyne-decline-iron / etc.)
- 可选 remix 轴(如 `× Beksinski` / `× Tsutomu Nihei`)

**输出**:
```yaml
prompt: |
  [完整 8 槽 prompt]
negative: |
  [负 tag 段]
aesthetic_pack: grimdark-imperium-v1
remix: null
philosophy_ref: philosophy.md
metadata:
  user_intent: "我要一个 grimdark warrior 的 hero shot"
  subject: "warrior-knight"
  faction: "imperial"
  setting: "ruined cathedral"
  composition: "low-angle hero shot, 2:3 portrait"
```

**自动应用商标→描述翻译**(参 `prompt-formulas.md` §2)。

**自检**:
- 8 槽都填满了吗?
- 商标词都翻译了吗?
- 派系图腾够密吗?(至少 3 个)
- 配色是不是 grimdark(desaturated + 单一暖光 source)?
- 有没有指明环境的 vertical / cathedral / industrial scale?

---

### 2. Silhouette 剪影

**目的**: 在加任何细节前,确认基础轮廓可读。如果 silhouette 不行,后面都白搞。

**prompt 加成**(在 reference prompt 基础上):
```
+ silhouette study, high contrast values, no fine detail, bold shape read,
+ figure against neutral mid-grey backdrop, no environment yet,
+ value structure only, monochromatic
```

**参数**: `size=1024x1024`, `quality=medium`(快迭代)

**检验**:
- 远 1m 看图——能不能 1 秒识别**这是谁 / 哪个派系**?
- 上下能区分吗?左右能区分吗?
- pauldron / weapon / banner 等关键剪影元素清楚吗?

**通过条件**: 至少 2 个不同的人(或 2 次自看)能 1 秒识别。

**不过**: 回到 philosophy.md 或 reference prompt 调整,重出。

---

### 3. Thumbnail 批量探索

**目的**: silhouette 锁定后,在它上面变 4-6 个不同的 pose / camera / lighting 想法。

**prompt 变体策略**(在 silhouette prompt 基础上各加一个轴):

| 变体 | 加的轴 |
|---|---|
| A. Defiant | `striding forward, weapon raised, chin up, low-angle hero shot` |
| B. Reverent | `kneeling in prayer, head bowed, eye-level intimate portrait` |
| C. Lord | `seated on a throne of skulls, hands resting on weapon across lap, frontal` |
| D. Lost | `staggering through wreckage, banner trailing, 3/4 from behind` |
| E. Watcher | `standing on a high ledge, looking down, distant figure, wide establishing` |
| F. Charge | `mid-stride, weapon swung, blood spray, blurred motion` |

**参数**: `size=1024x1024`, `quality=medium`, 跑 4-6 次,**并行**(MCP 当前是 single-thread 但可以连续快速调)。

**输出**: 4-6 张小图 + 一句话标签。

**用户选 1 张** → 进 Stage 4。

---

### 4. Blockout 锁定

**目的**: 选中的 thumbnail 扩到正式 size,锁相机 / 光照 / 主配色 / 整构图,中等细节。

**prompt 加成**:
```
[Stage 3 选中 thumbnail 的 prompt 原文]
+ mid-detail blockout, value structure locked, color palette established,
+ atmospheric lighting fully placed, environment fully rendered,
+ ornament density at 50% (will be intensified in detail pass)
```

**参数**: `size=1536x1024`(或竖版 `1024x1536`), `quality=high`

**检验**:
- value structure(明暗分布)合理吗?
- palette 一致吗?
- read order(眼睛先看哪儿)对吗?
- scale 表现出"insignificance"了吗?

**不过**: 回 Stage 3 选另一张,或回 Stage 1 改 reference。

---

### 5. Detail Pass 细节

**目的**: 把所有装饰 / 材质差异 / 边缘高光 / OSL / 风化推到 max。

**两种方式**:

**方式 A — 直接新出图**(prompt 加重):
```
[Stage 4 blockout 的 prompt 原文]
+ extreme detail pass, intricate ornament covering all surfaces,
+ weathering and material differentiation: matte ceramite vs polished brass
  vs tarnished gold vs cracked enamel,
+ edge highlights on all chipped surfaces,
+ object source lighting (OSL) glow on energy weapons / eye lenses / runes,
+ dust motes and ember sparks in light beams,
+ fine ornament: purity seals with red wax, gilt aquila filigree,
  skull-shaped greeble, oath chains, hanging banners with embroidered icons
```

**方式 B — `edit_image` 在 blockout 基础上修**(推荐,保 composition):
```python
edit_image(
  image_base64=<blockout_image_b64>,
  prompt="""Add extreme ornament density to all surfaces.
            Add tattered parchment seals with red wax stamps to belt and chest.
            Add gilt double-headed eagle filigree to chestplate.
            Add layered skull motifs as architectural elements.
            Add edge highlights on all chipped armor surfaces.
            Add OSL glow on the energy weapon.
            Add dust motes and ember sparks in the backlight beam.
            Keep composition / pose / camera / lighting EXACTLY the same.""",
  size="1536x1024", quality="high")
```

方式 B 通常更稳——保证 composition 不漂。

---

### 6. Polish 终修

**目的**: 最后一道——大气深度 / rim light / 色彩分级 / 灰尘粒子。

**用 `edit_image` 必走**:
```
edit_image(
  image_base64=<detail_pass_image_b64>,
  prompt="""Final polish pass:
            - Strengthen the cool ambient fill, deepen the shadow side.
            - Add a subtle rim light on the figure's silhouette edge from the back-key.
            - Add atmospheric depth: more incense smoke in midground, color shift
              warmer toward camera and cooler toward background.
            - Add fine particulate: drifting ash flakes, embers, dust motes.
            - Slight color grade: lift shadows toward cool blue, push highlights
              toward warm gold.
            - Sharpen the focal point (the figure's chest aquila and face).
            Keep all forms, composition, ornament EXACTLY as in source.""",
  size="1536x1024", quality="high")
```

**输出**: 最终 hero shot。

---

## 单 stage / fast lane(用户赶时间时的捷径)

用户说"快"或"先看一张" → 跳过 0 / 2 / 3,直接走:

```
Reference (1) → Blockout (4) → Polish (6)
```

仍然走管线但 3 次出图。

**绝不**降到 single-shot — 一张图直接出 final 不允许,因为没有 philosophy.md + silhouette check = 必然平庸。

---

## 失败处理

| 症状 | Stage | 处理 |
|---|---|---|
| GPT-image-2 拒(safety filter) | 任意 | 检查 prompt 有没有商标词没翻译;走 `prompt-formulas.md` §2 |
| 出图明显 "AI slop"(对称、光滑、anime) | 任意 | 加 negative tag;检查 philosophy.md 有没有具体到"not symmetric / not glossy / not anime"——如果太抽象就重写 |
| Silhouette 不可读 | 2 | 加 `bold shape, simplified, clear contour, silhouette-readable design` |
| Blockout 比 thumbnail 差 | 4 | 回 Stage 3 重选 thumbnail,或回 Stage 1 改 reference prompt |
| Detail pass 把构图打乱了 | 5 | 用方式 B(`edit_image`),不要新出图 |
| Polish 过度饱和 / 太亮 | 6 | edit_image 加 "reduce saturation, deepen shadows, restore low-key tone" |
| 全 6 stage 跑完仍然不行 | — | 回 Stage 0 重写哲学 — 这是 root cause |

---

## 复现登记(每 stage 出图都登)

每次 generate_image / edit_image 调用后,append 到 `20_Members/{user}/attachments/concept-designer-log.md`:

```yaml
- iteration_id: 2026-05-28-{HHMM}-{slug}
  stage: 4 (blockout)
  parent_iteration: 2026-05-28-{HHMM}-{slug}  # 上一阶段的 id
  timestamp: 2026-05-28T05:47:12Z
  prompt: |
    [完整 prompt]
  negative_prompt: |
    [negative]
  size: 1536x1024
  quality: high
  model: gpt-image-2
  url: https://trbucket-1419823200.cos.ap-shanghai.myqcloud.com/...png
  aesthetic_pack: grimdark-imperium-v1
  philosophy_ref: 20_Members/marx/.concept-designer/work/2026-05-28-warrior-knight/philosophy.md
  remix_axis: null
  pipeline_stage: 4
  notes: |
    [Claude 或用户的备注]
```

同时 append 到 vault 通用图片登记 `20_Members/{user}/attachments/图片URL.md`(per CLAUDE.md 规则)。
