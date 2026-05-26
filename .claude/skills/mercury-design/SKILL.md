---
name: mercury-design
description: 按照 Mercury Bank 的设计语言构建账户/财务/dashboard 类界面。适用于 DNS_fast 项目的 /vendors、/transactions、/accounts 等页面。触发条件：用户提到「按 Mercury 风格」「重做 vendors 页」「mercury 风」「按银行控制台风格」「warm minimal 风」时使用。
---

# Mercury Design Language — DNS_fast 专用

> 这是 Mercury Bank 视觉系统的逆向提取 + 工程化复刻指南。
> 用它构建的界面应该让人**第一眼以为是 Mercury 截图**，但绝不像素级抄。

---

## 1. 气质定位（必须先吃透这段）

Mercury 不是"金融科技"也不是"SaaS dashboard"——它是 **"editorial banking"**：
- 像在读《金融时报》而不是在用银行 App
- 像精密仪器而不是 toy product
- **克制是它最贵的资源**：宁可少一个元素，绝不多一个装饰
- 颜色是稀有金属——只在必要的地方使用，主体是 warm neutral

**3 个 forbidden words**（你做出来的界面如果让人想起这些词，就失败了）：
- ❌ "vibrant"（鲜艳）
- ❌ "gradient"（渐变——Mercury 几乎不用渐变）
- ❌ "playful"（俏皮）

**3 个 must-have words**：
- ✅ "restrained"（克制）
- ✅ "editorial"（编辑感）
- ✅ "precise"（精确）

---

## 2. 配色系统（精确十六进制）

```css
/* ===== Surface ===== */
--mercury-cream:        #F7F4ED;  /* 主背景。warm off-white，是 Mercury 的灵魂色 */
--mercury-paper:        #FFFFFF;  /* 卡片 / 表面背景 */
--mercury-vellum:       #FBF9F4;  /* 次级面板背景 */

/* ===== Ink (文本) ===== */
--mercury-ink:          #1D1D1B;  /* 主文本，不是纯黑 */
--mercury-ink-2:        #4A4A47;  /* 次级文本 */
--mercury-ink-3:        #7A7975;  /* tertiary，hints / metadata */
--mercury-ink-4:        #A8A6A0;  /* placeholder / disabled */

/* ===== Lines ===== */
--mercury-line:         #E8E4DA;  /* 主分割线 / 边框 */
--mercury-line-soft:    #EFECE3;  /* 更柔和的内部分割 */

/* ===== Accent（用得极少） ===== */
--mercury-accent:       #2D5BFF;  /* 链接 / 主交互。Mercury 的蓝偏冷不偏皇家蓝 */
--mercury-accent-soft:  #E8EEFF;  /* 选中态浅蓝 */

/* ===== Status ===== */
--mercury-positive:     #2D6E3E;  /* 余额上升 / 成功。低饱和绿 */
--mercury-positive-bg:  #E8F1EB;
--mercury-negative:     #B91C1C;  /* 余额下降 / 错误 */
--mercury-negative-bg:  #FBE9E9;
--mercury-warning:      #B45309;  /* 警告。琥珀色而不是鲜橙 */
--mercury-warning-bg:   #FBF1E0;
```

**配色铁律**：
1. **90% 表面** 是 cream 或 paper 这两个色之一
2. **数字本身用 ink 黑色**，不要给数字上彩色。只在「+ / - 」符号或 delta 百分比上用 positive/negative
3. **accent 蓝色**整个页面用得越少越好——只用在主 CTA、超链接、键盘焦点上
4. **绝不用渐变背景**——除非是模拟纸张的极轻 noise

---

## 3. 字体系统

Mercury 用的是商业字体 **Söhne / Söhne Mono**（Klim Type Foundry）。
**我们用免费等价物**：

```html
<!-- 通过 Google Fonts + CDN 加载 -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
```

