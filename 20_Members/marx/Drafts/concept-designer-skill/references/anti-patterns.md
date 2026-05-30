---
placeholder_links: true
---

# Concept Designer Anti-Pattern 清单 — 什么会让你的图塌成 generic AI slop

> 这是负面清单。每次出图前 / 出图后,对照这条清单。**任何一条 hit 都视为不合格**。
> 灵感来自 `frontend-design` skill 的 anti-slop 列表 + `awesome-claude-design` 的 fingerprint 目录 + 40k 反模式调研。

---

## 1. 通用 AI slop 指纹(任何风格都不能 hit)

❌ **purple gradients on white backgrounds** — 默认 AI 美学
❌ **cyan/magenta neon over-saturation** — Stable Diffusion 默认调
❌ **chromatic aberration polish** — ArtStation 流量陷阱
❌ **bokeh-and-neon "cyberpunk" generic**
❌ **smooth airbrushed faces with anime-style large eyes**
❌ **everyone is conventionally attractive and 25-30 years old**
❌ **每张图都是 "1girl standing in cyberpunk city"** — 默认 SD prompt 残留
❌ **soft pastel + glow + sparkles** — 默认 Midjourney 美化
❌ **3-column hero grid in any rendered "UI" element**
❌ **teal accent #16d5e6** — Linear / 现代 SaaS 默认色

## 2. Grimdark / 40k 反模式(本 skill 主战场)

❌ **干净 / 光滑 / 全新 armor** — 40k armor 是千年风化的;Star Wars 是 clean,我们不是
❌ **现代军事写实(Call of Duty / Battlefield 2042)** — 战术装备会把图推到"操作员 with sci-fi gun"
❌ **对称居中 hero 姿势** — 40k 是哥特,垂直 + 不对称;对称读 Star Trek
❌ **动漫 / 萌系比例** — Marine 是 8 英尺巨块,不是少年
❌ **明亮饱和日光 + 蓝天** — 40k 在黄昏 / 虚空夜 / 烛光,不是 high noon
❌ **没有派系图腾的通用剑士** — 不能从盔甲/旗帜/印封识别派系 = 不是 40k
❌ **无背景或抠图白底** — 40k 必须有教堂 / 工业 / 战壕环境
❌ **可读现代英文字母 in armor** — 应该是 High Gothic 伪拉丁或派系符文
❌ **塑料 miniature on display stand** — 我们要的是世界,不是产品照
❌ **骷髅太少** — 40k 视觉密度的骷髅大概是直觉的 **2-3 倍**
❌ **整张图一种饱和色** — 必须有明暗分布、warm-cool 对比
❌ **过度对称的火焰 / 闪电 / 能量光** — Midjourney 默认花花圈圈

## 3. Mnemosyne 专属反模式

❌ **直接画地球** —— 摇篮纪之后地球绝迹
❌ **画明显西方天主教教堂(纯哥特)** —— Mnemosyne 是 **中西混合**,要有楚汉元素
❌ **画双头鹰 aquila** —— 那是 40k Imperium 的;Mnemosyne 用断翼凤 / 龙 / 偏刻环
❌ **任何"善意宇宙"暗示**(微笑救世主 / 圣光救赎)—— 违反"宇宙满是牙齿"底色
❌ **后人类 / 纯粹意识 / 飞升到不再是人** —— 分形可,变质不行
❌ **明确画出"回望者"** —— 只能暗示,不能确指
❌ **写明熵烬诸神的根本目的** —— 显形 OK,目的留白

## 4. Prompt 层反模式(skill 写 prompt 时自检)

❌ **白话长句没逗号分隔** — 模型把白话当低权重上下文,不是 token
❌ **20+ quality tags 堆一起** — `masterpiece, ultra-detailed, 4k, 8k, photorealistic, hyperrealistic, best quality, professional` → 这种堆叠 GPT-image-2 会反过来稀释
❌ **直接喂商标词 to GPT-image-2** — `Warhammer 40k` / `Space Marine` / `John Blanche` 会被 reject
❌ **完全省略 negative prompt** — 没有 negative = 模型默认走 AI slop
❌ **没有 medium 槽** — 模型不知道你要 oil painting 还是 photo,会乱
❌ **没有 lighting 槽** — 永远要明说光照(没说默认就是 flat AI lighting)
❌ **artist references 堆 5+ 个** — 多了互相抵消,选 2-3 个最关键的
❌ **forget aspect ratio** — 没说就默认 1024x1024 方图,grimdark 多数要 portrait 或 wide

## 5. Pipeline 反模式(整个流程层)

❌ **跳过 philosophy.md 直接出图** — 没有命名美学就是平庸输出的 root cause
❌ **single-shot 一次出 final** — skill 必拒;最少 3 stage(reference → blockout → polish)
❌ **silhouette 没过就进 detail** — silhouette 不行,后面都白搞
❌ **不用 edit_image,每次新出图** — 浪费,而且 composition 会漂
❌ **不记录 prompt / 不存历史** — 跑了 20 张你忘了哪张哪个 prompt,无法迭代
❌ **不把 URL 登记到 attachments** — 违反 vault CLAUDE.md 媒体工作流规则

## 6. 自检 checklist(每张图出完后)

复用 `mercury-design` skill 的 "10 条全打勾才算" 模式:

- [ ] 出图前**写**了 philosophy.md 吗?
- [ ] 商标词都被翻译成描述了吗?
- [ ] 8 槽 prompt 都填了吗?
- [ ] negative prompt 至少 6 个通用 anti-tag?
- [ ] 派系图腾密度够吗(至少 3 个 visible icons)?
- [ ] 是 low-key chiaroscuro 还是 flat lighting?
- [ ] 有 warm + cool 对比吗?
- [ ] 装甲是 weathered + edge-chipped 吗?(不是 polished plastic)
- [ ] 环境有 cathedral / industrial / battlefield 尺度吗?
- [ ] 图里没有可读英文字母 in armor?
- [ ] 配色饱和度 ≤ Zorn 调色板水平?
- [ ] 整张图的 silhouette 是否远距可读?
- [ ] 是否避开了第 1-5 节列出的所有 anti-pattern?
- [ ] 是否登记了 URL + prompt 到 attachments?

**13 条全打勾**才算合格。否则**回 pipeline 上一步**,不要 ship。

---

## 7. 二级检查 — "如果别人不知道这是 AI 出的会怎么评?"

最后一关:**假装你是 Adrian Smith 这种级别的概念设计师在看你的图**,问自己:

1. 这张图的**第一秒 read** 是什么?有没有立刻成立?
2. 如果我给 ArtStation 上传,会不会被一眼看出是 AI slop?
3. 这张图能登 Black Library 封面吗?(还是只能在 Pinterest 凑数)
4. 一个**忠实粉丝**看完这张图,会不会说"这不是 40k / 不是 Mnemosyne"?
5. 这张图有没有**记忆点**——下周还能记得是哪张吗?

任何一条答 No → 不合格。回 pipeline。
