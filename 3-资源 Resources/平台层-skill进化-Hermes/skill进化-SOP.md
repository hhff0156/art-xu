---
文档编号: 平台-进化-Hermes-SOP-001
文档类型: 操作手册
版本: v1.0
状态: 活跃(待员工测试)
最后更新: 2026-05-27
ACCESS LEVEL: PLATFORM
tags: [skill进化, hermes, SOP]
aliases: [skill进化 SOP]
---

# Skill 自我进化 · SOP

> 完整流程见 [[README|总入口]] §1。本文给精确操作 + 角色分工 + 触发条件 + triage + 人审闸。

## 0. 角色分工(三道闸的执行者)

| 角色 | 能做 | 不能做 |
|---|---|---|
| **员工 + 其 AI 助手** | 用完 skill 写 field report(带真实 I/O)、入队 | 直接改 skill |
| **evolve.py + 三模型评委会** | 攒批 → 逼问 → **产出提案**(skill diff + 回归测试) | 直接改 skill / 自动 commit |
| **skill 维护者(人)** | review 提案、triage、合入、升版 | — |

铁律:**自动只到"提案";改 skill 落地永远由人 review 后执行(skill 是团队共享资产 = 治理类)。**

## 1. 成员侧:用完 skill 就反馈(30 秒)

```
用完任意团队 skill → 跟 AI 助手说:
  "按 field-report 模板,写我这次用 {skill名} 遇到的问题"
→ 助手按 field-report模板.md.template 生成报告(贴真实输入+实际输出+哪里不对+期望)
→ 入队:
  python3 .../scripts/collect_report.py {skill名} <报告.md>
  (或助手直接把报告写进 队列/{skill}/field-reports/)
```

> 没遇到问题也可以报 "good run"(选填):记录一次成功的真实 I/O —— 它能当**正向 eval 用例**(防止进化把本来对的改坏)。

## 2. 触发进化(闸①:批量)

满足任一即可跑一次进化,**不要每条报告就跑**:

- 某 skill 的 `field-reports/` 攒够 **≥3 条**(可调);或
- 每周定期跑一次(对有新反馈的 skill);或
- 维护者明确说"进化 {skill名}"。

```
python3 .../scripts/evolve.py {skill名}
```

evolve.py 会:读 skill 文本 + 该 skill 队列里所有 `status: queued` 的报告 + 进化记忆 → 调远程 `improve_skill`(三模型)→ 综合三家 → 写一份「进化提案-记录」到 `队列/{skill}/提案/进化提案-{日期}.md` → 更新 `记忆/evolver-{skill}.MEMORY.md`。**不碰 skill 本体。**

## 3. 三模型评委会做什么(闸②:只到提案)

`improve_skill` 让 Opus4.7 / GPT5.5 / Gemini3.1Pro **各自独立**:

1. 看「skill 全文 + 这批真实 I/O 报告」;
2. 按 skill 效果 rubric(见 [[evals规范]] §2)打**效果分**,并回答**"为什么不是 10?怎么到 10?"**;
3. 给**排序的具体改法**(改 skill 的哪段、怎么改);
4. 针对每条报告**建议一条回归测试**(确定性断言优先,语义的走 LLM-judge)。

三家不聚合。提案记录把三份并列,供维护者对照。

## 4. 人审 + triage(闸③:落地由人)

维护者拿到提案后:

1. **Triage 每条改法**:是 skill 的锅(采纳)/ 用户输入问题(不改 skill,或在 skill 里加输入校验)/ 模型天花板(标记、不强改)。
2. **看三家共识**:三家都点的改法 = 高优先级;只一家点的存疑,人判。
3. **防 Goodhart**:警惕"只是讨好评委"的改动;每个采纳的改法**必须配一条回归测试**才算数。
4. **合入**:改 skill 代码(走对应 skill 的写权限/治理流程)→ 把回归测试存进 `队列/{skill}/evals/` → skill-board 该 skill 版本号 +1、记一条版本日志 → 把对应 field report 的 `status` 改为 `resolved`。

## 5. 固化与回归(让增益留得住)

- 每条被修复的 report → 永久 eval 用例(进 `evals/`)。
- 之后任何人改这个 skill,先 `python3 .../scripts/run_eval.py {skill名}` 跑回归:确定性断言必须全绿(语义项看 LLM-judge 分不下滑)。坏了立刻发现。
- 这就是 Garry Tan 说的"改进落成代码 + Evals + 单测,增益留得住"。

## 6. 安全 / 边界

- field report 里的真实输入可能含敏感信息 → 员工侧**脱敏**后再贴。
- 进化提案是治理类草稿;合入 skill 走该 skill 的写权限规则(`.claude/skills/` 团队共享 skill 按 CLAUDE.md §2.1 走起草-review 流程)。
- 评委会经 score-mcp,密钥在服务器,成员只用 vmcp token。

## Changelog
- **v1.0** · 2026-05-27 · 初版 · 收集→批量→三模型提案→人审→落地→回归 全流程 + 三道闸。