**为什么是这三个**：
- **Inter Tight** — 比 Inter 更紧凑、字距更接近 Söhne，免费、广覆盖
- **JetBrains Mono** — tabular numbers 必须用 mono，这个比 Geist Mono 更易得
- **Instrument Serif** — 极少量出现的"编辑感"点缀（hero 数字 / 关键 label）

```css
--font-sans: 'Inter Tight', system-ui, -apple-system, sans-serif;
--font-mono: 'JetBrains Mono', ui-monospace, monospace;
--font-serif: 'Instrument Serif', 'Iowan Old Style', serif;

/* 全局开 tabular nums */
body { font-variant-numeric: tabular-nums; }
```

**字号阶**（基于 16px = 1rem）：

| 名称 | px / rem | 用途 | 字重 | letter-spacing |
|------|---------|------|------|----------------|
| `display-lg` | 56 / 3.5 | hero 总余额数字 | 500 | -0.04em |
| `display-md` | 40 / 2.5 | 页面主标题 | 500 | -0.03em |
| `h1` | 28 / 1.75 | section 标题 | 500 | -0.02em |
| `h2` | 20 / 1.25 | 卡片标题 | 500 | -0.015em |
| `body` | 14 / 0.875 | **正文默认。Mercury 用 14 而不是 16** | 400 | -0.005em |
| `body-sm` | 13 / 0.8125 | 表格、密集信息 | 400 | 0 |
| `caption` | 11 / 0.6875 | 标签、metadata、UPPERCASE eyebrow | 500 | 0.06em（大写时） |
| `mono-lg` | 32 / 2 | 卡片余额 | 500 | -0.02em |
| `mono-md` | 16 / 1 | 表格金额 | 500 | -0.01em |

**字体使用规则**：
- 所有**金额、ID、时间戳**一律 `font-mono`
- **数字 token 永远 tabular** —— 不能让数字跳动错位
- Serif 一年只出现 3-5 次——hero 大数字之前的一个 eyebrow label，或一句 quote 式的强调
- **大写文字必须加 letter-spacing 0.06-0.1em**，否则像电报字

---

## 4. 间距系统（4px 网格）

只允许这些值：`4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 56 / 80`（px）

Tailwind 对应：`1 / 2 / 3 / 4 / 5 / 6 / 8 / 10 / 14 / 20`

**常用模板**：
- 卡片内 padding：`24px`（紧凑型）或 `32px`（呼吸型）
- 卡片之间 gap：`20px`
- section 之间 margin：`56px` 或 `80px`
- 表格 row padding：`16px` 上下、`20px` 左右
- 行内元素 gap：`8px` 或 `12px`

**呼吸大于装饰** —— 不确定多少间距时，加大不减小。

---

## 5. 形状系统

**圆角**（Mercury 偏方一点）：
```css
--radius-sm: 4px;   /* 徽章、tag */
--radius-md: 6px;   /* 按钮、输入框 */
--radius-lg: 10px;  /* 卡片 */
--radius-xl: 14px;  /* 大型容器 / 弹窗 */
```

**边框**：
- 1px 实线，颜色 `--mercury-line`（永远不要用更粗的边框）
- **不要用阴影来分割空间**——用 1px 线 + 背景色差

**阴影**（Mercury 几乎不用阴影。仅以下场景用）：
```css
/* 弹窗 / 浮层 */
--shadow-popover: 0 1px 0 rgba(0,0,0,0.02), 0 12px 32px -8px rgba(29,29,27,0.12);

/* hover 提示（用得很少） */
--shadow-hover: 0 1px 0 rgba(0,0,0,0.04), 0 4px 12px -4px rgba(29,29,27,0.06);

/* 默认卡片：NO SHADOW —— 只用 1px 边框 */
```

---

## 6. 组件 Pattern Library

### 6.1 账户/余额卡片

