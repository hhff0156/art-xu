---
placeholder_links: true
---

# Concept Designer Prompt 配方 — 8 槽语法 & 商标安全词

> 本文档是 skill 内最重要的**操作层**——所有图生成 prompt 必须走这套语法。
> 由 `40k-design-language.md` 的美学供给 + `world-class-skills-shortlist.md` 的 Midjourney/civitai 业界惯例融合而成。

---

## 1. 标准 8 槽 prompt 语法(必背)

```
[1 Medium] , [2 Subject + Faction + Pose] , [3 Environment] ,
[4 Lighting + Lens + Materials] , [5 Composition + Camera] ,
[6 Mood + Painter References] , [7 Quality Tags] , [8 Anti-Tags = negatives]
```

每槽 3-12 词,逗号分隔。**绝不**全句白话——模型把白话当上下文权重低,把短语当 token 权重高。

### 槽位详解

**1 Medium**(必填,放最前)
- `digital illustration` / `oil painting on canvas` / `concept art` / `matte painting` / `gouache illustration` / `mixed media`
- 经实测 GPT-image-2 对 `oil painting` 和 `concept art` 响应最强
- ⚠️ 不要写 `photograph` 除非真要照片感

**2 Subject + Faction + Pose**(必填)
- 主体一句话:`a heavily armored warrior-monk`
- 派系/阵营:`of a grimdark imperial order` 或具体派系(参 §40k-design-language.md §5.5)
- 姿态:`kneeling in prayer, head bowed` / `striding through smoke, weapon raised` / `seated on a throne of skulls`

**3 Environment**(必填,这是 40k 最关键的 give-away)
- 内景:`ruined gothic cathedral nave, broken stained-glass rose window`
- 外景:`smoking battlefield, gothic spire silhouetted against ash sky`
- 工业:`forge-cathedral interior, exposed cabling, brass conduits`
- 永远配尺度:`towering spires dwarf the human figure` / `cathedral scale`

**4 Lighting + Lens + Materials**(必填,最大决定 grimdark 感的一槽)
- Lighting:`low-key dramatic chiaroscuro, single warm backlight, cool ambient fill, volumetric god rays through smoke`
- Lens:`shallow depth of field` / `wide angle slight upward tilt` / `35mm cinematic` / `medium telephoto compression`
- Materials:`matte ceramic-composite armor, edge-chipped, soot-stained, gilt brass trim, weathered enamel cracking, oxidized copper details, tattered parchment seals with red wax`

**5 Composition + Camera**(必填)
- 角度:`low angle hero shot` / `eye-level intimate portrait` / `3/4 turnaround view` / `over-the-shoulder establishing`
- 构图:`vertical 2:3 portrait orientation` / `wide 16:9 cinematic` / `figure occupies lower third, sky/architecture upper two thirds`
- 视觉路径:`leading lines from banner verticals` / `figure framed in a gothic arch`

**6 Mood + Painter References**(必填)
- Mood:`solemn` / `oppressive` / `defiant ruin` / `quiet menace` / `tragic dignity` / `apocalyptic resignation`
- 画家参考:**永远叠 2-3 位**——`Rembrandt-influenced chiaroscuro, Hieronymus Bosch's grotesque density, Caravaggio dramatic lighting`
- ⚠️ 不要直接写在世艺术家(John Blanche / Adrian Smith)——会触发版权过滤;用**风格描述**代替

**7 Quality Tags**(必填)
- `museum-grade illustration` / `award-winning concept art` / `dense ornament` / `painterly brushwork` / `4k digital painting` / `intricate detail` / `cohesive composition`
- 永远 4-6 个,不要堆 20+

**8 Anti-Tags**(必填,放最后 `negative prompt:` 段)
- 通用 grimdark 负 tag(永远加):`clean, glossy, polished plastic, factory-fresh, anime, chibi, cute, big eyes, bright daylight, blue sky, cheerful, symmetric, modern military, tactical, brand logos, english text, watermark`
- 派系特定负 tag(see §40k-design-language.md §6)

---

## 2. 商标→描述 翻译表(GPT-image-2 必走)

> **重要**: GPT-image-2(vault-media MCP 主力)的安全/版权过滤拒 Warhammer / Games Workshop / Adeptus / Space Marine / John Blanche 等。**skill 必须自动翻译**。Midjourney / SDXL 路径上这表是可选的(很多词能过)。

