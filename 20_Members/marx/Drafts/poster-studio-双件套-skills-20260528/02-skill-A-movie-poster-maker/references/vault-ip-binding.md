---
placeholder_links: true
---

# Vault IP 绑定(读 视觉风格.md 自动喂)

> 用户的 vault 里每个 IP 都有 `视觉风格.md`(IDB 6 个故事都有,Mnemosyne 有派系徽 / 字标 / 星球设计)。本 reference 教 Claude 怎么把笔记里的"导演锚 + 色温 + 配色 + 镜头语言"映射到 7 段式骨架的槽位。

## 视觉风格笔记的常见特征

按 marx 的 IDB 笔记(`筹码视觉风格.md` / `跑鞋视觉风格.md` / `站台视觉风格.md` / `夹层视觉风格.md` 等),这类文件通常含以下字段:

1. **导演锚**:开篇就写,如 "毕赣 + Paul Thomas Anderson"
2. **色温链 / palette**:如 "色温四段链(4200K暖橙→3000K冷紫→2700K鬼蓝→3200K车内暖橙)"
3. **物体崇拜对象**:核心 anomaly,如 "筹码 — 物体崇拜级"
4. **VFX 约束**:如 "禁止 VFX 特效,实拍光线变化"
5. **片段拆解**:如 "段一 / 段二 / 段三" 各自的视觉语言
6. **声音线索**(VE-XX):虽然不直接转视觉,但暗示节奏 / 情绪

## 抽取规则(本 skill 实现)

```
1. 读 视觉风格.md 全文
2. 用 LLM 自然语言理解 + 规则 hybrid 抽取:
   a. 找"导演锚 / 导演 / xx 风" 关键词附近的人名 → 抽出 director_anchor
   b. 找"色温 / palette / 配色 / 调色" 关键词附近的数字 + 颜色描述 → 抽出 palette
   c. 找"物体崇拜 / anomaly / 关键道具 / 主物件" 关键词 → 抽出 key_object
   d. 找"光照 / 打光 / lighting" 关键词附近段落 → 抽出 lighting_rules
   e. 找"构图 / 镜头 / 角度 / framing" 关键词附近段落 → 抽出 framing_rules
3. 把这些字段映射到 7 段式槽位:
   - director_anchor → 直接拼进 typography 推荐(参考 typography-rules)
   - palette + lighting_rules → 拼进 6 lighting
   - key_object → 拼进 4 secondary("[key_object] in center focus, treated with object-worship lighting")
   - framing_rules → 拼进 7 framing
4. 缺什么向用户问什么(logline、tagline、aspect)
```

## 实例:筹码

**`筹码视觉风格.md` 原文片段**(简化):
```
导演锚:毕赣 + Paul Thomas Anderson
色温四段链:4200K暖橙 → 3000K冷紫 → 2700K鬼蓝 → 3200K车内暖橙
段三 2700K 必须是鬼蓝(毕赣《地球最后的夜晚》招牌死蓝)
段三末车内 3200K 暖橙 — 必须是冷光中的局部暖
物体崇拜级视觉处理:筹码每一次入手/入兜/摆桌/输出 都给特写
禁止 VFX,必须通过实拍光线变化
```

**抽取结果**:
- director_anchor: 毕赣 + PTA
- palette: 4200K 暖橙 / 3000K 冷紫 / 2700K 鬼蓝 / 3200K 暖橙
- key_object: 筹码(物体崇拜级)
- lighting_rules: color-temperature break, 局部暖在冷光中, 实拍非 VFX
- typography(推断): 现代极简(毕赣风格) + 深红或鬼蓝标题

**映射到 7 段式**(基于用户给的 logline "三片筹码输完"):
- 1 summary: "A solitary middle-aged man stands at the rooftop edge at the moment he loses everything"
- 2 subject: "weathered Asian man in late 40s, navy trench coat, slicked-back hair"
- 3 action: "right hand opens, three poker chips fall in slow motion"
- 4 secondary: **"three poker chips treated with object-worship lighting — each chip in clear focus catching sodium streetlight, one chip cracked"**  ← 从 key_object 抽来
- 5 setting: "rooftop of 1990s Kowloon walkup, distant neon Chinese signs in soft bokeh"
- 6 lighting: **"color-temperature break — warm sodium 3200K rim-light on subject, deep sapphire blue 2700K ambient (Bi Gan reference), wet asphalt reflecting both, no VFX — naturalistic practical lighting only"**  ← 从 palette + lighting_rules 抽来
- 7 framing: "medium-wide cinematic shot, low angle, subject in left third, falling chips on rule-of-thirds intersection, dead negative space top-right for poster title. Bold title '筹码' in condensed Chinese display gothic at bottom-center safe zone. 1024×1536 portrait 2:3 aspect."