```
┌────────────────────────────────────────┐
│ CHECKING · USD                          │  ← eyebrow caption（大写 11px）
│                                          │
│ $12,834.50                              │  ← mono-lg 数字
│ ─────                                    │  ← 极短的 underline 装饰（可选）
│                                          │
│ +$1,240.00 last 30 days   →             │  ← 14px body，正负号才上色
└────────────────────────────────────────┘
   1px line, cream bg, 24px padding, no shadow
```

**关键**：
- eyebrow 用 caption 字号 + 大写 + 灰色
- 数字本身**黑色**，不要彩色
- 趋势那行只在 `+` / `-` 符号上色，数字保持黑色
- 卡片右下可以有一个 hairline 箭头（→），表示可点击

### 6.2 多账户列表（Mercury 招牌组件）

```
ACCOUNTS                              4 accounts
─────────────────────────────────────────────
○  Operating Account                  $12,834.50
   Checking · ****1234                
─────────────────────────────────────────────
○  Reserve                            $5,000.00
   Savings · ****5678                 
─────────────────────────────────────────────
○  Marketing                          $1,205.32
   Checking · ****9012                
```

**关键**：
- 全宽 row，hairline 分割（不是卡片）
- 左侧极小圆点指示器（status dot，6px 直径）
- 账户名 14px medium，子标题 13px regular gray
- 金额 mono，右对齐，**不加货币符号在每行**（顶部已说明 USD）

### 6.3 交易记录表格

```
DATE        DESCRIPTION                CATEGORY        AMOUNT
─────────────────────────────────────────────────────────────
May 18      Stripe payout              Income          +$5,420.00
May 18      AWS · Monthly bill         Software        −$1,205.32
May 17      Notion · Subscription      Software        −$48.00
```

**关键**：
- 表头 caption 字号 + 大写 + 字距 0.06em + 灰色
- 表头下面 1px line（不要用 thead 背景）
- row 之间也是 1px hairline
- 日期左对齐 mono，金额右对齐 mono
- **金额前的 +/−** 用对应 status 色，数字本身保持 ink 黑色
- 类目用 13px 灰色文本（不要用 badge，没必要）
- 没有交替背景色（zebra striping —— Mercury 不用）

### 6.4 按钮

```css
/* Primary */
background: var(--mercury-ink);  /* 黑色 */
color: var(--mercury-paper);
border-radius: 6px;
padding: 10px 16px;
font: 500 14px var(--font-sans);
letter-spacing: -0.005em;
/* hover: opacity 0.9，不要变色 */

/* Secondary */
background: transparent;
border: 1px solid var(--mercury-line);
color: var(--mercury-ink);
/* hover: background var(--mercury-vellum) */

/* Tertiary（文本按钮） */
color: var(--mercury-accent);
background: transparent;
/* hover: underline */
```

### 6.5 状态徽章

```
●  Active             ← 6px dot + 13px text，dot 是 status 色，text 是 ink 黑
●  Pending review     ← 不用矩形 badge 框！dot + text 即可
```

如必须用矩形 badge：
- 高度 22px，padding 4 12px，圆角 4px
- 背景用 `--mercury-{status}-bg`（淡色）
- 文字用 `--mercury-{status}`
- **绝不**用饱和色背景 + 白字

### 6.6 Hero 数字（多账户合计）

```
TOTAL BALANCE · ALL ACCOUNTS         As of May 19, 09:33
                                      
$18,486.50  ↗                        ← 56px mono medium
                                      
+ $1,420.30 (8.3%) past 30 days      ← 14px body，+ 号绿色
```

**关键**：
- eyebrow 永远在上，右边可以放更新时间
- 数字下面**没有任何装饰**，靠空间衬托
- 趋势用 ↗ ↘ 小箭头（→ 是平），不用 lucide 那种图标

---

## 7. 布局规则

