# Schema — 文案工作台画布化 (P0 PROTOTYPE)

`schemaVersion = "p0.1"` · 无 LLM、纯 mock · 单文件、零依赖 · `file://` 直开 · 全中文优先

> [!info] 本文档定义三个导出文件(`workflow.json` / `layout.json` / `export.canvas`)的字段语义、9 类节点、`status` 枚举、`fingerprint` 与 `cacheKey` 公式、`stale` 传递规则、`approved` 的人工边界,以及 `.canvas` 的单向性。**本文档本身即语义真理源**;任何实现细节若与本文档冲突,以本文档为准。

---

## 0. 本轮 battle 坑 → 本 schema 如何规避

| 上一轮踩的坑 (battle) | 后果 | 本 schema 的规避设计 |
| --- | --- | --- |
| **双真理源**:`edges` 和 `upstreamNodeIds` 各存一份,改一个忘改另一个,图断裂 | 拓扑与依赖不一致,下游莫名不更新 | `edges` 是**唯一**拓扑真理源;`upstreamNodeIds` 标注为**派生字段**,`edges` 一变就重算,任何写入只能落到 `edges` |
| **坐标混进内容**:把 `x/y/zoom` 塞进 `workflow.json` | 内容 diff 被坐标噪声污染,合并冲突 | 坐标/视图全部隔离到 `layout.json`;`workflow.json` 严禁出现任何坐标字段 |
| **缓存键漏字段**:`cacheKey` 没把 `promptTemplate` / `params` / 上游指纹算进去 | 改了 prompt 却命中旧缓存,产物不刷新 | `cacheKey` 公式**逐项钉死**(见 §6),少一项即视为实现错误 |
| **随机数进产物**:mock 文本含 `Math.random()` / 时间戳 | `fingerprint` 每次都变,全图永远 `stale` | mock run 产物为**纯函数**,严禁 RNG/网络/时间进入 `text`(`producedAt` 只进元数据,不进 `text`,不进 `fingerprint`) |
| **自动置 approved**:跑一下就把审核节点标通过 | 未经人工的内容被打包发布 | `approved` **仅**人工点击置位,`approvedBy="manual"`;mock run 对审核节点只能产出 `needs-review` |
| **过期审核仍有效**:上游变了,审核结论却还挂着 approved | 发布了过期内容 | 审核节点转 `stale` 时**强制**重置 `review.status="pending"`、`approvedBy=null` |
| **从画布回写内容**:把 `.canvas` 当编辑器,改完反向同步 | 可视层污染语义层,真理源失守 | `.canvas` **单向**导出、可视留痕;**无任何**从 `.canvas` 导入/回写 `workflow.json` 的路径 |
| **成环 / 自环**:DAG 退化成有环图 | mock 拓扑运行死循环 | 建边前做**环检测**;成环或自环则**拒绝**建边并写一条 log |

---

## 1. 三个文件的职责切分

| 文件 | 内容 | 是否真理源 | 含坐标 |
| --- | --- | --- | --- |
| `workflow.json` | 节点内容 + 语义 + 拓扑(`edges`) | ✅ **SSOT(单一真理源)** | ❌ 严禁 |
| `layout.json` | 节点坐标 + 视图(zoom/pan) | 仅视图真理源 | ✅ 仅此处 |
| `export.canvas` | Obsidian JSON Canvas 可视快照 | ❌ 派生、单向 | ✅(取自 layout) |

> [!warning] `workflow.json` 是内容与语义的唯一真理源,不含任何坐标/视图信息;`export.canvas` 永远是它的**下游派生快照**,改 `.canvas` 不影响任何东西。

---

## 2. 九类节点 (NODE TYPES)

每类节点出厂自带合理的默认 `promptTemplate` 与 `params`。`brief` 是根节点(无上游);`release` 是终端节点。

| # | `type` | 类型名(中文) | 图标 | 角色 | 上游 / 下游约束 |
| --- | --- | --- | --- | --- | --- |
| 1 | `brief` | 项目 Brief | 📋 | 根节点 | **无上游**(root) |
| 2 | `audience` | 受众 | 👥 | 内容 | — |
| 3 | `selling` | 卖点 | 💡 | 内容 | — |
| 4 | `claim` | 主张 | 🎯 | 内容 | — |
| 5 | `headline` | 标题 | ✏️ | 内容 | — |
| 6 | `body` | 正文 | 📝 | 内容 | — |
| 7 | `variants` | 变体 | 🔀 | 内容 | — |
| 8 | `review` | 人工审核 | 🔍 | **审核节点** | 唯一携带 `review` 对象;产 `needs-review`/`approved` |
| 9 | `release` | 发布包 | 📦 | **终端节点** | 仅可从 `approved` 且非 `stale` 的上游审核节点打包 |

