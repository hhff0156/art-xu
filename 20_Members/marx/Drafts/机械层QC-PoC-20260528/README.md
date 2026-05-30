---
title: 机械层 QC · gate2 前置确定性扫描(PoC v0.1)
type: poc
author: claude(claudian)
owner: marx
created: 2026-05-28
status: PoC · 非治理 · 落 marx 自由区
tags: [poc, 审稿系统, gate2, 机械层, 确定性回归]
placeholder_links: true
---

# 机械层 QC · gate2 前置确定性扫描(PoC v0.1)

> 这是「写作执行-责编评审」优化里 **gap①(机械层前置)** 的可跑 PoC。
> 灵感:NousResearch/autonovel 的「ANTI-SLOP 机械正则层 + LLM judge」双机制;
> 理念:把你 skill 进化里已经在用的 **确定性回归断言**,搬到创作 QC。
> 定位:在三模型评委 / 责编 persona **之前**,先用纯本地正则把确定性问题挡掉,
> 别让「错别字、cascade 残留、AI-slop」浪费 LLM 算力和人脑。

## 为什么需要它(真实证据)

| 故事 | 机械层一眼看穿的 | 而当时谁漏了 |
|---|---|---|
| 化妆镜 | 状态行白纸黑字「收银员**银戒**删除」,正文 1011/1013 行**银戒仍在** | 责编 v3 自报「已核查无残留」+ 四人盲审 **全漏** |
| 杯水 | 「傻瓜」2 处**只在 changelog**(v1.3 已全替换为傻宝77)→ 不误报 | (反例:蠢 grep 会在这里误报) |

确定性问题就该用确定性手段抓 —— 又快又全又免费(无 API)。

## 跑法

```
python qc.py <稿件.md> [--config 故事-qc-config.json] [--slop slop-default.txt] [--out 报告.md] [--strict]
```
mac 同学 `alias python=python3`;Windows 默认 `python`。纯 Python 3 标准库,跨平台。

三个现成演示:
```
python qc.py "../../../1-项目 Projects/IDB/化妆镜/化妆镜叙事稿.md" --config samples/化妆镜-qc-config.json --slop slop-default.txt
python qc.py "../../../1-项目 Projects/IDB/杯水/杯水小说.md"       --config samples/杯水-qc-config.json   --slop slop-default.txt
python qc.py samples/_合成坏样例.md --slop slop-default.txt --banned 银戒 --forbidden 林岚
```

## 五类检查 × 四档严重度

| 严重度 | 检查 | 含义 | 退出码影响 |
|---|---|---|---|
| 🟥 CRITICAL | 永不揭·L-014 | forbidden 词出现在**正文** → 合规红线 | 失败(1) |
| 🟧 ERROR | cascade·残留词 | banned 词出现在**正文** → 上游改了下游没跟 | 失败(1) |
| 🟨 WARN | AI-slop / 标点 | slop 词(三档,见下)、叠标点、中英标点混用 | `--strict` 才失败 |
| ⬜ INFO | 元区提及 / 句式统计 | banned 词只在 changelog/状态行(无害);句子开头分布 | 不失败 |

**分区感知**是关键:脚本把稿子切成 frontmatter / 代码块 / changelog / 相关笔记 / 状态行 / **正文**,
同一个词在正文是 ERROR、在元区只是 INFO。这就是它不是一条蠢 grep 的原因。

## AI-slop 三档(v2 · 借自 autonovel ANTI-SLOP.md)

`slop-default.txt` 用整行 `[TIER1]`/`[TIER2]`/`[TIER3]` 切档,qc.py 分档处理:

| 档 | 语义 | 触发 | 例 |
|---|---|---|---|
| **Tier1 见即杀** | 几乎不会是好句 | 任一出现即 WARN | delve / 彰显 / 赋能 |
| **Tier2 成簇可疑** | 单个无妨,成簇=AI 腔 | **同一段落 ≥3 次**才 WARN | 仿佛 / 不由自主 / 深吸一口气 |
| **Tier3 废话** | 零信息口头禅 | 任一出现即 WARN | 值得注意的是 / 综上所述 |