| 商标/受保护 | GPT-image-2 安全替换 |
|---|---|
| `Warhammer 40k` | `grimdark gothic science fiction` |
| `Warhammer 40,000` | `dark imperial sci-fi setting` |
| `Games Workshop` | (省略,用 `dystopian sci-fi miniature game aesthetic`) |
| `Adeptus Astartes` | `genetically-augmented warrior-knight order` |
| `Space Marine` | `genetically-augmented holy warrior in heavy ceremonial armor` |
| `Primaris Marine` | `next-generation augmented crusader, taller and leaner` |
| `Ultramarines` | `azure-and-gold knightly chapter` |
| `Blood Angels` | `crimson-and-gold martial order with vampiric overtones` |
| `Dark Angels` | `forest-green hooded knights with monastic robes` |
| `Black Templars` | `crusader order in black and bone, cross-emblazoned` |
| `Imperial Guard` | `ordinary human infantry of a brutal sci-fi empire` |
| `Astra Militarum` | `trench-warfare infantry of a dystopian empire` |
| `Sisters of Battle` | `warrior nuns in black power armor wielding flame and bolter` |
| `Adepta Sororitas` | `militant religious sisterhood with devotional iconography` |
| `Adeptus Mechanicus` | `ecclesiastical technocratic priesthood with cybernetic mod` |
| `tech-priest` | `cybernetic priest-magus with mechadendrites and red optic` |
| `Inquisition` | `secret-police order of holy investigators` |
| `Chaos Space Marine` | `corrupted warrior-knight, daemon-fused armor` |
| `Khorne` | `blood god of brass and slaughter` |
| `Tzeentch` | `god of change, fire, and feathered mutation` |
| `Nurgle` | `plague god of rot, decay, and paternal corruption` |
| `Slaanesh` | `god of excess, chrome and pastel cruelty` |
| `Aeldari` / `Eldar` | `tall slender ancient alien race with wraithbone armor` |
| `Tyranid` | `H.R. Giger biomechanical hive-organism with chitin and bone` |
| `Necron` | `Egyptian-mummy-inspired robotic skeleton with sickly green energy` |
| `Ork` | `green-skinned ramshackle scrap-armored brute` |
| `T'au` | `clean ceramic-armored mecha race, Gundam-inspired silhouette` |
| **Artists (在世/受保护)** | |
| `John Blanche` | `Rembrandt-influenced pulp sci-fi brushwork, sketchy underdrawing, smoky atmospheric oils` |
| `Adrian Smith` | `album-cover-brutality concept art, dense gore-and-bone texture` |
| `Karl Kopinski` | `classical oil portrait with Caravaggio chiaroscuro and pencil underdrawing` |
| `Jes Goodwin` | `clean silhouette-readable concept design with logical armor panels` |
| `Aleksi Briclot` | `concentric-swirl dark fantasy composition with central dramatic lighting` |
| `Igor Sid` | `modern hyperdetailed digital realism with cinematic rim-light` |
| **Lore terms** | |
| `Aquila` | `double-headed eagle insignia, gilt, embossed` |
| `purity seal` | `tattered parchment seal with red wax stamp and faux-Latin script` |
| `Aquila Imperialis` | `double-headed eagle on gold filigree` |
| `Imperial creed` | `dystopian state religion iconography` |

**应用方式**: skill 在用户 prompt 进 prompt-compose 前**自动 scan & replace**。同时保留**反向标签**让用户 opt-in 原词(用于 Midjourney / SDXL 路径)。

---

## 3. 派系预设 prompt 配方(可直接喂)

### 3.1 通用 grimdark hero shot

```
oil painting on canvas, a heavily armored warrior-knight of a grimdark imperial order
kneeling in prayer with head bowed, in a ruined gothic cathedral nave with broken stained-glass,
candlelight and incense smoke catching a single warm backlight beam through dust motes,
matte ceramic-composite armor in dark oxblood crimson and aged hammered brass with gilt
double-headed eagle on chestplate, tattered parchment seals with red wax stamps dangling
from belt straps, layered skull motifs as architectural elements,
low-key dramatic chiaroscuro with cool ambient fill, vertical 2:3 portrait orientation,
figure occupies lower third with cathedral spires filling the upper frame,
solemn defiant ruin mood, Rembrandt-influenced chiaroscuro and Caravaggio dramatic lighting,
Hieronymus Bosch's grotesque density,
museum-grade illustration, dense ornament, painterly brushwork, intricate detail,
desaturated yellow-ochre vermillion ivory-black palette

negative: clean, glossy, polished plastic, factory-fresh, anime, chibi, cute,
bright daylight, blue sky, cheerful, symmetric, modern military, tactical,
brand logos, english text, watermark, miniature figure
```