> [!note] 节点库左栏对应这 9 个按钮,点击即把该类型节点加入画布。审核节点(`review`)是**唯一**拥有 `review` 字段的节点类型。

---

## 3. 状态枚举 (`node.status`)

`status` ∈ `"empty" | "ready" | "running" | "done" | "needs-review" | "approved" | "stale" | "error"`

| `status` | 徽标语义 | 何时进入 |
| --- | --- | --- |
| `empty` | 无输出 | 节点尚无 `output` |
| `ready` | 上游齐备、未跑 | 全部上游均有新鲜输出,本节点未运行 |
| `running` | mock 运行中 | mock run 期间(同步、瞬时态) |
| `done` | 有新鲜输出 | **非审核节点**产出新鲜 `output` 后 |
| `needs-review` | 待人工裁决 | **审核节点**产出输出后(等待人工) |
| `approved` | 人工通过 | **仅**人工在审核节点点击通过 |
| `stale` | 自身 `cacheKey` 漂移,**或任一上游 stale** | 见 §7 stale 规则 |
| `error` | 运行/校验异常 | mock 运行失败或数据非法 |

> [!important] `running` 是同步瞬时态(mock 无异步):进入即立刻产出结果并转 `done`/`needs-review`,UI 上仅作过场。`approved` **绝不**由任何自动化路径置位(见 §8)。

---

## 4. `workflow.json` 字段逐项含义 (SSOT)

```jsonc
{
  "schemaVersion": "p0.1",            // 固定;参与 cacheKey 计算
  "workflowId": "wf-...",             // 工作流唯一 id
  "title": "未命名文案工作流",         // 工作流标题(显示用)

  "modelProfile": {                    // mock 模型档案(P0 无真实 LLM)
    "id": "mock",                      // 固定 "mock";参与 cacheKey 计算
    "label": "P0 Mock (no LLM)"        // 显示名
  },

  "nodes": [
    {
      "id": "n-brief",                 // 节点唯一 id(edges 的 source/target 引用它)
      "type": "brief",                 // 9 类之一(§2)
      "title": "项目 Brief",            // 节点标题(Inspector 可编辑)

      "promptTemplate": "...{{upstream}}...", // 字符串;可含 {{upstream}} 占位符
                                              // (run 时替换为上游输出拼接);参与 cacheKey

      "params": { "tone": "克制", "len": 120 }, // 对象;键值参数;参与 cacheKey
                                                // (以 stableStringify 稳定序列化)

      "inputs": {
        "upstreamNodeIds": [],          // ⚠ 派生字段:= edges 中所有 target==本节点的 source(去重、可排序)
                                        //    图数据依赖来源;不可手写,edges 变动时重算同步
        "refs": [                       // 非边的外部引用(不进拓扑、不进 upstreamNodeIds)
          { "kind": "vault-note", "value": "10_brief.md", "note": "原始需求" },
          { "kind": "text",       "value": "目标转化率 3%", "note": "" }
        ]                               // refs[].kind ∈ "vault-note" | "text"
      },

      "output": null,                  // 见下方 output 结构;无输出时为 null
      // "output": {
      //   "text": "...",                       // mock 产物文本(纯函数,无 RNG)
      //   "fingerprint": "a1b2c3...",          // = hash(output.text)(cyrb53);仅变更检测
      //   "producedFromCacheKey": "k9...",     // 产出时刻的 cacheKey 快照(stale 判定锚点)
      //   "producedAt": "2026-05-30T21:56:51Z" // ISO 串,但由 cacheKey **确定性派生**(非墙钟 new Date,见 §9);仅元数据,不进 text/fingerprint
      // },

      "review": null,                  // 仅 type=="review" 时为对象,其余恒为 null
      // "review": {
      //   "status": "pending",                  // "pending" | "approved" | "changes-requested"
      //   "approvedBy": null,                    // 通过时 "manual";stale 时强制回 null
      //   "notes": ""                            // 审核备注(Inspector 编辑)
      // },

      "cacheKey": "k9...",             // 实时重算(见 §6);不持久依赖、每次改动后全图重算
      "status": "empty"                // §3 枚举;实时派生
    }
  ],

  "edges": [
    { "id": "e-1", "source": "n-brief", "target": "n-audience" } // 拓扑唯一真理源
  ]
}
```

### 4.1 派生关系(避免双真理源)

