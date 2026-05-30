---
文档类型: skill-field-report
skill: "lyric-writing"
reporter: "claudian (基于 marx 自评 commit 810b342)"
date: "2026-05-28"
severity: "难受"
status: queued
tags: [skill进化, field-report, post-mortem]
placeholder_links: true
---

# Field Report · lyric-writing · 2026-05-28

> 这是一份 **post-mortem field report** —— skill 上线后 ~12h 由作者 marx 自己 fix 的一个问题。把这次"上线就翻车 → 自查修复"的真实 I/O 固化为永久 eval,防止之后改 description 再退化。
>
> 来源 commit:`810b342 fix(skills/lyric-writing): trigger coverage 56%→100% + 18 韵部数据清理`
> 父 commit:`a572c71 feat(skills): add lyric-writing skill (bilingual ZH/EN, MIT, self-authored)`

## 1. 真实输入 / 场景

合入 a572c71 之后,marx 用 23 条"常见用户句式"做了 global review,例如:
- "写一首歌"
- "write a song"
- "主题曲"
- "影视主题曲"
- "帮我写歌词"
- "hook"
- "中华新韵"
- "vocal melody"
- "topline"
- "verse-chorus structure"

每条句式作为 user 首条消息送入 agent loader,期望 routing 选中 `lyric-writing` skill。

## 2. skill 实际产出(修复前)

23 条句式只有 **13/23 = 56.5%** 触发了 `lyric-writing`。10 条被路由到 `music-composition`,丢失本 skill 独有的「字调对位 + 中华新韵 + vocal direction」三个核心增益。

典型漏触发样本(直接进 music-composition 的):
- "写一首歌" → music-composition(它的 description 只覆盖了乐理 / harmony,但被宽泛 trigger 吃掉)
- "主题曲" → music-composition
- "中华新韵" → 无明显 routing(被当作泛中文文学问题)
- "topline" / "verse-chorus structure" → music-composition

附加问题(同次 review 发现):
- `assets/中华新韵-18部.md` 有 4 个韵部出现**重复示例字**(麻韵「傻」x2、波韵「说」x2、开韵「待」x2、姑韵「苦」x2)——assets 数据 bug,影响生成时的押韵字库
- 14 姑韵字段含**非正式注释** "雨(不算!)" —— 工程化质量
- 两个文件 column header 命名不一致:`assets` 用「麻」、`references` 用「麻韵」——agent 跨文件查询时易 mismatch

## 3. 哪里不对

**核心问题:这是个典型"description 太抽象"的 trigger 失败案例**

修复前 description 仅列了 ~10 个英文 trigger phrase + 5 个中文 phrase。**漏了"写一首歌 / 主题曲 / hook / 中华新韵 / topline / verse-chorus structure"这 6 个最高频的真实表达**。

附加问题:assets 数据有 4 处 dup + 1 处非正式注释 + 1 处命名不一致 —— **没有任何**回归测试拦它们。下次 marx 再改 description / 再改 18 韵部,有 100% 概率再次出现类似问题。

## 4. 我期望的结果

**修复后 description(commit 810b342 已落)** 把 trigger 分 5 组明示:English / 中文整曲 / 中文歌词 / 中文人声 / 诊断式问法。覆盖率到 100%(28/28)。

但 **trigger 覆盖率 + assets 数据完整性都没有任何自动化保护机制** —— marx 这次靠"手动 global review"发现。**这是 evolve.py + run_eval.py 应该自动 catch 的事**。

## 5. 可固化为断言?

- [x] 可以,且这是**最有价值的部分**:
  - assert: `description 包含子串 "写一首歌"`
  - assert: `description 包含子串 "主题曲"`
  - assert: `description 包含子串 "hook"`
  - assert: `description 包含子串 "中华新韵"`
  - assert: `description 包含子串 "vocal melody" 或 "topline"`
  - assert: `description 包含子串 "verse-chorus structure"`
  - assert: `assets/中华新韵-18部.md 内每个韵部的示例字数组无重复` (Python 集合检查)
  - assert: `assets/中华新韵-18部.md 内不含 "(不算!)" / "!"  风格非正式注释` (regex)
  - assert: `assets/中华新韵-18部.md 与 references/*中华新韵*.md 的 header 命名一致` (跨文件 diff)

这些是**确定性 binary 断言**——CI 上 1 秒跑完。把 marx 本次手动 review 的"56% → 100%"这一刻钉死成永久 eval。

## 6. 归类

- [x] skill 的锅 + 工具链锅 —— skill 没自带 trigger coverage test、assets 没 schema 检查。**真正可进化的不是 description 本身,是"如何防止下次再退化"——即把 marx 这次的 manual review 自动化**。

> 给 evolve 评委会的"特殊请求":本报告不只是要 description diff,**优先建议一组"trigger / assets 健康度回归测试"**——这才是"增益留得住"的锁。
