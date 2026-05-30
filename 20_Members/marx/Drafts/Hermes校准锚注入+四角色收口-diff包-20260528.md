---
title: 鼓 2 · Hermes 校准锚注入 + 四角色收口 · 精确 diff 包
type: patch-draft
author: claude（claudian）
owner: marx
created: 2026-05-28
status: draft
治理类: true
scope: 平台层 / 审稿系统 / score-mcp
aliases: [Hermes校准锚diff, 鼓2 diff包]
tags:
  - draft
  - patch
  - 治理类
  - hermes
  - score-mcp
  - 跨平台脚本基线
placeholder_links: true
---

# 鼓 2 · Hermes 校准锚注入 + 四角色收口 · 精确 diff 包

> [!warning] 治理类 + 跨平台脚本基线 · 仅起草
> 改的是平台层共享的 [[审稿系统-Hermes]] + 服务器 `score_mcp.py` + 客户端 `score.py`。按 [[CLAUDE.md]] 治理类边界，**AI 只给精确 diff，由 @marx 本人改 + 在 CVM 上 `pm2 restart score-mcp` + push**。所有改动**纯 Python 标准库**（不引新依赖），符合 §5.x 跨平台基线。
> 上游：[[P1启动包-打分系统收口+三决策推荐-20260528]]（你已采纳收口）· [[校准基准集-阶段1-可执行checklist-20260528]] §1.5

---

## 0. 这个包解决什么

核实代码后定位到**真正的病根**：

- Hermes rubric **已经是 6 维 + 四档锚点**（不用迁），但锚点是**文字档位描述**，**没有"已定档的真实样本"当刻度**——所以三模型还是各自理解"8 分长什么样"，正是你诊断的「安全分/hedging」。
- 服务器 `score_draft(draft, rubric, upstream, context, …)` **rubric-agnostic**：客户端把文本喂进去。校准锚最该走一个**专用 `anchors` 槽 + 强指令**（塞进 `context` 会稀释"以此为尺"的命令）。

**本包 = 5 个 diff + 1 个今天就能用的零改临时方案。**执行顺序见 §6。

| Diff | 文件 | 改什么 | 依赖 |
|---|---|---|---|
| A | `server/score_mcp.py` | 加 `anchors` 专用槽 + 两条防 hedging 硬规则 | 无 |
| B | `scripts/score.py` | 加 `--anchors` 入参（镜像 `--context`） | A |
| C | `成稿打分-rubric-v1.md` → v1.1 | 写"校准锚样本怎么用" + 无证据禁给 7+ | 无 |
| D | `审稿系统-Hermes/README.md` → v2.x | 写进四角色收口 | 无 |
| E | `责编大师.md` / 5DIM-小说版 | L-026 persona 转 craft-only + 补第 6 维 | 收口 |
| 临时 | （无需改码） | 锚样本走现有 `--context` 先跑起来 | 无 |

> [!note] 锚内容 ≠ 本包
> 5 篇锁定样本的**正文+共识分+关键观察**是 [[校准基准集-阶段1-可执行checklist-20260528]] 阶段 1 的产出，按 IP 存 `校准锚-{IP}.md`（**不写死进通用 rubric**，遵 rubric §3 原则）。本包只造"管道"，阶段 1 出"水"。

---

## Diff A · `Hermes成稿打分层/server/score_mcp.py`（核心）

**A-1 · `build_prompt` 加 `anchors` 形参**（第 77 行）

```diff
-def build_prompt(rubric, draft, upstream, context, memory, story, version):
+def build_prompt(rubric, draft, upstream, context, memory, story, version, anchors=""):
     up = f"【上游 anchor】\n{upstream}" if upstream else "(未提供上游档案)"
     ctx = f"【IP 审美/经验 context】\n{context}" if context else "(未提供 IP context)"
     mem = memory if memory else "(无历史记忆,本次为首评)"
+    anc = f"{anchors}" if anchors else "(本次未提供校准锚样本——无尺可对,所有分仅供参考)"
```

**A-2 · prompt 里插"校准锚样本"块**（紧跟"评分标准"之后，第 83-85 行区域）

```diff
 ==================== 评分标准(权威源)====================
 {rubric}
 
+==================== 已锁校准锚样本(同 IP 已定档的真实样本 · 打分前先读 · 这是你的刻度)====================
+{anc}
+
 ==================== IP 审美 / 经验 context ====================
 {ctx}
```

