---
文档编号: 平台-档-2026-LES-OBS
文档类型: 平台层 lessons · Obsidian wikilink resolver 行为 + DOM probe util
版本: v1.0
状态: 活跃 · 提层自 IDB lessons.md L-002 + L-003 v2 子模式 4 + 子模式 6
最后更新: 2026-05-22
maintainer: ["@marx"]
ACCESS LEVEL: PLATFORM
aliases: [LES-OBS, Obsidian-wikilink-治理]
---

# 平台-档-2026-LES-OBS · Obsidian wikilink resolver 行为 + DOM probe util

> 文档编号:平台-档-2026-LES-OBS
> 文档类型:平台层 lessons · Obsidian 静态行为约束(跨 IP 共享)
> ACCESS LEVEL:PLATFORM

---

## 0. 这份文档是什么

整合 vault 中所有关于 **Obsidian wikilink resolver 静态行为** 的 lessons + DOM probe 实证 util。

源条目(IDB lessons.md):

| 编号 | 描述 | 状态 |
|------|------|------|
| **L-002** | Obsidian wikilink resolver 不消费 frontmatter aliases · 五大诊断 | 完整内容仍在 [[lessons\|IDB lessons]] · 本文为提层索引 + key takeaway |
| **L-003 v2 子模式 4** | 接力卡红链白名单含 false positive(代码块 / inline code / .template 内 wikilink 字符串) | 同上 |
| **L-003 v2 子模式 6** | Obsidian wikilink filename-based · 不 fallback `directory/_index.md` | 同上 |

提层目的:让其他 IP(Mnemosyne / 后续)能直接引用 `[[平台-档-2026-LES-OBS Obsidian wikilink + DOM probe|平台-档-2026-LES-OBS]]` 而不需通过 IDB lessons.md(IDB-internal scope)间接引用。

---

## 1. L-002 五大诊断 · key takeaway

**核心结论**:本 vault Obsidian wikilink resolver **不消费 frontmatter aliases**。**唯一 ground truth 是 UI 渲染的 DOM**。

五大诊断(本 vault 实测,跨 Obsidian session 仍有效):

1. **wikilink resolver 不查 alias map** · 只走 filename + path-based fuzzy match。aliases 字段**只服务于** autocomplete / Quick Switcher / 未来修复预埋,**不服务于** `[[X]]` wikilink 解析
2. **临时方案 = pipe syntax** `[[长名|短名]]`(robust 解 · 全 vault L-002 严选)
3. **.template 后缀文件不进索引**(`template_in_md_list: false`)— 模板内 wikilink **永远不会**被 unresolvedLinks 报告,**无论对错都不被验证**。模板设计必须 pipe syntax(实例化前无法验证)
4. **Obsidian preview view 有独立 HTML cache**,源文件改了 view 不一定 invalidate · `previewMode.rerender(true)` 或 detach + new leaf 才强刷
5. **Obsidian 长文档默认 virtualized rendering** · DOM 里只有当前视口的 anchor · probe 前必须 `applyScroll(目标行号-5)` + sleep ≥ 1.5s

**不能信**(各自有滞后或盲区):
- `unresolvedLinks` 表(滞后)
- `getFirstLinkpathDest` API(本 vault 不查 alias)
- `getLinkSuggestions`(只服务 autocomplete)
- `frontmatter.aliases`(只是 metadata)

**完整事件 + 关联**:[[lessons|IDB lessons]] L-002

---

## 2. L-003 v2 子模式 4 · wikilink false positive 过滤

**核心结论**:接力卡 / 文档列出的"预期红链"可能包含**非真红链**(false positive)。

3 类 false positive(实测验证):

| 类型 | 实例 | 实证位置 |
|------|------|---------|
| **markdown 代码块**(` ```yaml...``` `)内 wikilink 字符串 | `[[回响会]]` | [[三联枢纽规范]] L61 in `yaml` block |
| **inline code**(反引号)内 wikilink 字符串 | `[[反链档案]]` | [[反链待办工作法]] L119 |
| **.template 后缀文件**(L-002 附 1) | `[[共享角色档案]]` | `_剧元数据.md.template` L180 |

**应对**:**不能纯 grep `\[\[.*\]\]` 字符串匹配验红链** · 必须用 `app.metadataCache.unresolvedLinks` 实测过滤,或 DOM probe 四步法(本文 §4)

**完整事件 + 关联**:[[lessons|IDB lessons]] L-003 v2 子模式 4

---

## 3. L-003 v2 子模式 6 · Obsidian wikilink filename-based · 不 fallback `directory/_index.md`