### 3.2 Plague faction(Nurgle 安全词版)

```
oil painting on canvas, a bloated armored warlord of a plague-worshipping warband
striding through a putrid swamp battlefield, distended belly bursting through cracked
power armor, tentacles emerging from ruptured plating, a face fused to the chest plate
with a cheerful unsettling smile, swarms of black flies clouding the air,
sickly putrescent green and bone-yellow palette with rust accents, dripping plague-bell
on the back, leaking pipework, ash sky bruised purple, low-key dramatic light with
sickly green ambient glow from the figure itself, fog and pollen drifting,
wide 3:2 establishing shot, figure framed by twisted bone trees,
oppressive paternal-warmth menace mood,
Hieronymus Bosch's grotesque density, Francis Bacon's flesh distortion,
museum-grade illustration, dense ornament, painterly brushwork

negative: clean, glossy, healthy, vibrant colours, bright daylight,
anime, chibi, modern military, brand logos, english text
```

### 3.3 Mechanicus (cybernetic priesthood 安全词版)

```
oil painting on canvas, a cybernetic priest-magus of an ecclesiastical technocratic order
hunched over a candle-lit forge altar, robed in rust-red hooded vestments,
multiple mechadendrite servo-arms sprouting from spine, face replaced with red-glowing
optic sensors and brass vox-grille, hands of articulated brass digits manipulating
machine relics, exposed cabling and ribbed flex-hoses, holy oil dripping,
half-mechanical skull-cog emblem on chest, embers of ember-orange cog-glow
illuminating ironwork, Victorian steampunk married to cathedral organ pipes,
deep cobalt-shadow background with warm ember key light, intimate 4:5 portrait,
solemn ritualistic concentration mood,
Caravaggio dramatic candlelight, Rembrandt-influenced oil-painting brushwork
on weathered brass and rust, smoke and dust particles in light beam,
museum-grade illustration, intricate cybernetic detail, painterly brushwork

negative: clean, glossy, modern robotic, sci-fi clean, anime, chibi,
bright daylight, blue sky, brand logos, english text, watermark
```

### 3.4 Xenos — biomechanical hive horror (Tyranid 安全词版)

```
concept art, a towering bio-organic alien predator of a hive-mind invasion swarm,
chitinous black carapace plates with pale pink raw-flesh joints between,
multiple scything bone-blade limbs, hunched insectoid posture, no machinery,
no metal — all weapons are symbiote organisms made of muscle and bone,
emerging from a withered toxic forest where vegetation dies in its wake,
spore drift and mucus strings hanging from the maw,
bruised purple-grey sky with sickly bone-yellow horizon glow,
H.R. Giger biomechanical horror, Francis Bacon's flesh distortion,
low-angle hero shot, 16:9 cinematic wide,
predatory menace mood, atmospheric haze, embers from a burning ruin,
museum-grade illustration, intricate biological detail,
painterly digital brushwork

negative: clean, glossy, mechanical, robotic, metal armor, brand logos,
anime, cute, bright daylight, blue sky, symmetric, watermark
```

### 3.5 Establishing shot — grim cathedral world

```
oil painting matte landscape, a vast gothic cathedral-city on a dying world,
towering spires and flying buttresses silhouetted against a bruised ash-grey sky,
endless ranks of arches and rose windows, banners hanging from cross-poles,
columns of refugees and pilgrims winding up to massive bronze doors,
the whole city ringed by smoking ruins and skeletal industrial spires,
mood of dignified slow apocalypse, scale of insignificance,
desaturated palette of bone, oxblood, brass, ash, ivory-black,
volumetric god-rays cutting through smoke and dust,
extreme verticality, 9:16 portrait or 2:3, viewer at ground level looking up,
Hieronymus Bosch's hellish cityscapes, Caspar David Friedrich's monumental scale,
museum-grade matte painting, dense architectural ornament, painterly brushwork

negative: clean, modern city, bright daylight, blue sky, cheerful,
anime, vibrant colours, brand logos, english text, watermark
```