> [!danger] **`edges` 是拓扑的唯一真理源。`node.inputs.upstreamNodeIds` 是它的派生产物。**
> - `upstreamNodeIds(node)` ≜ `edges` 中所有 `target == node.id` 的 `source` 集合(去重)。
> - 任何"加边/删边/改边"操作**只**写 `edges`;写完**立即**对全图重算并同步 `upstreamNodeIds`。
> - 严禁直接编辑 `upstreamNodeIds` 作为权威数据,它在序列化里出现只是为了离线可读/可校验。
> - `refs` 与拓扑**无关**:它是外部引用(vault 笔记 / 自由文本),不进 `edges`、不进 `upstreamNodeIds`、不参与环检测,但参与 mock 文本生成(作为"refs 摘要")。

---

## 5. 指纹 (FINGERPRINT)

```text
fp(node) = hash(node.output.text)        // 非加密哈希,内联 cyrb53 实现
```

- **唯一用途**:变更检测(上游内容是否变了)。**非**安全哈希、**非**去重键。
- **无 `output` 则无指纹**:`fp(node)` 在节点无输出时不存在(下游 cacheKey 计算中以 `"EMPTY"` 占位,见 §6)。
- `fingerprint` 只对 `output.text` 取值;`producedAt` 等元数据**不**进指纹,以保证同一文本指纹稳定。
- **`producedAt` 确定性派生(实现已采用,schema 据此对齐)**:它是 ISO 串,但**由 `cacheKey` 确定性派生**,不是墙钟 `new Date()`——`new Date(Date.UTC(2026,0,1) + (parseInt(cacheKey.slice(0,11),16) % 1e8)*1000).toISOString()`(去毫秒)。这样「同内容重跑 / 同图重导出」逐字节一致(H3 复现);若有人「照旧 schema 改回真实墙钟」,导出每次都变,等于把 §0 坑#4(随机数/时间进产物)绕道引回。

```js
// 内联 cyrb53(非加密),仅用于变更检测
function cyrb53(str, seed = 0) {
  let h1 = 0xdeadbeef ^ seed, h2 = 0x41c6ce57 ^ seed;
  for (let i = 0, ch; i < str.length; i++) {
    ch = str.charCodeAt(i);
    h1 = Math.imul(h1 ^ ch, 2654435761);
    h2 = Math.imul(h2 ^ ch, 1597334677);
  }
  h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
  h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
  return (4294967296 * (2097151 & h2) + (h1 >>> 0)).toString(36);
}
const hash = (s) => cyrb53(s);
```

---

## 6. 缓存键 (CACHEKEY) — 必须正好这样组合

```text
cacheKey(node) = hash( join("|", [
    schemaVersion,                                   // 1. "p0.1"
    modelProfile.id,                                 // 2. "mock"
    node.promptTemplate,                             // 3. 原始模板字符串
    stableStringify(node.params),                    // 4. params 稳定序列化(键有序)
    upstreamNodeIds(node)                             // 5. 上游(有序)逐个取指纹
      .map(id => fp(id) ?? "EMPTY")                   //    无输出上游 → "EMPTY"
      .join(",")
]))
```

> [!important] 五个分量**缺一不可、顺序固定、分隔符固定**(`"|"` 连接顶层、`","` 连接上游指纹)。`upstreamNodeIds` 必须**有序**(实现里固定排序规则,如按 id 升序或按建边顺序),否则同一图会产生不同 cacheKey。

```js
// 稳定序列化:键名排序,保证同一 params 永远同一字符串
function stableStringify(obj) {
  if (obj === null || typeof obj !== "object") return JSON.stringify(obj);
  if (Array.isArray(obj)) return "[" + obj.map(stableStringify).join(",") + "]";
  return "{" + Object.keys(obj).sort()
    .map(k => JSON.stringify(k) + ":" + stableStringify(obj[k])).join(",") + "}";
}
```

---

## 7. 过期规则 (STALE) 与传递

```text
isStale(node) ⟺ node.output != null ∧ (
      cacheKey(node) !== node.output.producedFromCacheKey      // 自身漂移
   ∨  ∃ u ∈ upstream(node): isStale(u)                          // 任一上游 stale(递归)
)
```

| 触发条件 | 含义 |
| --- | --- |
| 节点无 `output` | **不可能** stale(stale 前提是有产物) |
| 自身 `cacheKey` ≠ 产出快照 | **stale** ⚠(自身的 prompt/params/直接上游产物变了) |
| 自身一致,但某上游 stale | **stale** ⚠(沿链传递) |
| 自身一致且全部上游均非 stale | 新鲜(`done` / `needs-review` / `approved`) |

