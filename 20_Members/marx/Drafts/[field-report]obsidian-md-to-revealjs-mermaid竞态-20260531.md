---
文档类型: skill-field-report
skill: "obsidian-md-to-revealjs"
reporter: "marx"
date: "2026-05-31"
severity: "阻断"
status: "queued"
tags: [skill进化, field-report]
---

# Field Report · obsidian-md-to-revealjs · 2026-05-31

> mermaid 渲染竞态:多图 deck 中部分图渲染成"Syntax error"错误图。图源全部合法,bug 在 skill 生成的渲染引导 JS。

## 1. 真实输入 / 场景(必填)

把一份含 **9 张 mermaid `flowchart`** 的 Obsidian md 转成 reveal deck:

```
python3 ~/.claude/skills/obsidian-md-to-revealjs/convert.py \
  --source "20_Members/marx/中文长篇小说AI工具-演示稿源-20260530.md" \
  --output "20_Members/marx/中文长篇小说AI工具-团队演示稿-20260530.reveal.js.html" \
  --vault-root "/Users/marx13738460375/Documents/Obsidian Vault"
```

源里 9 张图均为标准 `flowchart`(含 subgraph / classDef / `&` 并联 / 带标签虚线边)。代表性一张:

```
flowchart TD
    A["中文母语范本 2-3 篇"] --> B["book-analyzer 式抽取"]
    B --> C1["平均句长+分布"]
    C1 & C2 & C3 & C4 --> D["YAML 风格卡"]
    F --> G{"style-linter 断言"}
    G -->|"通过"| H["P3 / Hermes"]
```

## 2. skill 实际产出(必填)

转换报告正常:`1 cover + 14 content = 15 slides`。但浏览器打开后,**9 张图里有 4 张渲染成 mermaid 的错误图**(炸弹图标 + "Syntax error in text / mermaid version 10.9.6"),且**哪几张报错不稳定**(本次是杀手锏一/二/三 + capstone)。

skill 生成的渲染引导 JS(`<script>` 块):

```js
mermaid.initialize({ startOnLoad: false, ... });
const renderMermaid = (root) => {
  const scope = root || document;
  const nodes = scope.querySelectorAll('pre.mermaid:not([data-processed])');
  if (!nodes.length) return;
  try { mermaid.run({ nodes: Array.from(nodes) }); }   // ← 异步
  catch (e) { console.warn('mermaid render skipped:', e); }
};
Reveal.on('ready', () => renderMermaid());
Reveal.on('slidechanged', e => renderMermaid(e.currentSlide));
```

**诊断证据**(浏览器内 JS 实测):
- 9 张图逐张 `await mermaid.render(id, src)` → **9/9 全部 OK**(源全合法)。
- 从生成的 HTML 解码出的 `pre.mermaid` 文本 → 与源**逐字一致**,单独 `mermaid.parse()` 通过。
- 即:报错只发生在 skill 的**就地批量渲染**,不在图源。

## 3. 哪里不对(必填)

- **异步竞态**:`mermaid.run()` 是异步的,`data-processed` 标记在渲染**完成后**才打。`Reveal.on('ready')` 批量渲染 9 张尚未打标时,初始 `slidechanged`(或 `hash:true` 引发的初始导航)又触发一次 `renderMermaid` → 同一批节点被**并发渲染两次**。第二次读到的是半成品 / 已替换的 SVG 文本 → mermaid 当作图源解析 → "Syntax error"。
- **`:not([data-processed])` 守卫对异步无效**:并发的两次调用在标记落地前都认为节点"未处理"。
- **非确定性**:命中哪几张取决于异步时序,每次可能不同 → 难复现、难自查。
- **`slidechanged` 重渲染**会让"翻回已渲染过的 slide"再次触发,放大问题。

## 4. 我期望的结果(必填)

- 每张图**有且仅渲染一次**,无论图数量多少、无论怎么前后翻页,都**不出现错误图**。
- 渲染对隐藏 slide(`display:none`)也成立(flowchart 实测在隐藏容器里能正常出 SVG)。

**已验证可行的修复**(我已手动打到那一份输出 HTML 上,9/9 转绿):

```js
let mmDone = false;
const renderAllMermaid = async () => {
  if (mmDone) return; mmDone = true;                 // 防重入
  const nodes = Array.from(document.querySelectorAll('pre.mermaid'));
  let i = 0;
  for (const el of nodes) {                          // 串行 await,杜绝并发
    if (el.getAttribute('data-processed')) continue;
    try {
      const { svg } = await mermaid.render('mmd-' + (i++), el.textContent);  // 唯一 id
      el.innerHTML = svg; el.setAttribute('data-processed', 'true');
    } catch (e) { console.warn('mermaid render error:', e); }
  }
};
Reveal.on('ready', renderAllMermaid);                // 仅 ready,不挂 slidechanged
```

要点:① 串行 `await` 替代并发 `mermaid.run` 批量;② 逐图 `mermaid.render` 用**唯一 id**;③ `mmDone` 防重入;④ 去掉 `slidechanged` 重渲染(全部在 ready 一次性渲完)。若仍想保留懒渲染,则必须在调用前**同步**打 `data-processed` 占位,再 await。

## 5. 可固化为断言?(帮后续写回归测试)

- [x] 可以(确定性、可 headless 自查)。加载并等 mermaid 渲染后:
  - 断言 A:`document.querySelectorAll('.mermaid [aria-roledescription="error"]').length === 0`
  - 断言 B:`[...document.querySelectorAll('.mermaid')].every(el => el.querySelector('svg') && !el.textContent.includes('Syntax error'))`
  - 回归夹具:**一份含 ≥6 张 flowchart 的多图 md**(单图不易触发竞态,必须多图)。

## 6. 归类(evolve 时 triage)

- [x] **skill 的锅**(渲染引导 JS 的并发/重入处理)——`convert.py` 里生成该 `<script>` 的模板需改。
- [ ] 我输入有问题
- [ ] 模型能力天花板

---

> 备注:本次只**手改了那一份输出 HTML**(在 `20_Members/marx/` 自由区)让 deck 可用;**未改 skill 本体**(`.claude/skills/obsidian-md-to-revealjs/convert.py` 属团队治理资产)。skill 修复请走 review → PR。
