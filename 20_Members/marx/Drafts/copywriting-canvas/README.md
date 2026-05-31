# 文案工作台画布化 — P0 原型

> [!info] schemaVersion `p0.1` · NO LLM · mock only · 单文件 · 零依赖 · `file://` 可开
> 全部 UI 中文优先。暖中性极简「workbench」风,不是营销 landing。

---

## 这是什么

这是一个 **P0 验证原型**,只回答一个问题:

> **「文案工作台」这条工作流,适不适合用「节点式画布(DAG)」来组织?**

它把文案生产拆成一条**流水线 DAG**:Brief → 受众 / 卖点 → 主张 → 标题 / 正文 → 变体 → 人工审核 → 发布包。每个环节是画布上的一个节点,节点之间用连线表达「谁是谁的上游」,上游一变、下游自动标记「过期(stale)」。

P0 的三条边界,先写死在这里,免得验证时跑偏:

- **不接真实模型**。所有「生成」都是 mock(确定性占位文本,纯函数,无网络、无 RNG)。我们验证的是**交互范式**,不是文案质量。
- **不改现有入口**。这是一个**独立的单文件 `prototype.html`**,跟现有任何系统/产品入口完全隔离,删掉它不影响任何东西。
- **低风险**。零依赖、零构建、零后端、零写盘(导出走浏览器下载)。双击即开,看完即扔。

> [!warning] P0 不验证什么
> 不验证文案好不好、不验证模型选型、不验证多人协作/鉴权、不验证持久化存储。这些都是 P1 以后的事。P0 只问「画布范式是否成立」。

---

## 如何打开

三选一,都不需要安装任何东西:

1. **双击** `prototype.html`(最省事)。
2. 浏览器地址栏直接敲 `file:///…/prototype.html`。
3. (可选)想用更干净的本地地址,在文件所在目录起一个静态服务器:

```bash
python3 -m http.server 8000
# 然后浏览器打开 http://localhost:8000/prototype.html
```

> [!note] 为什么三种都行
> 因为原型是**原生 HTML/CSS/JS 单文件,无外部库 / 无 CDN**。它不依赖任何网络请求,所以 `file://` 协议下也能完整运行。本地起 server 只是为了让某些浏览器的 file:// 限制更宽松,不是必须。

---

## 支持哪些操作

| 操作 | 在哪做 | 说明 |
|---|---|---|
| **加节点** | 左栏「节点库」 | 9 个类型按钮,点一下就在画布上加一个对应类型的节点(带合理的默认 promptTemplate + params)。 |
| **连线(建边)** | 画布 | 从节点**右侧输出口** `pointerdown` 拉一条临时线,在另一节点**左侧输入口** `pointerup` 落下即建边。**防自环、防成环**:加边前做环检测,会成环就拒绝并记一条日志。 |
| **拖拽** | 画布 | 指针拖动节点卡移动位置(只更新 `layout` 里的坐标,不动语义)。 |
| **编辑(Inspector)** | 右栏 | 选中节点后,编辑标题、`promptTemplate`、`params`(键值)、`refs`(增删 vault-note / text 引用);只读查看 `output` 与 `status`。 |
| **模拟生成** | Inspector | 对单个节点点「模拟生成」,产出确定性占位文本(详见下文)。 |
| **手动 approve** | Inspector(仅审核节点) | 审核节点额外有 `notes` + 「标记为 approved」/「请求修改」按钮。**approved 只能由人手动置位**。 |
| **模拟运行全部** | 顶部工具条 | 按**拓扑序**对全图依次 mock run。 |
| **导出三种文件** | 顶部工具条 | `workflow.json` / `layout.json` / `export.canvas`,各一个下载按钮。 |
| **重置** | 顶部工具条 | 回到 seed 默认流水线。 |
| **看事件** | 底部日志面板 | stale / run / export / approve / 建边拒绝 等事件,都带时间戳。 |

### 节点类型(9 种)

`brief`(项目 Brief,根节点,无上游) · `audience`(受众) · `selling`(卖点) · `claim`(主张) · `headline`(标题) · `body`(正文) · `variants`(变体) · `review`(人工审核) · `release`(发布包,终点)。

### 状态徽标(node.status)

`empty`(无输出) · `ready`(上游齐备未跑) · `running`(mock 运行中,瞬时) · `done`(非审核节点有新鲜输出) · `needs-review`(审核节点有输出待裁决) · `approved`(审核节点人工通过) · `stale`(⚠ cacheKey 漂移,**或任一上游 stale**) · `error`(预留态,P0 mock 同步无失败路径,不会写入)。

