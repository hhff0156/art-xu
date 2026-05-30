---
placeholder_links: true
---

# 版式细则 · 配置全表 · 字体指南

> 本文件按需读取(lazy load):要写 `cfg.json`、调版式、选字体时再看。

## 1. config.json 全字段

```json
{
  "src": "/abs/or/relative/底图.png",      // 必填:底图路径
  "out": "/abs/or/relative/成图.png",      // 必填:输出路径(也可用 --out 覆盖)
  "orientation": "vertical",               // vertical(题画诗,默认) | horizontal(横排字幕)
  "title": "芒种",                          // 标题列(可空)
  "lines": ["绿野平铺接远天","芒种时节雨如烟","一声布谷催农急","白鹭斜飞过暮田"],
  "signature": "丙午芒种",                  // 落款(可空)
  "seal": "芒",                             // 朱文印里的字(取首字,可空)
  "font": "mashanzheng",                   // 路径 或 关键词:mashanzheng/zhimangxing/songti/kaiti/heiti
  "ink": [38,34,30],                        // 墨色 RGB(暖近黑)
  "seal_color": [170,54,44],                // 朱红 RGB
  "ink_bleed": true,                        // 轻墨晕(模拟墨入宣纸)
  "bleed_radius": 1.6,                      // 墨晕模糊半径
  "bleed_alpha": 0.45,                      // 墨晕透明度
  "block": {                                // 题字块定位
    "right_x": 872,                         // [竖排] 最右列(标题列)的 x 中心
    "top_y": 100,                           // 首字 y 中心
    "col_gap": 58,                          // 列间距(往左递减)
    "char_step": 44,                        // 字间竖向步距
    "title_size": 48,
    "body_size": 42,
    "sig_size": 24,
    "left_x": 80,                           // [横排] 起始 x
    "line_step": 63                         // [横排] 行距
  }
}
```

不写的字段都有默认值;`block` 不写则按图宽高比例自动放在右上(`right_x≈0.85W, top_y≈0.10H`)。

## 2. 题画诗版式铁律(竖排)

- **列序右→左**:最右是标题列,往左依次是正文各句(每句一列),再往左是落款列,落款下方盖朱文印。
- **古制去标点**:每句只留字,不要逗号句号。
- **标题短、顶部对齐**:标题字号略大(`title_size`),只占两三字,顶端起。
- **落款**:字号最小(`sig_size`),起点比正文略低(脚本自动下移 `0.7*char_step`)。常用「干支纪年 + 节气/月令」,如 2026=**丙午**年 → `丙午芒种`、`丙午仲夏`。
- **朱文印**:红色描边方框 + 框内红字(取 `seal` 首字)。一张画通常一两枚印足矣;若底图已有作者印,题诗印要小、不抢。

## 3. 构图:题字放哪

1. 先 `Read` 底图,找**最大留白**(山水画常在天空/上方)。
2. **避开主体与已有印章**。
3. 让题字与主体**对角平衡**:主体在左下 → 题字放右上;主体在右 → 题字放左上。
4. 竖排块高度 ≈ `char_step × 最长句字数`,确认底部不压到远山/主体——压到就调小 `top_y` 或 `char_step`。

## 4. 字体指南

| 关键词 | 字体 | 气质 | 来源 |
|---|---|---|---|
| `mashanzheng` | 马善政毛笔楷书 | 庄重、清晰,题画诗首选 | OFL,脚本自动下载 |
| `zhimangxing` | 志莽行书 | 洒脱、连笔,更艺术 | OFL,脚本自动下载 |
| `songti` | 宋体/STSong/SimSun/Noto Serif CJK | 印刷衬线,端正,无毛笔字时兜底 | 系统自带 |
| `kaiti` | 楷体(若系统有) | 楷书印刷体 | mac 默认常无,Windows 有 simkai |
| `heiti` | 黑体/苹方/微软雅黑/Noto Sans | 现代无衬线,适合横排字幕 | 系统自带 |

- **古风题画诗** → `mashanzheng`(稳)或 `zhimangxing`(野)。
- **现代字幕/标语** → `heiti`。
- 脚本找不到关键词字体时:先查系统 → 再(毛笔字)在线下载到 `~/.cache/shiwentu-fonts/` → 最后兜底任意 CJK 字体并打印警告。
- 想用自带字体:`font` 直接填 `.ttf/.ttc/.otf` 绝对路径。

## 5. 轻墨晕原理

文字层做一份高斯模糊副本(`bleed_radius`)、降透明度(`bleed_alpha`)垫在清晰字层下方 → 字缘出现柔和墨晕,像墨渗进宣纸。`ink_bleed:false` 可关(现代字幕通常关)。

## 6. 可直接套用的样例:芒种题画诗

底图为 1024×1024 古风水墨(人物在左下、远山在右、上方大留白、右下已有作者印):

```json
{
  "src": "原图.png",
  "out": "芒种题画诗.png",
  "orientation": "vertical",
  "title": "芒种",
  "lines": ["绿野平铺接远天", "芒种时节雨如烟", "一声布谷催农急", "白鹭斜飞过暮田"],
  "signature": "丙午芒种",
  "seal": "芒",
  "font": "mashanzheng",
  "ink": [38, 34, 30],
  "seal_color": [170, 54, 44],
  "ink_bleed": true,
  "block": { "right_x": 872, "top_y": 100, "col_gap": 58, "char_step": 44,
             "title_size": 48, "body_size": 42, "sig_size": 24 }
}
```

题字落在**右上留白**,与左下人物对角平衡,底部不压远山。改字号/位置只动 `block`,秒级重出。

## 7. 横排字幕样例

```json
{
  "src": "底图.png", "out": "字幕图.png",
  "orientation": "horizontal",
  "title": "标题一行", "lines": ["副标题或一句话标语"],
  "font": "heiti", "ink": [20,20,20], "ink_bleed": false,
  "block": { "left_x": 80, "top_y": 60, "title_size": 64, "body_size": 36, "line_step": 56 }
}
```