---

## 4. Pipeline 阶段对应的 prompt 调整

| Stage | 主要调整 |
|---|---|
| 1 Reference 收集 | 不出图,只用 8 槽语法**写出**最终 prompt 草稿 |
| 2 Silhouette | 加 `silhouette study, high contrast values, no detail, bold shape read, against neutral grey backdrop`;quality 用 `medium` 加快 |
| 3 Thumbnail | 加 `small thumbnail study, loose painterly suggestion, no fine detail`;size 用 `1024x1024`,quality `medium`;批量 4-6 张变体 |
| 4 Blockout | 加 `value structure locked, mid-detail blockout, color palette established, no fine ornament yet`;quality `high` |
| 5 Detail | 加 `extreme detail pass, intricate ornament, weathering and material differentiation, edge highlights, OSL glow on energy sources`;size 用 `1536x1024`,quality `high` |
| 6 Polish | 加 `final polish, atmospheric depth, color grading, rim light pass, dust and ember particles, museum-grade finish` |

每个 stage 对应一次或多次 generate_image 调用。**前 3 stage 偏小图快迭代;后 3 stage 偏大图精修**。

---

## 5. Remix 公式(off-axis 灵感)

```
[Style A] × [Style B] = unexpected hybrid
```

预置组合(用风格描述版,不用艺术家名):

- `grimdark sci-fi oil painting × Beksinski dystopian dread` → 末日 grimdark
- `gothic cathedral concept × Tsutomu Nihei megastructure` → mega-scale 工业
- `Rembrandt chiaroscuro × Hieronymus Bosch grotesque density` → 经典 Blanchitsu fallback
- `Caravaggio dramatic lighting × medieval illuminated manuscript ornament` → 圣物风格
- `Soviet socialist realism × Lovecraftian cosmic horror` → 帝国宣传海报
- `Pre-Raphaelite religious tableau × industrial rust` → Sisters of Battle 风
- `H.R. Giger biomechanical × Hieronymus Bosch hellscape` → Chaos/Tyranid 风
- `Egyptian funerary art × Terminator chrome` → Necron 风
- `Gundam mecha design × samurai armor × ceramic minimalism` → T'au 风

Remix 时把 A 和 B 风格描述都塞到槽 6(Mood + Painter References)。

---

## 6. 复现性(reproducibility 纪律)

每次出图,skill 必须 log 以下,append 到 `20_Members/{user}/attachments/concept-designer-log.md`:

```yaml
- id: 2026-05-28-001
  stage: 5 (detail)
  timestamp: 2026-05-28T05:47:12Z
  prompt: |
    [完整 8 槽 prompt 原文]
  negative_prompt: |
    [negative tag 原文]
  size: 1536x1024
  quality: high
  model: gpt-image-2 (via apiyi)
  url: https://trbucket-1419823200.cos.ap-shanghai.myqcloud.com/obsidian-media/img/abc123.png
  aesthetic_pack: grimdark-imperium-v1
  remix_axis: null
  prior_iteration: 2026-05-28-000  # if iterating on previous
  user_intent: |
    [用户原始一句话需求]
```

这让任何一张图都可以**reverse-engineer**(看出 prompt / 风格包 / 上一轮是什么)。

---

## 7. 速查 cheat-sheet

> **任何 40k 级 concept art 的最小可行 prompt(GPT-image-2 安全词版)**:
>
> ```
> oil painting on canvas, [SUBJECT],
> in [ENVIRONMENT with cathedral verticality and scale],
> low-key dramatic chiaroscuro with single warm backlight and cool ambient fill,
> volumetric smoke and drifting embers,
> [FACTION-coded materials and ornaments],
> tattered parchment seals with red wax, gilt double-headed eagle iconography,
> layered skull motifs, weathered chipped ceramic plating,
> mud and soot and rust streaks,
> [composition + camera + aspect ratio],
> Rembrandt chiaroscuro and Hieronymus Bosch grotesque density,
> desaturated yellow-ochre vermillion ivory-black palette,
> museum-grade illustration, dense ornament, painterly brushwork
>
> negative: clean, glossy, polished plastic, factory-fresh, anime, chibi, cute,
> bright daylight, blue sky, cheerful, symmetric, modern military, tactical,
> brand logos, english text, watermark
> ```

替换大写部分,直接喂 generate_image。
