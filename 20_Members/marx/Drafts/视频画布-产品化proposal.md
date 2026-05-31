---
tags: [proposal, draft, video-studio, canvas]
status: draft-待评审
author: Claudian（代 marx 起草）
created: 2026-05-30
scope: project
relates: ["[[video-canvas-prototype.html]]", "[[平台层-MCP操作SOP]]", "[[PORT-REGISTRY]]"]
---

# 视频画布 Canvas · 产品化 Proposal（草稿）

> [!warning] 治理类改动 — 本文件仅为「起草建议」
> 落地会修改 `.claude/skills/video-studio-web/`（团队共享 skill 资产，CLAUDE.md §2.1）。
> 按「决策/执行/起草三权分离」：**AI 只起草**，决策与执行权在 marx。本提案给出精确到文件/字符的改动清单与回滚方案，**需 marx review 后亲自执行（或本会话明确授权某文件），push 优先走 PR**。
> 原型见 [[video-canvas-prototype.html]]，走查见 `video-canvas-walkthrough.gif`。

---

## 0. 一句话目标

把原型里的节点画布，做成现有 `video-studio-web`（端口 3020）的**第 6 个 tab「🎬 画布」**，接通真实 vault-media MCP（Seedance 2.0 / GPT-image-2 / Veo 3.1），支持「上游产物喂下游」的工作流，并能把整张图存成 **Obsidian 原生 `.canvas`**。

---

## 1. 技术选型（结论复用 Step 1 调研）

| 候选 | 许可 | 与现栈契合 | 结论 |
|---|---|---|---|
| **React Flow `@xyflow/react`** | MIT | 原生 React 19 / Next 16，节点 UI 开箱即用（拖拽/缩放/连线/minimap） | ✅ **选它** |
| tldraw | 部分商用授权 | 偏「白板/自由画布」，节点-连线流水线要自己搭 | ⚠️ 备选 |
| 纯自研（原型那套 SVG+DOM） | 自有 | 完全可控但要自维护拖拽/缩放/连线/碰撞 | ❌ 仅原型用 |

> React Flow 已被 Stripe / Typeform 用于生产级 workflow 编辑器；MIT 免费、无供应商锁定，符合 CLAUDE.md「团队共享脚本可控、跨平台」精神（纯前端 npm 包，不引入 mac-only 依赖）。

---

## 2. 现有架构复用点（来自代码侦察）

> 现栈：Next.js 16.2.6 / React 19.2.4 / Tailwind 4 / TS 5；源码在 `.claude/skills/video-studio-web/source/`。

| 复用资产 | 现有路径 | 画布如何复用 |
|---|---|---|
| 异步生成入口 | `app/api/generate/` | 每个节点点「生成」→ POST 同样的 `{tool,prompt,params,image_base64?}` |
| 轮询 | `app/api/tasks/[id]/` | 节点拿 `task_id` 后复用现有 2s 轮询拿 COS URL |
| ffmpeg 拼接 | `app/api/compose/` | 「拼接」节点把上游多个视频 URL 交给它 |
| 画廊持久化 | `lib/vault.ts` → `20_Members/{user}/.video-studio/gallery.jsonl` | 节点出图/出片后照常 append |
| 角色卡 | `app/components/CharacterPanel.tsx` + `characters.json` | 「角色参考」节点直接读角色卡 |
| MCP 客户端 | `lib/vault-media.ts` | 完全不动，画布经 `/api/generate` 间接调用 |
| 健康探针 | `app/api/health/` + `TopBar.tsx` | 画布顶栏复用同一 health 状态 |

**关键结论**：画布是「**新 UI 层**」，底层生成/轮询/存储**全部复用**，不重写 MCP 协议、不碰密钥。

---

## 3. 节点类型 → MCP 工具映射

| 画布节点 | tool（传给 /api/generate） | 主要入参 | 上游依赖（连线语义） |
|---|---|---|---|
| 提示词 | —（纯数据） | `prompt` 文本 | 无；输出文本喂下游 prompt |
| 文生图 | `generate_image` | `size` | 可接提示词节点 |
| 文/图生视频 | `text_to_video` / `image_to_video` | `duration/resolution/ratio` | 接图节点→走 i2v；只接提示词→走 t2v |
| Veo 8s | `veo_text_to_video` | `fast/landscape` | 接提示词 |
| 角色参考 | —（读 `characters.json`） | `reference_image_url` | 输出参考图喂视频节点 |
| 拼接 | 走 `/api/compose`（ffmpeg） | 上游视频 URL 列表 | 接多个视频节点 |