- **为什么分档**:平表会把孤立的「仿佛」「深吸一口气」也报警(误伤);三档让这类**只在成簇时**才报,误报大降(实测合成样例 slop WARN 6→2、充电宝 1→0)。
- **IDB 提醒**:韩江式「她笑了」、Machado 列举句法是**合法手法**,放该故事 config 的 `slop_allow` 豁免。
- 中文词条靠你口味长;数据源参考 `slop-forensics`(GitHub)、EQ-Bench Slop Score。

## 每故事配置(qc-config.json)

```json
{
  "story": "化妆镜",
  "banned": ["银戒"],            // cascade 残留词:旧人名/旧道具/旧设定,改稿后本应消失的
  "forbidden": ["真实姓名X"],    // 永不揭项(L-014 七维 / 永久不解释清单)
  "slop_extra": [],              // 本故事额外想抓的陈词
  "slop_allow": ["她笑了"]       // 本故事合法手法,从 slop 默认表豁免(如韩江式克制句)
}
```
`banned` 词表从哪来?—— 每次 cascade(改人名/删道具)时,把「被替换掉的旧词」登记进来,
以后任何版本只要正文还有它就报警。这正好顺手补上了 ip-* skill 假设却从不存在的 cascade 追踪。

## 接到 gate2 的位置(建议)

```
小说成稿 → 【机械层 QC(本脚本)】→ 红就退回作家,绿才进 →
         → ② 责编 persona craft 反馈 → ③ 三模型评委打分 → ④ 人工拍板
```
机械层只挡确定性问题,**不替代**语义评审。它让三模型和你只去判「真正需要判断力的东西」。

## gap④ 配套工具(2026-05-28 扩展)

把 PoC 长成「自动生成词表 + 全库扫描」:

| 脚本 | 干什么 | 跑法 |
|---|---|---|
| `gen_banned.py` | 扫稿件 changelog/状态行,自动抽「被替换/删除的旧词」→ 候选 banned 表(高/低置信,人工核) | `python gen_banned.py 稿件.md` |
| `scan_vault.py` | 全库逐故事跑机械层,出一张体检表 + 正文残留明细 | `python scan_vault.py "1-项目 Projects/IDB" --slop slop-default.txt` |

**全库实跑(2026-05-28)· 7 篇全配 config 覆盖**(见 `全库扫描-IDB-全config覆盖.md`):
- **化妆镜** 🟥:正文 2 处「银戒」残留(状态行却写"已删除")——唯一真残留。
- **跑鞋** 139 条 WARN:**全是半角逗号「,」误用**(中文正文应全角「，」)——系统性格式缺陷,正对应当年用户吐槽跑鞋「有错别字」。
- 7/7 配了 config;其中 **3 篇有非空 banned**(化妆镜=银戒、杯水=傻瓜+列举式、筹码=TEX-α-001/撒码者/回响会),**4 篇 banned 为空**(充电宝/夹层/站台/跑鞋——其 cascade 是风格/场次级,无离散旧词)。

### 策展纪律(配 banned 时的硬规矩,血泪换来)
`gen_banned` 给的是**候选,必须人工核**,否则照单全收必误报。核的标准:**banned 只收「改稿后本该 0 出现的离散旧词」**——
- ✅ 收:改名的角色(傻瓜→傻宝77)、删掉的道具(银戒)、删掉的离散元素(TEX-α-001/撒码者/回响会)
- ❌ 不收:① 仍合法的现行词(杯水『水杯』明确保留)② 常用词/风格句(夹层『她从来不知道』正文有合法用例、『便利店』疑似合法复用)③ 整句编辑说明
- 每篇 config 的 `_说明` 字段记了本篇为什么这么配,便于复核。

`gen_banned`(抽候选)+ 人工核 + `scan_vault`(全库盯)= 「改稿登记旧词 → 全库自动盯残留」闭环,顺手补上 ip-* skill 假设却从不存在的 cascade 追踪。

## 这是 PoC,刻意没做的(留给 review 后定)

- 没接进 score-mcp / 任何 skill(纯独立脚本,先验证价值)
- 错别字检测只做了标点/格式(真·错别字要词典,PoC 不引依赖)
- slop 默认表是保守起步,**口味要你自己调**(IDB 偏极简,别误伤克制句式)
- 没写进任何治理文件 —— 接 gate2 流程属治理类,要走提案。本脚本只落你自由区。

## Changelog
- v0.1 · 2026-05-28 · claudian 起草 · 分区感知 + 5 类检查 + 三演示(化妆镜/杯水/合成)
