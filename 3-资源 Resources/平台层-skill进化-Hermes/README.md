---
文档编号: 平台-进化-Hermes-000
文档类型: 系统总入口
版本: v1.0
状态: 活跃(待员工测试)
最后更新: 2026-05-27
ACCESS LEVEL: PLATFORM
tags: [skill进化, hermes, evals]
aliases: [skill进化-Hermes, skill自我进化体系]
---

# 平台层 · Skill 自我进化体系 (Hermes) · 总入口

> 用**真实使用反馈 + 三前沿模型评委会**逼我们的 skill 持续进化,改进沉淀成 **skill 代码 + Evals + 回归单测**,所以增益留得住。配方源自 [[人物_Garry_Tan]](见 [[概念_Evals]]),评委会复用 [[审稿系统-Hermes|审稿系统-Hermes]] 已部署的三模型面板。

## 0. 一句话

**员工用完一个 skill → 让 AI 助手写一份带真实 I/O 的 field report → 攒一批 → 三模型评委会逼问"为什么不是 10 分、怎么到 10" → 产出 skill 改动 + 回归单测的提案 → 人审通过 → 落地,报告变永久 eval。** 循环几轮,skill 突飞猛进。

## 1. 全流程

```
[收集] 员工用完 skill,AI 助手按 field-report模板 写报告(带真实输入+实际输出+哪里不对+期望)
        ↓ 自动入队
[队列] 队列/{skill}/field-reports/*.md   ← 每个 skill 一个反馈队列
        ↓ 攒够一批(≥N 条 / 每周 / 或人说"进化 X")  ← 闸①:批量,不 per-report
[评委] evolve.py → 远程 improve_skill(score-mcp 三模型面板)
        各看「skill 文本 + 这批真实 I/O 报告」→ 效果分 + 为什么不是10 + 排序改法 + 建议的回归测试
        ↓ 三家各评各的,不聚合
[提案] 综合三家 → 写「进化提案-记录」:建议的 skill diff + 每条报告对应的回归单测
        ↓                                          ← 闸②:只到提案,不自动改 skill
[人审] 维护者 review 提案(skill 是团队共享资产=治理类)→ triage(skill的锅?用户/模型的锅?)
        ↓ 通过                                       ← 闸③:落地由人,不自动 commit
[落地] 改 skill 代码 + 把回归测试存进 该 skill 的 evals/ + skill-board 版本号+1
        ↓
[固化] 被修复的 field report → 永久 eval 用例;以后 run_eval 跑回归,坏了立刻发现
        ↺ 下一批继续
```

## 2. 三道闸(为什么不是"每条反馈自动改 skill")

| 闸 | 规则 | 防什么 |
|---|---|---|
| ① **批量,不 per-report** | 攒一批再评,让模型看模式而非单条噪音 | 单个边角案例/误用把全队 skill 带偏;A/B 相反诉求来回震荡 |
| ② **自动只到"提案"** | 自动收集/排队/跑出提案;**不自动改 skill** | skill 是共享资产(治理类),无人 review 直接改 = 高危 |
| ③ **落地由人** | 维护者 review + triage 后才合入 | Goodhart 刷分(skill 朝"少收到抱怨"而非"真更好"进化) |

## 3. 两层测试(缺一不可)

进化"留得住"靠**两层**一起判(详见 [[evals规范]]):

- **① LLM-as-judge**:三模型看「真实输入 + 真实输出」打效果分 + "为什么不是10"。抓语义/调性/完整度。**要真实输出,不要标准答案。**
- **② 确定性单测 / binary 断言**:对输出做可复现检查(格式/必含项/正确性)。**这是"增益留得住"的锁,也防刷分。**

> ⚠️ 只有 ① 会漂移、有自我偏袒、会被刷分;② 把 skill 钉在客观事实上。**field report 修复后必须固化成一条 ②**。

## 4. 目录结构

```
平台层-skill进化-Hermes/
├── README.md                     ← 本文件
├── skill进化-SOP.md              ← 完整操作流程 + 角色 + 触发 + triage
├── field-report模板.md.template  ← 员工 AI 助手按此写反馈(结构化,带真实 I/O)
├── evals规范.md                  ← 两层测试标准 + 报告→回归测试 的做法
├── 进化提案-记录.md.template     ← 每次进化跑的提案归档(三家批判+diff+测试+签字)
├── scripts/
│   ├── collect_report.py         ← 入队:把一份 field report 追加进 队列/{skill}/
│   ├── evolve.py                 ← 跑进化:攒批→远程三模型→提案+回归测试→等人审
│   └── run_eval.py               ← 真实结果测试:跑 skill 的 eval 用例 + 确定性断言(Phase2)
├── 记忆/
│   └── evolver-{skill}.MEMORY.md ← 每 skill 的反复弱项/进化历史(Hermes 格式,随 git 共享)
└── 队列/
    └── {skill}/
        ├── field-reports/        ← 待进化的反馈队列
        └── evals/                ← 该 skill 的回归测试集(用例 + 断言)
```

## 5. 关系

- **评委会**:复用 [[审稿系统-Hermes]] 的 `score-mcp` 服务(同三模型 Opus4.7/GPT5.5/Gemini3.1Pro,新增 `improve_skill` 工具)。成员同一把 vmcp token 即可调。
- **台账**:每次进化 = [[Dataview-skills看板|skill-board]] 里该 skill 版本号 +1 + 一组新 eval(skill-board 已在记版本日志)。
- **概念**:[[概念_Evals]] / [[概念_Skill]] / [[人物_Garry_Tan]]。

## 6. 成员怎么参与(一句话)

**用完任何团队 skill,跟你的 AI 助手说一句:"按 field-report 模板,写我这次用 {skill名} 遇到的问题"**,它会带着真实输入/输出生成报告并入队。剩下的(攒批、三模型逼问、提案)自动跑;改 skill 由维护者审过才落地。详见 [[skill进化-SOP]] §成员侧。

## Changelog
- **v1.0** · 2026-05-27 · 初版体系结构(待员工测试)· 复用 score-mcp 三模型面板 + field-report 燃料管道 + 两层测试 + 三道闸。
