---
placeholder_links: true
---

# 海报字体渲染六规则(GPT-image-2 适配版)

> Ideogram 文档的原话改写,并在 vault 实战中验证 GPT-image-2 完全吃这套。

## 六条铁律

### 1. 把要渲染的文字用英文引号括起来,放在 prompt 段首

```
✅ Bold title "筹码" rendered ...
✅ "BURNING DAYLIGHT" written across ...
❌ A poster with "筹码" 标题 written in 楷书   ← 中英混排,模型识别引号外内容会模糊
❌ Title 筹码 in cinematic font              ← 没引号,模型可能不认为这是要渲染的字
```

### 2. 显式 case

```
✅ all-caps Latin subtitle "CHIPS"
✅ title-case Chinese phrase "筹码"
✅ mixed-case credit block "Directed by Bi Gan"
```

模型不会自己猜你想要 ALL CAPS 还是 Title Case。每个标题都标注。

### 3. 锚定**具名字体风格**(不要泛词)

| ❌ 不要写 | ✅ 应该写 |
|---|---|
| modern font | Bauhaus geometric sans / Futura |
| classy font | 1970s slab serif / Cooper Black / Trajan |
| cinematic title | brutalist condensed bold display / Bebas Neue |
| handwritten | Wong Kar-wai-style hand-drawn slab |
| Chinese font | classical Kaiti / Song script vertical / Tao Bao display gothic |
| elegant serif | Didot didone hairline serif |

具名字体风格 = 模型在训练集里见过的真实字体 → 渲染稳定。

### 4. Aspect ratio 永远放在 prompt 末尾

模型按顺序读 prompt 决定画面认知。Aspect ratio 早,模型先决定 framing,后构图,出图比例对但构图崩。

```
✅ ...subject in left third, falling chips on rule-of-thirds intersection. 1024×1536 portrait 2:3 aspect.
❌ Aspect ratio 1024×1536. A solitary middle-aged man stands...   ← framing 先决定,构图就崩
```

### 5. **明示文字位置 + 留白区**

```
✅ Bold title "筹码" positioned at the bottom-center safe zone, top-right negative space reserved for credit block
✅ "CHIPS" written across the top-third banner area, character figure occupies the lower two-thirds
```

不说位置 = 模型可能把标题贴在主角脸上。

### 6. **一个主体 · 一种字体风格 · 一个排版规则 · 一个约束**

```
✅ Bold title "筹码" rendered in condensed Chinese display gothic, all-caps Latin subtitle "CHIPS" below in matching weight, both positioned at the bottom-center safe zone
❌ Bold title "筹码" in Kaiti, with "CHIPS" in Bebas Neue, plus tagline "你赢了吗" in Wong Kar-wai cursive, all positioned somewhere ← 三种字体一起,排版会乱
```

如果真要多字体(电影海报常见情况),**按层级分句**:
```
1. 标题层:Bold title "筹码" in condensed Chinese display gothic, bottom-center.
2. Latin 副层:Below the title, smaller all-caps Latin "CHIPS" in matching weight.
3. 演员表层:Top-right corner, three lines of small clean sans-serif credit block "STARRING / DIRECTED / PRODUCED BY ...".
```

## 几个常见的"想渲染但渲不出来"情况

| 现象 | 原因 | 修正 |
|---|---|---|
| 渲染的中文字是"乱码繁体" | GPT-image-2 中文识别比 Ideogram 弱半档,生僻字 / 异体字 / 简繁混 都容易错 | 1) 用常见字 2) 同时附 Latin 转写让模型有第二个 anchor 3) 接受少量错字,用 Photoshop 后期 |
| 标题字大小不对(太小/太大) | 没说占多少比例 | 加 "title occupies 8% of frame height" |
| 标题字位置不对 | 没指定位置 | 加 "positioned at X-Y safe zone" |
| 显示是渲染了但字体错 | 字体名太泛(modern, classy) | 用具名字体风格(参考上表) |
| 长 tagline 渲染像乱码 | 字越多越错 | 短句 + 拆行,或者只渲染标题,tagline 用 Photoshop 后期 |

## 中文标题的特殊处理

GPT-image-2 对中文渲染**单字 1-4 字最稳**。建议:

- **3-4 字电影标题**:稳。例:"筹码"(2 字)、"刺客信条"(4 字)
- **5-6 字电影标题**:可控。加引号 + 标注 "Chinese title 6 characters horizontal layout"
- **超过 8 字标题**:建议拆主副,例 "主标:夜的尽头 + 副标:THE END OF NIGHT"

## tagline / 副标的最佳实践

| 长度 | 怎么写 |
|---|---|
| 1-5 字 / 1-10 char Latin | 跟标题一起渲染,做 typographic 强对比 |
| 6-12 字 / 11-30 char Latin | 单独一行,小号,top-center 或 bottom-center |
| > 12 字 | 不要在生图里渲染。让 Photoshop 后期加 |

## 演职员表(credit block)

电影海报底部"演员 / 导演 / 制作" 那条小字 — **永远不要让 AI 渲染真实姓名**(姓名会乱码 + 拼错 + 错位)。生图时只占位:

```
✅ Bottom-third reserved as a horizontal credit block area (small clean sans-serif text), to be filled in post
❌ At the bottom: "STARRING ZHANG ZIYI, TONY LEUNG, DIRECTED BY WONG KAR-WAI"   ← 实名一定会错
```

留位置,Photoshop 后期填字。

## 字体推荐(按导演锚)

| 导演锚 | 推荐字体 / 风格(写进 prompt) |
|---|---|
| 王家卫 | hand-drawn slab serif / 港式衬线 / 错位排版 |
| 张艺谋 | bold condensed display / 巨幅毛笔 / 大字压顶 |
| 徐克 | classical Kaiti vertical / 武侠书法 |
| 王晶 | gold-edged display gothic / 港式金边粗黑 |
| 毕赣 | condensed display gothic / 现代极简 |
| 是枝裕和 | small clean serif / 日式克制 |
| 蔡明亮 | minimal sans-serif / 静默 |
| 伯格曼 | brutalist condensed bold / 神学审视 |
| 王晶 / 杜琪峰 | gold-edged extruded display |
| Villeneuve / Nolan | brutalist condensed bold / Bebas Neue family |
| Wes Anderson | symmetric condensed serif / Futura / 居中对齐 |
| Tarantino | grindhouse display / 复古立体描边 |
| Kurosawa | brush-stroke Kanji / 隶书 |

直接拼进 7 段式的 `typography` 子句。
