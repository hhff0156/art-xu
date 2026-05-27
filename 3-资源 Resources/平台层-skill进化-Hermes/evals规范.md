---
文档编号: 平台-进化-Hermes-EVALS-001
文档类型: Evals 标准
版本: v1.0
状态: 活跃(待员工测试)
最后更新: 2026-05-27
ACCESS LEVEL: PLATFORM
tags: [skill进化, hermes, evals]
aliases: [skill evals 规范, skill效果rubric]
---

# Skill Evals 规范(两层测试 + 效果 rubric)

> "逼进化"要留得住,靠**两层测试**一起判:① 三模型 LLM-judge(主观效果);② 确定性单测(客观锁)。本文定义两层的标准、skill 效果 rubric、以及"field report → 回归测试"的做法。

## 1. 两层测试(缺一不可)

| | ① LLM-as-judge(三模型) | ② 确定性单测 / binary 断言 |
|---|---|---|
| 判什么 | 效果/语义/调性/完整度 | 格式、必含项、正确性等可机器判定的事实 |
| 要什么 | **真实输入 + 真实输出**(不需标准答案) | 预定义规则(有时是 golden 答案) |
| 特性 | 有眼力,但**会漂移/自我偏袒/可被刷分** | 可复现、便宜、**防刷分的锁** |
| 跑在 | `improve_skill`(进化时)+ `run_eval.py`(回归时) | `run_eval.py`(每次改 skill 前后) |

**硬规则**:每条被采纳修复的 field report,**必须落一条 ②**(确定性断言);纯语义问题至少落一条 ① 的判据。只有 ① 没有 ② = 早晚被刷分带偏。

## 2. Skill 效果 rubric(improve_skill 用 · 每维 0–10)

三模型看「skill 全文 + 真实 I/O」按此打分,并答"为什么不是 10、怎么到 10":

| # | 维度 | 审什么 |
|---|---|---|
| 1 | **触发准确** | 该触发时触发、不该触发时不抢;触发关键词/边界清晰 |
| 2 | **流程完备** | 步骤覆盖任务全程,无关键缺口;顺序合理 |
| 3 | **输出正确** | 真实输出是否正确/有效/可用(对照报告里的"哪里不对/期望") |
| 4 | **鲁棒性** | 是否扛得住报告里的失败场景 + 常见边角;有降级/校验 |
| 5 | **清晰可执行** | 对 agent 无歧义(不靠猜);指令精确到可照做 |
| 6 | **护栏与安全** | 写权限/密钥/破坏性操作有边界;不越界 |

> 维度可按 skill 类型裁剪;rubric 本体在本文件维护,改它即全队生效。

## 3. eval 用例文件格式(`队列/{skill}/evals/*.md`)

每条 eval 用例(多数来自被修复的 field report):

```markdown
---
case_id: gch-001
skill: git-commit-helper
source: field-report-2026-05-27-001   # 来源报告(可追溯)
type: regression                      # regression | positive | adversarial
---
## 输入
<喂给 skill 的真实输入>

## 期望(判据,非唯一答案)
<什么算对>

## ② 确定性断言(机器判定)
- assert: 首行字符数 <= 72
- assert: 首行匹配正则 ^(feat|fix|docs|refactor|chore|test)
- assert: 包含 "Co-Authored-By:"
- assert_not: 首行以 "。" 或 "." 结尾

## ① LLM-judge 判据(语义)
- 这条 commit message 是否准确且简洁地概括了输入 diff?为什么不是 10 分?
```

`run_eval.py` 解析 `assert:` / `assert_not:` 行做确定性检查;`① LLM-judge 判据` 交三模型判。

## 4. 断言写法(② 层的常用模式)

- **格式/长度**:`首行<=72`、`是合法 JSON`、`是合法 mermaid`
- **必含/禁含**:`包含 X`、`不得出现 Y`
- **正则**:`匹配 ^...`
- **结构**:`恰好 N 段`、`含 H2 标题`
- **正确性(有 golden 时)**:`等于/diff 通过 参考输出`(仅适用有唯一正确答案的 skill)

> 没唯一答案的 skill(commit message / 文案 / 批判)→ 用**结构性断言 + LLM-judge**,不要硬套 golden。

## 5. field report → 回归测试(关键动作)

进化人审采纳一条改法时,**同时**把触发它的 report 转成一条 `evals/` 用例:
1. report 的"真实输入" → 用例 `## 输入`
2. report 的"期望" + §5 可固化断言 → `## ② 确定性断言`
3. 语义部分 → `## ① LLM-judge 判据`
4. `source:` 指回原报告,`type: regression`

→ 从此这个问题被永久钉住:谁再把它改坏,`run_eval.py` 立刻红。

## Changelog
- **v1.0** · 2026-05-27 · 初版 · 两层测试 + 六维效果 rubric + eval 用例格式 + 报告转回归测试。