**A-3 · "你的任务"段加两条防 hedging 硬规则**（第 99 行）

```diff
 按上面标准的六维 + 四档校准锚点逐维打分。各打各的,不要揣测其他评委。
+【打分前必读 · 两条硬规则】
+1) 先读【已锁校准锚样本】,逐维找到最接近的锚样本,先定位本稿在该维的"档位"(对标哪一篇),再给分;不得脱离锚样本凭印象打分。
+2) 任一维度若给不出稿中"具体场号/段落/句子"作依据,该维禁止给到 7 分及以上(最高 6)——杜绝无证据的"中间安全分"。
 {OUT_SCHEMA}
```

**A-4 · `score_draft` 暴露 `anchors` 入参 + 透传**（第 146、154 行）

```diff
 @mcp.tool
 def score_draft(draft: str, rubric: str, upstream: str = "", context: str = "",
-                memory: str = "", story: str = "story", version: str = "1") -> dict:
+                memory: str = "", story: str = "story", version: str = "1",
+                anchors: str = "") -> dict:
     """...（docstring 末尾补一句）...
+    anchors=已锁定的同 IP 校准锚样本(校准基准集 5 篇的正文/节选+共识分+关键观察),作打分刻度。"""
     if not APIYI_KEY:
         return {"error": "服务器未配置 APIYI_API_KEY"}
-    prompt = build_prompt(rubric, draft, upstream, context, memory, story, version)
+    prompt = build_prompt(rubric, draft, upstream, context, memory, story, version, anchors)
```

> 向后兼容：`anchors` 默认 `""`，老调用不传 = 行为同今天（但 prompt 会明示"无尺可对，仅供参考"，提醒别当裁决）。

---

## Diff B · `Hermes成稿打分层/scripts/score.py`（客户端加 `--anchors`）

镜像现有 `--context` 的写法（client 已有 `--upstream`/`--context` 的成熟模式）：

**B-1 · argparse**（第 416 行后）
```diff
     ap.add_argument("--context", nargs="*", default=[], help="B·IP级背景:作者品味-跨IP/lessons 等")
+    ap.add_argument("--anchors", nargs="*", default=[], help="校准锚样本(校准基准集);默认仓库内 校准锚-{IP}.md")
```

**B-2 · main() 读文件**（第 431 行后，仿 context）
```diff
     context = [(pathlib.Path(p).name, read(p)) for p in a.context]
+    anchors = [(pathlib.Path(p).name, read(p)) for p in a.anchors]
+    anchors_str = "\n\n".join(f"【校准锚:{n}】\n{c}" for n, c in anchors)
```

**B-3 · 透传到远程/本地**
- 远程：`remote_score(...)` 第 337 行的 `args` dict 加 `"anchors": anchors_str`。
- 本地：`build_prompt(...)` 调用补 `anchors_str` 实参（client 端 `build_prompt` 同步加形参，同 Diff A-1）。

> [!warning] ⚠️ 一处要你核一眼
> 第 337 行 `args` 里 `upstream`/`context` 当前传的是**列表 of (name,content)**，而服务器签名是 `str`。请确认 client 在传给远程前对 upstream/context 做没做 join；`anchors` **按 upstream/context 同款处理**即可（我给的是 `anchors_str` 已 join 的字符串，最稳）。

---

## Diff C · `成稿打分-rubric-v1.md` → v1.1

**C-1 · §2 硬性 加一条**（第 72 行后）
```diff
 - 每维依据必须**具体到稿中位置 / 句子**,不许"写得不错""略平"这种空话。
+- **任一维若给不出稿中具体证据(场号/段落/句子)→ 该维禁止给 7+（最高 6）**。无证据的"中间安全分"视为无效。
```

**C-2 · 新增 §3.5**（插在 §3 之后、§4 之前）
```markdown
## 3.5 校准锚样本（已定档的真实样本 · 当刻度）

四档锚点是**文字描述**；校准锚样本是**本 IP 已锁定共识分的真实成稿**（来自《校准基准集》5 篇：天花板/合格/边界/失败）。三异构模型靠它把"8 分"对齐到同一把尺。

- **怎么传**：经 `score_draft` 的 `anchors` 入参 / `score.py --anchors`（推荐）；过渡期可走 `--context`。
- **存哪**：按 IP 存 `校准锚-{IP}.md`（正文或节选 + 6 维共识分 + 关键观察），**不写死进本通用 rubric**（同 §3 可插拔原则）。
- **怎么用**：打分前先读，逐维找最接近的锚样本定位本稿档位，再给分（见服务器 prompt 两条硬规则）。
- **没有锚样本时**：分数仅供参考，不得当 gate2 裁决。
```

