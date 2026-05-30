---
name: movie-poster-maker
description: Generate cinematic movie / TV / story posters via vault-media MCP (GPT-image-2 + Seedance 2.0). Use this skill WHENEVER the user wants to make a poster, key visual, 海报, 主视觉, 概念图, key art, one-sheet, teaser poster, streaming banner, social cut, or motion poster for any film / show / story / IP. Built on the Ideogram-derived 7-block prompt schema with a bilingual genre × director-anchor enum (covering 古装武侠 / 民国谍战 / 港风警匪 / 仙侠 / 现代都市 / 心理悬疑 / 黑色电影 / 公路片 + 王家卫 / 张艺谋 / 徐克 / 王晶 / 毕赣 / 是枝裕和 / 蔡明亮 / Nolan / Villeneuve / Aronofsky / Wes Anderson / Tarantino / Kurosawa etc.). Drives "one brief, four deliverables" (2:3 one-sheet + 16:9 banner + 1:1 social + 9:16 story). Includes 5 named motion-poster presets on top of Seedance image_to_video. Triggers include — Chinese: "做张海报 / 出张海报 / 海报 / 主视觉 / 概念图 / 一稿四出 / 运动海报 / 电影海报 / 剧海报 / key art / 给{故事}做张海报 / IDB 的{故事}主视觉" ; English: "movie poster" / "key art" / "one-sheet" / "key visual" / "motion poster" / "make a poster for ..." / "poster for the show". Do NOT use for: ordinary product mock-ups, ad creatives, logo / icon design, generic illustration. For pure logo / 字标 / 派系徽 use the vault-media MCP directly without this skill.
owner: marx
version: 0.1
license: MIT
placeholder_links: true
---

# Movie Poster Maker —— 电影/剧/故事海报生成

> 一个专注电影海报的 prompt 工坊。把"logline + 类型 + 导演锚 + 字体偏好"组装成 Ideogram 7 段式英文 prompt,喂给 vault-media MCP 的 GPT-image-2,出图;可选用 Seedance 2.0 加 5s 运动让它成为 motion poster。

## 适用 / 不适用

✅ **适合用本 skill**:
- 用户说"为 X 做张海报 / 给 X 出张主视觉 / 给 X 出张概念图"
- 用户在做 IDB / 银河遗纪 / 任意自己的 IP 的 key art / one-sheet / teaser
- 用户要"一稿四出"(2:3 单页 + 16:9 banner + 1:1 social + 9:16 竖屏)
- 用户要"运动海报"(静态海报 → 5s 微动循环)
- 用户给了 logline 但没头绪怎么写 prompt
- 用户给了一段 `视觉风格.md`,想"按这个调性"出海报

❌ **不适合**:
- 纯 logo / 派系徽 / 字标 / 图标设计(直接用 vault-media MCP `generate_image`,不需要本 skill 的导演锚和构图模板)
- 商品广告 / 平面广告 / 营销图(本 skill 偏电影感美学)
- AI 艺术风格自由探索(本 skill 强约束在"电影海报"语境)
- 海报后期(覆盖文字 / 调色 / 合成):让用户用 Photoshop / Affinity / Figma

## 核心哲学(三句话)

1. **7 段式骨架是工业标准**(Ideogram 3.0 + 优设 + Lettercrafted 收敛)。不要让用户自由写 prompt——他们写出来的 90% 缺少"光照"或"构图",出图就出不好。
2. **类型 × 导演锚 是中文 IP 的护城河**。英文向工具(Ideogram / getimg.ai / Civitai)对古装 / 民国 / 港风束手无策。我们用双语 enum 把 `张艺谋 / 徐克 / 毕赣 / 是枝裕和 / 伯格曼` 当一等公民锚定 token。
3. **GPT-image-2 文字渲染逼近 Ideogram**——但**只有按 Ideogram 文字规则喂 prompt** 才能稳渲。规则在 [[references/typography-rules]],雷打不动。

## 何时该读哪个 reference

读取顺序按用户问的话:

| 用户问 | 读哪个 reference |
|---|---|
| "怎么写海报 prompt" | [[references/7-block-schema]] |
| "古装 / 民国 / 港风 用哪个导演锚" | [[references/genre-director-table]] |
| "标题字体怎么放 / 怎么不出错字" | [[references/typography-rules]] |
| "一稿四出怎么做" | [[references/aspect-adaptation]] |
| "运动海报 / motion poster" | [[references/motion-poster-presets]] |
| "从 vault 笔记里拿调性" | [[references/vault-ip-binding]] |
| "我给你个 prompt 模板用" | [[assets/prompt-templates]] |