### 7.1 重算时机
> **每次改动后(改 promptTemplate / params / refs / 加删边 / 任意 run)立即重算全图 cacheKey,并据上式重新标记每个节点的 `stale`。**

### 7.2 多级传递靠递归,不靠 cacheKey 自动级联

> [!danger] 这是一个**反直觉但必须钉死**的点(本轮验收实测踩中)。
> `cacheKey` 的上游分量(§6 分量 5)只纳入**直接上游**的 `output` 指纹——**只看一层**。所以当你改了某个上游、却**没有重跑**它的中间下游时:
> ```text
> 改 brief 并重跑 brief  →  audience/selling 直接子 stale ✓
> 但 claim/headline/…(更下游)未重跑  →  其【直接上游】output.text 没变  →  指纹没变  →  其 cacheKey 没变  →  ✗ 不会自动 stale
> ```
> 即 **cacheKey 链式级联只能传一层**。要让 stale 沿整条 DAG 传下去,必须由 `isStale` **递归 OR 上游的 stale**(上式第二项)兜底,**不能**指望 cacheKey 自动级联。
> 这也是 §7.3「审核转 stale 撤销 approved」与 §8「release 只从非 stale 上游打包」能真正生效的前提:祖先一变,后代(含审核/发布)立即 stale。

### 7.3 审核节点转 stale 的强约束

> [!danger] **审核节点(`type=="review"`)一旦被判定为 `stale`,必须同时执行:**
> ```text
> review.status     = "pending"
> review.approvedBy = null
> ```
> 理由:审核结论是针对**当时那份内容**做出的;内容已过期,旧的 approved 结论无效,必须撤销并要求重新人工裁决。

---

## 8. 通过 (APPROVED) — 仅人工

| 规则 | 说明 |
| --- | --- |
| 置位入口 | **仅**用户在审核节点 Inspector 点击「标记为 approved」 |
| `approvedBy` | 置为 `"manual"`(P0 无鉴权体系) |
| 自动化禁令 | mock run / 拓扑全跑 / 任何自动化路径**绝不**置 `approved` —— 审核节点经 mock run 只能到 `needs-review` |
| 失效 | 审核节点转 `stale` 时自动撤销(§7.3) |
| 发布门禁 | `release` 节点**只能**从「`status==approved` 且 **非** `stale`」的上游审核节点打包;否则拒绝并写 log |

---

## 9. mock 运行 (MOCK RUN —「模拟生成」)

对某节点点击「模拟生成」时:

1. `status → running`(同步过场)。
2. 计算 `text` —— **确定性占位文本,纯函数**,输入为:
   - `type` 类型标签;
   - **填充后**的 `promptTemplate`(`{{upstream}}` 替换为各上游 `output.text` 的有序拼接);
   - `params` 摘要;
   - `refs` 摘要。
   > [!danger] **严禁 LLM / 网络 / 随机数(no RNG)进入 `text`**,否则指纹不稳定、全图永远 stale。`producedAt` 时间戳**只**进元数据,不进 `text`;且 `producedAt` 本身也**确定性派生自 `cacheKey`(非墙钟 `new Date()`)**,见 §4.1——否则重导出逐字节漂移。
3. 写 `output`:
   ```text
   output = {
     text,
     fingerprint:          hash(text),
     producedFromCacheKey: cacheKey(node),   // 当前 cacheKey 快照
     producedAt:           deterministicProducedAt(cacheKey)   // ISO 串但确定性派生(非墙钟),见 §4.1
   }
   ```
4. 状态落地:**非审核节点 → `done`;审核节点 → `needs-review`(绝不 `approved`)**。
5. **重算全图 `cacheKey`**,据 §7(含递归传递)重新标记全图 `stale`:本节点指纹变化使直接下游漂移,更下游经 `isStale` 递归 OR 上游 stale 而连带过期。
6. 追加一条 `run` 日志(带时间)。

> [!note] 顶部「模拟运行全部」按**拓扑序**对全图依次执行上述流程。

---

## 10. `layout.json` 字段(仅坐标/视图)

```jsonc
{
  "schemaVersion": "p0.1",
  "workflowId": "wf-...",            // 与 workflow.json 对应
  "positions": {                     // 节点 id → 画布坐标
    "n-brief":    { "x": 40,  "y": 60  },
    "n-audience": { "x": 320, "y": 20  }
  },
  "view": { "zoom": 1.0, "pan": { "x": 0, "y": 0 } }  // 画布缩放与平移
}
```

> [!info] `layout.json` **只**含坐标与视图,与内容/语义完全解耦。删除它不丢任何文案内容,仅丢失摆位。

