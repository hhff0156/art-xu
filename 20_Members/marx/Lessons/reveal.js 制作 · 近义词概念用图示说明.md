# reveal.js 制作 · 近义词 / 概念辨析尽量用图示说明

**触发场景**：用户让我把"几个相近词的辨析"做成 reveal.js 演示文稿（例：MCP / API / Hooks / CLI / SDK / RPC / Webhook / Callback…）

**核心教训**：近义词辨析靠"段落 + 列表"在演讲场景里读不动，必须**图示先行**。

---

## Do（每次做这类 deck 时必做的事）

1. **每个核心概念配 1 张隐喻图**
   - 不是装饰图，是**用一个具体物件承担概念的语义重量**
   - 例：API = 菜单 / 地基；CLI = 服务员 / 终端；MCP = 国际通用手势；Hooks = 叫号铃
   - 越具体、越生活化越好——观众看到铃铛就秒懂"事件触发"

2. **一张"全局关系总图"**
   - 把所有概念放到同一坐标系里（层级 / 流向 / 象限）
   - 这张图是 deck 的**钥匙 slide**，整场演讲都靠它建立心智模型
   - 优先用 mermaid `flowchart`，复杂时叠加生成图

3. **一张"分类矩阵图"**
   - 2x2 或 3x3 都行，关键是找到**两个正交维度**做横纵轴
   - 例：本案例用的是"谁的代码 × 谁先开口"
   - 矩阵图比 mindmap 更能让人**一眼归类陌生词**

4. **每个"类似词 / 同类词"分组用一张 mindmap**
   - mermaid `mindmap` 是 reveal.js 里最省力的同类词可视化方式
   - 每个根节点 = 一个核心概念，子节点 = 同类词
   - 不要把所有同类词堆一张大 mindmap，按"以谁为中心"切几张

5. **所有图保持全局风格统一**
   - 固定一套 base style 字符串（色板 + 笔触 + 构图）拼在每个 prompt 末尾
   - 本案用：`米色 #f5ecd9 底 + 海军蓝 #1a3a5c 线 + 砖红/沙绿/芥末黄三色 accent + 等距蓝图风`
   - **同一 deck 6 张图必须看上去是一套**，否则视觉破碎抵消信息密度

---

## Don't（这些动作要避免）

- **不要只靠 mermaid**：mermaid 表达"流程"和"层级"强，但表达"隐喻"弱。隐喻必须用真图。
- **不要每张图都重新设计风格**：一旦风格不统一，观众的注意力全去对比风格了，丢主线。
- **不要给生图 prompt 加文字标签**：图里出现 AI 乱写的英文/中文字几乎必丑，统一在 base style 加 `NO text NO letters NO numbers`。
- **不要忘记 `size:"1024x1024"`**：CLAUDE.md 提过其他 size 偶发 400，1024 最稳。
- **不要省略生图直接交付**：用户明确要"多用图示"时，**纯文字 + mermaid 不够交差**。

---

## 标准操作清单（以本次 6 图为模板）

| # | 图类型 | 用什么生成 | 落到第几页 slide |
|---|---|---|---|
| 1 | 封面四象限图（所有概念一眼总览） | 生图 | cover |
| 2-N | 每个核心概念的隐喻图 | 生图 | 各概念页 |
| N+1 | 全局关系总图 | mermaid `flowchart` | 总图页 |
| N+2 | 2x2 分类矩阵图 | 生图（或 mermaid quadrantChart） | 矩阵页 |
| N+3..M | 各类"同类词"分组 | mermaid `mindmap` × 几张 | 类似词系列 |
| M+1 | 一句话总结 | mermaid 简化版 flowchart | 收尾页 |

**节奏建议**：14 张左右 slide 是这类辨析 deck 的甜点区间，再多观众失焦，再少讲不透。

---

## 失败模式备忘

- **图片没落盘**：用 MCP 工具 `mcp__vault-media__generate_image` 直接调时返回的 base64 不一定被 Claudian 写盘 → 改用直接 HTTP（见 CLAUDE.md 第 2 节），自己解码落盘。
- **图风格漂移**：第 N 张图突然换风格 → base style 字符串没拼到 prompt 末尾。检查代码里的字符串拼接顺序。
- **slide 数爆框**：写完 md 后数一下 `##` 数量，超过 18 就考虑合并相邻概念到一个 slide。
- **mermaid 在 reveal.js 首次进入某 slide 才渲染**：这是 SKILL.md 已记录的已知限制，不要把它当 bug 反复重跑。

---

## 升级条件

如果以后 IP 项目里也大量出现"做概念辨析 deck"的需求（很可能：剧本世界观术语、AI 工具栈术语、影视工业流程术语），把本 lesson 复制到 `1-项目 Projects/{相关 IP}/task/lessons/` 转成项目级 lesson，按 [[00_Team/Guidelines/命名规范]] §7.2 加 frontmatter，再走团队评审流程（见 [[00_Team/Guidelines/Claudian 常用指令]]）。

---

## 关联产出

- md 源（已升级到 PARA 正式位置）：[[MCP-API-Hooks-CLI 概念关系图解]]
- 演示稿（vault 内）：`MCP-API-Hooks-CLI 概念关系图解.reveal.js.html`（HTML 演示资产）
- 演示稿（离线包，单文件可独立播放）：`~/Downloads/MCP-API-Hooks-CLI-deck-20260525/`
- 图片素材：`20_Members/marx/attachments/{concept-cover,api-foundation,cli-terminal,mcp-protocol,hooks-bell,matrix-2x2}-20260525.png`

**创建于 2026-05-25**
