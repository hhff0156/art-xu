# Vocal Direction · 演唱指引

> 同一段词配同一段曲,vocal direction 不同情绪可以差三档。
> 这份 reference 解决:换气放哪、力度怎么走、什么时候 belt、什么时候 head voice、melisma 放哪。

## 标注符号(本 skill 全局通用)

| 符号 | 含义 |
|---|---|
| `/` | 轻换气(快速,情绪连贯) |
| `//` | 深换气(明显停顿,情绪重置) |
| `p / mp / mf / f / ff` | 力度:极弱 / 中弱 / 中强 / 强 / 极强 |
| `[belt]` | 胸声硬冲(高位置 + 大音量) |
| `[head]` | 头声(高音区轻盈) |
| `[falsetto]` | 假声(虚化,情绪退) |
| `[mix]` | 混声(胸声 + 头声折中) |
| `[whisper]` | 气声 / 接近耳语 |
| `~` | 短延音 |
| `~~` | 长延 / melisma(一字多音) |
| **粗体** | 该字加演唱重音 |

例句:`[mix] 我 / 站在原 **地** ~ // [belt] 回头看那 **天** ~~ p`

## 换气点设计 3 原则

1. **换气优先放在句法停顿处**:逗号、句号、语义转折。换在"我看见你/笑了"是对的,换在"我看/见你笑了"是错的。
2. **歌曲速度决定换气密度**:慢歌(< 80 BPM)4-6 字一换;中速(90-120)8-12 字一换;快歌(> 120)按乐句换。
3. **关键句保留长气**:副歌核心句、bridge 重头戏,不在中间换气,让情绪推到底。

## 力度推进 4 种基本曲线

### 曲线 A · 阶梯上升(常见副歌)
```
verse:     mp ──────────  mp
pre-chorus:    mp ─ mf
chorus:                 ─ f ──── f
bridge:                          ff (peak)
final chorus: f → ff
```

### 曲线 B · 起伏波浪(叙事歌)
```
段段都有 mp → mf → mp 的小循环,整体不爬高,稳态推进。
适合 indie / folk / 民谣。
```

### 曲线 C · 反差冲击(rock / 后摇)
```
verse 极弱 p ─ chorus 突然 ff
没有 pre-chorus 过渡,靠强烈反差冲击。
```

### 曲线 D · 单调反向(实验 / drone)
```
全程一个力度,靠织体 / 情绪推进。
适合 lo-fi、shoegaze。
```

## Belt vs Head vs Mix 选择树

```
问题 1:这一句的最高音是?
  ├── 我音域中音区(A4 以下) → mix 或 chest (普通胸声)
  └── 高于 A4
      ├── 情绪要"刺出去 / 撕裂感" → [belt]
      ├── 情绪要"飘起来 / 释怀" → [head]
      └── 情绪要"虚化 / 内省" → [falsetto]

问题 2:这是副歌爆点还是 bridge 静音?
  ├── 副歌爆点:[belt] f → ff
  ├── Bridge 内省:[head] 或 [falsetto] mp → p
  └── Verse 平稳:[mix] mp

问题 3:连续高音多少句?
  ├── 一句:[belt] 可以
  ├── 两句以上:第二句务必降档到 [mix] 或 [head],避免嗓子撑爆
  └── 全段都高:考虑改旋律,人声不是堆料
```

## Melisma · 一字多音的 5 种用法

1. **情绪起来**:副歌"自由"两个字,「由」字带 melisma → 情绪上扬
2. **替换平淡**:本来直白下行结尾,加一个 melisma 拐弯 → 不土
3. **R&B 标志**:每句尾固定 melisma(Mariah / Whitney 风)
4. **东方花腔**:京剧 / 戏曲 / 中国风,关键字 melisma 是风格识别
5. **掩盖弱点**:某个字音色不合适,用 melisma 滑过去,转移注意力

**警告**:每首歌 melisma 数量上限大约 3-5 处。多了变炫技,听感累。

## 第二遍 / 第三遍重复时如何变化(避免 boring)

歌曲结构里副歌通常出现 2-3 次,每次必须有变化,否则听众疲劳。常用手法:

| 手法 | 操作 | 效果 |
|---|---|---|
| 加 ornament | 第 2 遍加 melisma / slide / vibrato | 情绪更投入 |
| 提八度 | 第 3 遍整段提高八度 | 高潮感 |
| 反差转换 | 第 2 遍突然 p / [falsetto] | "情绪退一步再冲" |
| 加和声 | 第 2 遍加 backing vocal | 厚度 |
| 改 melody | 第 3 遍局部改音(改 2-3 个音) | 新鲜感 |
| 减织体 | 第 2 遍乐器 drop(只剩 piano + vocal) | 突出 vocal |

## 输出模板

给一段词配 vocal direction 时,产出格式:

```
[第 1 遍 Chorus] f
[mix] 你说时间 / [belt] 会带走一切 //
[mix] 可它只 / [belt] 偷走了我的从前 ~ //

[第 2 遍 Chorus] mp → ff
[falsetto] p 你说时间 / [head] mf 会带走一切 //
[mix] 可它只 // [belt] ff 偷走了我的从 **前** ~~ //
```

> 第 2 遍故意从 falsetto 退一步再冲到 belt ff,反差最大化。

## 跟 music-composition 的协作

当 user 问整曲创作时:
1. **music-composition 给出旋律 contour**(范围 / 大跳 / 节奏切分)
2. **本 skill 配 vocal direction**(技术执行)
3. **本 skill 再回过头**确认 vocal direction 是否物理可行(连续高音、换气间隔、嗓子负荷)
4. 不可行就反馈给 music-composition 调整旋律

这是双向迭代,不是单向流水线。
