---
title: 提案 · gate2 在 pointwise 之外补 pairwise 对锚(治 hedging 的更稳一招)
type: proposal-draft
author: claude(claudian)
owner: marx
created: 2026-05-28
status: draft · 仅起草 · 决策权+执行权在 marx
治理类: true
scope: 平台层 / 审稿系统 / score-mcp
aliases: [pairwise对锚提案, gap3提案, gate2-pairwise]
tags: [draft, proposal, 治理类, hermes, score-mcp, 校准基准集]
related:
  - "[[Hermes校准锚注入+四角色收口-diff包-20260528]]"
  - "[[P1启动包-打分系统收口+三决策推荐-20260528]]"
  - "[[成稿打分-rubric-v1]]"
  - "[[审稿系统-Hermes]]"
  - "[[打分loop-SOP]]"
placeholder_links: true
---

# 提案 · gate2 补 pairwise 对锚(治 hedging 的更稳一招)

> [!warning] 治理类 + 跨平台基线 · 仅起草
> 改平台层 [[审稿系统-Hermes]] + 服务器 `score_mcp.py` + rubric。按 [[CLAUDE.md]] 三权分离:**AI 只给 diff,marx 改码 + CVM `pm2 restart score-mcp` + push**。纯 Python 标准库,符合 §5.x。
> 上游:本提案是 [[Hermes校准锚注入+四角色收口-diff包-20260528]] 的**姊妹篇** —— 你那份让锚以 few-shot 进 prompt(锚当"背景");本份让锚当"**对手**"(pairwise)。**同一份 `校准锚-{IP}.md`,两种用法,可叠加。**

---

## 0. 一句话

你今天的校准锚 diff 已经把「8 分长什么样」用 few-shot 喂给三模型了。但**让模型打绝对分(pointwise)本身就 drift-prone** —— 这是"安全分/hedging"的土壤。更稳的一招:别问「这稿几分」,问「**这稿 vs 合格锚,哪个更好、凭哪句**」。pairwise 比 pointwise 更贴人类判断、更抗漂移。本提案给 score-mcp **加一个 pairwise 对锚工具,与现有 pointwise 并存**。

---

## 1. 问题:pointwise 的结构性病(你已经在治,但治法可以更狠)

| 现状 | 病 |
|---|---|
| `score_draft` 让三模型各给 6 维 0–10 **绝对分** | 绝对分**跨 run 漂移**(同一稿不同次,均值飘 3–8 分);模型不确定时**收敛到中间安全分** |
| 校准锚(你今天的 diff)以 few-shot 进 prompt | 缓解,但模型仍在做"绝对定位",锚只是参考,**没强制它做比较** |
| 放行线 = 三家综合 ≥48 + 无维 ≤4 | 阈值本身是绝对数,**换模型版本就要重标** |

**根因**:人类其实也很难说"这篇是 8.0 还是 8.4",但很容易说"这篇比那篇好"。**比较是更自然、更稳的判断形态。**

---

## 2. 方案:加 `compare_to_anchor`,与 `score_draft` 并存

### 2.1 两条腿,各管一件事

| 工具 | 形态 | 管什么 | 何时用 |
|---|---|---|---|
| `score_draft`(现有) | pointwise 6 维绝对分 | **看趋势 / 给 craft 方向**(每篇打一次看演进) | 日常、监控、出 Top3 改稿 |
| `compare_to_anchor`(**新增**) | pairwise 对锚比较 | **卡放行**(本稿是否 ≥ 合格锚) | gate2 决断时刻 |

> 这正是文献结论:**pointwise 适合"看大量样本的质量趋势",pairwise 适合"做二元放行决断"**。两者不矛盾,各取所长。

### 2.2 对哪个锚?——优先「合格/边界」锚(有论文支撑)

2026/03 论文《Mediocrity is the key for LLM-as-a-Judge Anchor Selection》:**最有决策价值的锚不是天花板,是"勉强合格/边界"那一档**。所以:
- **主对照**:本稿 vs **合格锚 / 边界锚**(回答"过没过线")
- **辅对照**(可选):本稿 vs **天花板锚**(回答"离优秀还差多少",给 craft 用)