**核心结论**:Obsidian wikilink resolver 是 strict filename-based / path-based,**不会自动 fallback** 到目录入口文件。

| wikilink 形式 | 解析行为 |
|---|---|
| `[[X]]`(直接目录名) | **NULL** ❌ · 不 fallback 到 `X/_index.md` |
| `[[A/B]]`(完整路径但无文件 `A/B.md`) | **NULL** ❌ · 不 fallback 到 `A/B/B.md` |
| `[[X/_index]]` 或 `[[A/B/_index]]` | ✅ 解析(明确 path-based) |
| `[[X]]` 当存在 `X/X.md` | ✅ filename fuzzy match 命中 |

**应对**(两种真解法):

| 解法 | 操作 | 优劣 |
|------|------|------|
| **(i) wikilink 改 pipe syntax** | `[[X]]` → `[[X/_index\|X]]`(显示文字一致 · 解析到具体文件) | 不动文件名 · 需改 N 处 wikilink |
| **(ii) `_index.md` rename 同目录内同名 md** ✅ **2026-05-21 B5 实证有效** | `X/_index.md` → `X/X.md`(filename fuzzy match 命中) | wikilink 0 改 · `_index` 命名约定丢失(小代价)|

**实测样本**(2026-05-21 Phase 2 B5):5 个 `_index.md` rename 为目录同名 md + 1 处完整路径 wikilink 改短形 = **19 处目录路径红链全消**(metadataCache 实测 0 unresolved)。

**完整事件 + 关联**:[[lessons|IDB lessons]] L-003 v2 子模式 6

---

## 4. DOM probe 四步法 · 原版 + 改进版

### 4.1 原版(L-002 附 3 · 2026-05-21 立)

```js
// Step 1: force rerender(清 preview HTML cache)
await leaf.view.previewMode.rerender(true);

// Step 2: scroll into viewport(virtualized rendering 限制)
leaf.view.applyScroll(目标行号 - 5);

// Step 3: wait async render
await new Promise(r => setTimeout(r, 1800));

// Step 4: DOM probe
const anchors = leaf.view.containerEl.querySelectorAll("a.internal-link");
// 查 class · 是 "internal-link"(绿) 还是 "internal-link is-unresolved"(红)
```

**已知限制**(2026-05-21 B5 实测):**多 leaf 切换后 view 不热加载** · 在 obsidian-cli `eval` 中跑多个 probe 时,第 2-N 个 probe 因 leaf 切换 view 未初始化,返回 0 anchor(不是 fail,是 obsidian-cli `openFile` API 限制)。

### 4.2 改进版 v2(2026-05-21 B5 收尾 · follow-up 5 立)

```js
async function domProbeV2(path, line, targetText) {
  const file = app.vault.getAbstractFileByPath(path);
  if (!file) return {path, error: "file not found"};

  // 改进 1:用 getLeaf(true) 创建新 leaf,不复用 active
  const leaf = app.workspace.getLeaf(true);
  await leaf.openFile(file, {state: {mode: "preview"}, active: true});

  // 改进 2:轮询等 previewMode 真初始化(比单一 setTimeout 鲁棒)
  let waitCount = 0;
  while (!leaf.view.previewMode && waitCount < 20) {
    await new Promise(r => setTimeout(r, 100));
    waitCount++;
  }

  // Step 1-3(原四步法)
  if (leaf.view.previewMode?.rerender) leaf.view.previewMode.rerender(true);
  if (leaf.view.applyScroll) leaf.view.applyScroll(Math.max(0, line - 5));
  await new Promise(r => setTimeout(r, 2500));  // 增到 2500ms 防 slow render

  // Step 4:增强 DOM probe(同时记录 active markdown leaves 数 · 帮助 debug)
  const containerEl = leaf.view.containerEl;
  const anchors = containerEl.querySelectorAll("a.internal-link");
  const allLeaves = [];
  app.workspace.iterateAllLeaves(l => {
    if (l.view.getViewType() === "markdown") {
      allLeaves.push(l.view.file?.path || "untitled");
    }
  });

  const matches = [];
  anchors.forEach(a => {
    const tx = (a.textContent || "").trim();
    const dh = a.dataset?.href || a.getAttribute("data-href") || "";
    if (!targetText || tx.includes(targetText) || dh.includes(targetText)) {
      matches.push({
        text: tx, class: a.className, dataHref: dh,
        isUnresolved: a.classList.contains("is-unresolved")
      });
    }
  });

  return {
    path: path.split("/").pop(), line, targetText,
    anchorTotal: anchors.length, matchCount: matches.length,
    matches: matches.slice(0, 10),
    activeMarkdownLeaves: allLeaves.length
  };
}
```

