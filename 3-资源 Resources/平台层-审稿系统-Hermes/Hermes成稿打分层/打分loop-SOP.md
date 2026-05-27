---
文档编号: 平台-审-Hermes-SOP-001
文档类型: 操作手册
版本: v1.0
状态: 活跃
最后更新: 2026-05-27
ACCESS LEVEL: PLATFORM
tags:
  - 审稿系统
  - hermes
  - SOP
aliases:
  - 打分 loop SOP
  - 成稿打分流程
---

# 成稿打分 loop · SOP

> gate 2。**三个异构模型当评委给小说成稿打分 → Claudian 据此改稿 → 再打分 → loop，直到达标或触顶轮次，人工拍板。** 评分标准见 [[成稿打分-rubric-v1]]，评委见 [[三模型评委会-说明]]。

---

## 0. 角色分工（三权 + 工具，不可越界）

| 干活的 | 能做 | 不能做 |
|---|---|---|
| **人（你）** | 四步前置、审 draft、看三份分、**签字放行/退回** | — |
| **Claudian**（Obsidian 内） | 写 draft、把 scorecard 落盘、据三份分**改稿** | 替你签放行字 |
| **Hermes**（host 后台，3 profile） | 读稿 + rubric + 上游档案，**输出三份独立分数** | 写 vault 任何文件（**只读**）；自动签字 |

铁律：**Hermes 只读 vault + 输出分数；一切写盘走 Claudian；放行只认人工签字。**（依据 [[CLAUDE|CLAUDE.md]] + Hermes SOUL）

---

## 1. 全流程

```
【人工四步前置】 1 新开故事 → 2 树状图 → 3 方法论筛选 → 4 鱼骨图
        │  （gate1：按 ../结构稿审稿层/ 标准人工过一遍结构稿）
        ▼
【Claudian 写 draft】 在 20_Members/{你}/ 自由区写小说初稿
        │  人工 review，觉得 OK
        ▼
【v1 入 project】 1-项目 Projects/{IP}/{故事名}/审稿/{故事名}小说-v1.md
        ▼
┌──────────────── gate2 打分 loop（全程在 project · 方案①）────────────────┐
│ ① Hermes 并行跑 3 个 scorer profile，各读 vN 稿 + rubric + 上游档案       │
│ ② 三家各输出一份 scorecard（六维分 + Top3 改稿优先级），互不通气          │
│ ③ Claudian 把三份 scorecard 写进 {故事名}打分-vN.md（套 打分记录.md.template）│
│ ④ Claudian 综合三家 Top3 → 改稿 → {故事名}小说-v(N+1).md                  │
│ ⑤ 回 ①，对 v(N+1) 重新打分                                               │
└── 停：三家综合都≥48/60 且无维≤4  ‖  或 跑满 5 轮 → 交人工拍板 ────────────┘
        ▼
【人工拍板】 看三份分 + 稿子：
   通过 → 把达标版升为 canonical：{故事名}小说.md（接下游 写执/剧本/分镜）
   退回 → 说明方向，回 loop 或回鱼骨图
```

## 2. 文件落位（方案① · loop 全程在 project）

每个故事在自己目录下开一个 `审稿/` 子目录装 loop 全过程：

```
1-项目 Projects/{IP}/{故事名}/
├── {故事名}小说.md            ← canonical 终稿（达标后从审稿/升上来；下游只认这份）
├── {故事名}鱼骨图.md / 写执文档.md / 结构稿审稿.md   （上游，打分时 anchor）
└── 审稿/
    ├── {故事名}小说-v1.md
    ├── {故事名}打分-v1.md      ← 套 打分记录.md.template，装三份 scorecard
    ├── {故事名}小说-v2.md
    ├── {故事名}打分-v2.md
    └── …
```

> ⚠ 写 `1-项目 Projects/{IP}/**` 按 CLAUDE.md 属「需人工确认后写」。方案① 选择把 loop 放 project，所以**每轮 Claudian 改稿 / 落盘前都要你点头**——这是方案① 的代价，也是人在环里的保证。

## 3. 怎么跑三个评委

### 一次性前置(每个成员各自在自己 host)

```bash
# apiyi 单 key,路由到三家模型;只写 host,绝不进 vault/git
printf 'APIYI_API_KEY=sk-你的key\nAPIYI_BASE_URL=https://api.apiyi.com/v1\n' >> ~/.hermes/.env
chmod 600 ~/.hermes/.env
# macOS python.org 解释器若报 SSL: CERTIFICATE_VERIFY_FAILED：
#   脚本已自动回退用 /etc/ssl/cert.pem;仍不行就 pip install certifi 或跑 "Install Certificates.command"
```

### 方式 A · 脚本(已跑通 · 推荐)

`scripts/score.py` 三家并行调用、各打各的、自动汇编成打分记录。无密钥内嵌,可随 git 分发。