这跟你「锁 5 篇:天花板/合格/边界/失败」完全兼容,只是提示**给边界锚更重的决策权重**。

### 2.3 抗 position bias(2026 best-practice 硬要求)

pairwise 有个已知坑:模型偏爱"排在前面/后面"的那篇。解药是**每次比较跑两个顺序**(稿在前、锚在前各一次),**翻盘就标低置信**。即「shuffle on every pairwise call」。

---

## 3. 精确 diff(score_mcp.py · 已读全文 245 行)

> 纯增量:**不动** `score_draft` / `improve_skill` / `PANEL` / `health`。新增一个 schema + 一个 prompt builder + 一个 tool。向后兼容。

**D-1 · 新增 pairwise 输出 schema**(接在 `OUT_SCHEMA` 之后,约第 57 行后)
```python
PAIR_SCHEMA = """只输出一个 JSON(无代码块/解释),结构:
{
  "per_dim": {"结构忠实度":"A更好|B更好|相当", ...六维同样},
  "overall": "A更好" | "B更好" | "相当",
  "margin": "明显" | "微弱",
  "evidence": "凭稿中/锚中具体句子说明 overall 判断(不许空话)",
  "verdict_vs_anchor": "达到或超过锚" | "未达锚"
}
A=待评稿,B=校准锚样本。逐维比,再给整体;无具体句子证据不许下'A更好'。"""
```

**D-2 · 新增 pairwise prompt builder**(仿 `build_prompt`,约第 101 行后)
```python
def build_compare_prompt(rubric, draft, anchor, anchor_score, first):
    # first 控制呈现顺序,用于跑两遍消 position bias
    a_label, b_label = ("【A=待评稿】","【B=校准锚】") if first == "draft" else ("【A=校准锚】","【B=待评稿】")
    a_text, b_text = (draft, anchor) if first == "draft" else (anchor, draft)
    return f\"\"\"你是成稿审稿评委之一。下面给你两篇成稿,请**逐维比较哪篇更好**,不要打绝对分。
==================== 评分标准(比较时的六维口径)====================
{rubric}
==================== 校准锚的已定共识分(供你理解锚的水准)====================
{anchor_score or '(未提供)'}
==================== {a_label} ====================
{a_text}
==================== {b_label} ====================
{b_text}
==================== 你的任务 ====================
逐维判 A/B 谁更好,再给整体;务必指出凭哪句。各判各的,不揣测其他评委。
{PAIR_SCHEMA}\"\"\"
```

**D-3 · 新增 tool `compare_to_anchor`**(仿 `score_draft`,约第 164 行后)
```python
@mcp.tool
def compare_to_anchor(draft: str, anchor: str, rubric: str, anchor_score: str = "",
                      story: str = "story", version: str = "1") -> dict:
    \"\"\"三模型各自独立做 pairwise:待评稿 vs 校准锚,逐维+整体哪个更好(不打绝对分)。
    每个模型跑两个呈现顺序消 position bias;翻盘即标低置信。各判各的、不聚合。\"\"\"
    if not APIYI_KEY:
        return {"error": "服务器未配置 APIYI_API_KEY"}
    results = []
    def one(seat, model):
        out = {"seat": seat, "model": model}
        for first in ("draft", "anchor"):
            p = build_compare_prompt(rubric, draft, anchor, anchor_score, first)
            out[first] = extract_json(call_model(model, p))
        # 两序一致性:overall 是否翻盘
        a = (out.get("draft") or {}).get("overall"); b = (out.get("anchor") or {}).get("overall")
        out["consistent"] = (a is not None and b is not None and
                             {"draft":a,"anchor":_flip(b)}["draft"] == a and a == _flip(b))
        return out
    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        futs = [ex.submit(one, s, m) for s, m in PANEL]
        for f in cf.as_completed(futs):
            results.append(f.result())
    return {"story": story, "version": version, "mode": "pairwise-vs-anchor",
            "panel": [m for _, m in PANEL], "comparisons": results}

def _flip(v):  # 顺序反转后 "A更好"<->"B更好"
    return {"A更好":"B更好","B更好":"A更好","相当":"相当"}.get(v, v)
```