> [!note] 图→视频的「桥」
> `image_to_video` 入参是 `image_base64`，而上游图节点产出的是 **COS URL**。需要一个小桥：服务端 fetch 该 URL → base64 → 再调 `image_to_video`。封装到 `lib/media-bridge.ts`（见 §6）。参考图同理需先压缩（CLAUDE.md 媒体规则：上限 ~1MB，最长边 640、JPEG q60）。

---

## 4. 数据模型与持久化（含 Obsidian .canvas 杀手锏）

**双轨存储**（因为 JSON Canvas 无法无损承载我们的富节点）：

1. **Canonical（权威）**：`workflow.json` —— React Flow 原生 `{nodes,edges}`，每个 node 带 `{type, model, params, status, prompt, resultUrl}`。这是真正驱动画布的数据。
2. **镜像视图**：同名 `.canvas` —— Obsidian JSON Canvas v1.0：
   - 提示词/参数 → `text` 节点
   - 出图/出片产物 → `link` 节点（指 COS URL）或 `file` 节点（若已内联到笔记）
   - 颜色按节点类型映射（1=clay/视频，3=amber/图，4=sage/角色…）
   - **作用**：在 Obsidian 里能原生打开这张工作流图、点开产物、嵌进笔记——**LibTV/Flora 这类外部 SaaS 做不到**。

**落位**（你的自由区，符合写权限）：
```
20_Members/{user}/.video-studio/workflows/
  ├── {工作流名}.json     # canonical
  └── {工作流名}.canvas   # Obsidian 镜像（可选生成）
```

---

## 5. 文件改动清单（精确路径，待 review）

> 全部在 `.claude/skills/video-studio-web/source/` 下。**治理类**：列出供 review，AI 不擅自写。

### 5.1 新增
| 文件 | 作用 |
|---|---|
| `app/components/CanvasTab.tsx` | 画布主组件（ReactFlow 容器 + 工具栏 + 检查器） |
| `app/components/canvas/nodes/PromptNode.tsx` 等 6 个 | 各类型自定义节点渲染 |
| `app/components/canvas/useWorkflow.ts` | 画布状态、拓扑运行编排、单点重跑 |
| `lib/canvas.ts` | workflow.json ⇄ JSON Canvas 映射、拓扑排序、node→generate payload |
| `lib/media-bridge.ts` | COS URL → base64（图生视频桥）+ 参考图压缩 |
| `app/api/canvas/route.ts` | GET/POST 读写 workflow.json（+ 可选写 .canvas 镜像） |

### 5.2 修改
| 文件 | 改动（摘要级） |
|---|---|
| `app/components/Studio.tsx` | tabs 数组加一项「🎬 画布」；条件渲染 `<CanvasTab/>`；把已有 `gallery/characters/health` state 透传进去 |
| `package.json` | dependencies 加 `"@xyflow/react": "^12"` |
| `app/api/generate/`（可能） | 支持「上游图 URL」入参（或完全在 `lib/media-bridge.ts` 内处理，尽量不动此路由） |

---

## 6. 关键代码草图（示意，非最终）

**(a) Studio.tsx — 注入 tab（diff 片段）**
```tsx
const TABS = [
  /* …现有 5 个… */
+ { key: 'canvas', label: '🎬 画布' },
];
// 渲染区
+ {tab === 'canvas' && (
+   <CanvasTab gallery={gallery} characters={characters} health={health} />
+ )}
```

**(b) CanvasTab.tsx — 骨架**
```tsx
import { ReactFlow, Background, Controls, MiniMap } from '@xyflow/react';
import '@xyflow/react/dist/style.css';
import { nodeTypes } from './canvas/nodes';
import { useWorkflow } from './canvas/useWorkflow';

export default function CanvasTab(props) {
  const { nodes, edges, onConnect, onNodesChange, runAll, runNode, exportCanvas } = useWorkflow(props);
  return (
    <div className="h-full w-full">
      <ReactFlow nodes={nodes} edges={edges} nodeTypes={nodeTypes}
        onConnect={onConnect} onNodesChange={onNodesChange} fitView>
        <Background variant="dots" /><Controls /><MiniMap />
      </ReactFlow>
      {/* 顶栏：运行全部 / 导出.canvas / 缩放（复用 Mercury 主题样式） */}
    </div>
  );
}
```

