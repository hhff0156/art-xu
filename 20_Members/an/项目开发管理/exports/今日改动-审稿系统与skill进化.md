---
title: 今日两大改动 · 审稿系统 + Skill 自我进化
date: 2026-05-27
tags: [审稿系统, skill进化, hermes, 体系说明]
---

# 今日两大改动 · 文稿评审 + Skill 自我进化

> 2026-05-27。两套系统**共享同一个三前沿模型评委会**(`score-mcp`,Opus 4.7 / GPT-5.5 / Gemini 3.1 Pro,经 apiyi 单 key,各打各的、不聚合),已部署在团队服务器 `mcp.swgn100k.com`。一套评小说成稿、一套逼 skill 进化。

---

## 总览

| 系统 | 干什么 | 对象 | 闭环 | 产物 |
|---|---|---|---|---|
| **文稿评审 (gate2)** | 三模型给小说成稿打分,驱动改稿 | 小说稿 + rubric | 打分 → 人改稿 → 再打分 | 三份 scorecard + 达标终稿 |
| **Skill 自我进化** | 三模型逼 skill 进化,改进沉淀成代码+测试 | skill + 真实 I/O 反馈 | 反馈 → 提案 → 人审改 skill → 回归 | 更好的 skill + 永久 eval |

共享底座:**`score-mcp` 服务**(三工具:`score_draft` / `improve_skill` / `health`),成员用同一把 vmcp token 调,无需各自配 apiyi key。

---

# 一、文稿评审系统 · gate2 三模型评委会

## 1.1 定位:创作流水线的两层 gate

```mermaid
flowchart LR
  YG[鱼骨图定稿] --> G1[层1 结构稿审稿 gate1 人工按标准]
  G1 --> WX[写作执行]
  WX --> CG[小说成稿]
  CG --> G2[层2 Hermes 成稿打分 gate2 三模型]
  G2 --> DOWN[下游 剧本/分镜]
```

- **层1 结构稿审稿**(保留原系统):人工按「树状图+鱼骨图审稿标准」过结构稿。
- **层2 Hermes 成稿打分**(本次新建):三模型给小说成稿打分 + 改稿 loop。

## 1.2 三评委(为什么是这三家)

| 席位 | 厂商 | apiyi 模型 id | 强项 |
|---|---|---|---|
| Opus | Anthropic | `claude-opus-4-7` | 多文件/长程推理,看结构忠实度稳 |
| GPT | OpenAI | `gpt-5.5` | 综合智力第一,笔法/节奏全面 |
| Gemini | Google | `gemini-3.1-pro-preview` | 纯推理领先,补主题内核深推理 |

**选型逻辑**:不是"找三个最强",而是 **「头部水准 + 厂商多样性」**——三家分属 Anthropic / OpenAI / Google,避免同源共享盲区,三评委才有意义。各打各的、**不聚合**,放行由人工看三份分签字。

## 1.3 评分标准(rubric v1):六维 + 校准锚点

每维 0–10(满分 60),合格线 ≈ 7,任一维 ≤4 自动退回。三个异构模型**共用这一把尺 + 校准锚点**,保证分数可比。

| # | 维度 | 审什么 | 9–10 | 7–8(合格) | 5–6 | ≤4(退回) |
|---|---|---|---|---|---|---|
| 1 | **结构忠实度** | 是否忠实落实鱼骨图/树状图/写执 | 骨架全中,副核心一一落位 | 主线对,个别副核心漂移 | 缺关键节点或私自加线 | 偏离骨架/换了故事 |
| 2 | **笔法与声音** | 是否达指定作家风格;语言精度 | 风格几可乱真,无废笔 | 风格在,偶有出戏句 | 风格模糊,泛文学腔 | 风格错位/AI 味重 |
| 3 | **节奏与张力** | 段落节奏、情绪曲线、留白密度 | 张弛精准,留白有呼吸 | 整体顺,个别段拖/赶 | 平,缺起伏 | 流水账/失控 |
| 4 | **人物刻画** | 动机颗粒度、"不直说"式传递 | 动机细腻、反直白、立体 | 基本立得住 | 扁平或动机跳变 | 工具人/OOC |
| 5 | **主题与留白** | 主核心是否立得住;留白克制 | 内核有余味,留白有力 | 主题清楚但偏说教 | 主题浮于表面 | 无核心/强行升华 |
| 6 | **调性与合规** | 符合 IP 审美基调 + 无合规风险 | 调性精准,零风险 | 调性对,小瑕 | 调性偏移 | 跑调/有风险 |

