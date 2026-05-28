---
文档编号: 平台-审-Hermes-000
文档类型: 系统总入口
版本: v2.1
状态: 活跃
最后更新: 2026-05-28
ACCESS LEVEL: PLATFORM
tags:
  - 审稿系统
  - hermes
aliases:
  - 审稿系统-Hermes
  - 平台层审稿系统总入口
---

# 平台层 · 审稿系统 (Hermes) · 总入口

全 IP 共享的审稿系统，**两层 gate**：

```
鱼骨图定稿 ──▶ ★层1 结构稿审稿(gate1) ──▶ 写作执行 ──▶ 小说成稿 ──▶ ★层2 Hermes成稿打分(gate2) ──▶ 下游(剧本/分镜)
                人工按标准过结构稿                                 三模型评委会打分 loop 到达标
```

## 两层各管什么

| 层 | 目录 | gate | 审什么 | 谁来评 |
|---|---|---|---|---|
| **层1 结构稿审稿** | `结构稿审稿层/` | gate1 | 树状图 + 鱼骨图**结构**是否合规放行 | 人工按标准逐项打勾 |
| **层2 Hermes 成稿打分** | `Hermes成稿打分层/` | gate2 | 小说**成稿**的笔法/节奏/人物/主题/调性 | 三个异构大模型 + 人工拍板 |

边界不重叠：层1 审「结构能不能进写作」，层2 审「成稿能不能立」。

## 层1 · 结构稿审稿（保留原系统）

- 标准：[[树状图+鱼骨图审稿标准-v1]]（4 层 25 项满分门槛 + 6 层选择性门槛 + 规则约束）
- 自检：[[故事结构稿自检表-v1]]（作者交稿前逐项打勾）
- 索引/触发：`结构稿审稿层/README.md`；新 IP 用 `README-base.md` 派生
- PROJECT LAW：鱼骨图→写作执行之间必须跑通，严禁跳关（L-012）

## 层2 · Hermes 成稿打分（本次新建）

- **怎么打分**：[[成稿打分-rubric-v1]]（六维 + 校准锚点 + 输出格式）
- **谁打分**：[[三模型评委会-说明]]（Opus 4.7 / GPT-5.5 / Gemini 3 Pro，三家各打各的、不聚合）
- **怎么跑 loop**：[[打分loop-SOP]]（四步前置 → Claudian draft → v1 入 project → 三模型打分 → 改稿 loop → 人工拍板）
- **打分引擎(已跑通)**：`Hermes成稿打分层/scripts/score.py` — 三家经 apiyi 单 key 并行打分,无密钥内嵌,可 push
- **记录模板**：`Hermes成稿打分层/打分记录.md.template`
- **profile 模板**：`Hermes成稿打分层/profile模板/scorer-{opus,gpt,gemini}.yaml.template`（Hermes 守护进程路径,可选）

## gate2 四角色收口（v2.1 · 2026-05-28 · L-039）

| 角色 | 谁 | 出什么 | gate |
|---|---|---|---|
| ① 结构 | 人工 checklist（树状图+鱼骨图标准）| 放行/退回 | gate1（结构稿审稿）|
| ② 责编 craft | 评论家 + 责编双 persona（含原 L-026 川端/走走/滨口/坂元）| 责编 QC-6维 + 行级修改意见（**不出裁决分**）| 软 gate（评论审稿 ⑧，可回炉 ≤3）|
| ③ gate2 裁决 | Hermes 三异构模型（Opus/GPT/Gemini）| 6维对齐校准锚的三份独立 scorecard | 硬 gate（小说定稿 ⑨）|
| ④ 拍板 | 人工（争议升 4 人委员会）| 看三份分 + ②craft 签 verdict | — |

- **标尺**：校准基准集 5 锚（天花板用外部真人顶级短篇），4 人委员会一次性 + 季度刷新「作者」；真人不做日常逐篇打分。
- **收口变更（L-039）**：原 L-026「四人盲审委员会做 gate2 裁决」(PROJECT LAW) → 四 persona 降为 ② 责编 craft；gate2 数字裁决移交 ③ Hermes。详见 [[平台-档-2026-16STAGE 16 阶段流水线|16STAGE]] §2 + 责编大师 §6。

## 成员怎么用（push/pull 即用）

本目录随 git 分发,成员 pull 后**标准/SOP/打分脚本/记忆全到位,无需各自重写**。脚本零 pip 依赖、无写死本机路径,**pull 即用**。成员唯一要做的一步(约 30 秒)——配自己的 apiyi key:

```bash
# 见 Hermes成稿打分层/scripts/.env.example;改掉 key 再执行
mkdir -p ~/.hermes && printf 'APIYI_API_KEY=sk-换成你的key\nAPIYI_BASE_URL=https://api.apiyi.com/v1\n' >> ~/.hermes/.env && chmod 600 ~/.hermes/.env
```

然后 `python3 Hermes成稿打分层/scripts/score.py <小说稿.md> --upstream <鱼骨图> <写执> --context "作者品味-跨IP.md" --out <打分记录.md>` 即可跑三模型打分(详见 [[打分loop-SOP]] §3)。

- **记忆全队共享**:评委的"反复弱项/校准"积累在仓库内 `Hermes成稿打分层/记忆/scorer-{IP}.MEMORY.md`(Hermes 格式),**随 git 流转**——pull 即得全队积累。谁跑打分谁 commit 记忆改动。
- ⚠ **secret 隔离铁律**:apiyi key 永远只在 host `~/.hermes/.env`,仓库里一行都不能有(`.gitignore` 已忽略 `.env`,且 `.env.example` 不含真实密钥)。脚本/记忆都不含 key。
- 🔧 macOS 若报 SSL 证书错,脚本已自动回退系统 CA bundle(`/etc/ssl/cert.pem`)。

## 关联

- 流程位：[[平台-档-2026-3GATE 三 PROJECT LAW gate 标准|3GATE]] / [[平台-档-2026-16STAGE 16 阶段流水线|16STAGE]]
- 审美 anchor 源：[[作者品味-跨IP]]
- Hermes 工作区：[[20_Members/marx/hermes-workspace/README|Hermes Workspace]]
- 平台 MOC 节点：[[平台层-审稿系统]]

## Changelog

- **v2.1** · 2026-05-28 · L-039 · 写入 gate2 四角色收口 · L-026 降级为 ② 责编 craft · 裁决归 ③ Hermes 三模型。
- **v2.0** · 2026-05-27 · 目录升级为「审稿系统-Hermes」·拆两层(结构稿审稿层 / Hermes成稿打分层)·新增 gate2 三模型评委会打分 loop。
- v1.0 · 2026-05-14/21 · 结构稿审稿层落地(原 平台层-审稿系统)。

---

> 平台。