---

## 11. `export.canvas` 字段(Obsidian JSON Canvas v1.0,单向)

派生自 `workflow.json`(内容/状态)+ `layout.json`(坐标),输出标准 JSON Canvas v1.0。

```jsonc
{
  "nodes": [
    {
      "id": "n-brief",
      "type": "text",                 // 固定 "text"
      "x": 40, "y": 60,               // 取自 layout.positions
      "width": 260, "height": 140,    // 固定/按内容估算
      "color": "1",                   // 按节点类型映射的字符串 "1".."6"
      "text": "## 📋 项目 Brief — 项目 Brief\nstatus: empty\n<output 前 120 字>"
    }
  ],
  "edges": [
    {
      "id": "e-1",
      "fromNode": "n-brief", "fromSide": "right",   // 输出口固定右侧
      "toNode":   "n-audience", "toSide": "left"    // 输入口固定左侧
    }
  ]
}
```

### 11.1 节点 `text` 模板
```text
## {icon} {typeLabel} — {title}
status: {status}
{output.text 的前 120 字}
```

### 11.2 颜色映射(`color` 为字符串 `"1"`..`"6"`)
| 类型组 | color |
| --- | --- |
| `brief` | `"1"` |
| `audience` / `selling` | `"2"` |
| `claim` | `"3"` |
| `headline` / `body` | `"4"` |
| `variants` | `"5"` |
| `review` / `release` | `"6"` |

### 11.3 单向性(无回写)
> [!danger] `.canvas` 是**单向可视留痕**。`workflow` → `.canvas` 是唯一方向。**不存在**从 `.canvas` 解析/导入/回写 `workflow.json` 或 `layout.json` 的任何路径。在 Obsidian 里挪动 `.canvas` 节点不会、也不应回流到工作台。

---

## 12. SEED 默认流水线

打开即见的真实 DAG(节点出厂带默认 `promptTemplate` + `params`):

```text
brief ──► audience ─┐
brief ──► selling ──┴─► claim ──► headline ─┐
                              └─► body ─────┴─► variants ──► review ──► release
```

对应 `edges`:

| edge | source → target |
| --- | --- |
| 1 | `brief → audience` |
| 2 | `brief → selling` |
| 3 | `audience → claim` |
| 4 | `selling → claim` |
| 5 | `claim → headline` |
| 6 | `claim → body` |
| 7 | `headline → variants` |
| 8 | `body → variants` |
| 9 | `variants → review` |
| 10 | `review → release` |

> `claim.inputs.upstreamNodeIds = [audience, selling]`、`variants.inputs.upstreamNodeIds = [headline, body]` —— 均由上述 `edges` 派生(§4.1),非手写。

---

## 13. UI 约定(工作台风格 / 流水线 DAG)

紧凑、暖中性极简(workbench),无 hero/landing 装饰;是**流水线 DAG**,不是自由白板。

| 区域 | 职责 |
| --- | --- |
| **左栏 · 节点库** | 9 个类型按钮,点击把对应类型节点加入画布 |
| **中部 · DAG 画布** | 绝对定位节点卡;指针拖拽移动(更新 `layout.positions`);SVG overlay 画连线(elbow/bezier);点节点选中;从右侧输出口 `pointerdown` 拉临时线、在另一节点左侧输入口 `pointerup` 建边;**加边前做环检测,自环/成环则拒绝并写 log**;卡片显示「图标+类型名 / 标题 / 状态徽标(配色) / stale ⚠」 |
| **右栏 · Inspector** | 编辑 标题 / `promptTemplate`(textarea) / `params`(键值) / `refs`(增删 vault-note·text);只读显示 `output`(带 stale 徽标)与 `status`;审核节点额外有 `notes` + 「标记为 approved」/「请求修改」;通用「模拟生成」按钮 |
| **底部 · 日志面板** | `stale` / `run` / `export` / `approve` / **建边拒绝** 等事件(带时间) |
| **顶部 · 工具条** | 模拟运行全部(拓扑序) / 导出 `workflow.json` / 导出 `layout.json` / 导出 `.canvas` / 重置 |

---

## 14. 约束 (CONSTRAINTS)

- 原生 HTML/CSS/JS **单文件**,**无外部库/CDN**,`file://` 可直接打开。
- 暖中性极简(workbench),不要 hero/landing 风。
- 代码须真实可运行、**无语法错误**。
- 全 UI 文本中文优先。
- 三个导出文件 + 应用内下载按钮一一对应(`workflow.json` / `layout.json` / `export.canvas`)。