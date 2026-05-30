---
placeholder_links: true
---

# 一稿四出(Aspect Adaptation)

> getimg.ai 的标志性 UX:同一个创意自动出 4 个交付件——单页 / banner / social / story。本 reference 解释怎么在 GPT-image-2 上实现。

## 四个标准比例

| 用途 | aspect | GPT-image-2 size 参数 | 备注 |
|---|---|---|---|
| **One-sheet 单页** | 2:3 portrait | `1024x1536` 或 `1536x1024` | 经典电影海报正式版式 |
| **Streaming banner** | 16:9 landscape | `1536x1024`(横) | Netflix / 院线 / KV 大图 |
| **Social square** | 1:1 | `1024x1024` | Instagram / Weibo / 朋友圈 |
| **Story / vertical** | 9:16 portrait | `1024x1536`(竖,近似) | TikTok / 抖音 / Stories |

⚠️ **GPT-image-2 暂不原生支持 9:16** — 用 `1024x1536` 出图后,**prompt 里加上 "mobile portrait composition, safe zone at top and bottom, subject vertically centered"** 让构图适配竖屏裁切。

## 串行 vs 并发

**默认串行**:GPT-image-2 单次调用约 15-30s,4 张串行 = 60-120s。

**为什么不并发**:apiyi 上游有 rate-limit 触发风险,并发 ≥ 3 时容易 429。如果用户着急,**最多并发 2**,Web app 已经做了。

## 4 张的 prompt 怎么改

**基础 prompt 不变**,只改 framing 槽位 + size 参数。

### 例:筹码

**基础 brief**:
- summary / subject / action / secondary / setting / lighting 槽位 1-6 全部不变
- 槽位 7(framing)按 4 个比例分别改

| 稿 | framing 槽位写法 | size |
|---|---|---|
| 2:3 单页 | `medium-wide cinematic shot, low angle from chest height, subject in left third, falling chips on rule-of-thirds intersection, dead negative space top-right for poster title, 1024×1536 portrait 2:3 aspect.` | `1024x1536` |
| 16:9 banner | `cinemascope wide shot, eye-level, subject in right third, environment occupies left two-thirds, plenty of horizontal sky for title overlay, 1536×1024 landscape 16:9 aspect.` | `1536x1024` |
| 1:1 social | `square framing, medium shot, subject centered, three falling chips spanning vertical midline, balanced negative space for both top title and bottom credit, 1024×1024 square aspect.` | `1024x1024` |
| 9:16 story | `vertical mobile portrait composition, subject vertically centered, environment cropped tight on both sides, safe zone at top and bottom for caption overlays, 1024×1536 portrait approximating 9:16 aspect.` | `1024x1536` |

注意:
- **核心元素**(主角 + 三片筹码 + 鬼蓝水洼)4 张都保留,**只换 framing**
- 不要在 banner 把主角放中间(横屏宽,主角在中间会很空);不要在 story 把主角放底(竖屏主角应该垂直居中或上 1/3)
- 1:1 是最容易出问题的——电影感构图多 anamorphic,1:1 强迫"裁掉两边"。建议给主体留 50-60% 高度,top/bottom 留出 20% 各

## 标题位置在 4 个稿里怎么变

| 稿 | 标题位置(写进 prompt) | 演职员表位置 |
|---|---|---|
| 2:3 单页 | `title at bottom-center safe zone (lower 12% of frame)` | `bottom credit band, last 6% of frame` |
| 16:9 banner | `title at left-third vertical band` 或 `title across the top-third horizontal band` | `bottom-right corner small block` |
| 1:1 social | `title at top-center or bottom-center, 1 line max` | `omit / move to caption` |
| 9:16 story | `title at top-third (above subject head)` | `omit / move to caption` |

## 一稿四出的执行步骤(本 skill)

```
1. 拿到基础 brief(用户给的或表单填的)
2. 拼基础 prompt(7 段式骨架,槽位 1-6 复用)
3. 串行生成 4 张:
   for aspect in [2:3, 16:9, 1:1, 9:16]:
     a. 槽位 7(framing)按上表替换
     b. 标题位置按上表替换(在 typography 子句里)
     c. size 参数按上表
     d. 调 vault-media generate_image
     e. 拿到 COS URL → 加入结果列表
4. 一次回复给用户 4 张图,清晰标注是哪稿
5. 全部追加进 图片URL.md,描述里标 [2:3 / 16:9 / 1:1 / 9:16]
```

## 用户可能想自定义的 aspect

允许。但只支持 GPT-image-2 原生:
- `1024x1024`(1:1)
- `1024x1536`(2:3)
- `1536x1024`(16:9 近似)
- `2048x2048`(高分辨率方稿)
- `3840x2160`(4K 16:9)

其他比例不行 → 出图后用 Photoshop / ffmpeg 裁切。

## 输出格式(一稿四出回复用户)

```markdown
**[story_title] · 一稿四出 · [genre × director_anchor]**

### 2:3 单页
![](URL1)

### 16:9 Banner
![](URL2)

### 1:1 Social
![](URL3)

### 9:16 Story
![](URL4)

四稿核心元素一致(主角 / 物体 / 光照),仅 framing 与标题位置不同。模型:GPT-image-2,各约 20s。

→ 已追加进 [[20_Members/{user}/attachments/图片URL]](4 行)
```
