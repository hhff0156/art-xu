---
tags: [lesson, image-generation, vault-media, mcp, pil, workflow]
created: 2026-05-27
scope: project
source: 银河遗纪 IP Logo 视觉资产库批次② 派系图标生成
status: active
---

# 视觉创意级图片生成必须走 vault-media MCP · 不能用 PIL 代偿

**触发场景**：用户让我"生成 6 个派系图标 / 5 个纪元章印 / 一套人物头像 / 一组场景插画 / 任何**全新的视觉创意内容**"。

**核心教训**：图片任务分两类，**清晰分流**：

| 类型 | 走什么 | 例子 |
|---|---|---|
| **视觉创意生成**（从 0 到 1 画新内容） | **必须** vault-media MCP `generate_image` / `edit_image` | 派系图标、纪元章印、角色立绘、概念插画 |
| **已有视觉资产的二次合成** | PIL（本地）即可 | 加字标、贴边框、上颜色蒙版、做尺寸归一化、字标锁定版 |

---

## Do（每次做创意级图片时必做）

1. **先判断任务性质**——是「无中生有」还是「在已有图上改」？
   - 无中生有 → MCP
   - 已有图修改 → PIL 合成 OK，但**不要碰图标本体的像素**，只在 canvas 外围加内容

2. **MCP prompt 必须显式约束画布占比**——GPT-image-2 默认会让 icon 飘在大片黑色里，prompt 里写死："The icon MUST FILL approximately 75-85 PERCENT of the canvas — no excessive negative space, no tiny logo floating in a sea of black."

3. **颜色描述用语言 + hex 双保险**——只给 hex 不够，要补：
   - "platinum white-gold — pale silvery off-white with very subtle warm hint, NOT yellow, NOT mustard, NOT saturated gold — think polished platinum metal"
   - GPT-image-2 对 hex 的 fidelity 一般，文字描述兜底

4. **批量生成统一风格用 COMMON_STYLE 模板**——头部固定一段 base style 字符串拼到每个 prompt 前面，确保 6 张图视觉一致：
   ```
   "Minimalist heraldic faction insignia, Warhammer 40K chapter icon style. "
   "SINGLE bold flat silhouette CENTERED on pure pitch-black background. "
   "NO fine details, NO scales, NO texture, NO gradient, NO outline. "
   "Flat vector style, sharp edges. "
   ```

5. **失败立即回炉同样走 MCP**——某张不合格不要心疼 API 调用，改 prompt 重生。**不要试图用 PIL"修复"创意问题**（比如发现 icon 太小，**不能**用 PIL 放大——会失真；要 prompt 加 "fill 80%" 重画）。

---

## Don't（这些动作要避免）

- **不要用 PIL `ImageDraw.ellipse / rectangle / polygon` 画图标**——几何形状画出来呆板没笔触，没有 GPT-image-2 训练出的 heraldic 视觉权重。早期我考虑过"PIL 画一个菱形 + 一条线就行嘛"——错的。
- **不要为了"省时间 / 省 API token"跳过 MCP**——视觉质量是 IP 的根基，省那几分钟和几分钱不值得。
- **不要把 MCP 重画 + PIL 合成混为一谈**——MCP 重画 = 重新生成 = 原图被破坏；PIL 合成 = 在 canvas 上加东西 = 原图保留。两者性质完全不同。批次① 字标锁定的失误就是误把"重画一遍带字标"当成"在原图旁边贴字标"。
- **不要对一张已生成的图反复跑 MCP 期待小修小补**——MCP 每次都会重画整张，构图会变。要么接受重画整张的代价，要么用 PIL 改 canvas 外围（不动 icon 本体）。

---

## 错误反例（本次踩过的坑）

### 反例 1：用 MCP 试图重画 + 加字标（批次① 第一稿）

**错误做法**：让 MCP `generate_image` 给一个 prompt 是「把这只凤凰画在左边，右边加 MNEMOSYNE 字标」——结果 GPT-image-2 把凤凰也重画了一遍，丢失了早上定稿的精确形状。

**正确做法**：MCP 只用于 0→1 生成；字标锁定版用 PIL 把已有凤凰 PNG 当 source，pixel 级保留，只在 canvas 上加字标。详见 `lockup_compose_v3.py`。

### 反例 2：考虑过用 PIL 画派系图标（批次② 决策点）

**当时想**：六大派系图标很简单（齿轮、菱形、3 圆），PIL 几何函数就能画，省 API。

**为什么错**：PIL 画的几何形状缺少 heraldic 视觉权重——线条粗细变化、负空间张力、收边处理都不到位。同样是 8 齿齿轮，MCP 画出来有「教权感」，PIL 画出来像 PowerPoint clip-art。

**正确做法**：批次② 派系图标全部走 MCP `generate_image`，仅在出图不合格时（icon 占比小、颜色偏）改 prompt 重画，**不用 PIL 后处理"修"创意问题**。

### 反例 3：对偏色直接想用 HSV shift（差点踩的坑）

**当时想**：纯能神使生成出来颜色偏黄不像白金，PIL HSV shift 一下就好。

**为什么错**：HSV shift 是局部颜色调整，破坏图标的视觉一致性；且本质上是在修 prompt 不对引起的问题，应该回到源头改 prompt（加文字描述+换 hex）。

**正确做法**：用户选「方案 C」——MCP 重做。

---

## 一句话总结

**"创意像素 = MCP；外围合成 = PIL；颜色微调 = 改 prompt 重画"。三者绝不互相替代。**

---

## 相关资产

- 银河遗纪 Logo 视觉资产库：[[2-领域 Areas/Mnemosyne银河遗纪-IP/素材/银河遗纪-Logo-视觉资产库.md]]
- 批次② 派系图标生成脚本：`/tmp/vm_gen_batch2.py`
- 批次② 重做（吸取本 lesson）：`/tmp/vm_gen_batch2_redo.py`
- 字标锁定 PIL 合成脚本（正面案例）：`/tmp/lockup_compose.py` / `lockup_compose_v3.py`