```bash
N=1; IP=IDB; STORY=杯水
DIR="1-项目 Projects/$IP/$STORY"
python3 "3-资源 Resources/平台层-审稿系统-Hermes/Hermes成稿打分层/scripts/score.py" \
  "$DIR/审稿/${STORY}小说-v${N}.md" \
  --upstream "$DIR/${STORY}鱼骨图.md" "$DIR/${STORY}写作执行文档.md" \
  --context "2-领域 Areas/创作管线方法论/作者品味-跨IP.md" \
  --ip "$IP" --story "$STORY" --version "$N" \
  --out "$DIR/审稿/${STORY}打分-v${N}.md"
# 输出三份独立 scorecard + 达标判定;终端打印进度,--out 写 markdown
```

**两个增强**(默认开启,可关):
- **B·喂 IP context**(`--context`):把 [[作者品味-跨IP]](必要时加 IP lessons)喂进去,三家判调性更准。**canon 太大,别整篇喂**,挑相关段。
- **A·跨故事记忆**(Hermes 格式·随仓库全队共享):自动把"反复弱项/校准"蒸馏到**仓库内** `记忆/scorer-{IP}.MEMORY.md`(markdown·§ 分隔·≤2200 字),随 git push/pull 流转——**成员 pull 即得全队积累、口径统一**;每次打分注入 prompt 让评委复核老毛病;逐轮原始分存同目录 `scorer-{IP}.detail.json`。`--no-memory` 可关。**谁跑打分谁 commit 记忆改动。**

> ⚠ 写 `--out` 到 project 属「需人工确认后写」。脚本只生成文件;**是否纳入 project 由你点头**(方案①)。已实测(面板 Opus4.7/GPT5.5/Gemini3.1Pro):IDB·杯水 v1 → 50 / 40 / 56,三家各打各的。

### 方式 C · 远程 MCP 服务(已上线 · 最省事)

打分器已部署成共享服务 **`https://mcp.swgn100k.com/score`**(镜像 vault-media,详见 [[部署说明]])。成员在 `.claude/mcp.json` 加一个 `score-mcp`(token 用已有的 vault-media `vmcp_`),即可在 **Claudian 里直接调 `score_draft`**——**不必装脚本、不必配 apiyi key**。服务器握 key、并行三模型、返回三份 scorecard;记忆/落盘仍由 Claudian 写进 git 仓库。

### 方式 B · Hermes 守护进程(可选 · 本机暂未装)

若日后装了 Hermes(`~/.local/bin/hermes`),可把三评委做成三个 profile 常驻、走 cron 调度:

```bash
hermes profile create scorer:{IP}-opus   # 同理 gpt / gemini
hermes setup --profile scorer:{IP}-opus  # provider 选 openai 兼容,base_url 填 apiyi,model 填对应 id
# 把 profile模板/ 对应内容填进各 profile 的 memory
```

两种方式**调的是同一组模型、同一把 apiyi key、同一份 rubric**,结果等价。Hermes 对 vault 只读,落盘一律走 Claudian/脚本 `--out` + 人工确认。

## 4. 停止与签字

- **达标线**：三家综合**都** ≥ 48/60 且**无任一维 ≤4**（可在 IP 微调清单调）。
- **触顶**：跑满 **5 轮**仍未达标 → 停 loop，交人工。连续不达标往往是上游（鱼骨图/写执）的问题，考虑回 gate1。
- **签字**：达标 ≠ 自动通过。**人工**看三份分 + 稿子，说触发语签字（见 §5）。Claude / Hermes **不得自签**。
- 通过后把达标版升为 canonical `{故事名}小说.md`，解锁下游（写执细化 / 剧本 / 分镜）。

## 5. 触发语（人对 Claudian 说）

| 你说 | Claudian 动作 |
|---|---|
| 「{故事名}成稿提交打分」 | 把当前稿落为 `审稿/{故事名}小说-v{N}.md`，提示你去 host 跑三评委 |
| 「{故事名}打分落盘」 | 把三份 scorecard 写进 `审稿/{故事名}打分-v{N}.md`（套模板） |
| 「{故事名}按打分改稿」 | 综合三家 Top3 → 写 `审稿/{故事名}小说-v{N+1}.md` |
| 「{故事名}打分通过」 | 把达标版升为 `{故事名}小说.md`（canonical）+ 记录签字人/日期/达标版本号 |
| 「{故事名}打分退回」 | 记录退回理由，回 loop 或回鱼骨图 |

## 6. 升级规则

- rubric 锚点的升级走 [[成稿打分-rubric-v1]] §5。
- 本 SOP 的流程/触发语变更在 §7 Changelog 留痕。

## 7. Changelog

- **v1.0** · 2026-05-27 · 初版 · 三模型评委会 + loop 全程在 project（方案①）+ 5 触发语。

---

> 平台 · gate 2 成稿打分层。