**每个评委固定返回**:六维分 + 每维一句依据 + 综合分 + **本稿 Top-3 改稿优先级** + 一句话总评 + 自判(仅参考)。

**放行参考线**(人工拍板,不自动):三家综合**都** ≥ 48/60 且**无任一维 ≤4** → 可放行;否则进下一轮改稿。

## 1.4 打分 loop 流程

```mermaid
flowchart TD
  A[人工四步前置 故事/树状图/方法论/鱼骨图] --> G1[gate1 结构稿审稿 人工]
  G1 --> E[Claudian 在 member 区写小说 draft]
  E --> F[人工 review OK]
  F --> V1[v1 入 project 审稿/小说-v1]
  V1 --> S[Hermes 三模型并行打分 各打各的]
  S --> R[三份 scorecard 六维+Top3]
  R --> RW[Claudian 综合三家 Top3 改稿 vN+1]
  RW --> S
  S --> STOP{三家综合都≥48/60 且无维≤4 或满5轮}
  STOP -->|否| RW
  STOP -->|是| H[人工拍板签字]
  H --> CANON[升 canonical 小说.md 解锁下游]
```

## 1.5 三种调用方式(远程为主)

| 方式 | 怎么用 | 谁适合 |
|---|---|---|
| **远程 MCP(推荐)** | Claudian 调 `score-mcp` 的 `score_draft` | 全员,无需 apiyi key |
| 本地脚本 | `score.py --local`(自备 key) | 开发/兜底 |
| Hermes 守护 | 装 Hermes 后常驻 | 暂未装 |

## 1.6 记忆(Hermes 格式,随 git 全队共享)

跨故事累积「反复弱项 / 校准」到仓库内 `记忆/scorer-{IP}.MEMORY.md`(§ 分隔、≤2200 字,对齐真·Hermes 持久记忆格式),每次打分注入 prompt 让评委复核老毛病;逐轮原始分存 `detail.json`。**记忆在本地(留 git、全队共享),服务器只当打分引擎(stateless)。**

## 1.7 文件清单(`3-资源 Resources/平台层-审稿系统-Hermes/`)

- `README.md` / `平台层-审稿系统.md`(MOC 节点)
- `结构稿审稿层/`:gate1 标准 + 自检表(原系统,移入子目录)
- `Hermes成稿打分层/`:`成稿打分-rubric-v1.md`、`三模型评委会-说明.md`、`打分loop-SOP.md`、`打分记录.md.template`、`profile模板/`、`scripts/score.py`、`server/score_mcp.py` + `部署说明.md`、`记忆/`

---

# 二、Skill 自我进化系统

## 2.1 配方(源自 Garry Tan)

> 用三个不同前沿模型看 skill 的**输入和输出**,打效果分,问"为什么不是 10 分?怎么到 10?"。循环几轮,skill 突飞猛进——因为改进落成 **skill 代码 + Evals(LLM 当评委)+ 单元测试**,增益留得住。

关键:**评的是 skill 的真实产出,不是它的文本**(评菜不是评菜谱)。

## 2.2 进化流程

```mermaid
flowchart TD
  U[员工用完 skill] --> RP[AI 助手写 field report 带真实输入+实际输出+哪里不对+期望]
  RP --> Q[入队 队列/skill/field-reports]
  Q --> T{攒够≥3 或维护者说进化X}
  T -->|否 继续攒| Q
  T -->|是| EV[evolve.py 调 improve_skill]
  EV --> P[三模型各看 skill+真实IO 打效果分+为什么不是10+改法+回归测试]
  P --> PR[写进化提案 skill diff + 回归测试 草稿]
  PR --> HR{维护者 review + triage skill的锅/用户/模型天花板}
  HR -->|驳回| Q
  HR -->|采纳| LAND[改 skill 代码 + 存回归测试 evals/]
  LAND --> VB[skill-board 版本号+1]
  LAND --> REG[被修复的 report 变永久 eval]
  REG --> RUN[run_eval.py 跑回归 确定性断言全绿]
```