不要一次读所有 — 按需 lazy load。

## 典型工作流

### 场景 A:用户说"为 X 做张海报"(已有 logline)

```
1. 读 vault 找有没有 X 的视觉风格笔记
   Grep "视觉风格" + Glob "**/{X}**" → 如果有命中,Read 文件
2. 没有的话,问用户(或推断):
   - 故事 logline?
   - 类型?(去 references/genre-director-table 表选)
   - 导演锚?(去 references/genre-director-table 表选)
   - 主视觉对象?(那个让人记住故事的"物体崇拜级" — 筹码/跑鞋/箱子)
3. 按 references/7-block-schema 拼 prompt(中文 brief → 英文 prompt)
4. 按 references/typography-rules 加标题字段(引号 + all caps + 具名字体)
5. 调 vault-media MCP `generate_image`:
   - size: 1024x1024(方稿,最稳)或 1536x1024(2:3 单页接近)
   - quality: high
6. 拿到 COS URL → 回复 `![](URL)` 内联
7. 追加进 `20_Members/{当前用户}/attachments/图片URL.md` 登记表
   (按 CLAUDE.md §媒体工作流硬性规则;只登记"用户主动确认要留"的成品)
```

### 场景 B:用户说"一稿四出"

```
1-4. 同场景 A
5. 拼好基础 prompt 后,串行调 4 次 generate_image:
   - prompt 都加上 "Aspect ratio Y, optimized for [one-sheet|banner|social|story]"
   - size 选最接近的:
     · 2:3 one-sheet → 1024x1536(竖)
     · 16:9 banner → 1536x1024(横)
     · 1:1 social → 1024x1024
     · 9:16 story → 1024x1536(竖,同 2:3,但 prompt 提示 mobile portrait)
   注:GPT-image-2 暂不支持 9:16 原生比例,会落到 1024x1536 ≈ 2:3。
   user 想要真 9:16 — 后期裁切 / 让 web app 自动重新生成 prompt 加"mobile portrait composition, safe zone at top and bottom"
6. 四个 URL 都拿到 → 一次回复 ![](URL1)![](URL2)... ,讲清哪个是哪稿
7. 追加四行到登记表(描述里标 [2:3] / [16:9] 等)
```

### 场景 C:用户说"做运动海报"

```
1. 先确保有静态海报 URL(从画廊 / 用户提供 / 重新生成)
2. 用 references/motion-poster-presets 5 个预设之一 — 让用户选,或按调性推荐:
   - 心理悬疑 → 静止呼吸
   - 古装 / 武侠 → 烟雾粒子 或 光斑游移
   - 现代都市 → 轻推近
   - 终极 reveal → 镜头拉远
3. 调 vault-media MCP `image_to_video`:
   - image_base64: 静态海报压缩后的 base64(longest 640, JPEG q=60)
   - prompt: 该预设的固定英文 prompt
   - duration: 5
   - resolution: 480p
   - ratio: 2:3 或与原稿一致
4. 返回 `<video controls poster="原静态海报URL" src="新视频URL" width="640"></video>` 内联
5. 追加进 `视频URL.md` 登记表

⚠️ image_to_video 跨会话不要再加 poster=(CLAUDE.md §媒体工作流硬性规则) —— 同一对话内可以加,因为我们刚生成的就是源图
```

### 场景 D:用户给了一段 `视觉风格.md`

```
1. Read 那份 视觉风格.md
2. 抽取(用 LLM 自然语言理解,不是正则):
   - 导演锚(原文已写,如 "毕赣+PTA")
   - 色温链(原文已写,如 "暖橙→冷紫→鬼蓝→暖橙")
   - 物体崇拜对象(原文已写,如 "筹码 — 物体崇拜级")
   - 镜头语言偏好(原文已写,如 "禁止 VFX,实拍光线变化")
3. 按 references/vault-ip-binding 把这些 token 映射到 7 段式槽位
4. 后续同场景 A 的 step 3-7
```

## prompt 命名约定(本 skill 嘴里说的 prompt 是什么)