> ⚠️ 一处要你定:`_flip` 是把"锚在前"那次的结论翻回"稿视角"再比一致性。逻辑我写了,跑前你扫一眼语义对不对。客户端 `score.py` 再加个 `--anchor 文件` + `--mode compare` 入口(镜像现有 `--context`,我可在你说"继续"后给 B 包 diff)。

---

## 4. 放行逻辑(rubric / 打分loop-SOP 改动)

| 现状(pointwise) | 增补(pairwise) |
|---|---|
| 三家综合 ≥48 + 无维 ≤4 → 可放行 | **三家都判"达到或超过合格锚"且两序一致 → 可放行**;有家翻盘/判未达 → 进改稿 |
| —— | 仍**人工签字**;争议(三家分歧 / 与 pointwise 矛盾)升 4 人委员会 |

写进 [[成稿打分-rubric-v1]] 新增 §4.1「pairwise 对锚放行线」+ [[打分loop-SOP]] loop 增「pairwise 决断」一步。**不删 pointwise**,它继续看趋势。

---

## 5. 外部证据

| 来源 | 结论 |
|---|---|
| 《Pairwise or Pointwise?》(arXiv 2504.14716) | pairwise 更贴人类偏好;pointwise 分数 run 间漂移、对 judge/prompt 改动更不稳 |
| EQ-Bench 创作榜 | 直接用 **pairwise + Elo**,理由「比纯 rubric 更有区分度」;评委正是 Opus 4.7 / GPT-5.5 / Sonnet —— **和你面板同款** |
| 《Mediocrity is the key…Anchor Selection》(2603.16848) | 最有决策价值的锚是**合格/边界档**,不是天花板 |
| 2026 LLM-judge best practice | pairwise 必须 shuffle 顺序消 position bias;judge 60–90 天漂移要月度校准 |

---

## 6. 决策清单(marx 填)

| # | 决策 | 选项 |
|---|---|---|
| 1 | 加不加 pairwise 对锚 | ☐ 采纳 ☐ 改写后采纳 ☐ 不采纳 |
| 2 | 与 pointwise 关系 | ☐ 并存:pointwise 看趋势 + pairwise 卡放行(推荐)☐ pairwise 取代 pointwise ☐ 只做试验不进放行线 |
| 3 | 对哪个锚 | ☐ 主对合格/边界锚(推荐)☐ 对全部 5 锚 ☐ 仅天花板 |
| 4 | position bias | ☐ 跑两序+一致性检查(推荐,贵一倍)☐ 单序(省一半,容 bias) |
| 5 | 落地节奏 | ☐ 等校准锚锁完(阶段1)再上 ☐ 先拿现有候选锚试跑 |

---

## 7. 影响 / 回滚 / 没动的事

- **改的文件**:`score_mcp.py`(纯增量新 tool)、`score.py`(加 `--anchor/--mode`)、[[成稿打分-rubric-v1]](§4.1)、[[打分loop-SOP]]、[[审稿系统-Hermes]] README(四角色 ③ 注明 pairwise 选项)。
- **回滚**:新 tool 不被调用 = 行为同今天;rubric/SOP git revert。
- **我没动**:没改 score_mcp.py 一个字、没碰 rubric、没跑 git、没动你今天的校准锚 diff 包(本份与它叠加,不冲突)。

## 相关
- 姊妹篇:[[Hermes校准锚注入+四角色收口-diff包-20260528]](锚当背景)· 本份(锚当对手)
- 同批:[[提案-写执foundation-gate-20260528]](gap②)· [[机械层QC-PoC-20260528/README|机械层 QC PoC]](gap①)
- 上游:[[P1启动包-打分系统收口+三决策推荐-20260528]] 四角色 ③ gate2 打分