**C-3 · frontmatter + Changelog**
```diff
-版本: v1.0
-最后更新: 2026-05-27
+版本: v1.1
+最后更新: 2026-05-28
```
Changelog 加：`- **v1.1** · 2026-05-28 · 加校准锚样本机制(§3.5)+ 无证据禁给 7+ 硬规则(§2),配合 score_mcp anchors 槽。`

---

## Diff D · `审稿系统-Hermes/README.md` → v2.x（写进四角色收口）

在「层2 · Hermes 成稿打分」节后插入：

```markdown
## gate2 四角色收口（v2.x · 谁裁决/谁出意见/谁定尺）

| 角色 | 谁 | 职责 | 出什么 |
|---|---|---|---|
| ① 结构 gate1 | 人工 | 树状图+鱼骨图结构合规 | 放行/退回 |
| ② 责编 craft | L-026 多 persona（川端/走走/滨口/坂元…） | 多视角**行级**修改意见 | craft 反馈（**不出裁决分**） |
| ③ gate2 打分 | Hermes 三异构真模型（Opus/GPT/Gemini） | 6 维对齐校准锚打分 | 三份独立 scorecard（裁决数字输入） |
| ④ 拍板 | marx（争议升 4 人委员会） | 看三份分+责编反馈签字 | 最终 verdict |

- **标尺**：校准基准集 5 锚，由 4 人委员会一次性 + 季度刷新「作者」；真人不做日常逐篇打分。
- **变更**：L-026 persona 盲审从「gate2 裁决」降为「②责编 craft 反馈」；裁决数字归③。
```

---

## Diff E · L-026 persona 5→6 维 + craft-only（轻，指针）

`责编大师.md` / L-038「5DIM-小说版」定义处（杯水责编用的那套）：
- (a) 补第 6 维 **主题与留白**（与 Hermes rubric 对齐，5→6）。
- (b) 把 persona 输出从「综合分 + 通过/退回裁决」改为「**6 维向的行级 craft 意见**」，删掉"Gate 2 通过"字样（裁决归 Diff D ③④）。

> 我没读 `责编大师.md` 全文（388 行），这条先给方向；你说"展开 Diff E"我再读全文给精确 diff。

---

## 临时方案（今天就能跑，零改码）

阶段 1 锁完 5 篇后，先把它们整理成 `校准锚-IDB.md`，**走现有 `--context` 跑起来**验证效果：
```
python3 score.py 杯水小说.md \
  --upstream 杯水鱼骨图.md 杯水写作执行.md \
  --context "作者品味-跨IP.md" "校准锚-IDB.md" \
  --ip IDB --story 杯水 --version 2 --out 杯水打分-v2.md
```
能用就证明锚有效，再按 Diff A/B 升级到专用 `anchors` 槽（更强指令）。

---

## 6. 执行顺序 / 验收 / 回滚（给 @marx）

**顺序**：① 阶段 1 出 `校准锚-IDB.md` →（可选先跑临时方案验证）→ ② 应用 Diff A+B（改码）→ CVM `pm2 restart score-mcp` → ③ Diff C/D 文档 → ④ Diff E。
**验收**：
- `health` 探活正常（panel 三家 + key 就位）。
- `--dry-run` 看 prompt 里"已锁校准锚样本"块有内容。
- **关键**：重打杯水/跑鞋，分数应向阶段 1 人评共识**收敛** + 评语出现"对标 X 锚/具体场号"——即 §1.5 验收。
**回滚**：Diff A/B 纯增量（`anchors` 默认空），revert 提交即恢复；文档类 git revert。

---

## 相关笔记
- 上游：[[P1启动包-打分系统收口+三决策推荐-20260528]] · [[校准基准集-阶段1-可执行checklist-20260528]] §1.5
- 影响：[[审稿系统-Hermes]] · [[成稿打分-rubric-v1]] · [[三模型评委会-说明]] · [[平台层-MCP操作SOP]]
- 法规：[[CLAUDE.md]]（治理类 + §5.x 跨平台基线）