### 「模拟生成」到底做了什么

- 文本是**纯函数**,只由 `(类型标签 + 填充后的 promptTemplate + params 摘要 + refs 摘要)` 决定,其中 `{{upstream}}` 被替换为上游输出的拼接。
- **严禁 LLM / 网络 / 随机数**进入文本——否则指纹不稳定,stale 检测就废了。
- 产出后:写 `output{text, fingerprint, producedFromCacheKey, producedAt}`;非审核节点 → `done`,审核节点 → `needs-review`(**绝不自动 approved**);重算全图 cacheKey,沿链标记下游 stale;追加一条 `run` 日志。

> [!important] approved 与 release 的红线
> - **任何 mock run / 自动化绝不置 approved**。`approved` 只能由用户在审核节点手动点出来,`approvedBy="manual"`(P0 无鉴权)。
> - **`release` 只能从「status==approved 且非 stale」的上游审核节点打包**。审核过期内容失效:审核节点一旦转 stale,`review.status` 自动重置为 `pending`、`approvedBy` 清空。

---

## 三个导出文件各是什么 + 边界

| 文件 | 内容 | 角色 |
|---|---|---|
| `workflow.json` | 节点的**内容 + 语义**(type / title / promptTemplate / params / inputs / output / review / cacheKey / status)+ `edges` 拓扑。**不含任何坐标 / 视图**。 | **唯一真理源(SSOT)** |
| `layout.json` | `{ schemaVersion, workflowId, positions:{id:{x,y}}, view:{zoom,pan} }`。**只有坐标 / 视图**。 | 布局,与语义**分离** |
| `export.canvas` | Obsidian JSON Canvas v1.0,**单向可视留痕**。 | 给眼睛看的快照 |

> [!info] 为什么 workflow 和 layout 要拆开
> 内容/语义(workflow)和「节点摆在哪、缩放多少」(layout)是两种生命周期完全不同的东西。拆开后,语义可以脱离任何画布坐标独立存在、独立比对、独立喂给下游;布局怎么乱拖都不污染真理源。这是刻意的分离,不是偷懒。

> [!info] `.canvas` 是**单向**的
> `export.canvas` 由 workflow + layout 渲染而来:
> - 每个节点是一个 `type:"text"` 的 canvas node,`x/y` 取自 layout,`color` 按类型取字符串 `"1"`..`"6"`,`text` 形如:
>   ```
>   ## {icon} {typeLabel} — {title}
>   status: {status}
>   {output 前 120 字}
>   ```
> - 每条边是 `{id, fromNode, fromSide:"right", toNode, toSide:"left"}`。
>
> **明确声明:没有任何从 `.canvas` 导入 / 回写 workflow 的路径。** 在 Obsidian 里改了 `.canvas` 不会、也不该影响 workflow。它就是一张可分享、可归档的可视截图。

---

## 数据模型坑规避要点

详细字段定义见 [[schema.md]]。这里只点几个**最容易踩、踩了就全盘错**的地方:

> [!danger] 单一拓扑真理源:`edges` 说了算,别搞双真理源 battle
> 图的依赖关系**只**由 `edges` 表达(`edges` 是拓扑的唯一真理源)。`node.inputs.upstreamNodeIds` 是**派生量**——它等于「所有 `target == 本节点` 的边的 `source`」,在 `edges` 一变动就**重算同步**。
> **千万不要把 upstreamNodeIds 当成可独立编辑的真理源**,否则它和 `edges` 会打架,图就坏了。

> [!danger] cacheKey 必须正好这样组合
> ```
> cacheKey(node) = hash(join("|", [
>   schemaVersion,
>   modelProfile.id,
>   promptTemplate,
>   stableStringify(params),
>   upstreamNodeIds(有序).map(id => fp(id) ?? "EMPTY").join(",")
> ]))
> ```
> - `params` 必须 **stableStringify**(键有序),否则键序抖动会假性触发 stale。
> - 上游必须**先排序**再取指纹拼接,否则顺序抖动会假性触发 stale。
> - 无输出的上游记 `"EMPTY"`。

