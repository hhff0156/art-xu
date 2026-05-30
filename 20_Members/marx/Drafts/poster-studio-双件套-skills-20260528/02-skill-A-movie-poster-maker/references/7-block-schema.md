---
placeholder_links: true
---

# 7 段式 Prompt 骨架(电影海报版)

> 工业标准。Ideogram 3.0 的文档原话,优设 / Lettercrafted / getimg.ai 内部全部收敛在此。GPT-image-2 也吃这套。

## 7 个槽位(中英对照)

按顺序写 — **模型按读到的顺序构建画面认知**,所以"主体"在前,"框架"在末。

| # | 槽位 | 中文 | 英文 token | 例子 | 必填 |
|---|---|---|---|---|---|
| 1 | **summary** | 图像总览(一句话) | image summary | "A solitary man stands on a rain-soaked Hong Kong rooftop at 3 AM, holding three poker chips" | ✅ |
| 2 | **subject** | 主体细节 | main subject | "weathered Asian man in late 40s, navy trench coat, slicked back hair, one chip pressed to his temple" | ✅ |
| 3 | **action** | 姿态 / 动作 | pose or action | "back-half turned to camera, gaze drifting down toward the chips, frozen mid-thought" | ✅ |
| 4 | **secondary** | 次要元素 | secondary elements | "three poker chips in clear focus, one dropping mid-air, blurred neon Chinese signs in background" | ✅(电影海报必填) |
| 5 | **setting** | 场景与背景 | setting & background | "rooftop edge of a Kowloon walkup, mid-1990s Hong Kong skyline, low ceiling of fog" | ✅ |
| 6 | **lighting** | 光照与氛围 | lighting & atmosphere | "color-temperature break: warm sodium 3200K key light on subject, deep sapphire-blue ambient (毕赣鬼蓝 reference), wet asphalt reflecting both" | ✅ |
| 7 | **framing** | 构图 / 取景 | framing & composition | "medium-wide shot, low angle from chest height, leading lines of building edges converge to subject, rule-of-thirds with chip in lower-third sweet spot, 1536×1024 aspect" | ✅(aspect 必须放最后) |

## 拼装规则

1. **7 个槽位按编号顺序串成一段**,中间用句号 + 空格分隔。
2. **每段单独成句**,不要嵌套。模型识别句号作为槽位边界。
3. **总长度** 250-450 token(英文)。超 500 会被截或质量下降。
4. **不要冗余**:槽位 5 已经说了"Kowloon 屋顶",槽位 6 不要再重复"在屋顶上";槽位 6 只讲光。
5. **形容词限量**:每个槽位 3-6 个形容词够了。一上来就 12 个形容词 = 模型选哪个都行 = 出图风格漂移。

## 中文 logline → 7 槽位的展开方法

**用户中文 brief**:
> "拍一张《筹码》的海报,毕赣 + PTA 风,赌徒在楼顶把三片筹码输出去,2:3 单页"

**展开步骤**(本 skill 在背后做):

**Step 1:抽取关键信息**
- 故事:筹码
- 类型:现代心理-赌徒
- 导演锚:毕赣 + PTA
- 关键动作:楼顶 + 三片筹码 + 输出去
- 比例:2:3

**Step 2:查 `genre-director-table` 拿 4 元组**
- palette:暖橙 + 鬼蓝 + 黑(毕赣) + sodium street lamp(PTA)
- lighting:color-temperature break(毕赣) + low-key 高反差(PTA)
- visual-anchor:筹码 + 楼顶 + 鬼蓝水洼倒影
- typography:condensed display gothic + bottom-centered

**Step 3:填 7 槽位**
1. summary: "A solitary middle-aged man stands at the edge of a Hong Kong rooftop at the moment he loses everything"
2. subject: "weathered Asian man in his late 40s, oversized navy trench coat, slicked-back hair, hollow expression"
3. action: "right hand opens, three poker chips fall in slow motion mid-frame, his gaze fixed forward not down"
4. secondary: "three falling chips catch a single sodium streetlight beam, one chip cracked, ash floating up from a half-burnt cigarette in his left hand"
5. setting: "rooftop ledge of a 1990s Kowloon walkup, distant neon signs in 中文 characters (Chinese characters) visible in soft background bokeh, low fog ceiling"
6. lighting: "color-temperature break — warm sodium 3200K rim-light on subject from camera-left, deep sapphire blue ambient fill (Bi Gan reference), wet asphalt reflecting both temperatures, deep shadows in the right third (Paul Thomas Anderson high-contrast reference)"
7. framing: "medium-wide cinematic shot, low angle from chest height, anamorphic 2.39:1 lens compression, subject in left third, falling chips on rule-of-thirds intersection, dead negative space top-right for poster title, 1024×1536 portrait 2:3 aspect"

**Step 4:加标题层(typography slot,见 `typography-rules.md`)**
> Bold title "筹码" rendered in condensed Chinese display gothic, all caps Latin subtitle "CHIPS" below, both positioned at the bottom-center safe zone

**Step 5:拼成最终 prompt**

```
A solitary middle-aged man stands at the edge of a Hong Kong rooftop at the moment he loses everything. Weathered Asian man in his late 40s, oversized navy trench coat, slicked-back hair, hollow expression. Right hand opens, three poker chips fall in slow motion mid-frame, his gaze fixed forward not down. Three falling chips catch a single sodium streetlight beam, one chip cracked, ash floating up from a half-burnt cigarette in his left hand. Rooftop ledge of a 1990s Kowloon walkup, distant neon Chinese-character signs visible in soft background bokeh, low fog ceiling. Color-temperature break — warm sodium 3200K rim-light on subject from camera-left, deep sapphire blue ambient fill, wet asphalt reflecting both temperatures, deep shadows in the right third. Medium-wide cinematic shot, low angle from chest height, anamorphic 2.39:1 lens compression, subject in left third, falling chips on rule-of-thirds intersection, dead negative space top-right for poster title. Bold title "筹码" rendered in condensed Chinese display gothic with all-caps Latin subtitle "CHIPS" below, both positioned at the bottom-center safe zone. 1024×1536 portrait 2:3 aspect.
```

454 token,完美在 250-500 区间。

## 常见错误(及修正)

| 错误 | 为什么不行 | 修正 |
|---|---|---|
| "make a movie poster" | 模型不知道什么电影什么时代什么风格 | 加 summary 槽位的完整 logline |
| "moody dark dramatic poster" | 形容词太抽象,模型乱猜 | 改成具体光照参数(`color-temperature break, sodium 3200K key`) |
| "with cool lighting" | 没说什么颜色温度什么方向 | `cool 4000K ambient from top-left, warm 3000K rim from bottom-right` |
| 把 aspect 放在 prompt 开头 | 模型先决定 framing,后构图,出图比例对但构图崩 | aspect **永远放最后** |
| 7 段全英文但夹杂个 "古装" | 模型对中文 token 在英文 prompt 里识别不稳 | 翻成 "wuxia historical Chinese" 或 "Ming dynasty period drama" |

## 速查(给模型自己看)

写电影海报 prompt **必须**有 7 段,**顺序固定**,**aspect 在末尾**。每段 30-80 token。形容词 3-6 个。