**改进点**:
1. `getLeaf(true)` 创建新 leaf 不复用 active leaf · 避免 view 状态污染
2. 轮询等 `previewMode` 初始化 · 比固定 setTimeout 鲁棒
3. wait 时间 1800ms → 2500ms · 兜底 slow render(中文长文档)
4. 增 `activeMarkdownLeaves` 字段 · 帮助 debug 多 probe 场景

**已验证 @ 2026-05-22 · Phase 3 任务 B-2 · 多 probe 序列实测 · 发现 v2 缺陷 2 个**

实测矩阵(claudian-2026-05-22 跑 obsidian-cli eval 全链路):

| probe | 文件 | line | targetText | anchorTotal | matchCount | 结论 |
|---|---|---|---|---|---|---|
| 1 | Mnemosyne README | 84 | "5DIM" | 4 | **0** ⚠️ | scroll 不准 · anchor 抓到但视口不含 |
| 2 | task/memory.md | 1 | "鱼骨图" | 3 | **1 ✓** | ✓ `Mnemosyne 通用鱼骨图-长篇` · isUnresolved=true |
| 3 | README-IDB | 1 | "CLAUDE-IDB" | **0** ⚠️ | 0 | view 未充分渲染 · L1=frontmatter |

**v2 缺陷 1 · `applyScroll(line - 5)` 行号策略不可靠**:用 vault 源行号 · 但 Obsidian preview **渲染后显示行号 ≠ 源行号**(frontmatter 折叠 / callout / 长 paragraph 换行均改变)。probe 1 失败因 scroll 到错位 · probe 3 失败因 L1=frontmatter 无对应渲染位置。

**v2 缺陷 2 · `getLeaf(true)` 不 detach 导致 leaves 累增**:多 probe 序列实测 leaves 5 → 6 → 7(每 probe +1)· 资源泄漏 · 长期影响 Obsidian 性能。本次实测后用 `leaves.slice(1).forEach(l => l.detach())` 手动清理回 1。

**v2 既有 4 改进点实测评分**:

| §4.2 v2 改进点 | 评分 |
|---|---|
| 1. `getLeaf(true)` 不复用 active | ✓ work · 但暴露需 detach |
| 2. 轮询等 previewMode 初始化 | ⚠️ 部分有效 · 渲染慢时 anchor 仍 0(probe 3) |
| 3. wait 1800→2500ms | ⚠️ 仍可能不够 |
| 4. `activeMarkdownLeaves` debug 字段 | ✓ 帮助实测发现 leaves 累增 |

**结论**:v2 在单文件 + 正确 line 选择下可信(probe 2 ✓)· 多 probe 序列下部分失败(probe 1/3 ⚠️)· 留 v3 改进 见 §4.2.1。

### 4.2.1 v3 改进版(2026-05-22 B-2 实测后立)

```js
async function domProbeV3(path, targetText) {
  const file = app.vault.getAbstractFileByPath(path);
  if (!file) return {path, error: "file not found"};
  const leaf = app.workspace.getLeaf(true);
  try {
    await leaf.openFile(file, {state: {mode: "preview"}, active: true});

    // v2 保留:轮询等 previewMode 真初始化
    let waitCount = 0;
    while (!leaf.view.previewMode && waitCount < 20) {
      await new Promise(r => setTimeout(r, 100));
      waitCount++;
    }
    if (leaf.view.previewMode?.rerender) leaf.view.previewMode.rerender(true);
    await new Promise(r => setTimeout(r, 2500));

    // v3 改进 2:遍历找含 targetText 的 anchor · scrollIntoView 替代 applyScroll(不依赖源行号)
    const containerEl = leaf.view.containerEl;
    const allAnchors = containerEl.querySelectorAll("a.internal-link");
    let targetAnchor = null;
    allAnchors.forEach(a => {
      const tx = (a.textContent || "").trim();
      const dh = a.dataset?.href || a.getAttribute("data-href") || "";
      if (!targetAnchor && (tx.includes(targetText) || dh.includes(targetText))) {
        targetAnchor = a;
      }
    });
    if (targetAnchor) targetAnchor.scrollIntoView({block: "center"});
    await new Promise(r => setTimeout(r, 500));  // 二次渲染等

    // v3 改进 4:二次抓(scroll 后可能更多 anchor 渲染入视口)
    const finalAnchors = containerEl.querySelectorAll("a.internal-link");
    const matches = [];
    finalAnchors.forEach(a => {
      const tx = (a.textContent || "").trim();
      const dh = a.dataset?.href || a.getAttribute("data-href") || "";
      if (tx.includes(targetText) || dh.includes(targetText)) {
        matches.push({
          text: tx, isUnresolved: a.classList.contains("is-unresolved")
        });
      }
    });
    return {
      path: path.split("/").pop(), targetText,
      anchorTotal: finalAnchors.length, matchCount: matches.length,
      matches: matches.slice(0, 10)
    };
  } finally {
    leaf.detach();  // v3 改进 1:try/finally 保 detach 必跑 · 防 leaves 累增
  }
}
```