本 skill 提到 "prompt" 永远指**喂给 GPT-image-2 的最终英文 prompt**(因为 GPT-image-2 看英文更稳)。用户的中文输入永远要先翻成英文,再按 7 段式拼。

| 名字 | 含义 |
|---|---|
| **brief** | 用户的输入(中文 / 英文 / 混合,自由形式) |
| **slot** | 7 段式骨架的 7 个槽位(summary / subject / action / secondary / setting / lighting / framing) |
| **anchor** | 类型 × 导演 给出的 4 元组(palette / lighting / visual-anchor / typography) |
| **prompt** | 最终拼出来给 GPT-image-2 的英文文本 |

## 质量自检 checklist(每次生图前过一遍)

- [ ] 7 段式 7 个槽位都填了(没有"光照"槽空着,这会让出图变成"任意亮度")
- [ ] 类型 × 导演锚已选(没有"用户没指定就默认现代/电影感"——必须选一个)
- [ ] 主视觉对象已明确(没有"主体 = 主角的脸",至少要说"主角站在一个 X 旁边")
- [ ] 标题文本若要渲染:加引号 + 显式 case + 具名字体
- [ ] Aspect ratio 写在 prompt 最后,size 参数对应
- [ ] 全英文(因为 GPT-image-2 英文 prompt 更稳,中文 logline 在内部翻译)
- [ ] 总长度 < 500 token(超长会被截或质量下降)

## 输出格式(回复用户时)

```markdown
**[story_title] 海报 · [genre × director_anchor]**

![](COS_URL)

构图:[一句话总结你拼的 prompt]
模型:GPT-image-2

→ 已追加进 [[20_Members/{user}/attachments/图片URL]]
→ 如要一稿四出 / 改风格 / 加运动,告诉我
```

不要回复完整 7 段式 prompt(太长,污染对话)——除非用户明确说"看看 prompt"。

## 文件布局

```
movie-poster-maker/
├── SKILL.md                          # 本文件(模型读的入口)
├── LICENSE                           # MIT
├── references/                       # 按需 lazy load
│   ├── 7-block-schema.md             # Ideogram 7 段式 + 中英对照
│   ├── genre-director-table.md       # 双语 类型 × 导演 enum + 4 元组解析
│   ├── typography-rules.md           # GPT-image-2 文字渲染六规则
│   ├── aspect-adaptation.md          # 一稿四出(2:3 / 16:9 / 1:1 / 9:16)
│   ├── motion-poster-presets.md      # 5 个 Seedance 运动预设
│   └── vault-ip-binding.md           # 怎么读 视觉风格.md 自动填表
└── assets/
    └── prompt-templates.md           # 18 套现成 prompt 模板(每类型 × 导演组合一套)
```

## 与既有 skill / 工作流的关系

| 项目 | 关系 |
|---|---|
| `vault-media` MCP | 上游依赖。本 skill 是 MCP 的"高阶包装",不替代它 |
| CLAUDE.md §媒体工作流 | 本 skill **完全遵守**:URL 不下载本地、`![](url)` 内联、追加登记表、模型标注 |
| `claudian-media-mcp-setup` skill | 上游依赖。假设 MCP 已装好 |
| `poster-studio-web` skill(本套件 B 件) | 同套件 GUI 版。两者共享 references/ 的规则,B 件把它转成表单 UI |
| `video-studio-双件套` | 同档次。共享 vault-media MCP,本 skill 偏 poster,video-studio 偏视频内容 |
| `frontend-design` / `mercury-design` | 视觉设计语言(配色 / 调性)的来源 |

## 升级 / 改进

本 skill 是 v0.1,要改:
- 加新类型 / 导演锚 → 加 `references/genre-director-table.md` 的表
- 新运动预设 → 加 `references/motion-poster-presets.md`
- 全局规则变化 → 改 SKILL.md(治理类,走 CLAUDE.md §"治理类改动"流程)

## 谁可以改 / 谁可以提 PR

skill 本体(`.claude/skills/movie-poster-maker/`)按 vault CLAUDE.md §"治理类改动":AI 起草,人 review,人 merge。

## 相关

- vault CLAUDE.md §媒体工作流(硬性规则)
- [[01-top5调研报告]] —— 调研依据
- [[00-总体设计]] —— 套件全貌
- `poster-studio-web` —— GUI 版
- `video-studio-双件套` —— 同套件 video 件,可拿运动海报 idea