> [!danger] fingerprint 与 stale 的因果链(多级传递)
> - `fp(node) = hash(output.text)`,**非加密哈希(内联 cyrb53)**,只用于变更检测;**无输出则无指纹**。
> - **stale 判定**:节点 stale 当 `(有 output 且 cacheKey(node) !== output.producedFromCacheKey)` **或** `(任一上游 stale)`。后半句是沿 DAG 传递的关键。
> - **为什么不能只靠 cacheKey 自动级联**:cacheKey 的上游分量只纳入**直接上游**的 `output.text` 指纹(SPEC 五分量,只看一层)。中间节点尚未重跑时它的 `output.text` 没变 → 指纹没变 → 更下游 cacheKey 不会变。所以跨层传递必须由 `isStale` **递归 OR 上游 stale** 实现,不能指望 cacheKey 链式自动级联。**每次改动后重算全图**,不要「只算被改的那个」。

> [!danger] 审核节点转 stale 必须连带失效审核结论
> 审核节点一旦变 stale,`review.status` **必须重置为 `pending`**、`approvedBy=null`。因为它之前 approve 的是旧内容,旧结论对新内容无效。漏掉这一步会导致「approved 了过期内容」——这是 P0 最危险的语义 bug。

---

## P0 no-go 证伪标准

> [!caution] 本节是验证的硬门槛。命中任意一条 → **P1 no-go(暂不进入 P1)**。
> 验证规模(下限,必须满足后才看证伪条目):
> **至少 3 个真实写手 × 每人 2 个真实文案任务**(即 ≥ 6 次真实任务观测)。用真实写手、真实任务,不是团队内部空跑。

逐条证伪标准:

1. **绕开节点流程 → P1 no-go**
   若 **超过 50%** 的任务里,用户**绕开节点式流程**——即不靠「加节点 / 连线 / 沿 DAG 推进」,而是**只在 Inspector 里直接堆草稿**(把工作台当成一个文本框用)——则说明画布范式没有被真正采纳,**判 P1 no-go**。

2. **理解不了「上游变更导致下游 stale」→ P1 no-go**
   若用户在 **5 分钟内无法理解**「改了上游、下游为什么会被标记 stale(过期)」这个核心机制,说明 stale 的可解释性不过关,**判 P1 no-go**。

3. **`.canvas` 复现不稳定 → P1 no-go**
   若导出的 `export.canvas` **不能稳定复现同一个 workflow 的可视结构**(同一份 workflow+layout 多次导出、或在 Obsidian 里打开后,节点/连线的可视结构不一致或与画布对不上),说明可视留痕不可信,**判 P1 no-go**。

> [!note] 怎么算「通过」
> 上述三条**均不命中**,且 ≥ 6 次真实任务里画布范式被自然采纳,才算 P0 验证通过、可以考虑进入 P1。

---

## 已知未解决风险 / 进入 P1 需改的现有系统(暂不改)

> [!warning] 下列均为**已知、刻意未做**的事项。P0 不碰,记录在此供 P1 决策。

**P0 自身的已知未解决风险:**

- **mock 文本无真实质量信号**。确定性占位文本能验证交互,但验证不了「文案到底好不好」「上游改动是否真的让下游内容更好」。
- **非加密哈希存在碰撞理论可能**(cyrb53)。P0 规模下可忽略,但不能用于安全/防篡改场景。
- **零持久化**。刷新即丢,全靠手动导出三件套;没有自动保存、没有版本历史。
- **无并发 / 无鉴权**。`approvedBy="manual"` 是占位,单机单人假设;多人同时编辑行为未定义。
- **`params` 编辑器只支持扁平键值**;嵌套/复杂 params 在 P0 未覆盖,可能与未来真实模型参数对不上。
- **环检测只在「加边」时做**;若未来允许批量导入 edges,需要补一次全图环检测。
- **`.canvas` 是单向快照**:在 Obsidian 里手改了 `.canvas` 的任何修改都会在下次导出时被覆盖,且不回写 workflow——这是设计,但对用户而言是一个需要明说的「陷阱」。

**进入 P1 需要改、但 P0 阶段明确不动的现有系统:**

- **接入真实模型 / modelProfile**:把 `modelProfile.id="mock"` 换成真实模型路由,mock run 改为真实生成。涉及网络、密钥、配额、超时与失败重试——P0 全不碰。
- **持久化与多人协作后端**:workflow/layout 的存储、版本、锁、协同。
- **现有产品入口**:P1 才考虑把画布范式接进现有文案入口;P0 阶段**保持完全隔离,绝不改动现有入口**。
- **鉴权与审计**:真实的 `approvedBy`(谁批的)、审批留痕、权限分级。

> [!important] 一句话原则
> P0 期间,以上系统**一律不动**。先用这个零风险单文件原型把「画布范式是否成立」证伪/证成,再谈改任何真实系统。