## 实例:跑鞋

**`跑鞋视觉风格.md` 原文片段**(简化):
```
导演锚:Aronofsky + Cronenberg
克制 body horror — 截肢不入镜
被子下截肢位置极轻微起伏(幻肢觉)
钙质消耗伏笔(膝盖咯 / 右小腿咔)
```

**抽取**:
- director_anchor: Aronofsky + Cronenberg
- key_object: 跑鞋 / 截肢部位
- lighting_rules: 克制 body horror, 不入镜
- 特别:幻肢觉视觉化(微动)→ 适合做"静止呼吸"运动海报

**映射 7 段式**(假设 logline "穿上无法停下的跑鞋"):
- 1 summary: "A young Asian woman lies in a hospital bed at dawn, blanket covering her legs which subtly rise as if running"
- 2 subject: "early-20s Asian woman, hospital gown, pale skin, eyes wide open, peaceful expression"
- 3 action: "lying perfectly still, only the blanket over where her legs would be shows subtle rhythmic rise and fall — phantom limb motion"
- 4 secondary: **"a pair of empty running shoes placed on the bedside chair, perfectly aligned, treated with object-worship lighting — soft halo from window light"**
- 5 setting: "minimalist white hospital room, dawn light through floor-length windows, IV drip stand in corner"
- 6 lighting: "high-key naturalistic dawn light through windows, color temp 5500K daylight, soft shadows, body-horror restraint — no graphic injury visible, suggestion only"
- 7 framing: "medium-wide overhead-leaning shot, subject horizontal across frame center, running shoes in lower-left third, ample white space above for poster title and tagline. Title '跑鞋' bottom-center small condensed serif. 1024×1536 portrait 2:3 aspect."

## 实例:夹层

**`夹层视觉风格.md` 原文片段**(简化):
```
导演锚:伯格曼 + 蔡明亮
脸部 close-up 逼问感
夹层荧光灯·略偏冷绿·走廊景深极长
硬光 + 阴影对比·女主脸部一半亮一半暗
```

**抽取**:
- director_anchor: 伯格曼 + 蔡明亮
- key_object: 走廊 / 夹层 / 荧光灯
- lighting_rules: 硬光 + 阴影,一半亮一半暗,冷绿荧光
- framing_rules: 脸部 close-up + 走廊景深极长 + 不对称

**映射**:
- 5 setting: "narrow corridor between two walls — the 'mezzanine layer' — with extreme depth, single row of fluorescent tubes overhead extending to vanishing point"
- 6 lighting: "hard fluorescent overhead key from above, slight cool-green color shift in the tubes, deep cast shadows, subject's face split half-bright half-shadow (Bergman reference), no fill light on shadow side"
- 7 framing: "close-up to medium close-up, subject's face dominating left two-thirds, infinite corridor stretching into right third, eye-line meets viewer directly, claustrophobic. Title '夹层' top-right small white sans-serif. 1024×1536 portrait 2:3 aspect."

## 怎么在 web app 里做(本套件 B 件)

UI 上加左侧 sidebar:
- 自动扫 vault `2-领域 Areas/{IP}-IP/.../视觉风格.md` 和 `1-项目 Projects/{IP}/{故事}/视觉风格.md`
- 列出每条
- 点击某条 → 后端 POST `/api/styles` 读文件 → 抽取(LLM 或规则) → 填充表单字段

实现见 [[../03-skill-B-poster-studio-web/SKILL.md]] 的 styles API。

## 没有视觉风格.md 怎么办

直接走 [[genre-director-table]] 选预设。用户后续如果想沉淀,**强烈建议**他写一份 `视觉风格.md` 到对应 IP 路径,以后就有了。

## 写回 视觉风格.md(可选,v0.2)

成片满意后,可以反向**写一段"实拍记录"到 `视觉风格.md`**(在合适的位置追加),记录"这次海报用了什么 prompt + 什么参数,效果如何"。这让 IP 的视觉知识自我增长。

注意:写回 `视觉风格.md` 涉及 `1-项目 Projects/` 或 `2-领域 Areas/{IP}-IP/`,按 CLAUDE.md 是"需要人工确认才能写"。**必须 ask 用户**,不能自动追加。