**v3 关键改动 4 点**:

1. **probe 后 detach**:`try/finally` 保 `leaf.detach()` 必跑(即使 probe 中途抛错)· 修 v2 缺陷 2
2. **`scrollIntoView` 替代 `applyScroll`**:不依赖 vault 源行号 · 用 anchor 文本定位 · 修 v2 缺陷 1
3. **API 简化**:`(path, targetText)` · 移除 line 参数(行号策略整体不可靠)
4. **二次抓 anchor**:scroll 后 querySelectorAll 重跑 · 防视口外 anchor 不被发现

**未验证**:v3 本身**未在多 probe 序列中复测**(本次 B-2 时间内只立稿 · 留下一次 Phase 3 任务实证)· 应用 L-003 v2 子模式 1 snapshot 透明度。

**保留 v2 兼容**:既有 IP 调用 v2 API `(path, line, targetText)` 的代码不受影响 · v3 是另一函数(`domProbeV3`)· 不覆盖。

### 4.3 metadataCache 辅助验证(快速 baseline)

```js
// 验证整个 wikilink 在 vault 中的解析状态
const dest = app.metadataCache.getFirstLinkpathDest(wikilink, "");
// dest = null → 红链 / dest = TFile → 绿链(解析到具体文件)

// 抓全 vault 所有未解析 wikilink
const u = app.metadataCache.unresolvedLinks;
// 结构:{ "<source file>": { "<target string>": <count> } }
```

⚠️ **L-002 警告**:`metadataCache` 是**滞后的**(改文件后需 reload 才更新)· 跨平台 sync 时可能漂移。**真 ground truth 仍是 DOM probe 四步法**。但 metadataCache 适合**快速 baseline + 全 vault 扫描**。

---

## 5. 应用场景

任何创作/治理动作涉及 wikilink 时,应**先**:

- [ ] 1. 用 `getFirstLinkpathDest` 验目标 wikilink 是否解析(快速 baseline)
- [ ] 2. 若不解析 · 看是否在 inline code / yaml 块 / .template(L-003 v2 子模式 4 · false positive 过滤)
- [ ] 3. 若不在以上 · 看是否目录路径形式(L-003 v2 子模式 6 · 必须解法 (i) pipe syntax 或 (ii) rename)
- [ ] 4. 若需 UI 级 ground truth · 跑 DOM probe 四步法(本文 §4.1 原版 / §4.2 改进版)
- [ ] 5. 修复后 reload metadataCache · 复跑 step 1 确认

---

## 关联文档

- 源(完整内容):[[lessons|IDB lessons]] L-002 + L-003 v2 子模式 4 + 子模式 6
- 同平台 lessons:[[平台-档-2026-LES-DUO dual-Claude 协同工作法|LES-DUO]] / [[平台-档-2026-LES-DAN PARA 重构 dangling references|LES-DAN]]
- 入口:[[平台层-lessons-全局]]
- 治理:[[轻重提案二轨规范]] / [[跨IP修改广播协议-10人轻量版|跨 IP 修改广播协议]]

## Changelog

- **v1.1** · 2026-05-22 · @marx + @claudian · Phase 3 任务 B-2 多 probe 序列实测 · §4.2 「未验证」段更新为「已验证 + 发现 v2 缺陷 2 个」(applyScroll 行号策略不可靠 + leaves 累增)· 新增 §4.2.1 v3 改进版 util(scrollIntoView 替代 applyScroll + try/finally detach + API 简化移除 line 参数)· 实测时 obsidian-cli eval 跑全链路 3 probe + 1 清理
- **v1.0** · 2026-05-21 · @marx + @claude · Phase 2 收尾段 follow-up 3 · 提层自 IDB lessons.md(L-002 + L-003 v2 子模式 4 + 子模式 6)+ follow-up 5 DOM probe 改进版 util 嵌入 §4.2(单文件 covered 两个 follow-up)

---

> 平台。