## 2.3 三道闸(为什么不是"每条反馈自动改 skill")

| 闸 | 规则 | 防什么 |
|---|---|---|
| ① 批量,不 per-report | 攒一批再评,看模式 | 单条噪音/误用把全队 skill 带偏 |
| ② 自动只到"提案" | 不自动改 skill | 共享资产无人 review 直接改=高危 |
| ③ 落地由人 | 维护者 review+triage 后合入 | Goodhart 刷分(朝讨好评委进化) |

## 2.4 两层测试 + skill 效果 rubric

**两层缺一不可**:

| | ① LLM-as-judge(三模型) | ② 确定性单测/断言 |
|---|---|---|
| 判什么 | 效果/语义/调性 | 格式/必含项/正确性 |
| 要什么 | 真实输出(不需标准答案) | 预定义规则 |
| 作用 | 有眼力,但会漂移/可刷分 | 可复现,**防刷分的锁** |

**skill 效果 rubric(improve_skill 用,每维 0–10)**:1 触发准确 · 2 流程完备 · 3 输出正确 · 4 鲁棒性 · 5 清晰可执行 · 6 护栏与安全。三模型据此打分 + 答"为什么不是 10"。

## 2.5 燃料管道:真实使用反馈 → 永久 eval

员工用完 skill,AI 助手按 `field-report模板` 写一份**带真实输入 + skill 实际输出 + 哪里不对 + 期望**的报告(只写一句抽象抱怨没用)。每条被修复的报告 → 转成一条 `evals/` 回归用例,以后谁改坏 `run_eval.py` 立刻红。**这条管道顺便白嫖出了测试集。**

## 2.6 试点实证:git-commit-helper

真实跑了一轮:三模型**英雄所见略同**地诊断出——该 skill **写得像教程、不像契约**:无强制 MUST 规则、无自检步骤、漏团队要求的 `Co-Authored-By` 尾注、subject 行 50 vs 72 自相矛盾。并给出具体改法(加 MUST 章节/自检 step/补尾注/加反例)+ 6 条确定性回归断言。`run_eval.py` 对种子用例 4/4 断言通过。

## 2.7 文件清单(`3-资源 Resources/平台层-skill进化-Hermes/`)

- `README.md` / `skill进化-SOP.md` / `evals规范.md`
- `field-report模板.md.template` / `进化提案-记录.md.template`
- `scripts/`:`collect_report.py`(入队)、`evolve.py`(攒批→三模型→提案)、`run_eval.py`(回归断言引擎)
- `记忆/evolver-{skill}.MEMORY.md`(进化记忆,Hermes 格式)
- `队列/git-commit-helper/`:试点种子(field report + eval 用例 + 真实提案)

---

# 三、共享底座 · score-mcp 服务

```mermaid
flowchart LR
  CL[Claudian / 脚本 客户端] -->|Bearer vmcp token| NG[nginx mcp.swgn100k.com /score]
  NG -->|127.0.0.1:8010| SV[score-mcp FastMCP pm2]
  SV -->|apiyi 单 key 并行| M1[Opus 4.7]
  SV --> M2[GPT-5.5]
  SV --> M3[Gemini 3.1 Pro]
```

- **三工具**:`score_draft`(小说打分)、`improve_skill`(skill 进化)、`health`(探活)。
- **隔离部署**:独立目录/端口 8010/pm2 进程,nginx 加一个 `location /score`,**完全不碰团队的 vault-media 服务**;复用其 Bearer 鉴权 + TLS。
- **安全**:apiyi key 只在服务器 `.env`;脚本/记忆/仓库**零密钥**;成员只用 vmcp token。

---

# 四、使用速查

| 你想 | 说一句 / 跑什么 |
|---|---|
| 给小说成稿打分 | Claudian 调 `score_draft`(传稿+rubric+上游)→ 三份 scorecard |
| 报告 skill 问题 | "记一下我用 {skill} 遇到的问题" → 写 field report 入队 |
| 进化某 skill | "进化 {skill}"(攒够后)→ `evolve.py` 出提案 → 维护者审 |
| 跑 skill 回归 | `run_eval.py {skill}` → 断言全绿才算没回归 |

> **铁律**:放行/落地都由**人工签字**;skill 改动经维护者 review;密钥永不进 git。