**(c) lib/canvas.ts — 运行编排 + payload + Obsidian 映射**
```ts
export function topoOrder(nodes, edges) { /* Kahn 拓扑排序 */ }

export function nodeToGeneratePayload(node, upstream) {
  switch (node.type) {
    case 't2i': return { tool: 'generate_image', prompt: node.prompt, params: { size: node.params.size } };
    case 'i2v': return upstream.imageUrl
      ? { tool: 'image_to_video', image_url: upstream.imageUrl, prompt: node.prompt, params: node.params }
      : { tool: 'text_to_video',  prompt: node.prompt, params: node.params };
    case 'veo': return { tool: 'veo_text_to_video', prompt: node.prompt, params: node.params };
    /* … */
  }
}

export function toObsidianCanvas(nodes, edges) {
  return {
    nodes: nodes.map(n => ({ id:n.id, type: n.resultUrl ? 'link':'text',
      x:n.position.x, y:n.position.y, width:260, height:170,
      color: COLOR[n.type], url:n.resultUrl,
      text:`## ${LABEL[n.type]}\n${n.model}\n${n.prompt??''}` })),
    edges: edges.map((e,i)=>({ id:'e'+i, fromNode:e.source, fromSide:'right',
      toNode:e.target, toSide:'left' })),
  };
}
```

**(d) lib/media-bridge.ts — 图→视频桥**
```ts
export async function urlToBase64(cosUrl: string): Promise<string> {
  const res = await fetch(cosUrl);
  const buf = Buffer.from(await res.arrayBuffer());
  // 参考图压缩交给现有 Python(Pillow) 跨平台脚本（CLAUDE.md 媒体规则）
  return buf.toString('base64');
}
```

---

## 7. 影响范围 / 风险 / 回滚

- **影响范围**：纯**增量**——新增 1 个 tab + 若干新文件 + 1 个 npm 依赖。现有 5 个 tab、MCP 客户端、密钥、gallery 逻辑**零改动**（除 Studio.tsx 加一行 tab）。
- **风险**：
  - React Flow 体积（~独立 chunk，按需加载即可，不拖慢首屏）。
  - 图→视频 base64 桥涉及服务端 fetch COS + 压缩，需做超时/大小保护（沿用 nginx 413 经验，≤1MB）。
  - `.canvas` 镜像是「视图」，回写时以 `workflow.json` 为准，避免双向同步冲突（单向：json → canvas）。
- **回滚**：删 `CanvasTab` 相关新文件 + 撤 Studio.tsx 那行 tab + `npm rm @xyflow/react`。其余文件未动，零残留。

---

## 8. 实施分期（建议）

| 阶段 | 内容 | 产出 |
|---|---|---|
| P0 | 接 React Flow，搬原型 6 类节点 + 拖拽/缩放/连线（UI，仍 mock） | 能在 3020 看到画布 tab |
| P1 | 单节点「生成」接 `/api/generate` + 轮询（**真 MCP**） | 文生图/文生视频跑通 |
| P2 | 连线驱动：图→视频桥 + 「运行全部」拓扑执行 | 工作流链路打通 |
| P3 | 持久化 `workflow.json` + `.canvas` 镜像（`/api/canvas`） | 可存/读，Obsidian 能打开 |
| P4 | 角色参考节点接 `characters.json`；拼接接 `/api/compose` | 角色一致性 + 成片 |
| P5 | 打磨：保存多工作流、导出、minimap、快捷键 | 准生产 |

---

## 9. 待你拍板的决策

1. **存储双轨**（`workflow.json` 权威 + `.canvas` 镜像）——同意？还是只要其一？
2. **React Flow（MIT）** 作为底座——确认？
3. **多工作流管理**（命名文件、列表）vs 单画布——先做哪个？
4. **是否预留 LibTV 式 Agent API**：把「运行整张图」暴露成一个 skill，未来给 OpenClaw 自动跑？（可放 P5 之后）
5. 落地由谁执行：你本人改 `.claude/skills/`，还是本会话你明确授权我改**指定文件**（治理例外）？

---

## 10. 治理与 push 须知（CLAUDE.md 对齐）

- 本提案触碰 `.claude/skills/video-studio-web/`（团队共享）→ **治理类**：AI 起草、marx 决策+执行。
- 落地若由 AI 代笔（你本会话明确授权），**每个逻辑单元一个语义 commit**（`git-commit-helper` 规范，精确 `git add`，**绝不 push**）。
- 治理 push **优先开 PR 走评审**，不缺省 `GOVERNANCE_PUSH_OK=1` 直推 main。
- 新依赖 `@xyflow/react` 纯前端、跨平台，符合 §5.x 基线。
