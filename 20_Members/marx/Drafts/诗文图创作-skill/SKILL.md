---
name: 诗文图创作
description: >-
  把"文字/诗 + 图"合成为一张题字成图（题画诗、字幕图、信息图题跋、水印落款）的全流程 skill。
  核心:用 Pillow 把**精确文字（尤其中文）**合成到底图上——字 100% 准、像素级可控、**零乱码、零重画漂移**——
  而不是用 edit_image（GPT-image-2 渲染中文必乱码,且"加元素"会把整张图重画漂移）。
  支持竖排古制题画诗（题 + 正文 + 落款 + 朱文印 + 轻墨晕）与横排字幕;毛笔字体
  （Ma Shan Zheng 楷 / Zhi Mang Xing 行,OFL 免费、脚本按需下载）+ 宋体兜底;跨平台（Python+Pillow）。
  可选:先用 vault-media generate_image 生底图,合成后用 upload_image 上 COS。
  触发:用户说"题首诗到图上 / 给这张图题字 / 做张题画诗 / 古诗配图 / 在图上加诗 / 图上写字 /
  题跋 / 落款 / 诗配画 / 把诗放到留白处 / poem on image / inscribe text on image"等。
  不适用:纯生图无文字（直接 vault-media generate_image）;要文字"长进笔墨"且能接受整张重画
  （那才考虑 edit_image）;复杂多图层海报（用 movie-poster-maker / frontend-design）。
owner: marx
version: 0.1
license: MIT
placeholder_links: true
---

# 诗文图创作 —— 文字/诗 × 图 的合成工坊

> 一句话:把**精确文字(尤其中文)**用 Pillow 合成到图上——字 100% 准、像素级可控、**零乱码、零重画漂移**。这是 edit_image(GPT-image-2)做不到的:它渲染中文必乱码,且"加元素"会整张重画。

## 适用 / 不适用

✅ **适合**:
- "帮我把这首诗题到这张图上 / 给这张画题字 / 做张题画诗 / 古诗配画"
- "在图的留白处加几行字 / 加个落款 / 盖个章"
- "给截图/海报底图加一句标语/字幕"(精确文字)
- 要中文(古诗、对联、标题)出现在图上且**字必须正确**

❌ **不适合**:
- 纯生成图、不要文字 → 直接 vault-media `generate_image`
- 想要文字"用毛笔笔触长进画里"且能接受**整张重画**(可能换掉构图)→ 那才用 `edit_image`
- 复杂多图层商业海报排版 → `movie-poster-maker` / `frontend-design`

## 核心铁律(踩过的坑,务必遵守)

1. **中文/精确文字 → Pillow,绝不用 edit_image。** GPT-image-2 渲染整首中文诗几乎必乱码、出错字。矢量字体合成才能 100% 准。
2. **"在原图上加元素" → edit_image 不是局部叠加,它是 image-to-image 整张重画**,会顺手改掉人物/构图/笔触,给你一张*不同的*图。要加写意元素(如白鹭)→ 用 Pillow 画简笔,或明确告知用户"会重画、可能漂移"再用 edit_image。
3. **任何走 MCP 的 base64 调用,先压缩**:最长边 ≤768(图生视频)/≤1024,JPEG q55–60,控制在 ~1MB 内——否则 nginx 413 + 连接超时(这是 edit_image 老卡死的根因)。
4. **题画诗版式**:竖排、列序**右→左**、题(标题)→ 正文各句一列 → 落款 → 朱文小印;**古制去标点**(每句只留字)。
5. **字体**:古风用毛笔字——`mashanzheng`(马善政楷,庄重)或 `zhimangxing`(志莽行,洒脱);系统通常**没有楷体**,但有**宋体**(`songti`)可兜底。脚本会按需从 Google Fonts(OFL)下载毛笔字到本地缓存。
6. **轻墨晕**:把文字层做一份高斯模糊副本、降透明度垫在底下,模拟"墨入宣纸",显著提升原生感(脚本 `ink_bleed` 默认开)。
7. **构图**:动手前先 `Read` 原图——找最大留白、避开主体与已有印章、让题字与主体形成**对角平衡**。
8. **跨平台**(CLAUDE.md §5.x):脚本只用 Python 3 + Pillow,无 mac-only 命令;字体在 mac/Windows/Linux 字体目录里搜索,带 fallback + 占位符,绝不硬编码 `/Users/...`。

## 全流程(自然语言 → 成图)

**Step 1 · 厘清输入(必要时一句话问清)**
- 有没有底图?(有:给路径或 COS URL;无:要不要我用 `generate_image` 生一张?)
- 题什么字?(用户给文案 / 让我写一首——写诗时遵循体裁:七绝 7×4、五绝 5×4 等)
- 风格?(古风题画诗 / 现代横排字幕)

**Step 2 · 底图**
- 无底图 → `vault-media generate_image`,prompt 里强调**"上方/一侧大面积留白"**(给题字留地方),古风走"宋代文人画/水墨写意/暖色宣纸"。
- 拿到 COS URL → 下载到本地临时文件(供 Pillow 读)。
- 已有本地图 → 直接用。

**Step 3 · 文字** 写诗或取用户文案。去掉句末标点(题画诗惯例)。落款可用干支纪年(如 2026=丙午)+ 节气/月令。

**Step 4 · 找留白、定参数** `Read` 底图,目测留白区,确定 `block.right_x / top_y / col_gap / char_step / *_size`(见 references)。

**Step 5 · 跑脚本** 写 `cfg.json` → `python scripts/compose_text_image.py --config cfg.json`。

**Step 6 · 查看 + 微调** `Read` 输出图;不满意就改 `cfg.json` 里的位置/字号/字体重跑(秒级、确定、可复现)。

**Step 7 · 存档 + 登记** 存到 `20_Members/{当前用户}/attachments/`;按媒体规则登记进 `…/attachments/图片URL.md`(模型一栏写"本地 Pillow 合成")。
- **可选上 COS**:`upload_image` 工具落地后(见 `20_Members/marx/Drafts/提案-vault-media-upload_image工具-…`),读图→base64→`upload_image`→COS URL,既字准又合规。

## 脚本

```
python scripts/compose_text_image.py --config cfg.json [--out out.png]
```
- 纯 Python 3 + Pillow(`pip install Pillow`)。
- 字体:`font` 填绝对路径,或关键词 `mashanzheng/zhimangxing/songti/kaiti/heiti`;关键词会先查系统、再(毛笔字)自动下载到 `~/.cache/shiwentu-fonts/`,最后兜底任意 CJK 字体。
- 配置字段全表 + 版式细节 + 可直接套用的「芒种题画诗」样例 → 读 **[[references/layout-conventions]]**。

## 与其他工具的关系
| 需求 | 用什么 |
|---|---|
| 生底图(无文字) | vault-media `generate_image` |
| 把成品图上 COS | `upload_image`(提案中,落地后) |
| 复杂电影/剧海报 | `movie-poster-maker` |
| 通用前端/网页视觉 | `frontend-design` |
| 后期调色/PS 级合成 | 让用户用 Photoshop/Affinity |