- **最大宽度** 1200-1280px，居中
- **左右 padding** 32px（移动端 20px）
- **页面顶部** 始终有一条 thin top bar（高度 56px），左边 logo + 一句 location，右边 user/avatar/notification
- **两栏布局** 比 grid 更 Mercury —— 主内容 8/12，侧栏 4/12
- **垂直节奏** 用 `80px` 隔开主要 section，section 内部用 `40px` 隔开块

---

## 8. 动效（少而准）

Mercury 几乎没有"装饰性动画"。只有：
1. **页面进入** 60ms stagger fade-in（opacity 0→1，translateY 4px→0）
2. **hover** 透明度变化（不要变色 / 不要放大 / 不要阴影变化）
3. **数字变化** 用 number tween 100-200ms
4. **打开弹窗** 浮层 fade + scale 0.98→1，duration 120ms ease-out

**绝不**：bouncy spring、彩色 ripple、loading spinner 用品牌色（用灰色 spinner 即可）

---

## 9. Anti-Pattern 清单

构建时如果发现自己做了以下事情，**立刻停下**：

| ❌ 做了 | ✅ 应该 |
|--------|--------|
| 卡片加 `shadow-lg` | 用 1px border + cream 背景区分 |
| 数字用品牌蓝色 | 数字永远黑色，颜色给符号 |
| 按钮做渐变 | 纯色，黑底白字 |
| 状态 badge 用饱和色填充 | dot + text，或者淡背景 + 深字 |
| 整页背景纯白 | 用 cream `#F7F4ED` |
| 大段文字用 16px | 默认 14px，更密 |
| 标题用 Inter regular | Inter Tight 500 + 负字距 |
| 数字用 Inter | 数字必须 mono + tabular |
| 图标到处用 lucide 实心 | 优先 outline、stroke 1.5、size 14 |
| 圆角 ≥ 16px | 卡片最多 10-14px |
| 大量使用 grid 卡片网格 | 优先 list / 分割线 / 两栏 |

---

## 10. 复现 Checklist（构建任何 Mercury 风界面前对照）

- [ ] 背景是 `#F7F4ED` 还是 cream 系？
- [ ] 主字体是 Inter Tight？数字是 mono + tabular？
- [ ] 没有任何 box-shadow（弹窗除外）？
- [ ] 没有任何渐变背景？
- [ ] 所有金额数字是黑色，符号才上色？
- [ ] 所有标签 caption 是大写 + 0.06em 字距？
- [ ] 卡片用 1px hairline 分割而不是阴影？
- [ ] CTA 按钮是黑底白字而不是蓝色？
- [ ] 行高、间距都来自 4px 网格？
- [ ] 整个页面绿色和红色只出现在 + / − 符号和 status dot 上？

10 条全打勾才算 Mercury 风。否则是 "AI 自以为是的 Mercury"。

---

## 11. 启动模板（直接复制粘贴起手）

```tsx
"use client";

import { useState } from "react";

export default function MercuryStylePage() {
  return (
    <div className="min-h-screen font-sans" style={{ background: "#F7F4ED", color: "#1D1D1B" }}>
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&family=Instrument+Serif:ital@0;1&display=swap');
        .font-sans   { font-family: 'Inter Tight', system-ui, sans-serif; letter-spacing: -0.005em; }
        .font-mono   { font-family: 'JetBrains Mono', ui-monospace, monospace; font-variant-numeric: tabular-nums; letter-spacing: -0.01em; }
        .font-serif  { font-family: 'Instrument Serif', serif; }
        .eyebrow     { font-size: 11px; font-weight: 500; letter-spacing: 0.08em; text-transform: uppercase; color: #7A7975; }
        .hairline    { border-color: #E8E4DA; }
      `}</style>

      <div className="max-w-[1240px] mx-auto px-8 py-10">
        {/* sections go here */}
      </div>
    </div>
  );
}
```

---

> **使用本 skill 时**：把第 10 节 Checklist 当作 PR review，没全部通过不准合并。
