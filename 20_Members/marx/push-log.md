---
tags: [meta, git-log]
created: 2026-05-26
aliases: [Push 日志, git push log]
---

# Git Push 日志

本文件由 `.git/hooks/pre-push` 自动追加。每次 `git push` 前会在下方追加一条记录。

> [!note] 已知边界
> - 这是**本机**记录,`.git/hooks/` 不在版本库中,新机器需要重新装一遍 hook
> - hook 内部 `exit 0` 兜底,**失败不会阻断 push**
> - 删除分支会标记为 `DELETE`,新分支显示最近 20 条 commit
> - 用户名从 `.claudian/claudian-settings.json` 的 `userName` 字段动态读取
> - 如果本文件被删除,hook 会静默跳过(不会自己重建)——这是有意的,留给你一个"关闭开关"

---

## 2026-05-26 21:59:48 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `0110d4f` chore(.claude/skills/feishu-cc-bridge-deploy): 重写 SKILL.md 对齐自研 polling-bot — marx
- `2aa138c` chore(20_Members/marx/attachments): rm 3 张 feishu polling-bot 测试图 — marx
- `8896a41` feishu polling-bot inbox + ignore daemon-managed files — marx
- `e1c43c0` vault backup: 2026-05-26 20:58:30 — marx
- `041a85f` vault backup: 2026-05-26 20:28:30 — marx

**Changes:**

```
 .claude/skills/feishu-cc-bridge-deploy/SKILL.md    | 378 +++++++++------------
 .../scripts/setup-launchd-proxy.sh                 |  94 -----
 .../conv-1779791659525-cf76somf6.meta.json         |   2 +-
 .../conv-1779792010198-k6bg7dj99.meta.json         |   2 +-
 .../conv-1779797405390-zbbg66sc0.meta.json         |  23 ++
 .../conv-1779797476136-4c32plvzt.meta.json         |  23 ++
 .../conv-1779799543468-qvlppde5j.meta.json         |  23 ++
 .gitignore                                         |  10 +
 .../项目开发管理/skills/feishu-cc-bridge-deploy.md |  25 +-
 ...mes #17350 修复方案与本机诊断 patch-20260526.md | 255 ++++++++++++++
 ...Hermes memory provider 启用执行记录-20260526.md | 161 +++++++++
 ...s 分层加载 PoC 设计-OpenViking 风格-20260526.md | 301 ++++++++++++++++
 ...s 持久记忆与 learning loop 优化探讨-20260526.md | 147 ++++++++
 ...dge-deploy-SKILL.md.npm-version-bak-20260526.md | 269 +++++++++++++++
 20_Members/marx/push-log.md                        |  18 +
 .../项目开发管理/skills/feishu-cc-bridge-deploy.md |  25 +-
 16 files changed, 1428 insertions(+), 328 deletions(-)
```

---

## 2026-05-26 22:31:11 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `1316ecf` vault backup: 2026-05-26 22:29:31 — marx

**Changes:**

```
 .../conv-1779797405390-zbbg66sc0.meta.json         |  14 +-
 .../conv-1779797476136-4c32plvzt.meta.json         |  14 +-
 .../conv-1779799543468-qvlppde5j.meta.json         |   4 +-
 .../conv-1779800867112-te1kx7iux.meta.json         |  23 +
 .../conv-1779801562500-2pfs6wd6y.meta.json         |  23 +
 .../conv-1779802845359-8l3idn9vb.meta.json         | 157 ++++++
 .../conv-1779803049040-rghu3nd40.meta.json         |  23 +
 .../conv-1779805725325-rsgn20lb0.meta.json         |   9 +
 .../marx/Drafts/16STAGE-微调提案-20260526.md       | 336 +++++++++++++
 .../Hermes Step B 中文检索增强 PoC-20260526.md     | 171 +++++++
 .../Hermes-cron-OC-Hermes-watcher-提案-20260526.md | 301 +++++++++++
 .../Drafts/OC-Hermes-动态-首版基线-20260526.md     | 292 +++++++++++
 .../Plan-A-Hermes-Profile-Cron-提案-20260526.md    | 548 +++++++++++++++++++++
 20_Members/marx/Drafts/治理 cron 套餐-20260526.md  | 260 ++++++++++
 20_Members/marx/push-log.md                        |  37 ++
 15 files changed, 2196 insertions(+), 16 deletions(-)
```

---

## 2026-05-27 01:31:15 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `ad402ae` vault backup: 2026-05-27 00:59:34 — marx
- `2d32283` vault backup: 2026-05-27 00:29:32 — marx
- `e132498` vault backup: 2026-05-26 23:59:32 — marx
- `4c0cbe4` vault backup: 2026-05-26 23:29:31 — marx
- `f910abc` vault backup: 2026-05-26 22:59:31 — marx

**Changes:**

```
 .../conv-1779802845359-8l3idn9vb.meta.json         |  16 +-
 .../conv-1779805725325-rsgn20lb0.meta.json         | 301 +++++++++++++++-
 .../conv-1779807195313-5beww3a60.meta.json         |  23 ++
 .../conv-1779807556358-ila1pih5u.meta.json         |  23 ++
 .../conv-1779807747680-sgres8v2z.meta.json         | 193 +++++++++++
 .../conv-1779810392101-7601bgzu8.meta.json         | 240 +++++++++++++
 .../conv-1779810497716-oyjyhpyyy.meta.json         | 258 ++++++++++++++
 1-项目 Projects/IDB/水杯/水杯写作执行文档.md       | 382 +++++++++++++++++++++
 1-项目 Projects/IDB/水杯/水杯小说.md               | 365 ++++++++++++++++++++
 1-项目 Projects/IDB/水杯/水杯小说责编.md           | 276 +++++++++++++++
 1-项目 Projects/IDB/水杯/水杯树状图.md             | 120 +++++++
 1-项目 Projects/IDB/水杯/水杯鱼骨图.md             | 285 +++++++++++++++
 .../IDB-IP/canon/IDB-工具+思维结构+方法论.md       |   1 +
 .../marx/Drafts/mnemosyne-产品化讨论-20260526.md   | 186 ++++++++++
 .../Drafts/plan-a-eval-cron-命令草稿-20260526.md   | 236 +++++++++++++
 .../idb-g1a-three-branch-stacked-20260527.png      | Bin 0 -> 305454 bytes
 .../idb-g1b-three-branch-horizontal-20260527.png   | Bin 0 -> 745889 bytes
 .../idb-g1c-three-branch-compact-20260527.png      | Bin 0 -> 727480 bytes
 .../idb-g2a-bisected-stacked-20260527.png          | Bin 0 -> 744040 bytes
 .../idb-g2b-bisected-horizontal-20260527.png       | Bin 0 -> 738519 bytes
 .../idb-g2c-bisected-fulldoc-20260527.png          | Bin 0 -> 400915 bytes
 .../marx/attachments/idb-logo-balance-20260526.png | Bin 0 -> 885725 bytes
 .../attachments/idb-logo-silhouette-20260526.png   | Bin 0 -> 834278 bytes
 .../marx/attachments/idb-logo-stamp-20260526.png   | Bin 0 -> 998121 bytes
 .../attachments/idb-logo-v2-fracture-20260527.png  | Bin 0 -> 722005 bytes
 .../attachments/idb-logo-v2-symbol-20260527.png    | Bin 0 -> 733285 bytes
 .../idb-logo-v2-typography-20260527.png            | Bin 0 -> 724276 bytes
 .../mnemosyne-a1-binary-star-badge-20260527.png    | Bin 0 -> 1087772 bytes
 .../mnemosyne-a2-laplace-orrery-20260527.png       | Bin 0 -> 1268477 bytes
 .../mnemosyne-a3-fleet-launch-banner-20260527.png  | Bin 0 -> 1000737 bytes
 ...nemosyne-b1-iron-church-gear-cross-20260527.png | Bin 0 -> 880421 bytes
 .../mnemosyne-b2-chu-psychic-rune-20260527.png     | Bin 0 -> 1182261 bytes
 .../mnemosyne-b3-void-walker-anchor-20260527.png   | Bin 0 -> 1020918 bytes
 ...nemosyne-c1-interstellar-astrolabe-20260527.png | Bin 0 -> 972578 bytes
 .../mnemosyne-c2-entropy-serpent-duel-20260527.png | Bin 0 -> 729768 bytes
 ...nemosyne-c3-chronicle-archive-seal-20260527.png | Bin 0 -> 1206111 bytes
 .../mnemosyne-logo-abstract-mark-20260527.png      | Bin 0 -> 818119 bytes
 .../attachments/mnemosyne-logo-emblem-20260527.png | Bin 0 -> 1295373 bytes
 .../mnemosyne-logo-wordmark-20260527.png           | Bin 0 -> 794951 bytes
 20_Members/marx/hermes-workspace/SOUL.md           |  23 +-
 .../scratch/plan-a-idb-gate-status.prompt.md       |  59 ++++
 .../scratch/plan-a-idb-gate2-brief.prompt.md       |  93 +++++
 .../scratch/plan-a-idb-gate3-brief.prompt.md       | 117 +++++++
 .../plan-a-profile-critic-IDB.yaml.template        |  54 +++
 .../plan-a-profile-editor-IDB.yaml.template        |  97 ++++++
 .../plan-a-profile-writer-IDB.yaml.template        |  71 ++++
 20_Members/marx/push-log.md                        |  32 ++
 47 files changed, 3440 insertions(+), 11 deletions(-)
```

---

## 2026-05-27 04:31:28 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `0519c75` vault backup: 2026-05-27 01:59:37 — marx

**Changes:**

```
 20_Members/marx/push-log.md | 68 +++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 68 insertions(+)
```

---

## 2026-05-27 07:31:32 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `3f69eb9` vault backup: 2026-05-27 07:29:50 — marx
- `c24aa42` vault backup: 2026-05-27 04:59:44 — marx

**Changes:**

```
 20_Members/marx/push-log.md                        |  18 ++
 ...y-ai-raises-expectations-not-unemployment-原.md |  28 ++
 ...-generated-impersonation-原推文-https-x-com-.md |  27 ++
 ...elf-improving-agent-recipe-with-llm-as-judge.md |  30 ++
 ...the-mad-podcast-why-aws-and-azure-cannot-run.md |  59 ++++
 ...cs-who-ship-code-原推文-https-x-com-nikunj-s.md |  27 ++
 ...r-on-dependency-dieting-and-token-efficient-.md |  36 +++
 ...kenmaxxing-system-building-and-codex-vs-clau.md |  38 +++
 .../2026-05-27/人物_aaron_levie-公司_box-ceo.md    |  32 +++
 .../人物_aaron_levie-反驳-ai-抢工作-的悲观论.md    |  30 ++
 ...ell-philosopher-and-ethicist-at-公司_anthropic.md |  37 +++
 .../2026-05-27/人物_amanda_askell-防冒名声明.md    |  29 ++
 .../2026-05-27/人物_dan_shipper-公司_every-ceo.md  |  31 +++
 .../人物_garry_tan-公司_y_combinator-ceo.md        |  32 +++
 ...arry_tan-用三个前沿模型当评委逼-skill-自我迭代.md |  31 +++
 ...n-on-mad-podcast-why-aws-and-azure-cannot-run-.md |  59 ++++
 ...terviews-人物_ivan_burazin-on-the-mad-podcast-.md |  49 ++++
 ...��_nikunj_kothari-partner-at-公司_fpv_ventures.md |  31 +++
 ...��_nikunj_kothari-为什么-vc-也得亲自下场写代码.md |  29 ++
 ..._peter_steinberger-maintainer-of-产品_openclaw.md |  33 +++
 ...berger-给-公司_openclaw-瘦身-给-skill-作者提醒.md |  29 ++
 ...ang-codex-vs-claude-tokenmaxxing-systems-first.md |  33 +++
 .../人物_peter_yang-product-at-公司_roblox.md      |  39 +++
 Inbox/AI Digest/2026-05-27 AI Builders Digest.md   | 302 +++++++++++++++++++++
 24 files changed, 1089 insertions(+)
```

---

## 2026-05-27 10:41:24 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `5c4fa17` vault backup: 2026-05-27 10:39:42 — marx
- `602d3bd` vault backup: 2026-05-27 10:09:41 — marx
- `943bf55` vault backup: 2026-05-27 09:39:41 — marx
- `6dca02a` vault backup: 2026-05-27 09:03:11 — marx
- `4fc923c` vault backup: 2026-05-27 08:33:11 — marx
- `c9caf67` vault backup: 2026-05-27 07:59:52 — marx

**Changes:**

```
 .../conv-1779807195313-5beww3a60.meta.json         |  12 +-
 .../conv-1779810392101-7601bgzu8.meta.json         |  12 +-
 .../conv-1779810497716-oyjyhpyyy.meta.json         |  14 +-
 .../conv-1779842124330-fw0tz5anc.meta.json         | 236 +++++
 .../conv-1779848324332-hv4drd4sf.meta.json         | 945 +++++++++++++++++++++
 .../水杯写作执行文档.md => 杯水/杯水写作执行文档.md} |  20 +-
 .../IDB/{水杯/水杯小说.md => 杯水/杯水小说.md}     |  53 +-
 .../{水杯/水杯小说责编.md => 杯水/杯水小说责编.md} |  24 +-
 .../IDB/{水杯/水杯树状图.md => 杯水/杯水树状图.md} |  10 +-
 .../IDB/{水杯/水杯鱼骨图.md => 杯水/杯水鱼骨图.md} |  14 +-
 2-领域 Areas/IDB-IP/_admin/vi/idb-logo-main.png    | Bin 0 -> 346262 bytes
 2-领域 Areas/IDB-IP/_admin/vi/idb-logo-主视觉.md   |  44 +
 .../beishui-cup-empty-closure-20260527.png         | Bin 0 -> 1125588 bytes
 .../beishui-cup-looking-up-20260527.png            | Bin 0 -> 1833406 bytes
 .../beishui-cup-quiet-presence-20260527.png        | Bin 0 -> 1274147 bytes
 .../attachments/beishui-girl-found-20260527.png    | Bin 0 -> 1259592 bytes
 .../attachments/beishui-girl-last-sip-20260527.png | Bin 0 -> 1344063 bytes
 .../attachments/beishui-girl-longing-20260527.png  | Bin 0 -> 1332206 bytes
 .../idb-combined-lockup-v1-20260527.png            | Bin 0 -> 1463600 bytes
 .../idb-combined-lockup-v2-20260527.png            | Bin 0 -> 1017320 bytes
 .../idb-combined-lockup-v3-20260527.png            | Bin 0 -> 1049768 bytes
 .../idb-combined-lockup-v4-20260527.png            | Bin 0 -> 994154 bytes
 .../idb-combined-lockup-v5-20260527.png            | Bin 0 -> 1026119 bytes
 .../idb-combined-lockup-v6-20260527.png            | Bin 0 -> 668235 bytes
 .../idb-combined-lockup-v7-20260527.png            | Bin 0 -> 1046083 bytes
 .../idb-combined-lockup-v8-20260527.png            | Bin 0 -> 1036450 bytes
 .../marx/attachments/idb-composite-v1-20260527.png | Bin 0 -> 551687 bytes
 .../marx/attachments/idb-composite-v2-20260527.png | Bin 0 -> 610131 bytes
 .../marx/attachments/idb-composite-v3-20260527.png | Bin 0 -> 376115 bytes
 .../marx/attachments/idb-composite-v4-20260527.png | Bin 0 -> 427408 bytes
 .../marx/attachments/idb-composite-v5-20260527.png | Bin 0 -> 346262 bytes
 .../attachments/mnm-a1-entropy-crack-20260527.png  | Bin 0 -> 768026 bytes
 .../attachments/mnm-a2-galaxy-hook-20260527.png    | Bin 0 -> 767309 bytes
 .../attachments/mnm-a3-broken-spear-20260527.png   | Bin 0 -> 733212 bytes
 .../attachments/mnm-b1-chu-phoenix-20260527.png    | Bin 0 -> 667315 bytes
 .../marx/attachments/mnm-b2-iron-fist-20260527.png | Bin 0 -> 573424 bytes
 .../mnm-b3-entropy-serpent-20260527.png            | Bin 0 -> 709727 bytes
 .../attachments/mnm-c1-five-strokes-20260527.png   | Bin 0 -> 523419 bytes
 .../attachments/mnm-c2-exodus-arrow-20260527.png   | Bin 0 -> 556500 bytes
 .../marx/attachments/mnm-c3-gap-ring-20260527.png  | Bin 0 -> 639351 bytes
 .../attachments/mnm-d1-broken-wing-20260527.png    | Bin 0 -> 790898 bytes
 .../mnm-d2-broken-sword-standing-20260527.png      | Bin 0 -> 722278 bytes
 .../attachments/mnm-d3-angular-spiral-20260527.png | Bin 0 -> 592174 bytes
 .../mnm-e1-starship-silhouette-20260527.png        | Bin 0 -> 730597 bytes
 .../attachments/mnm-e2-mech-spine-20260527.png     | Bin 0 -> 780843 bytes
 .../attachments/mnm-e3-badge-gold-20260527.png     | Bin 0 -> 1019590 bytes
 .../mnm-e3-dragon-silhouette-20260527.png          | Bin 0 -> 786635 bytes
 .../attachments/mnm-e3-final-dark-20260527.png     | Bin 0 -> 803477 bytes
 .../attachments/mnm-e3-final-light-20260527.png    | Bin 0 -> 774928 bytes
 .../mnm-f1-double-gap-ring-20260527.png            | Bin 0 -> 636741 bytes
 .../attachments/mnm-f2-gate-arrow-20260527.png     | Bin 0 -> 632952 bytes
 .../mnm-f3-five-notch-ring-20260527.png            | Bin 0 -> 793991 bytes
 .../attachments/mnm-g1-cracked-hook-20260527.png   | Bin 0 -> 771489 bytes
 .../mnm-g2-horizontal-broken-sword-20260527.png    | Bin 0 -> 731265 bytes
 .../mnm-g3-twin-serpents-facing-20260527.png       | Bin 0 -> 823393 bytes
 .../attachments/mnm-g4-badge-crimson-20260527.png  | Bin 0 -> 742409 bytes
 .../mnm-g4-broken-wing-phoenix-20260527.png        | Bin 0 -> 674314 bytes
 .../attachments/mnm-g4-final-dark-20260527.png     | Bin 0 -> 386594 bytes
 .../attachments/mnm-g4-final-light-20260527.png    | Bin 0 -> 669146 bytes
 .../attachments/mnm-g5-spine-halberd-20260527.png  | Bin 0 -> 770943 bytes
 .../mnm-g6-dragon-head-seal-20260527.png           | Bin 0 -> 721773 bytes
 .../mnm-g7-three-ships-arrow-20260527.png          | Bin 0 -> 708613 bytes
 .../attachments/mnm-g8-badge-blue-20260527.png     | Bin 0 -> 1563576 bytes
 .../attachments/mnm-g8-final-dark-20260527.png     | Bin 0 -> 804759 bytes
 .../attachments/mnm-g8-final-light-20260527.png    | Bin 0 -> 665271 bytes
 .../attachments/mnm-g8-top-notch-ring-20260527.png | Bin 0 -> 707986 bytes
 .../mnm-g9-square-gate-arrow-20260527.png          | Bin 0 -> 621980 bytes
 20_Members/marx/push-log.md                        |  42 +
 3-资源 Resources/AI Digest wiki/概念/概念_Agent.md |  30 +-
 3-资源 Resources/AI Digest wiki/概念/概念_RL.md    |  40 +-
 .../AI Digest wiki/概念/概念_Sandbox.md            |  47 +
 3-资源 Resources/AI Digest wiki/概念/概念_Skill.md |  58 ++
 .../AI Digest wiki/概念/概念_Tokenmaxxing.md       |  34 +-
 ...opher-amanda-askell-on-fake-blog-posts-under.md |  29 +
 ...ceo-aaron-levie-on-why-ai-will-not-kill-jobs.md |  30 +
 ...-burazin-on-why-aws-and-azure-cannot-run-aut.md |  65 ++
 ...very-ceo-dan-shipper-on-the-pope-s-ai-moment.md |  29 +
 ...partner-nikunj-kothari-on-why-vcs-must-build.md |  30 +
 ...ner-peter-steinberger-on-dependency-diets-an.md |  34 +
 ...m-peter-yang-on-tokenmaxxing-and-skill-files.md |  33 +
 ...hy-aws-and-azure-cannot-run-autonomous-ai-原.md |  62 ++
 ...annot-run-autonomous-ai-人物_ivan_burazin-公.md |  55 ++
 ...-garry-tan-on-using-three-frontier-models-as.md |  32 +
 ...物_aaron_levie-ceo-of-公司_box-on-ai-and-jobs.md |  30 +
 ...n-why-ai-will-not-kill-jobs-原推-https-x-com-l.md |  30 +
 ...hy-ai-doesn-t-kill-jobs-it-raises-everyone-s-2.md |  30 +
 ...-why-ai-doesn-t-kill-jobs-it-raises-everyone-s.md |  30 +
 .../2026-05-27/人物_aaron_levie-公司_box-ceo-2.md  |  30 +
 ...aaron_levie-公司_box-ceo-on-ai-就业与-无限期待.md |  34 +
 ...��司_box-ceo-why-the-ai-kills-jobs-thesis-keeps.md |  40 +
 ...ll-disclaims-any-blog-posts-attributed-to-her-.md |  29 +
 ...nda_askell-philosopher-ethicist-公司_anthropic.md |  29 +
 ...-public-notice-on-fake-blog-posts-under-her--2.md |  29 +
 ...ll-public-notice-on-fake-blog-posts-under-her-.md |  29 +
 ...-公司_anthropic-philosopher-ethicist-a-short-i.md |  29 +
 ...nda_askell-公司_anthropic-philosopher-ethicist.md |  29 +
 ...�司_anthropic-哲学家提醒-那些-我写的博客-不是我.md |  31 +
 ...tices-the-pope-echoing-公司_every-from-2024-原.md |  29 +
 ...n_shipper-the-pope-babel-and-every-from-2024-2.md |  33 +
 ...dan_shipper-the-pope-babel-and-every-from-2024.md |  33 +
 ...per-公司_every-ceo-the-pope-accidentally-on-ai.md |  29 +
 .../人物_dan_shipper-公司_every-ceo-的两条引用.md  |  33 +
 ...n-making-agents-self-improve-via-skill-files-a.md |  29 +
 ...dent-ceo-of-公司_y_combinator-on-running-概念_.md |  31 +
 ...n-skill-files-into-self-improving-systems-wi-2.md |  30 +
 ...urn-skill-files-into-self-improving-systems-wi.md |  30 +
 ...�司_y_combinator-ceo-详解-llm-as-judge-评测闭环.md |  37 +
 ...�物_garry_tan-公司_y_combinator-president-ceo.md |  29 +
 ...司_ycombinator-president-ceo-use-frontier-model.md |  31 +
 ...ytona-on-人物_matt_turck-why-aws-and-azure-c-2.md |  51 ++
 ...daytona-on-人物_matt_turck-why-aws-and-azure-c.md |  51 ++
 ...on-人物_matt_turck-s-mad-podcast-why-aws-and-a.md |  68 ++
 ...公司_daytona-ceo-on-the-mad-podcast-why-aws-an.md |  51 ++
 ...�司_daytona-ceo-on-人物_matt_turck-s-mad-podcas.md |  45 +
 ..._ivan_burazin-why-公司_aws-and-公司_microsoft_az.md |  66 ++
 ...i-on-why-a-vc-has-to-build-原推-https-x-com-ni.md |  29 +
 .../人物_nikunj_kothari-why-this-vc-builds-2.md    |  29 +
 .../人物_nikunj_kothari-why-this-vc-builds.md      |  29 +
 ...i-公司_fpv_ventures-partner-on-why-vcs-should-.md |  29 +
 ...i-公司_fpv_ventures-partner-why-this-vc-keeps-.md |  29 +
 ...��物_nikunj_kothari-公司_fpv_ventures-partner.md |  29 +
 ...ari-公司_fpv_ventures-合伙人-vc-必须亲自-build.md |  31 +
 ...rger-on-the-产品_openclaw-dependency-purge-and.md |  29 +
 ...er-purging-deps-from-产品_openclaw-and-a-war-2.md |  39 +
 ...rger-purging-deps-from-产品_openclaw-and-a-war.md |  39 +
 ...rger-产品_openclaw-creator-killing-fat-deps-wr.md |  34 +
 ..._peter_steinberger-产品_openclaw-公司_openai-2.md |  31 +
 ...er-产品_openclaw-公司_openai-on-dep-bloat-and-.md |  36 +
 ...��_peter_steinberger-产品_openclaw-公司_openai.md |  30 +
 ...inberger-产品_openclaw-的依赖瘦身与-skill-减肥.md |  34 +
 ...dex-vs-claude-tokenmaxxing-and-systems-first-2.md |  45 +
 ...codex-vs-claude-tokenmaxxing-and-systems-first.md |  45 +
 ...on-codex-vs-claude-tokenmaxxing-and-shipping-w.md |  33 +
 ...uct-at-公司_roblox-on-coding-agents-概念_token.md |  38 +
 .../人物_peter_yang-product-公司_roblox.md         |  33 +
 ...�司_roblox-pm-ai-newsletter-operator-codex-vs-c.md |  37 +
 ...��司_roblox-pm-runs-a-140k-reader-ai-newsletter.md |  33 +
 ...peter_yang-公司_roblox-pm-先建系统才是新的-mvp.md |  40 +
 .../2026-05-27/公司_box-ceo-人物_aaron_levie.md    |  30 +
 .../2026-05-27/公司_every-ceo-人物_dan_shipper.md  |  29 +
 ...��司_fpv_ventures-partner-人物_nikunj_kothari.md |  29 +
 .../公司_y_combinator-ceo-人物_garry_tan.md        |  30 +
 Inbox/AI Digest/2026-05-27 AI Builders Digest.md   | 214 -----
 概念_Evals.md                                      |  43 +
 144 files changed, 3977 insertions(+), 348 deletions(-)
```

---

## 2026-05-27 11:45:35 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `4a41fc0` Merge branch 'main' of https://github.com/swgn100k/company-brain — marx
- `942fd24` vault backup: 2026-05-27 11:09:42 — marx

**Changes:**

```
 .../conv-1779810497716-oyjyhpyyy.meta.json         |  12 +-
 .../conv-1779848324332-hv4drd4sf.meta.json         |  13 +-
 .../素材/logo-assets/mnm-a2-galaxy-hook-20260527.png | Bin 0 -> 767309 bytes
 .../素材/logo-assets/mnm-a3-broken-spear-20260527.png | Bin 0 -> 733212 bytes
 .../素材/logo-assets/mnm-b1-chu-phoenix-20260527.png | Bin 0 -> 667315 bytes
 .../素材/logo-assets/mnm-b2-iron-fist-20260527.png | Bin 0 -> 573424 bytes
 .../素材/logo-assets/mnm-b3-entropy-serpent-20260527.png | Bin 0 -> 709727 bytes
 .../素材/logo-assets/mnm-c2-exodus-arrow-20260527.png | Bin 0 -> 556500 bytes
 .../素材/logo-assets/mnm-c3-gap-ring-20260527.png  | Bin 0 -> 639351 bytes
 .../素材/logo-assets/mnm-d1-broken-wing-20260527.png | Bin 0 -> 790898 bytes
 .../logo-assets/mnm-d2-broken-sword-standing-20260527.png | Bin 0 -> 722278 bytes
 .../素材/logo-assets/mnm-e2-mech-spine-20260527.png | Bin 0 -> 780843 bytes
 .../素材/logo-assets/mnm-e3-badge-gold-20260527.png | Bin 0 -> 1019590 bytes
 .../logo-assets/mnm-e3-dragon-silhouette-20260527.png | Bin 0 -> 786635 bytes
 .../素材/logo-assets/mnm-e3-final-dark-20260527.png | Bin 0 -> 803477 bytes
 .../素材/logo-assets/mnm-e3-final-light-20260527.png | Bin 0 -> 774928 bytes
 .../素材/logo-assets/mnm-f1-double-gap-ring-20260527.png | Bin 0 -> 636741 bytes
 .../素材/logo-assets/mnm-f3-five-notch-ring-20260527.png | Bin 0 -> 793991 bytes
 .../素材/logo-assets/mnm-g4-badge-crimson-20260527.png | Bin 0 -> 742409 bytes
 .../logo-assets/mnm-g4-broken-wing-phoenix-20260527.png | Bin 0 -> 674314 bytes
 .../素材/logo-assets/mnm-g4-final-dark-20260527.png | Bin 0 -> 386594 bytes
 .../素材/logo-assets/mnm-g4-final-light-20260527.png | Bin 0 -> 669146 bytes
 .../素材/logo-assets/mnm-g8-badge-blue-20260527.png | Bin 0 -> 1563576 bytes
 .../素材/logo-assets/mnm-g8-final-dark-20260527.png | Bin 0 -> 804759 bytes
 .../素材/logo-assets/mnm-g8-final-light-20260527.png | Bin 0 -> 665271 bytes
 .../素材/logo-assets/mnm-g8-top-notch-ring-20260527.png | Bin 0 -> 707986 bytes
 .../素材/银河遗纪-Logo-视觉资产库.md               | 236 +++++++++
 20_Members/marx/beishui-gallery.html               | 567 +++++++++++++++++++++
 20_Members/marx/push-log.md                        | 166 ++++++
 29 files changed, 982 insertions(+), 12 deletions(-)
```

---

## 2026-05-27 15:00:27 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `f444b65` vault backup: 2026-05-27 14:30:26 — marx
- `f037796` vault backup: 2026-05-27 13:28:33 — marx
- `c9675fc` vault backup: 2026-05-27 12:11:19 — marx

**Changes:**

```
 .claude/scheduled_tasks.lock                       |   1 +
 .../conv-1779807195313-5beww3a60.meta.json         |   2 +-
 .../conv-1779810392101-7601bgzu8.meta.json         |  16 +-
 .../conv-1779810497716-oyjyhpyyy.meta.json         |   2 +-
 .../conv-1779848324332-hv4drd4sf.meta.json         |   6 +-
 .../conv-1779854040141-wzcowjqdy.meta.json         |  23 +
 .../conv-1779855596259-avw7375q0.meta.json         |  23 +
 .../conv-1779858747099-q1o7e3auy.meta.json         |  23 +
 .../conv-1779859302174-a5ibry3oc.meta.json         |  23 +
 .../conv-1779863107597-tag7385z9.meta.json         |  23 +
 .obsidian/app.json                                 |   2 +-
 2-领域 Areas/IDB-IP/_admin/vi/idb-logo-main.mp4    | Bin 0 -> 141575 bytes
 2-领域 Areas/IDB-IP/_admin/vi/idb-logo-主视觉.md   |  20 +-
 .../marx/Drafts/company-brain-collaborates.html    | 817 +++++++++++++++++++++
 .../Drafts/网页入口-PoC-方案A-草稿-20260527.md     | 225 ++++++
 20_Members/marx/attachments/图片URL.md             |  40 +
 20_Members/marx/attachments/视频URL.md             |  22 +
 20_Members/marx/push-log.md                        |  47 ++
 18 files changed, 1294 insertions(+), 21 deletions(-)
```

---

## 2026-05-27 16:27:22 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `c1b4d6b` add transmodal-workstation skill (team-shared) — marx
- `79dd1a2` vault backup: 2026-05-27 15:59:55 — marx
- `fe67310` vault backup: 2026-05-27 15:30:05 — marx
- `7c7bab1` vault backup: 2026-05-27 15:00:29 — marx

**Changes:**

```
 .claude/scheduled_tasks.lock                       |   1 -
 .claude/skills/README.md                           |  21 +-
 .claude/skills/transmodal-workstation/SKILL.md     | 117 +++++
 .claude/skills/transmodal-workstation/setup.sh     | 141 ++++++
 .../source/.env.local.example                      |  10 +
 .../transmodal-workstation/source/.gitignore       |  40 ++
 .../skills/transmodal-workstation/source/README.md |  66 +++
 .../source/app/api/chat/backend/route.ts           |  25 +
 .../source/app/api/chat/route.ts                   | 336 ++++++++++++++
 .../source/app/components/ChatView.tsx             | 507 +++++++++++++++++++++
 .../source/app/components/MediaLightbox.tsx        | 146 ++++++
 .../source/app/components/MessageBody.tsx          | 127 ++++++
 .../source/app/components/SettingsBar.tsx          | 142 ++++++
 .../source/app/components/ToolCallCard.tsx         | 133 ++++++
 .../transmodal-workstation/source/app/globals.css  | 124 +++++
 .../transmodal-workstation/source/app/layout.tsx   |  23 +
 .../transmodal-workstation/source/app/page.tsx     |   5 +
 .../source/eslint.config.mjs                       |  18 +
 .../transmodal-workstation/source/lib/config.ts    |  21 +
 .../transmodal-workstation/source/next.config.ts   |   7 +
 .../transmodal-workstation/source/package.json     |  28 ++
 .../source/postcss.config.mjs                      |   7 +
 .../transmodal-workstation/source/tsconfig.json    |  34 ++
 .../conv-1779810392101-7601bgzu8.meta.json         |  12 +-
 .../conv-1779858747099-q1o7e3auy.meta.json         |  12 +-
 .../conv-1779859302174-a5ibry3oc.meta.json         |  12 +-
 .../conv-1779863107597-tag7385z9.meta.json         |   2 +-
 .../conv-1779866607393-8afhv76mp.meta.json         |  23 +
 .../conv-1779866795206-tll08q4mx.meta.json         |  23 +
 2-领域 Areas/IDB-IP/_admin/vi/idb-logo-main.mp4    | Bin 141575 -> 0 bytes
 2-领域 Areas/IDB-IP/_admin/vi/idb-logo-主视觉.md   |  13 +-
 .../logo-assets/mnm-e3-wordmark-color-horiz-20260527.png | Bin 0 -> 405664 bytes
 .../logo-assets/mnm-e3-wordmark-color-vert-20260527.png | Bin 0 -> 630349 bytes
 .../素材/logo-assets/mnm-e3-wordmark-horiz-20260527.png | Bin 0 -> 344365 bytes
 .../素材/logo-assets/mnm-e3-wordmark-vert-20260527.png | Bin 0 -> 485566 bytes
 .../素材/logo-assets/mnm-faction-iron-steel-20260527.png | Bin 0 -> 528443 bytes
 .../logo-assets/mnm-faction-primal-ochre-20260527.png | Bin 0 -> 462990 bytes
 .../logo-assets/mnm-faction-psyker-purple-20260527.png | Bin 0 -> 132801 bytes
 .../logo-assets/mnm-faction-psyker-purple-v2-20260527.png | Bin 0 -> 447859 bytes
 .../logo-assets/mnm-faction-pure-platinum-20260527.png | Bin 0 -> 549461 bytes
 .../logo-assets/mnm-faction-pure-platinum-v2-20260527.png | Bin 0 -> 106667 bytes
 .../logo-assets/mnm-faction-symbiotic-teal-20260527.png | Bin 0 -> 358503 bytes
 .../mnm-faction-void-badge-darkpurple-20260527.png | Bin 0 -> 883612 bytes
 .../logo-assets/mnm-faction-void-darkpurple-20260527.png | Bin 0 -> 373320 bytes
 .../logo-assets/mnm-faction-void-walker-20260527.png | Bin 0 -> 883612 bytes
 .../logo-assets/mnm-g4-wordmark-color-horiz-20260527.png | Bin 0 -> 305611 bytes
 .../logo-assets/mnm-g4-wordmark-color-vert-20260527.png | Bin 0 -> 460735 bytes
 .../素材/logo-assets/mnm-g4-wordmark-horiz-20260527.png | Bin 0 -> 127273 bytes
 .../素材/logo-assets/mnm-g4-wordmark-vert-20260527.png | Bin 0 -> 169994 bytes
 .../logo-assets/mnm-g8-wordmark-color-horiz-20260527.png | Bin 0 -> 552690 bytes
 .../logo-assets/mnm-g8-wordmark-color-vert-20260527.png | Bin 0 -> 888682 bytes
 .../素材/logo-assets/mnm-g8-wordmark-horiz-20260527.png | Bin 0 -> 240920 bytes
 .../素材/logo-assets/mnm-g8-wordmark-vert-20260527.png | Bin 0 -> 332045 bytes
 .../素材/银河遗纪-Logo-视觉资产库.md               |  65 ++-
 ...级图片生成必须走 vault-media MCP 不能用 PIL 代偿.md |  92 ++++
 20_Members/marx/attachments/图片URL.md             |  14 +
 20_Members/marx/attachments/视频URL.md             |  11 +-
 20_Members/marx/push-log.md                        |  37 ++
 20_Members/sangye6671/Drafts/README.md             |  15 +
 20_Members/sangye6671/Lessons/README.md            |   9 +
 20_Members/sangye6671/Memory/README.md             |   9 +
 20_Members/sangye6671/README.md                    |  34 ++
 20_Members/sylvia960451-ai/Drafts/README.md        |  15 +
 20_Members/sylvia960451-ai/Lessons/README.md       |   9 +
 20_Members/sylvia960451-ai/Memory/README.md        |   9 +
 20_Members/sylvia960451-ai/README.md               |  34 ++
 20_Members/tfcf67409-source/Drafts/README.md       |  15 +
 20_Members/tfcf67409-source/Lessons/README.md      |   9 +
 20_Members/tfcf67409-source/Memory/README.md       |   9 +
 20_Members/tfcf67409-source/README.md              |  34 ++
 70 files changed, 2548 insertions(+), 48 deletions(-)
```

---

## 2026-05-27 16:51:24 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `71cb8e5` transmodal-workstation: per-user identity warm-up — marx

**Changes:**

```
 .claude/skills/transmodal-workstation/setup.sh     | 42 +++++++++++++++++----
 .../source/app/api/chat/route.ts                   | 44 +++++++++++++++++-----
 2 files changed, 69 insertions(+), 17 deletions(-)
```

---

## 2026-05-27 17:04:06 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/docs/onboarding-one-click-marx` → `refs/heads/docs/onboarding-one-click-marx` (new branch, last 20 commits)

**Commits:**

- `9804884` docs(onboarding): 加一键接入提示词 + 统一分支命名标准 — marx
- `71cb8e5` transmodal-workstation: per-user identity warm-up — marx
- `c1b4d6b` add transmodal-workstation skill (team-shared) — marx
- `79dd1a2` vault backup: 2026-05-27 15:59:55 — marx
- `fe67310` vault backup: 2026-05-27 15:30:05 — marx
- `7c7bab1` vault backup: 2026-05-27 15:00:29 — marx
- `f444b65` vault backup: 2026-05-27 14:30:26 — marx
- `f037796` vault backup: 2026-05-27 13:28:33 — marx
- `c9675fc` vault backup: 2026-05-27 12:11:19 — marx
- `4a41fc0` Merge branch 'main' of https://github.com/swgn100k/company-brain — marx
- `8919517` docs(CLAUDE): 媒体工作流改为 COS 托管(生成→COS→URL→内联+登记) (#27) — dingan323424-dev
- `942fd24` vault backup: 2026-05-27 11:09:42 — marx
- `5c4fa17` vault backup: 2026-05-27 10:39:42 — marx
- `602d3bd` vault backup: 2026-05-27 10:09:41 — marx
- `943bf55` vault backup: 2026-05-27 09:39:41 — marx
- `6dca02a` vault backup: 2026-05-27 09:03:11 — marx
- `4fc923c` vault backup: 2026-05-27 08:33:11 — marx
- `c9caf67` vault backup: 2026-05-27 07:59:52 — marx
- `3f69eb9` vault backup: 2026-05-27 07:29:50 — marx
- `c24aa42` vault backup: 2026-05-27 04:59:44 — marx

---

## 2026-05-27 17:07:42 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/chore/vault-housekeeping-marx` → `refs/heads/chore/vault-housekeeping-marx` (new branch, last 20 commits)

**Commits:**

- `18a8c45` chore(vault): 归档会话索引 + push-log — marx
- `f6b6105` docs(onboarding): 加一键接入提示词 + 统一分支命名标准 (#28) — nbswgn100k-boop
- `71cb8e5` transmodal-workstation: per-user identity warm-up — marx
- `c1b4d6b` add transmodal-workstation skill (team-shared) — marx
- `79dd1a2` vault backup: 2026-05-27 15:59:55 — marx
- `fe67310` vault backup: 2026-05-27 15:30:05 — marx
- `7c7bab1` vault backup: 2026-05-27 15:00:29 — marx
- `f444b65` vault backup: 2026-05-27 14:30:26 — marx
- `f037796` vault backup: 2026-05-27 13:28:33 — marx
- `c9675fc` vault backup: 2026-05-27 12:11:19 — marx
- `4a41fc0` Merge branch 'main' of https://github.com/swgn100k/company-brain — marx
- `8919517` docs(CLAUDE): 媒体工作流改为 COS 托管(生成→COS→URL→内联+登记) (#27) — dingan323424-dev
- `942fd24` vault backup: 2026-05-27 11:09:42 — marx
- `5c4fa17` vault backup: 2026-05-27 10:39:42 — marx
- `602d3bd` vault backup: 2026-05-27 10:09:41 — marx
- `943bf55` vault backup: 2026-05-27 09:39:41 — marx
- `6dca02a` vault backup: 2026-05-27 09:03:11 — marx
- `4fc923c` vault backup: 2026-05-27 08:33:11 — marx
- `c9caf67` vault backup: 2026-05-27 07:59:52 — marx
- `3f69eb9` vault backup: 2026-05-27 07:29:50 — marx

---

## 2026-05-27 18:00:59 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `99ce24f` vault backup: 2026-05-27 17:37:55 — marx

**Changes:**

```
 .../conv-1779871998495-aqk4mqziu.meta.json         |  12 +-
 .../conv-1779872513274-q660uw60s.meta.json         |  12 +-
 .../conv-1779872863543-duvvkxajw.meta.json         |  23 ++++
 20_Members/ff4551987/Drafts/README.md              |  15 +++
 20_Members/ff4551987/Lessons/README.md             |   9 ++
 20_Members/ff4551987/Memory/README.md              |   9 ++
 20_Members/ff4551987/README.md                     |  34 +++++
 .../Drafts/vault-sync-skill/README-移动指引.md     |  65 +++++++++
 20_Members/marx/Drafts/vault-sync-skill/SKILL.md   | 149 +++++++++++++++++++++
 20_Members/marx/push-log.md                        |  30 +++++
 10 files changed, 346 insertions(+), 12 deletions(-)
```

---

## 2026-05-27 18:34:12 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `49b4b00` feat(00_Team/工具基线): 落地团队 MCP 配置基线 + Onboarding 改指向 — marx

**Changes:**

```
 00_Team/Onboarding/生图生视频-Claudian接入.md      |  22 ++--
 00_Team/工具基线/MCP-配置同步指南.md               |  87 +++++++++++++
 00_Team/工具基线/README.md                         |  49 ++++++++
 00_Team/工具基线/mcp.example.json                  |  19 +++
 .../工具基线-合规review与落地协同-20260527.md      | 135 +++++++++++++++++++++
 5 files changed, 300 insertions(+), 12 deletions(-)
```

---

## 2026-05-27 20:19:35 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `67c52f3` docs(drafts): CLAUDE.md §媒体工作流双轨制提案 + q283hc PR 反馈飞书草稿 — marx

**Changes:**

```
 ...UDE-md-媒体工作流-草稿分类-增补提案-20260527.md | 169 +++++++++++++++++++++
 .../q283hc-飞书私聊-媒体标星PR反馈-20260527.md     |  57 +++++++
 2 files changed, 226 insertions(+)
```

---

## 2026-05-27 21:02:30 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `482ee5a` feat(transmodal-workstation): SparkleIcon 思考时金色 + 慢转 + 淡入淡出 — marx

**Changes:**

```
 .../source/app/components/ChatView.tsx                | 12 +++++++-----
 .../transmodal-workstation/source/app/globals.css     | 19 +++++++++++++++++++
 2 files changed, 26 insertions(+), 5 deletions(-)
```

---

## 2026-05-28 00:00:36 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `810b342` fix(skills/lyric-writing): trigger coverage 56%→100% + 18 韵部数据清理 — marx
- `a572c71` feat(skills): add lyric-writing skill (bilingual ZH/EN, MIT, self-authored) — marx
- `dd015b3` feat(skills/music-composition): broaden description to trigger lyric/vocal sub-modules — marx
- `d3d1f63` vault backup: 2026-05-27 23:10:38 — marx
- `d19c9ba` feat(skills): document music-composition skill integration — marx
- `881eb32` vault backup: 2026-05-27 22:38:37 — marx
- `4692875` vault backup: 2026-05-27 22:08:37 — marx
- `80800c1` vault backup: 2026-05-27 21:38:37 — marx

**Changes:**

```
 .claude/skills/README.md                           |   6 +
 .claude/skills/lyric-writing/LICENSE               |  21 +
 .claude/skills/lyric-writing/SKILL.md              | 104 +++
 .../lyric-writing/assets/rhyme-cheatsheet-en.md    | 149 ++++
 .../assets/vocal-direction-glossary.md             | 113 +++
 .../skills/lyric-writing/assets/中华新韵-18部.md   | 102 +++
 .../lyric-writing/references/en/imagery-and-pov.md | 133 +++
 .../skills/lyric-writing/references/en/prosody.md  | 110 +++
 .../references/en/rhyme-techniques.md              | 117 +++
 .../skills/lyric-writing/references/hook-craft.md  | 129 +++
 .../lyric-writing/references/vocal-direction.md    | 127 +++
 .../skills/lyric-writing/references/workflow.md    | 136 +++
 .../skills/lyric-writing/references/zh/声调对位.md | 136 +++
 .../lyric-writing/references/zh/字数与句法.md      | 162 ++++
 .../skills/lyric-writing/references/zh/押韵分类.md | 133 +++
 .../skills/music-composition/KNOWN-LIMITATIONS.md  |  78 ++
 .claude/skills/music-composition/LICENSE.md        |  75 ++
 .claude/skills/music-composition/README.md         | 337 ++++++++
 .claude/skills/music-composition/SKILL.md          | 156 ++++
 .claude/skills/music-composition/UPSTREAM.md       |  57 ++
 .../music-composition/assets/cadence-reference.md  | 122 +++
 .../assets/chord-symbol-ambiguity-and-parsing.md   | 120 +++
 .../assets/chord-symbol-conventions.md             | 196 +++++
 .../assets/diagnostic-checklists.md                | 162 ++++
 .../music-composition/assets/form-templates.md     | 432 ++++++++++
 .../assets/intervals-and-scale-formulas.md         | 202 +++++
 .../music-composition/assets/jazz-voicings.md      | 320 +++++++
 .../music-composition/assets/modes-cheatsheet.md   | 231 +++++
 .../assets/music-theory-audit-rubric.md            | 101 +++
 .../assets/musical-brainstorming-cards.md          | 131 +++
 .../assets/progressions-catalog.md                 | 383 +++++++++
 .../music-composition/assets/response-templates.md | 450 ++++++++++
 .../assets/scale-degree-spelling-cheatsheet.md     | 118 +++
 .../assets/session-brief-and-decision-log.md       | 119 +++
 .../assets/trend-and-reference-matrices.md         |  75 ++
 .../assets/web-search-cheatsheet.md                | 240 ++++++
 .../music-composition/references/00-navigation.md  | 253 ++++++
 .../music-composition/references/analysis.md       | 325 ++++++++
 .../music-composition/references/counterpoint.md   | 273 ++++++
 .../creative-workflows/answer-calibration.md       | 170 ++++
 .../creative-workflows/musical-brainstorming.md    | 429 ++++++++++
 .../revision-and-feedback-loops.md                 | 135 +++
 .../creative-workflows/user-agent-collaboration.md | 324 +++++++
 .../references/critique-and-feedback.md            | 254 ++++++
 .../references/form/classical-forms.md             | 293 +++++++
 .../references/form/narrative-and-transitions.md   | 341 ++++++++
 .../references/form/popular-song-forms.md          | 391 +++++++++
 .../fundamentals/notation-and-conventions.md       | 408 +++++++++
 .../fundamentals/pitch-intervals-scales.md         | 287 +++++++
 .../fundamentals/prosody-and-language.md           | 223 +++++
 .../references/fundamentals/rhythm-meter.md        | 286 +++++++
 .../references/genres/afrobeats-and-amapiano.md    | 196 +++++
 .../references/genres/brazilian-pop-and-funk.md    | 274 ++++++
 .../references/genres/classical-periods.md         | 267 ++++++
 .../references/genres/country-americana.md         | 260 ++++++
 .../genres/cpop-and-southeast-asian-pop.md         | 268 ++++++
 .../references/genres/electronic-edm.md            | 332 ++++++++
 .../references/genres/film-tv-scoring.md           | 321 +++++++
 .../references/genres/folk-and-world.md            |  20 +
 .../references/genres/folk-roots-and-traditions.md | 187 +++++
 .../references/genres/game-music.md                | 273 ++++++
 .../references/genres/gospel-and-ccm.md            | 243 ++++++
 .../references/genres/hip-hop-rnb.md               | 287 +++++++
 .../references/genres/jazz-styles.md               | 304 +++++++
 .../references/genres/korean-traditional.md        | 309 +++++++
 .../references/genres/kpop-jpop.md                 | 248 ++++++
 .../references/genres/latin-pop-and-reggaeton.md   | 207 +++++
 .../genres/media-and-commercial-music.md           | 279 +++++++
 .../references/genres/mena-pop.md                  | 186 +++++
 .../references/genres/metal-punk-hardcore.md       | 273 ++++++
 .../references/genres/minor-and-hybrid-genres.md   | 276 ++++++
 .../references/genres/musical-theatre.md           | 318 +++++++
 .../references/genres/pop-rock.md                  | 268 ++++++
 .../references/genres/regional-scene-starters.md   | 182 ++++
 .../references/genres/south-asian-film-pop.md      | 204 +++++
 .../references/harmony/chord-construction.md       | 215 +++++
 .../references/harmony/chromatic-harmony.md        | 224 +++++
 .../references/harmony/functional-harmony.md       | 157 ++++
 .../references/harmony/jazz-harmony.md             | 287 +++++++
 .../references/harmony/modal-harmony.md            | 250 ++++++
 .../references/harmony/modulation.md               | 214 +++++
 .../references/harmony/reharmonization.md          | 278 ++++++
 .../references/harmony/voice-leading.md            | 252 ++++++
 .../references/instrument-idiom/bass.md            | 152 ++++
 .../references/instrument-idiom/brass.md           | 123 +++
 .../instrument-idiom/drums-percussion.md           | 178 ++++
 .../references/instrument-idiom/guitar.md          | 177 ++++
 .../references/instrument-idiom/overview.md        |  93 +++
 .../references/instrument-idiom/piano-keyboards.md | 136 +++
 .../references/instrument-idiom/strings.md         | 153 ++++
 .../references/instrument-idiom/vocals.md          | 176 ++++
 .../references/instrument-idiom/winds.md           | 132 +++
 .../references/melody/melodic-construction.md      | 205 +++++
 .../references/melody/motivic-development.md       | 257 ++++++
 .../references/melody/phrase-structure.md          | 249 ++++++
 .../orchestration/arrangement-density.md           | 332 ++++++++
 .../references/orchestration/choral-writing.md     | 253 ++++++
 .../orchestration/instruments-ranges-character.md  | 328 ++++++++
 .../orchestration/voicing-and-texture.md           | 384 +++++++++
 .../production-aware/arrangement-for-mix.md        | 271 ++++++
 .../production-aware/energy-and-dynamics.md        | 274 ++++++
 .../production-aware/pre-production-decisions.md   | 272 ++++++
 .../references/research/reference-track-digging.md | 212 +++++
 .../research/regional-trend-evolution-analysis.md  | 318 +++++++
 .../research/style-reference-and-copyright.md      | 199 +++++
 ...ser-listening-context-and-streaming-services.md | 204 +++++
 .../research/web-music-trend-research.md           | 184 ++++
 .../references/rhythm-groove/groove-and-feel.md    | 276 ++++++
 .../rhythm-groove/odd-meters-polyrhythm.md         | 259 ++++++
 .../references/rhythm-groove/rhythmic-devices.md   | 274 ++++++
 .../songwriting/hooks-and-memorability.md          | 283 +++++++
 .../references/songwriting/lyric-writing.md        | 345 ++++++++
 .../references/songwriting/topline-craft.md        | 328 ++++++++
 .../references/source-bibliography.md              | 350 ++++++++
 .../references/teaching-composition.md             | 319 +++++++
 .../techniques/20th-century-techniques.md          | 297 +++++++
 .../techniques/algorithmic-and-AI-assisted.md      | 262 ++++++
 .../techniques/constraint-based-composition.md     | 299 +++++++
 .../references/techniques/microtonal.md            | 228 +++++
 .../references/techniques/theme-and-variation.md   | 248 ++++++
 .../validation/first-release-readiness.md          | 154 ++++
 .../validation/phase-b-correctness-pass.md         |  78 ++
 .../validation/phase-c-smoke-test-results.md       |  76 ++
 .../references/validation/prompt-smoke-tests.md    | 104 +++
 .../validation/rc1-packaging-checklist.md          |  99 +++
 .../music-composition/references/workflow.md       | 301 +++++++
 .../scripts/music_theory_sanity_check.py           | 617 ++++++++++++++
 .../conv-1779876631852-fxlm5u3hu.meta.json         |  14 +-
 .../conv-1779884168142-w1wqn217i.meta.json         |   2 +-
 .../conv-1779891247575-u00x309e7.meta.json         |  23 +
 .../conv-1779891291411-scbjnntpj.meta.json         |  23 +
 .../conv-1779892036120-zm2q248ls.meta.json         |  23 +
 .../conv-1779893886294-q64fo6lf8.meta.json         |  23 +
 ...创作操作台-A骨架B语言-总体设计-草稿-20260527.md | 415 +++++++++
 .../marx/Drafts/music-composition-tryout.html      | 576 +++++++++++++
 20_Members/marx/Drafts/skills-frontend/README.md   |  94 +++
 20_Members/marx/Drafts/skills-frontend/index.html  | 594 +++++++++++++
 20_Members/marx/Drafts/skills-frontend/server.py   | 428 ++++++++++
 20_Members/marx/Drafts/skills/README.md            |  42 +
 .../marx/Drafts/skills/ip-canon-lint/SKILL.md      |  71 ++
 .../marx/Drafts/skills/ip-canon-lint/lint.py       |  54 ++
 .../Drafts/skills/ip-cross-ip-broadcast/SKILL.md   |  37 +
 .../marx/Drafts/skills/ip-expert-editor/SKILL.md   | 110 +++
 .../marx/Drafts/skills/ip-expert-reviewer/SKILL.md | 129 +++
 .../marx/Drafts/skills/ip-expert-writer/SKILL.md   | 105 +++
 .../marx/Drafts/skills/ip-experts-roster/SKILL.md  | 117 +++
 .../Drafts/skills/ip-lessons-bifurcate/SKILL.md    |  39 +
 .../marx/Drafts/skills/ip-pipeline-router/SKILL.md |  75 ++
 .../marx/Drafts/skills/ip-stage-planner/SKILL.md   |  34 +
 .../songwriting-skill-integration-proposal.md      | 265 ++++++
 .../marx/Drafts/songwriting-skills-shortlist.md    | 165 ++++
 .../marx/Drafts/zhantai-7hao-theme-v0.1.html       | 759 +++++++++++++++++
 20_Members/marx/Drafts/十万光年公司介绍.md         | 216 +++++
 .../marx/Drafts/十万光年公司介绍.reveal.js.html    | 927 +++++++++++++++++++++
 20_Members/marx/push-log.md                        |  19 +
 155 files changed, 33864 insertions(+), 8 deletions(-)
```

---

## 2026-05-28 00:21:28 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `f8cc761` feat(IP创作操作台): skills-frontend PoC v0.2 — 新增 lessons / state 页 + 主面板扩展 — marx

**Changes:**

```
 20_Members/marx/Drafts/skills-frontend/index.html  | 1254 +++++++++++++-------
 .../marx/Drafts/skills-frontend/lessons.html       |  537 +++++++++
 20_Members/marx/Drafts/skills-frontend/server.py   |  578 ++++++++-
 20_Members/marx/Drafts/skills-frontend/state.html  |  238 ++++
 4 files changed, 2162 insertions(+), 445 deletions(-)
```

---

## 2026-05-28 03:00:42 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `19b6d25` vault backup: 2026-05-28 02:22:41 — marx
- `07e96b4` vault backup: 2026-05-28 01:52:40 — marx
- `ab87c6c` vault backup: 2026-05-28 01:22:40 — marx
- `803ee90` vault backup: 2026-05-28 00:52:39 — marx

**Changes:**

```
 .../conv-1779891247575-u00x309e7.meta.json         |  12 +-
 .../conv-1779891291411-scbjnntpj.meta.json         |  12 +-
 .../conv-1779893886294-q64fo6lf8.meta.json         |  12 +-
 .../conv-1779897372272-zvi3ibzpo.meta.json         |  23 +
 .../conv-1779898478678-u5jo58suq.meta.json         |  23 +
 .../conv-1779901850347-3amxgul0u.meta.json         | 147 ++++
 .../conv-1779902407386-i8t0rpclp.meta.json         | 620 +++++++++++++++
 .../conv-1779902487651-lnxxr3ris.meta.json         | 272 +++++++
 .../conv-1779902723943-kk60yp2ny.meta.json         |  60 ++
 20_Members/marx/.poster-studio/gallery.jsonl       |   2 +
 20_Members/marx/.video-studio/characters.json      |   1 +
 20_Members/marx/.video-studio/gallery.jsonl        |   6 +
 20_Members/marx/.video-studio/wakeup-check.py      | 233 ++++++
 .../marx/Drafts/concept-designer-skill/LICENSE     |  40 +
 .../marx/Drafts/concept-designer-skill/README.md   | 185 +++++
 .../marx/Drafts/concept-designer-skill/SKILL.md    | 380 +++++++++
 .../concept-designer-skill/assets/style-packs.json | 183 +++++
 .../references/40k-design-language.md              | 333 ++++++++
 .../references/anti-patterns.md                    |  99 +++
 .../references/concept-pipeline.md                 | 355 +++++++++
 .../references/mnemosyne-ip-profile.md             | 210 +++++
 .../references/prompt-formulas.md                  | 301 +++++++
 .../references/world-class-skills-shortlist.md     | 241 ++++++
 .../concept-designer-skill/scripts/server.py       | 588 ++++++++++++++
 .../Drafts/concept-designer-skill/scripts/start.sh |  28 +
 .../Drafts/concept-designer-skill/webapp/README.md | 142 ++++
 .../Drafts/concept-designer-skill/webapp/app.css   | 738 +++++++++++++++++
 .../Drafts/concept-designer-skill/webapp/app.js    | 875 +++++++++++++++++++++
 .../concept-designer-skill/webapp/index.html       | 315 ++++++++
 .../marx/Drafts/lyric-vocal-upgrade-proposal.md    | 151 ++++
 .../00-总体设计.md                                 | 226 ++++++
 .../01-top5调研报告.md                             | 191 +++++
 .../02-skill-A-movie-poster-maker/LICENSE          |  21 +
 .../02-skill-A-movie-poster-maker/SKILL.md         | 206 +++++
 .../assets/prompt-templates.md                     | 133 ++++
 .../references/7-block-schema.md                   |  79 ++
 .../references/aspect-adaptation.md                | 100 +++
 .../references/genre-director-table.md             | 104 +++
 .../references/motion-poster-presets.md            | 158 ++++
 .../references/typography-rules.md                 | 126 +++
 .../references/vault-ip-binding.md                 | 125 +++
 .../03-skill-B-poster-studio-web/LICENSE           |  21 +
 .../03-skill-B-poster-studio-web/SKILL.md          | 210 +++++
 .../03-skill-B-poster-studio-web/setup.sh          | 165 ++++
 .../source/.env.local.example                      |  16 +
 .../03-skill-B-poster-studio-web/source/.gitignore |  42 +
 .../03-skill-B-poster-studio-web/source/README.md  |  48 ++
 .../source/app/api/gallery/route.ts                |  32 +
 .../source/app/api/generate/route.ts               | 314 ++++++++
 .../source/app/api/health/route.ts                 |  33 +
 .../source/app/api/meta/route.ts                   |  35 +
 .../source/app/api/preview/route.ts                |  46 ++
 .../source/app/api/promote/route.ts                |  70 ++
 .../source/app/api/styles/route.ts                 |  25 +
 .../source/app/api/tasks/[id]/route.ts             |  42 +
 .../source/app/components/GalleryDrawer.tsx        | 160 ++++
 .../source/app/components/MediaCard.tsx            | 217 +++++
 .../source/app/components/MediaLightbox.tsx        |  98 +++
 .../source/app/components/MotionTab.tsx            | 165 ++++
 .../source/app/components/PosterForm.tsx           | 322 ++++++++
 .../source/app/components/PromptPreview.tsx        | 172 ++++
 .../source/app/components/Studio.tsx               | 475 +++++++++++
 .../source/app/components/TopBar.tsx               |  63 ++
 .../source/app/globals.css                         | 309 ++++++++
 .../source/app/layout.tsx                          |  22 +
 .../03-skill-B-poster-studio-web/source/app/page.tsx |   5 +
 .../source/eslint.config.mjs                       |  14 +
 .../03-skill-B-poster-studio-web/source/lib/config.ts |  93 +++
 .../source/lib/poster-prompt.ts                    | 675 ++++++++++++++++
 .../03-skill-B-poster-studio-web/source/lib/tasks.ts |  88 +++
 .../source/lib/vault-media.ts                      | 162 ++++
 .../03-skill-B-poster-studio-web/source/lib/vault.ts | 284 +++++++
 .../03-skill-B-poster-studio-web/source/next-env.d.ts |   5 +
 .../source/next.config.ts                          |  13 +
 .../03-skill-B-poster-studio-web/source/package.json |  29 +
 .../source/postcss.config.mjs                      |   7 +
 .../03-skill-B-poster-studio-web/source/tsconfig.json |  34 +
 .../lyric-writing-20260528.md                      |  82 ++
 .../obsidian-md-to-revealjs-20260528.md            |  68 ++
 .../transmodal-workstation-20260528.md             |  95 +++
 .../00-总体设计.md                                 | 194 +++++
 .../01-top5调研报告.md                             |  54 ++
 .../02-skill-A-video-prompt-craft/SKILL.md         | 200 +++++
 .../03-skill-B-video-storyboard-helper/SKILL.md    | 263 +++++++
 .../04-skill-C-video-studio-web/SKILL.md           | 155 ++++
 .../04-skill-C-video-studio-web/setup.sh           | 161 ++++
 .../source/.env.local.example                      |  18 +
 .../04-skill-C-video-studio-web/source/.gitignore  |  31 +
 .../04-skill-C-video-studio-web/source/README.md   |  81 ++
 .../source/app/api/characters/route.ts             |  63 ++
 .../source/app/api/compose/route.ts                | 155 ++++
 .../source/app/api/gallery/route.ts                |  27 +
 .../source/app/api/generate/route.ts               | 174 ++++
 .../source/app/api/health/route.ts                 |  32 +
 .../source/app/api/refine/route.ts                 | 104 +++
 .../source/app/api/tasks/[id]/route.ts             |  40 +
 .../source/app/components/CharacterPanel.tsx       | 139 ++++
 .../source/app/components/Composer.tsx             | 487 ++++++++++++
 .../source/app/components/GenerateForm.tsx         | 588 ++++++++++++++
 .../source/app/components/MediaCard.tsx            | 184 +++++
 .../source/app/components/MediaLightbox.tsx        |  87 ++
 .../source/app/components/Studio.tsx               | 506 ++++++++++++
 .../source/app/components/TopBar.tsx               |  63 ++
 .../source/app/globals.css                         | 237 ++++++
 .../04-skill-C-video-studio-web/source/app/layout.tsx |  22 +
 .../04-skill-C-video-studio-web/source/app/page.tsx |   5 +
 .../source/eslint.config.mjs                       |  14 +
 .../04-skill-C-video-studio-web/source/lib/compose.ts | 190 +++++
 .../04-skill-C-video-studio-web/source/lib/config.ts |  85 ++
 .../04-skill-C-video-studio-web/source/lib/tasks.ts |  87 ++
 .../source/lib/vault-media.ts                      | 170 ++++
 .../04-skill-C-video-studio-web/source/lib/vault.ts | 148 ++++
 .../04-skill-C-video-studio-web/source/next.config.ts |  10 +
 .../04-skill-C-video-studio-web/source/package.json |  26 +
 .../source/postcss.config.mjs                      |   7 +
 .../04-skill-C-video-studio-web/source/tsconfig.json |  27 +
 .../05-验收报告.md                                 | 205 +++++
 .../06-composer增量补充-验收.md                    | 199 +++++
 .../marx/Drafts/zhantai-7hao-theme-v0.2.html       | 603 ++++++++++++++
 .../marx/Drafts/zhantai-7hao-vocals/01-zhaji.m4a   | Bin 0 -> 13267 bytes
 .../marx/Drafts/zhantai-7hao-vocals/02-nishuo.m4a  | Bin 0 -> 14399 bytes
 .../marx/Drafts/zhantai-7hao-vocals/03-wodun.m4a   | Bin 0 -> 14790 bytes
 .../marx/Drafts/zhantai-7hao-vocals/04-batoufa.m4a | Bin 0 -> 13973 bytes
 .../marx/Drafts/zhantai-7hao-vocals/05-37min.m4a   | Bin 0 -> 11591 bytes
 .../marx/Drafts/zhantai-7hao-vocals/06-yimian.m4a  | Bin 0 -> 13052 bytes
 .../marx/Drafts/zhantai-7hao-vocals/07-yaoshi.m4a  | Bin 0 -> 13055 bytes
 .../marx/Drafts/zhantai-7hao-vocals/08-guimen.m4a  | Bin 0 -> 10279 bytes
 .../marx/Drafts/zhantai-7hao-vocals/09-biewang.m4a | Bin 0 -> 6849 bytes
 .../marx/Drafts/主题曲大师-skill-spec-v0.1.md      | 343 ++++++++
 .../marx/Drafts/夜跑执行报告-20260528-claudian.md  | 354 +++++++++
 .../marx/attachments/concept-designer-log.md       |  28 +
 20_Members/marx/attachments/图片URL.md             |  13 +
 20_Members/marx/push-log.md                        | 200 +++++
 20_Members/marx/主题曲大师 README.md               | 283 +++++++
 .../记忆/evolver-lyric-writing.MEMORY.md           |   2 +
 .../记忆/evolver-lyric-writing.detail.json         |  17 +
 .../记忆/evolver-obsidian-md-to-revealjs.MEMORY.md |   2 +
 .../记忆/evolver-obsidian-md-to-revealjs.detail.json |  18 +
 .../记忆/evolver-transmodal-workstation.MEMORY.md  |   2 +
 .../记忆/evolver-transmodal-workstation.detail.json |  17 +
 .../队列/lyric-writing/field-reports/20260528-002817.md |  82 ++
 .../队列/lyric-writing/提案/进化提案-2026-05-28.md | 104 +++
 .../field-reports/20260528-002817.md               |  68 ++
 .../obsidian-md-to-revealjs/提案/进化提案-2026-05-28.md |  87 ++
 .../transmodal-workstation/field-reports/20260528-002817.md |  95 +++
 .../transmodal-workstation/提案/进化提案-2026-05-28.md |  98 +++
 146 files changed, 20448 insertions(+), 18 deletions(-)
```

---

## 2026-05-28 06:00:48 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `8384844` vault backup: 2026-05-28 03:52:46 — marx
- `060c753` vault backup: 2026-05-28 03:22:44 — marx

**Changes:**

```
 .../conv-1779902723943-kk60yp2ny.meta.json         | 891 ++++++++++++++++++++-
 .../concept-designer-入选提案.md                   | 313 ++++++++
 .../04-skill-C-video-studio-web/SKILL.md           |  20 +-
 .../marx/attachments/concept-designer-log.md       |  21 +
 20_Members/marx/attachments/图片URL.md             |   1 +
 20_Members/marx/push-log.md                        | 166 ++++
 6 files changed, 1402 insertions(+), 10 deletions(-)
```

---

## 2026-05-28 09:49:47 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `d08667a` vault backup: 2026-05-28 09:41:52 — marx
- `e5a81a7` vault backup: 2026-05-28 09:11:52 — marx
- `cf63a3c` vault backup: 2026-05-28 07:22:55 — marx
- `5974f75` vault backup: 2026-05-28 06:22:52 — marx

**Changes:**

```
 .../conv-1779901850347-3amxgul0u.meta.json         |  12 +-
 .../conv-1779902407386-i8t0rpclp.meta.json         |  15 +-
 .../conv-1779902487651-lnxxr3ris.meta.json         |  12 +-
 .../conv-1779902723943-kk60yp2ny.meta.json         |  15 +-
 .../marx/Drafts/concept-designer-skill/README.md   |  16 +-
 .../concept-designer-skill/scripts/server.py       | 182 ++++++++++--
 .../references/motion-poster-presets.md            |  30 +-
 .../03-skill-B-poster-studio-web/SKILL.md          |   1 +
 .../03-skill-B-poster-studio-web/source/lib/vault.ts |  16 +-
 .../04-验收报告.md                                 | 244 ++++++++++++++++
 .../00-总体设计.md                                 |  36 ++-
 .../03-skill-B-video-storyboard-helper/SKILL.md    |   8 +
 .../04-skill-C-video-studio-web/SKILL.md           |  27 +-
 .../04-skill-C-video-studio-web/setup.py           | 323 +++++++++++++++++++++
 .../04-skill-C-video-studio-web/source/README.md   |   3 +-
 .../marx/Drafts/十万光年企业介绍-软信版.docx       | Bin 0 -> 44168 bytes
 .../marx/attachments/concept-designer-log.md       |  61 ++++
 20_Members/marx/attachments/图片URL.md             |   2 +
 20_Members/marx/push-log.md                        |  24 ++
 ...res-partner-人物_nikunj_kothari-on-application.md |  29 ++
 ...��_cursor-trained-模型_composer_2-on-公司_fire.md |  65 +++++
 .../人物_garry_tan-on-playing-the-new-game.md      |  33 +++
 ...��物_peter_steinberger-on-agentic-dev-tooling.md |  34 +++
 .../人物_swyx-on-ai-infra-going-vertical.md        |  32 ++
 ...-using-产品_claude_code-for-non-technical-work.md |  34 +++
 ...ra_zhang-on-her-shifting-coding-agent-workflow.md |  32 ++
 ...ngineering-how-we-contain-claude-across-produc.md |  60 ++++
 ...�_aaron_levie-on-why-ai-hasn-t-stopped-enterpris.md |  39 +++
 ...k-vc-人物_matt_turck-on-the-boring-ai-scenario.md |  30 ++
 ...lit-ceo-人物_amjad_masad-receives-jordan-medal.md |  29 ++
 ...�物_guillermo_rauch-on-feedback-and-next-js-nig.md |  32 ++
 Inbox/AI Digest/2026-05-28 AI Builders Digest.md   | 213 ++++++++++++++
 Inbox/AI Digest/_Dashboard.md                      |   8 +-
 33 files changed, 1616 insertions(+), 81 deletions(-)
```

---

## 2026-05-28 12:49:50 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `76a0fc8` vault backup: 2026-05-28 12:41:53 — marx
- `791cd95` vault backup: 2026-05-28 10:11:52 — marx

**Changes:**

```
 .../conv-1779901850347-3amxgul0u.meta.json         |  14 +-
 .../conv-1779902723943-kk60yp2ny.meta.json         |  14 +-
 ...ansmodal-前端idle-watchdog-补丁草稿-20260528.md | 269 +++++++++++++++++++++
 20_Members/marx/attachments/图片URL.md             |  12 +
 20_Members/marx/push-log.md                        |  53 ++++
 ...why-ai-raises-expectations-not-unemployment-原.md |   0
 ...ai-generated-impersonation-原推文-https-x-com-.md |   0
 ...osopher-amanda-askell-on-fake-blog-posts-under.md |   0
 ...x-ceo-aaron-levie-on-why-ai-will-not-kill-jobs.md |   0
 ...an-burazin-on-why-aws-and-azure-cannot-run-aut.md |   0
 .../every-ceo-dan-shipper-on-the-pope-s-ai-moment.md |   0
 ...s-partner-nikunj-kothari-on-why-vcs-must-build.md |   0
 ...-self-improving-agent-recipe-with-llm-as-judge.md |   0
 ...n-the-mad-podcast-why-aws-and-azure-cannot-run.md |   0
 ...-vcs-who-ship-code-原推文-https-x-com-nikunj-s.md |   0
 ...ainer-peter-steinberger-on-dependency-diets-an.md |   0
 ...ger-on-dependency-dieting-and-token-efficient-.md |   0
 ...tokenmaxxing-system-building-and-codex-vs-clau.md |   0
 ...-pm-peter-yang-on-tokenmaxxing-and-skill-files.md |   0
 ...-why-aws-and-azure-cannot-run-autonomous-ai-原.md |   0
 ...-cannot-run-autonomous-ai-人物_ivan_burazin-公.md |   0
 ...eo-garry-tan-on-using-three-frontier-models-as.md |   0
 ...��物_aaron_levie-ceo-of-公司_box-on-ai-and-jobs.md |   0
 ...-on-why-ai-will-not-kill-jobs-原推-https-x-com-l.md |   0
 ...-why-ai-doesn-t-kill-jobs-it-raises-everyone-s-2.md |   0
 ...ie-why-ai-doesn-t-kill-jobs-it-raises-everyone-s.md |   0
 .../2026-05-27/人物_aaron_levie-公司_box-ceo-2.md  |   0
 ...�_aaron_levie-公司_box-ceo-on-ai-就业与-无限期待.md |   0
 ...-公司_box-ceo-why-the-ai-kills-jobs-thesis-keeps.md |   0
 .../2026-05-27/人物_aaron_levie-公司_box-ceo.md    |   0
 .../人物_aaron_levie-反驳-ai-抢工作-的悲观论.md    |   0
 ...kell-disclaims-any-blog-posts-attributed-to-her-.md |   0
 ...skell-philosopher-and-ethicist-at-公司_anthropic.md |   0
 ...manda_askell-philosopher-ethicist-公司_anthropic.md |   0
 ...ll-public-notice-on-fake-blog-posts-under-her--2.md |   0
 ...kell-public-notice-on-fake-blog-posts-under-her-.md |   0
 ...ll-公司_anthropic-philosopher-ethicist-a-short-i.md |   0
 ...manda_askell-公司_anthropic-philosopher-ethicist.md |   0
 ...公司_anthropic-哲学家提醒-那些-我写的博客-不是我.md |   0
 .../2026-05-27/人物_amanda_askell-防冒名声明.md    |   0
 ...notices-the-pope-echoing-公司_every-from-2024-原.md |   0
 ...dan_shipper-the-pope-babel-and-every-from-2024-2.md |   0
 ...�_dan_shipper-the-pope-babel-and-every-from-2024.md |   0
 ...ipper-公司_every-ceo-the-pope-accidentally-on-ai.md |   0
 .../人物_dan_shipper-公司_every-ceo-的两条引用.md  |   0
 .../2026-05-27/人物_dan_shipper-公司_every-ceo.md  |   0
 ...-on-making-agents-self-improve-via-skill-files-a.md |   0
 ...sident-ceo-of-公司_y_combinator-on-running-概念_.md |   0
 ...urn-skill-files-into-self-improving-systems-wi-2.md |   0
 ...-turn-skill-files-into-self-improving-systems-wi.md |   0
 ...公司_y_combinator-ceo-详解-llm-as-judge-评测闭环.md |   0
 .../人物_garry_tan-公司_y_combinator-ceo.md        |   0
 ...人物_garry_tan-公司_y_combinator-president-ceo.md |   0
 ...��司_ycombinator-president-ceo-use-frontier-model.md |   0
 ..._garry_tan-用三个前沿模型当评委逼-skill-自我迭代.md |   0
 ...daytona-on-人物_matt_turck-why-aws-and-azure-c-2.md |   0
 ...n-daytona-on-人物_matt_turck-why-aws-and-azure-c.md |   0
 ...zin-on-mad-podcast-why-aws-and-azure-cannot-run-.md |   0
 ...n-on-人物_matt_turck-s-mad-podcast-why-aws-and-a.md |   0
 ...n-公司_daytona-ceo-on-the-mad-podcast-why-aws-an.md |   0
 ...公司_daytona-ceo-on-人物_matt_turck-s-mad-podcas.md |   0
 ...interviews-人物_ivan_burazin-on-the-mad-podcast-.md |   0
 ...��_ivan_burazin-why-公司_aws-and-公司_microsoft_az.md |   0
 ...ari-on-why-a-vc-has-to-build-原推-https-x-com-ni.md |   0
 ...�物_nikunj_kothari-partner-at-公司_fpv_ventures.md |   0
 .../人物_nikunj_kothari-why-this-vc-builds-2.md    |   0
 .../人物_nikunj_kothari-why-this-vc-builds.md      |   0
 ...�物_nikunj_kothari-为什么-vc-也得亲自下场写代码.md |   0
 ...ari-公司_fpv_ventures-partner-on-why-vcs-should-.md |   0
 ...ari-公司_fpv_ventures-partner-why-this-vc-keeps-.md |   0
 .../人物_nikunj_kothari-公司_fpv_ventures-partner.md |   0
 ...thari-公司_fpv_ventures-合伙人-vc-必须亲自-build.md |   0
 ...��_peter_steinberger-maintainer-of-产品_openclaw.md |   0
 ...berger-on-the-产品_openclaw-dependency-purge-and.md |   0
 ...rger-purging-deps-from-产品_openclaw-and-a-war-2.md |   0
 ...berger-purging-deps-from-产品_openclaw-and-a-war.md |   0
 ...berger-产品_openclaw-creator-killing-fat-deps-wr.md |   0
 ...��_peter_steinberger-产品_openclaw-公司_openai-2.md |   0
 ...rger-产品_openclaw-公司_openai-on-dep-bloat-and-.md |   0
 ...�物_peter_steinberger-产品_openclaw-公司_openai.md |   0
 ...teinberger-产品_openclaw-的依赖瘦身与-skill-减肥.md |   0
 ...inberger-给-公司_openclaw-瘦身-给-skill-作者提醒.md |   0
 ...codex-vs-claude-tokenmaxxing-and-systems-first-2.md |   0
 ...g-codex-vs-claude-tokenmaxxing-and-systems-first.md |   0
 ..._yang-codex-vs-claude-tokenmaxxing-systems-first.md |   0
 ...g-on-codex-vs-claude-tokenmaxxing-and-shipping-w.md |   0
 ...oduct-at-公司_roblox-on-coding-agents-概念_token.md |   0
 .../人物_peter_yang-product-at-公司_roblox.md      |   0
 .../人物_peter_yang-product-公司_roblox.md         |   0
 ...公司_roblox-pm-ai-newsletter-operator-codex-vs-c.md |   0
 ...-公司_roblox-pm-runs-a-140k-reader-ai-newsletter.md |   0
 ...�_peter_yang-公司_roblox-pm-先建系统才是新的-mvp.md |   0
 .../2026-05-27/公司_box-ceo-人物_aaron_levie.md    |   0
 .../2026-05-27/公司_every-ceo-人物_dan_shipper.md  |   0
 .../公司_fpv_ventures-partner-人物_nikunj_kothari.md |   0
 .../公司_y_combinator-ceo-人物_garry_tan.md        |   0
 ...tures-partner-人物_nikunj_kothari-on-application.md |   0
 ...�司_cursor-trained-模型_composer_2-on-公司_fire.md |   0
 .../人物_garry_tan-on-playing-the-new-game.md      |   0
 .../人物_peter_steinberger-on-agentic-dev-tooling.md |   0
 .../人物_swyx-on-ai-infra-going-vertical.md        |   0
 ...on-using-产品_claude_code-for-non-technical-work.md |   0
 ...zara_zhang-on-her-shifting-coding-agent-workflow.md |   0
 ...-engineering-how-we-contain-claude-across-produc.md |   0
 ...物_aaron_levie-on-why-ai-hasn-t-stopped-enterpris.md |   0
 ...ark-vc-人物_matt_turck-on-the-boring-ai-scenario.md |   0
 ...eplit-ceo-人物_amjad_masad-receives-jordan-medal.md |   0
 ...人物_guillermo_rauch-on-feedback-and-next-js-nig.md |   0
 .../AI Digest/2026-05-27 AI Builders Digest.md     |   0
 .../AI Digest/2026-05-28 AI Builders Digest.md     |   0
 ...evie-token-cost-is-the-new-enterprise-pain-point.md |   0
 .../2026-05-20/andrej-karpathy-joins-anthropic.md  |   0
 ...gineering-scaling-managed-agents-decoupling-the-.md |   0
 ...new-in-claude-managed-agents-self-hosted-sandbox.md |   0
 .../claude-the-problem-solvers-featuring-scott-wu.md |   0
 ...garry-tan-tokenmaxxing-winfs-revisited-as-gbrain.md |   0
 ...-project-genie-expansion-computational-discovery.md |   0
 ...uch-vercel-s-new-cdn-pricing-claude-managed-agen.md |   0
 ...woodward-gemini-spark-google-s-personal-ai-agent.md |   0
 .../matt-turck-gemini-3-5-flash-benchmark-take.md  |   0
 .../nikunj-kothari-we-ve-entered-the-diffusion-era.md |   0
 .../peter-yang-builder-muscle-vs-influencer-reflex.md |   0
 .../ryo-lu-composer-2-5-as-a-cursor-all-rounder.md |   0
 .../sam-altman-capacity-commits-and-yc-token-grants.md |   0
 .../2026-05-20/swyx-a-4-step-ai-sdlc.md            |   0
 ...a-rebuilding-it-from-the-ground-up-for-the-ai-ag.md |   0
 ...ring-scaling-managed-agents-把-大脑-和-双手-解耦.md |   0
 ...ed-agents-新增自托管-sandbox-与-产品_mcp_tunnels.md |   0
 .../人物_andrej_karpathy-加入-公司_anthropic.md    |   0
 ...物_jake_stauch-on-training-data-重建-ai-时代的-it.md |   0
 .../人物_peter_yang-谈-builder-与-90-天-roadmap.md |   0
 .../2026-05-21/人物_swyx-的-ai-sdlc-四步法.md      |   0
 ...的-claude-账号-problem-solvers-系列-自托管-sandbox.md |   0
 ...o-人物_aaron_levie-token-成本是-cio-桌上的头号话题.md |   0
 ...or-设计师-人物_ryo_lu-模型_composer_2-5-全流程通吃.md |   0
 ...capital-人物_matt_turck-模型_gemini_3-5_flash-真香.md |   0
 ...��物_nikunj_kothari-从-assistant-到自主-worker-的-d.md |   0
 ...-labs-产品_project_genie-更新-产品_alphaevolve-era.md |   0
 ...oogle-vp-人物_josh_woodward-发布-产品_gemini_spark.md |   0
 ...ceo-人物_sam_altman-给-yc-在营批次每家-2m-的-token.md |   0
 ...物_guillermo_rauch-cdn-平滑定价-managed-agents-集成.md |   0
 ...ceo-人物_garry_tan-winfs-终于成真了-叫-产品_gbrain.md |   0
 .../AI Digest/2026-05-20 AI Builders Digest (20-41).md |   0
 .../AI Digest/2026-05-20 AI Builders Digest.md     |   0
 .../AI Digest/2026-05-21 AI Builders Digest.md     |   0
 145 files changed, 348 insertions(+), 14 deletions(-)
```

---

## 2026-05-28 14:01:45 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `4dd7565` feat(skills): add concept-designer skill (grimdark/40K concept art, MIT, self-authored) — marx
- `0f48e2d` vault backup: 2026-05-28 13:41:53 — marx
- `a7befd1` vault backup: 2026-05-28 13:11:53 — marx

**Changes:**

```
 .claude/skills/README.md                           |   5 +
 .claude/skills/concept-designer/LICENSE            |  40 +
 .claude/skills/concept-designer/README.md          | 199 +++++
 .claude/skills/concept-designer/SKILL.md           | 380 +++++++++
 .../concept-designer/assets/style-packs.json       | 183 +++++
 .../references/40k-design-language.md              | 333 ++++++++
 .../concept-designer/references/anti-patterns.md   |  99 +++
 .../references/concept-pipeline.md                 | 355 +++++++++
 .../references/mnemosyne-ip-profile.md             | 210 +++++
 .../concept-designer/references/prompt-formulas.md | 301 +++++++
 .../references/world-class-skills-shortlist.md     | 241 ++++++
 .claude/skills/concept-designer/scripts/server.py  | 734 +++++++++++++++++
 .claude/skills/concept-designer/scripts/start.sh   |  28 +
 .claude/skills/concept-designer/webapp/README.md   | 142 ++++
 .claude/skills/concept-designer/webapp/app.css     | 738 +++++++++++++++++
 .claude/skills/concept-designer/webapp/app.js      | 875 +++++++++++++++++++++
 .claude/skills/concept-designer/webapp/index.html  | 315 ++++++++
 .../source/app/api/open-folder/route.ts            |  35 +
 .../source/app/components/MessageBody.tsx          |  36 +-
 .../conv-1779901850347-3amxgul0u.meta.json         |  10 +-
 20_Members/marx/push-log.md                        | 163 ++++
 21 files changed, 5408 insertions(+), 14 deletions(-)
```

---

## 2026-05-28 14:15:40 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `2447941` feat(skills): land poster duo + IP workstation suite (11 skills, MIT) — marx
- `ce09177` feat(skills): land video-studio trio (video-prompt-craft + video-storyboard-helper + video-studio-web, MIT, self-authored) — marx

**Changes:**

```
 .claude/skills/README.md                           |  22 +
 .claude/skills/ip-canon-lint/SKILL.md              |  71 +++
 .claude/skills/ip-canon-lint/lint.py               |  54 ++
 .claude/skills/ip-cross-ip-broadcast/SKILL.md      |  37 ++
 .claude/skills/ip-expert-editor/SKILL.md           | 110 ++++
 .claude/skills/ip-expert-reviewer/SKILL.md         | 129 ++++
 .claude/skills/ip-expert-writer/SKILL.md           | 105 ++++
 .claude/skills/ip-experts-roster/SKILL.md          | 117 ++++
 .claude/skills/ip-lessons-bifurcate/SKILL.md       |  39 ++
 .claude/skills/ip-pipeline-router/SKILL.md         |  75 +++
 .claude/skills/ip-stage-planner/SKILL.md           |  34 ++
 .claude/skills/movie-poster-maker/LICENSE          |  21 +
 .claude/skills/movie-poster-maker/SKILL.md         | 206 +++++++
 .../movie-poster-maker/assets/prompt-templates.md  | 133 ++++
 .../references/7-block-schema.md                   |  79 +++
 .../references/aspect-adaptation.md                | 100 +++
 .../references/genre-director-table.md             | 104 ++++
 .../references/motion-poster-presets.md            | 186 ++++++
 .../references/typography-rules.md                 | 126 ++++
 .../references/vault-ip-binding.md                 | 125 ++++
 .claude/skills/poster-studio-web/LICENSE           |  21 +
 .claude/skills/poster-studio-web/SKILL.md          | 211 +++++++
 .claude/skills/poster-studio-web/setup.sh          | 180 ++++++
 .../poster-studio-web/source/.env.local.example    |  16 +
 .claude/skills/poster-studio-web/source/.gitignore |  42 ++
 .claude/skills/poster-studio-web/source/README.md  |  48 ++
 .../source/app/api/gallery/route.ts                |  32 +
 .../source/app/api/generate/route.ts               | 314 ++++++++++
 .../source/app/api/health/route.ts                 |  33 +
 .../poster-studio-web/source/app/api/meta/route.ts |  35 ++
 .../source/app/api/preview/route.ts                |  46 ++
 .../source/app/api/promote/route.ts                |  70 +++
 .../source/app/api/styles/route.ts                 |  25 +
 .../source/app/api/tasks/[id]/route.ts             |  42 ++
 .../source/app/components/GalleryDrawer.tsx        | 160 +++++
 .../source/app/components/MediaCard.tsx            | 217 +++++++
 .../source/app/components/MediaLightbox.tsx        |  98 +++
 .../source/app/components/MotionTab.tsx            | 165 +++++
 .../source/app/components/PosterForm.tsx           | 322 ++++++++++
 .../source/app/components/PromptPreview.tsx        | 172 ++++++
 .../source/app/components/Studio.tsx               | 475 +++++++++++++++
 .../source/app/components/TopBar.tsx               |  63 ++
 .../poster-studio-web/source/app/globals.css       | 309 ++++++++++
 .../skills/poster-studio-web/source/app/layout.tsx |  22 +
 .../skills/poster-studio-web}/source/app/page.tsx  |   0
 .../poster-studio-web}/source/eslint.config.mjs    |   0
 .../skills/poster-studio-web/source/lib/config.ts  |  93 +++
 .../poster-studio-web/source/lib/poster-prompt.ts  | 675 +++++++++++++++++++++
 .../skills/poster-studio-web/source/lib/tasks.ts   |  88 +++
 .../poster-studio-web/source/lib/vault-media.ts    | 162 +++++
 .../skills/poster-studio-web/source/lib/vault.ts   | 288 +++++++++
 .../skills/poster-studio-web/source/next-env.d.ts  |   5 +
 .../skills/poster-studio-web/source/next.config.ts |  13 +
 .../skills/poster-studio-web/source/package.json   |  29 +
 .../poster-studio-web}/source/postcss.config.mjs   |   0
 .../skills/poster-studio-web/source/tsconfig.json  |  34 ++
 .../source/启动海报工作台.command                  |  78 +++
 .claude/skills/video-prompt-craft/LICENSE          |  21 +
 .../skills/video-prompt-craft}/SKILL.md            |   4 +-
 .claude/skills/video-storyboard-helper/LICENSE     |  21 +
 .../skills/video-storyboard-helper}/SKILL.md       |   8 +-
 .claude/skills/video-studio-web/LICENSE            |  21 +
 .../skills/video-studio-web}/SKILL.md              |   0
 .../skills/video-studio-web}/setup.py              |   0
 .../skills/video-studio-web}/setup.sh              |   0
 .../video-studio-web}/source/.env.local.example    |   0
 .../skills/video-studio-web}/source/.gitignore     |   0
 .../skills/video-studio-web}/source/README.md      |   0
 .../source/app/api/characters/route.ts             |   0
 .../video-studio-web}/source/app/api/compose/route.ts |   0
 .../video-studio-web}/source/app/api/gallery/route.ts |   0
 .../source/app/api/generate/route.ts               |   0
 .../video-studio-web}/source/app/api/health/route.ts |   0
 .../video-studio-web}/source/app/api/refine/route.ts |   0
 .../source/app/api/tasks/[id]/route.ts             |   0
 .../source/app/components/CharacterPanel.tsx       |   0
 .../source/app/components/Composer.tsx             |   0
 .../source/app/components/GenerateForm.tsx         |   0
 .../source/app/components/MediaCard.tsx            |   0
 .../source/app/components/MediaLightbox.tsx        |   0
 .../source/app/components/Studio.tsx               |   0
 .../source/app/components/TopBar.tsx               |   0
 .../skills/video-studio-web}/source/app/globals.css |   0
 .../skills/video-studio-web}/source/app/layout.tsx |   0
 .../skills/video-studio-web/source/app/page.tsx    |   5 +
 .../video-studio-web/source/eslint.config.mjs      |  14 +
 .../skills/video-studio-web}/source/lib/compose.ts |   0
 .../skills/video-studio-web}/source/lib/config.ts  |   0
 .../skills/video-studio-web}/source/lib/tasks.ts   |   0
 .../video-studio-web}/source/lib/vault-media.ts    |   0
 .../skills/video-studio-web}/source/lib/vault.ts   |   0
 .../skills/video-studio-web}/source/next.config.ts |   0
 .../skills/video-studio-web}/source/package.json   |   0
 .../video-studio-web/source/postcss.config.mjs     |   7 +
 .../skills/video-studio-web}/source/tsconfig.json  |   0
 95 files changed, 6551 insertions(+), 6 deletions(-)
```

---

## 2026-05-28 14:38:44 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `71e1d3a` feat(transmodal-workstation): inject Claudian persona into dashboard system prompt — marx

**Changes:**

```
 .../skills/transmodal-workstation/source/app/api/chat/route.ts   | 9 +++++++++
 1 file changed, 9 insertions(+)
```

---

## 2026-05-28 14:48:46 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `00326f5` docs(video-storyboard-helper): point video-studio-web ref to :3020 — marx
- `8ddfff5` fix(video-studio-web): move dev/start to port 3020 — marx
- `e5344b8` fix(poster-studio-web): move dev/start to port 3010 — marx
- `fae72b2` fix(transmodal-workstation): pin dev/start to port 3000 — marx

**Changes:**

```
 .claude/skills/poster-studio-web/SKILL.md                 | 6 +++---
 .claude/skills/poster-studio-web/source/README.md         | 2 +-
 .claude/skills/poster-studio-web/source/package.json      | 4 ++--
 .claude/skills/transmodal-workstation/source/package.json | 4 ++--
 .claude/skills/video-storyboard-helper/SKILL.md           | 2 +-
 .claude/skills/video-studio-web/SKILL.md                  | 4 ++--
 .claude/skills/video-studio-web/setup.py                  | 2 +-
 .claude/skills/video-studio-web/setup.sh                  | 2 +-
 .claude/skills/video-studio-web/source/README.md          | 2 +-
 .claude/skills/video-studio-web/source/package.json       | 4 ++--
 10 files changed, 16 insertions(+), 16 deletions(-)
```

---

## 2026-05-28 14:56:16 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `b909a39` chore(marx): add skills-board port registry + dashboard — marx

**Changes:**

```
 20_Members/marx/skills-board/PORT-REGISTRY.md  |  50 +++++
 20_Members/marx/skills-board/README.md         |  54 ++++++
 20_Members/marx/skills-board/build_board.py    | 257 +++++++++++++++++++++++++
 20_Members/marx/skills-board/serve.py          |  39 ++++
 20_Members/marx/skills-board/skills-board.html |  27 +++
 5 files changed, 427 insertions(+)
```

---

## 2026-05-28 15:02:24 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `a88a6af` refactor(skills-frontend): rename IP 创作操作台 → 文案工作台 — marx

**Changes:**

```
 20_Members/marx/Drafts/skills-frontend/README.md              | 11 +++++++----
 20_Members/marx/Drafts/skills-frontend/index.html             |  4 ++--
 20_Members/marx/Drafts/skills-frontend/lessons.html           |  2 +-
 20_Members/marx/Drafts/skills-frontend/server.py              |  8 ++++----
 20_Members/marx/Drafts/skills-frontend/state.html             |  2 +-
 ...��-草稿-20260527.md => 文案工作台-A骨架B语言-总体设计-草稿-20260527.md} |  6 +++---
 6 files changed, 18 insertions(+), 15 deletions(-)
```

---

## 2026-05-28 15:49:55 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `dda0c51` vault backup: 2026-05-28 15:31:54 — marx

**Changes:**

```
 .claude/skills/ip-canon-lint/LICENSE               |  21 ++
 .claude/skills/ip-cross-ip-broadcast/LICENSE       |  21 ++
 .claude/skills/ip-expert-editor/LICENSE            |  21 ++
 .claude/skills/ip-expert-reviewer/LICENSE          |  21 ++
 .claude/skills/ip-expert-writer/LICENSE            |  21 ++
 .claude/skills/ip-experts-roster/LICENSE           |  21 ++
 .claude/skills/ip-lessons-bifurcate/LICENSE        |  21 ++
 .claude/skills/ip-pipeline-router/LICENSE          |  21 ++
 .claude/skills/ip-stage-planner/LICENSE            |  21 ++
 .../conv-1779901850347-3amxgul0u.meta.json         |  12 +-
 .../conv-1779902407386-i8t0rpclp.meta.json         |  14 +-
 .../conv-1779902487651-lnxxr3ris.meta.json         |  14 +-
 .../conv-1779902723943-kk60yp2ny.meta.json         |  12 +-
 .../conv-1779949642228-6hpxsao3p.meta.json         |  22 ++
 .../marx/Drafts/ip-skills-落盘执行包-20260528.md   | 133 +++++++++++
 .../00-总体设计.md                                 |   2 +-
 .../03-skill-B-poster-studio-web/SKILL.md          |   4 +-
 .../03-skill-B-poster-studio-web/setup.sh          |  23 +-
 .../source/.env.local.example                      |   4 +-
 .../source/app/components/Studio.tsx               |   2 +-
 .../source/app/layout.tsx                          |   2 +-
 .../source/启动海报工作台.command                  |  78 +++++++
 .../04-验收报告.md                                 |  24 +-
 20_Members/marx/Drafts/skills/README.md            |  10 +-
 .../marx/Drafts/skills/ip-canon-lint/LICENSE       |  21 ++
 .../marx/Drafts/skills/ip-canon-lint/SKILL.md      |   2 +-
 .../Drafts/skills/ip-cross-ip-broadcast/LICENSE    |  21 ++
 .../Drafts/skills/ip-cross-ip-broadcast/SKILL.md   |   2 +-
 .../marx/Drafts/skills/ip-expert-editor/LICENSE    |  21 ++
 .../marx/Drafts/skills/ip-expert-editor/SKILL.md   |   2 +-
 .../marx/Drafts/skills/ip-expert-reviewer/LICENSE  |  21 ++
 .../marx/Drafts/skills/ip-expert-reviewer/SKILL.md |   2 +-
 .../marx/Drafts/skills/ip-expert-writer/LICENSE    |  21 ++
 .../marx/Drafts/skills/ip-expert-writer/SKILL.md   |   2 +-
 .../marx/Drafts/skills/ip-experts-roster/LICENSE   |  21 ++
 .../marx/Drafts/skills/ip-experts-roster/SKILL.md  |   2 +-
 .../Drafts/skills/ip-lessons-bifurcate/LICENSE     |  21 ++
 .../Drafts/skills/ip-lessons-bifurcate/SKILL.md    |   2 +-
 .../marx/Drafts/skills/ip-pipeline-router/LICENSE  |  21 ++
 .../marx/Drafts/skills/ip-pipeline-router/SKILL.md |   2 +-
 .../marx/Drafts/skills/ip-stage-planner/LICENSE    |  21 ++
 .../marx/Drafts/skills/ip-stage-planner/SKILL.md   |   2 +-
 .../marx/Drafts/夜跑执行报告-20260528-claudian.md  |   8 +-
 20_Members/marx/push-log.md                        | 246 +++++++++++++++++++++
 44 files changed, 949 insertions(+), 57 deletions(-)
```

---

## 2026-05-28 15:50:46 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `1a2c13f` feat(skills-frontend): 文案工作台 generalized → 团队 skill(user/IP 自动发现) — marx

**Changes:**

```
 .../skills}/skills-frontend/README.md              |  36 ++--
 .claude/skills/skills-frontend/SKILL.md            |  57 ++++++
 .../skills}/skills-frontend/index.html             |   7 +-
 .../skills}/skills-frontend/lessons.html           |   0
 .../skills}/skills-frontend/server.py              | 221 +++++++++++++--------
 .../skills}/skills-frontend/state.html             |  10 +-
 6 files changed, 224 insertions(+), 107 deletions(-)
```

---

## 2026-05-28 15:57:46 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `bd25084` chore(skills-board): 台账同步 skills-frontend 升级为团队 skill — marx

**Changes:**

```
 20_Members/marx/skills-board/PORT-REGISTRY.md  | 2 +-
 20_Members/marx/skills-board/skills-board.html | 2 +-
 2 files changed, 2 insertions(+), 2 deletions(-)
```

---

## 2026-05-28 18:49:57 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `460ef5d` vault backup: 2026-05-28 18:27:58 — marx
- `1ab9dc3` vault backup: 2026-05-28 16:27:55 — marx

**Changes:**

```
 .../conv-1779949642228-6hpxsao3p.meta.json         |  15 +-
 .../conv-1779953964591-m3g9zvu2e.meta.json         |  23 +
 .../conv-1779962570778-dv6lucgee.meta.json         |  23 +
 .../CLAUDE-压缩-20260528/00-压缩说明与落地步骤.md  |  81 +++
 .../Drafts/CLAUDE-压缩-20260528/CLAUDE.压缩草稿.md | 239 ++++++++
 .../CLAUDE-压缩-20260528/平台层-MCP操作SOP.md      | 113 ++++
 20_Members/marx/push-log.md                        | 103 ++++
 .../AI Digest wiki/概念/概念_AI_Infra垂直化.md     | 162 ++++++
 .../AI Digest wiki/概念/概念_IP护城河.md           |  89 +++
 ...026-05-28 讨论纪要-AI Infra 垂直化与 IP 护城河.md | 120 ++++
 ...�论纪要-AI Infra 垂直化与 IP 护城河.reveal.js.html | 624 +++++++++++++++++++++
 11 files changed, 1585 insertions(+), 7 deletions(-)
```

---

## 2026-05-28 20:00:32 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `96f555d` vault backup: 2026-05-28 19:56:27 — marx

**Changes:**

```
 .../conv-1779953964591-m3g9zvu2e.meta.json         |  12 +-
 .../conv-1779962570778-dv6lucgee.meta.json         |  12 +-
 .../CLAUDE-压缩-20260528/00-压缩说明与落地步骤.md  |   8 +-
 .../CLAUDE.原文备份-20260528.md                    | 465 +++++++++++++
 .../README-起草说明.md                             |  51 ++
 .../app/api/chat/route.ts                          | 479 ++++++++++++++
 .../app/components/ChatView.tsx                    | 723 +++++++++++++++++++++
 20_Members/marx/push-log.md                        |  29 +
 .../平台层-MCP操作SOP.md                           |   0
 CLAUDE.md                                          | 472 ++++----------
 10 files changed, 1888 insertions(+), 363 deletions(-)
```

---

## 2026-05-28 21:01:15 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `8aa8ae1` docs(marx): 存档 CLAUDE.md 压缩的规范 commit message,标记压缩提案已落地 — marx
- `eafbfb2` vault backup: 2026-05-28 20:56:28 — marx
- `ff91214` vault backup: 2026-05-28 20:26:28 — marx

**Changes:**

```
 .../conv-1779953964591-m3g9zvu2e.meta.json         |   2 +-
 .../conv-1779962570778-dv6lucgee.meta.json         |  12 +-
 .../conv-1779969523791-yryswrqtj.meta.json         |  22 +
 .../conv-1779970896197-d3cd1f7pg.meta.json         | 452 ++++++++++++++++++++
 .../conv-1779970952810-nxcav3yjw.meta.json         |  22 +
 .../conv-1779972775187-1sdssaiwq.meta.json         |   9 +
 ...�要-企业落地 治理权限合规集成 builder共识与分歧.md | 470 +++++++++++++++++++++
 ...�要-企业落地 治理权限合规集成 builder共识与分歧.md | 162 +++++++
 .../CLAUDE-压缩-20260528/00-压缩说明与落地步骤.md  |  30 +-
 20_Members/marx/push-log.md                        |  27 ++
 10 files changed, 1197 insertions(+), 11 deletions(-)
```

---

## 2026-05-29 09:53:46 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `23f9ca7` vault backup: 2026-05-29 09:52:39 — marx
- `39814c1` vault backup: 2026-05-29 09:22:39 — marx
- `f222ad2` vault backup: 2026-05-29 07:16:44 — marx
- `e310ad6` vault backup: 2026-05-29 00:16:29 — marx
- `035b090` vault backup: 2026-05-28 23:46:29 — marx
- `a15e5c3` vault backup: 2026-05-28 23:16:29 — marx
- `0daef59` vault backup: 2026-05-28 22:46:29 — marx
- `508b725` vault backup: 2026-05-28 22:16:28 — marx

**Changes:**

```
 .../conv-1779962570778-dv6lucgee.meta.json         |  12 +-
 .../conv-1779970896197-d3cd1f7pg.meta.json         |  12 +-
 .../conv-1779970952810-nxcav3yjw.meta.json         | 504 ++++++++++++-
 .../conv-1779972775187-1sdssaiwq.meta.json         | 823 ++++++++++++++++++++-
 .../conv-1779975829354-wpy0p71s5.meta.json         | 263 +++++++
 .../conv-1779978826041-mnh2iza44.meta.json         |  23 +
 .../conv-1779980393354-grebtf2yx.meta.json         |  23 +
 .../conv-1780016582248-7pyafoi5a.meta.json         |  23 +
 .../conv-1780017056349-y4vu86vlf.meta.json         |  23 +
 .../TODO-IDB-评审委员会与校准基准集-v1.0.md        |   7 +
 2-领域 Areas/IDB-IP/_admin/剧本-README-IDB.md      |   6 +-
 ...�要-企业落地 治理权限合规集成 builder共识与分歧.md |   8 +-
 ...��地 治理权限合规集成 builder共识与分歧.reveal.js.html | 650 ++++++++++++++++
 .../Drafts/Claudian全栈方案适配度评估-20260528.md  | 137 ++++
 .../Hermes校准锚注入+四角色收口-diff包-20260528.md | 221 ++++++
 .../P1启动包-打分系统收口+三决策推荐-20260528.md   | 122 +++
 .../gate2收口-完整canon-diff包+广播稿-20260528.md  | 220 ++++++
 .../skill台账收口+README漂移修正-提案-20260528.md  | 191 +++++
 .../README-起草说明.md                             |  51 --
 .../app/api/chat/route.ts                          | 479 ------------
 .../app/components/ChatView.tsx                    | 723 ------------------
 .../Drafts/写作执行与评审流程-现状图解-20260528.md | 138 ++++
 .../十万光年-秀水街五四青年发言稿-20260605.docx    | Bin 0 -> 40029 bytes
 .../十万光年-秀水街五四青年发言稿-20260605.md      |  84 +++
 .../marx/Drafts/提案-Opus4.8版本bump-20260529.md   | 102 +++
 .../Drafts/提案-gate2-pairwise对锚-20260528.md     | 186 +++++
 .../Drafts/提案-写执foundation-gate-20260528.md    | 130 ++++
 ...提案-责编评论自检清单-autonovel提炼-20260528.md | 112 +++
 .../marx/Drafts/机械层QC-PoC-20260528/README.md    | 120 +++
 .../Drafts/机械层QC-PoC-20260528/gen_banned.py     |  85 +++
 20_Members/marx/Drafts/机械层QC-PoC-20260528/qc.py | 366 +++++++++
 .../机械层QC-PoC-20260528/samples/_合成坏样例.md   |  18 +
 .../samples/充电宝-qc-config.json                  |   8 +
 .../samples/化妆镜-qc-config.json                  |   8 +
 .../samples/夹层-qc-config.json                    |   8 +
 .../samples/杯水-qc-config.json                    |   8 +
 .../samples/站台-qc-config.json                    |   8 +
 .../samples/筹码-qc-config.json                    |   8 +
 .../samples/跑鞋-qc-config.json                    |   8 +
 .../Drafts/机械层QC-PoC-20260528/scan_vault.py     | 142 ++++
 .../Drafts/机械层QC-PoC-20260528/slop-default.txt  |  92 +++
 .../全库扫描-IDB-全config覆盖.md                   |  21 +
 .../机械层QC-PoC-20260528/化妆镜-QC报告-样例.md    |  26 +
 20_Members/marx/Drafts/校准基准集-评分表-空白.csv  |  43 ++
 .../marx/Drafts/校准基准集-锁定脚手架-20260528.md  | 152 ++++
 .../校准基准集-阶段1-可执行checklist-20260528.md   | 205 +++++
 .../Drafts/校准锚-IDB-容器-待阶段1填充-20260528.md |  80 ++
 .../marx/attachments/充电宝小说-html/style.css     | 511 +++++++++++++
 .../attachments/充电宝小说-html/充电宝小说.html    | 539 ++++++++++++++
 20_Members/marx/autonovel/ANTI-SLOP.md             | 345 +++++++++
 20_Members/marx/autonovel/CRAFT.md                 | 386 ++++++++++
 20_Members/marx/autonovel/SOURCE.md                |  60 ++
 20_Members/marx/autonovel/program.md               | 214 ++++++
 20_Members/marx/push-log.md                        |  29 +
 .../AI Digest wiki/人物/人物_Ali_Ghodsi.md         |  33 +
 .../AI Digest wiki/人物/人物_Arvind_Jain.md        |  33 +
 .../AI Digest wiki/人物/人物_Bret_Taylor.md        |  33 +
 .../AI Digest wiki/人物/人物_Clem_Delangue.md      |  33 +
 .../AI Digest wiki/人物/人物_Harrison_Chase.md     |  33 +
 .../AI Digest wiki/人物/人物_Ivan_Burazin.md       |  33 +
 .../AI Digest wiki/人物/人物_Jonathan_Frankle.md   |  34 +
 .../AI Digest wiki/人物/人物_Madhu_Guru.md         |  31 +
 .../AI Digest wiki/人物/人物_May_Habib.md          |  33 +
 .../AI Digest wiki/人物/人物_Ryan_Carson.md        |  33 +
 .../AI Digest wiki/人物/人物_Scott_Wu.md           |  25 +-
 .../AI Digest wiki/人物/人物_Thariq.md             |  33 +
 .../AI Digest wiki/概念/概念_AI治理.md             |  92 +++
 .../AI Digest/2026-05-29 AI Builders Digest.md     |  57 ++
 3-资源 Resources/平台层-人才库/责编大师.md         |   9 +-
 .../Hermes成稿打分层/scripts/score.py              |   9 +-
 .../Hermes成稿打分层/server/score_mcp.py           |  24 +-
 3-资源 Resources/平台层-审稿系统-Hermes/README.md  |  17 +-
 .../平台-档-2026-16STAGE 16 阶段流水线.md          |  22 +-
 CLAUDE.md                                          |   3 +-
 Inbox/AI Digest/2026-05-29 ❌ Digest Failed.md     |  28 +
 Inbox/AI Digest/_Dashboard.md                      |  30 +-
 76 files changed, 8117 insertions(+), 1324 deletions(-)
```

---

## 2026-05-29 10:26:35 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `da0f3f1` docs(score-mcp): 记录 gate2/skill 评委 Opus 4.7→4.8 bump 提案与执行 — marx

**Changes:**

```
 20_Members/marx/Drafts/提案-Opus4.8版本bump-20260529.md | 8 ++++----
 1 file changed, 4 insertions(+), 4 deletions(-)
```

---

## 2026-05-29 10:35:52 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `aa914d7` vault backup: 2026-05-29 10:29:40 — marx

**Changes:**

```
 .../conv-1779972775187-1sdssaiwq.meta.json         |  12 +--
 .../conv-1780016582248-7pyafoi5a.meta.json         |  12 +--
 .../conv-1780017056349-y4vu86vlf.meta.json         |  12 +--
 .../conv-1780020208261-m3p5b8c4e.meta.json         |  24 +++++
 .../十万光年-秀水街五四青年发言稿-20260605.docx    | Bin 40029 -> 40676 bytes
 .../十万光年-秀水街五四青年发言稿-20260605.md      |  66 ++++++------
 20_Members/marx/push-log.md                        | 118 +++++++++++++++++++++
 .../AI Digest/2026-05-29 AI Builders Digest.md     |  75 +++++++------
 8 files changed, 238 insertions(+), 81 deletions(-)
```

---

## 2026-05-29 10:38:49 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `9e20e08` feat(follow-builders): 备份 digest 自检系统脚本到 vault — marx

**Changes:**

```
 20_Members/marx/follow-builders 自检系统/README.md |  62 +++
 .../marx/follow-builders 自检系统/run-digest.sh    | 510 +++++++++++++++++++++
 .../marx/follow-builders 自检系统/verify-digest.py | 307 +++++++++++++
 3 files changed, 879 insertions(+)
```

---

## 2026-05-29 10:48:12 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `ae321fc` feat(follow-builders): digest 自检 PASS 后自动推送飞书 — marx

**Changes:**

```
 20_Members/marx/follow-builders 自检系统/README.md |  15 +-
 .../marx/follow-builders 自检系统/push-feishu.py   | 174 +++++++++++++++++++++
 .../marx/follow-builders 自检系统/run-digest.sh    |  14 +-
 3 files changed, 201 insertions(+), 2 deletions(-)
```

---

## 2026-05-29 15:38:45 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `d648e37` feat(transmodal-workstation): 本地附件图/视频在网页里可渲染(新增 /api/vault-file) — marx
- `c68d167` vault backup: 2026-05-29 15:19:11 — marx
- `a3966aa` vault backup: 2026-05-29 14:49:10 — marx
- `6b8e3b3` vault backup: 2026-05-29 14:19:10 — marx
- `19a12d6` vault backup: 2026-05-29 13:49:10 — marx
- `0eaf049` vault backup: 2026-05-29 13:19:10 — marx
- `4d5e0dd` vault backup: 2026-05-29 12:48:42 — marx
- `7ab32c5` vault backup: 2026-05-29 12:18:41 — marx
- `a3b53e6` vault backup: 2026-05-29 11:48:41 — marx
- `af378e1` vault backup: 2026-05-29 11:18:41 — marx

**Changes:**

```
 .claude/skills/transmodal-workstation/SKILL.md     |  23 +-
 .../source/app/api/chat/route.ts                   |  52 ++-
 .../source/app/api/vault-file/route.ts             | 163 +++++++++
 .../source/app/components/ChatView.tsx             | 122 ++++++-
 .../source/app/components/MessageBody.tsx          |  71 +++-
 .../source/app/s/[skill]/page.tsx                  |  10 +
 .../conv-1779972775187-1sdssaiwq.meta.json         |  20 +-
 .../conv-1780016582248-7pyafoi5a.meta.json         |   2 +-
 .../conv-1780017056349-y4vu86vlf.meta.json         |   2 +-
 .../conv-1780020208261-m3p5b8c4e.meta.json         |  16 +-
 .../conv-1780022710088-k0sl34igh.meta.json         |  23 ++
 .../conv-1780027141830-el0bsd4mr.meta.json         |  23 ++
 .../conv-1780029986297-gbv28he51.meta.json         |  23 ++
 .../conv-1780033530000-au8p7o09s.meta.json         |  23 ++
 .../conv-1780035525375-8k6wcrpin.meta.json         |  23 ++
 .../conv-1780038204216-71f5vtqbr.meta.json         |  23 ++
 .gitignore                                         |   3 +
 20_Members/marx/Drafts/IDB-16阶段流程图.mmd        |  53 +++
 20_Members/marx/Drafts/IDB-16阶段流程图.png        | Bin 0 -> 558674 bytes
 ...kstation-本地图渲染-同步source-提案-20260529.md | 373 +++++++++++++++++++++
 .../提案-vault-media-upload_image工具-20260529.md  |  78 +++++
 .../民革提案-中美大模型差距建言-20260529.docx      | Bin 0 -> 48626 bytes
 .../Drafts/民革提案-中美大模型差距建言-20260529.md | 234 +++++++++++++
 20_Members/marx/Drafts/诗文图创作-skill/SKILL.md   |  86 +++++
 .../references/layout-conventions.md               | 106 ++++++
 .../诗文图创作-skill/scripts/compose_text_image.py | 207 ++++++++++++
 20_Members/marx/attachments/_芒种_cfg.json         |  17 +
 20_Members/marx/attachments/_芒种_src.png          | Bin 0 -> 1242945 bytes
 20_Members/marx/attachments/图片URL.md             |  24 ++
 20_Members/marx/attachments/芒种题画诗-毛笔楷.png  | Bin 0 -> 1064986 bytes
 20_Members/marx/attachments/芒种题画诗.png         | Bin 0 -> 1058509 bytes
 20_Members/marx/push-log.md                        |  65 ++++
 32 files changed, 1814 insertions(+), 51 deletions(-)
```

---

## 2026-05-29 16:06:21 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `17704ef` feat(诗文图创作): 芒种题画诗定稿 — 真·瘦金体题画诗 + 登记 — marx
- `2e52a39` feat(transmodal-workstation): vault-file 支持 HTTP Range + mp3/音频内联播放器 — marx
- `afb9b99` vault backup: 2026-05-29 16:01:11 — marx

**Changes:**

```
 .../source/app/api/vault-file/route.ts             |  71 +++++++++++++--
 .../source/app/components/MediaLightbox.tsx        |   2 +-
 .../source/app/components/MessageBody.tsx          |  22 ++++-
 .../conv-1780027141830-el0bsd4mr.meta.json         |  12 +--
 .../conv-1780035525375-8k6wcrpin.meta.json         |  12 +--
 .../conv-1780038204216-71f5vtqbr.meta.json         |  12 +--
 .../conv-1780039474223-z00tkaekp.meta.json         |  24 +++++
 .../素材/logo-assets/mnm-crosscolor-matrix-20260529.png | Bin 0 -> 495789 bytes
 .../素材/logo-assets/mnm-e3-blue-20260529.png      | Bin 0 -> 403556 bytes
 .../素材/logo-assets/mnm-e3-crimson-20260529.png   | Bin 0 -> 313905 bytes
 .../素材/logo-assets/mnm-e3-gold-20260529.png      | Bin 0 -> 337374 bytes
 .../素材/logo-assets/mnm-g4-blue-20260529.png      | Bin 0 -> 181345 bytes
 .../素材/logo-assets/mnm-g4-crimson-20260529.png   | Bin 0 -> 136146 bytes
 .../素材/logo-assets/mnm-g4-gold-20260529.png      | Bin 0 -> 143778 bytes
 .../素材/logo-assets/mnm-g8-blue-20260529.png      | Bin 0 -> 317574 bytes
 .../素材/logo-assets/mnm-g8-crimson-20260529.png   | Bin 0 -> 260549 bytes
 .../素材/logo-assets/mnm-g8-gold-20260529.png      | Bin 0 -> 269902 bytes
 .../素材/银河遗纪-Logo-视觉资产库.md               | 100 ++++++++++++++++++---
 ...kstation-本地图渲染-同步source-提案-20260529.md |   6 +-
 .../民革提案-中美大模型差距建言-20260529.docx      | Bin 48626 -> 47877 bytes
 .../Drafts/民革提案-中美大模型差距建言-20260529.md |  57 +++---------
 20_Members/marx/attachments/_芒种_cfg.json         |   8 +-
 20_Members/marx/attachments/图片URL.md             |   8 +-
 20_Members/marx/attachments/芒种题画诗_瘦金.png    | Bin 0 -> 1052345 bytes
 20_Members/marx/push-log.md                        |  58 ++++++++++++
 25 files changed, 299 insertions(+), 93 deletions(-)
```

---

## 2026-05-29 16:26:12 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `dbc1003` chore(诗文图创作): 清理芒种题画诗中间产物 — marx

**Changes:**

```
 20_Members/marx/attachments/_芒种_src.png  | Bin 1242945 -> 0 bytes
 20_Members/marx/attachments/芒种题画诗.png | Bin 1058509 -> 0 bytes
 2 files changed, 0 insertions(+), 0 deletions(-)
```

---

## 2026-05-29 17:24:55 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `46ec245` feat(银河遗纪): 政体/派系/飞升入 canon 并轨收口 + 广播稿 — marx
- `5a32ab1` vault backup: 2026-05-29 17:06:12 — marx
- `1abd2e8` vault backup: 2026-05-29 16:36:11 — marx

**Changes:**

```
 .claude/skills/git-commit-helper/SKILL.md          |  51 ++++-
 .claude/skills/lyric-writing/SKILL.md              |  43 ++--
 .../skills/lyric-writing/assets/中华新韵-18部.md   |  16 +-
 .../skills/lyric-writing/references/zh/押韵分类.md |   2 +-
 .claude/skills/obsidian-md-to-revealjs/SKILL.md    |  15 +-
 .claude/skills/transmodal-workstation/SKILL.md     |  14 ++
 .claude/skills/transmodal-workstation/setup.sh     |   7 +
 .../conv-1780027141830-el0bsd4mr.meta.json         |  12 +-
 .../conv-1780038204216-71f5vtqbr.meta.json         |  12 +-
 .../conv-1780039474223-z00tkaekp.meta.json         |  12 +-
 .../conv-1780041721020-8lev2e2qh.meta.json         | 236 +++++++++++++++++++++
 .../conv-1780042173565-9ohc6ukgi.meta.json         |  23 ++
 .../conv-1780044963826-90082wnwd.meta.json         |   9 +
 .../Mnemosyne银河遗纪-IP/素材/势力与思潮/README.md |  92 ++++++++
 .../素材/势力与思潮/_迭代稿/主要势力+思潮0405 .1.xlsx | Bin 0 -> 15300 bytes
 .../势力与思潮/_迭代稿/主要势力+思潮0405（重要）.xlsx | Bin 0 -> 18491 bytes
 .../势力与思潮/_迭代稿/主要势力+思潮_补全版0405.xlsx | Bin 0 -> 11891 bytes
 .../势力与思潮/_迭代稿/主要势力+思潮_补全版0410.1.xlsx | Bin 0 -> 14632 bytes
 .../素材/势力与思潮/_迭代稿/主要势力-重要.xlsx     | Bin 0 -> 13062 bytes
 .../素材/势力与思潮/_迭代稿/主要思潮0405 .2.xlsx   | Bin 0 -> 13390 bytes
 .../势力与思潮/_迭代稿/各时代思潮发展对照表0405.xlsx | Bin 0 -> 8068 bytes
 .../素材/势力与思潮/主要势力+思潮_补全版0411.xlsx  | Bin 0 -> 12958 bytes
 .../势力与思潮/主要国家+思潮+政治军事（定稿0405）.xlsx | Bin 0 -> 15774 bytes
 .../素材/势力与思潮/主要时间线045思潮事件线.xlsx   | Bin 0 -> 30618 bytes
 .../素材/势力与思潮/人类各时代思潮与宗教发展总结1.1.docx | Bin 0 -> 33891 bytes
 .../素材/势力与思潮/各时代思潮发展对照表1.1.xlsx   | Bin 0 -> 14177 bytes
 .../太空时代·星际诸子文明势力世界观设定文档0405.docx | Bin 0 -> 13128 bytes
 .../太空时代主要宗教思想的发展与演变（含阴阳家）.docx | Bin 0 -> 9391 bytes
 .../太空时代主要宗教思想的发展与演变（萨满等）.docx | Bin 0 -> 8212 bytes
 .../素材/势力与思潮/岗位内分工学习书单0405.xlsx    | Bin 0 -> 9642 bytes
 .../素材/势力与思潮/星际诸子-11政体总表.md         |  80 +++++++
 .../势力与思潮/星际诸子-思潮通史与六势力（早期版）.md |  59 ++++++
 .../势力与思潮/星际诸子思潮通史（正式无世界观版）.docx | Bin 0 -> 9215 bytes
 .../素材/势力与思潮/设计需求方向0411.1.xlsx        | Bin 0 -> 11159 bytes
 .../Mnemosyne银河遗纪-IP/素材/历史对标/README.md   |  41 ++--
 .../大探索纪/星际大航海·原创理论体系（儒释道法兵融合版）.docx | Bin 0 -> 8025 bytes
 .../大探索纪/星际大航海·原创理论体系（规范版）.docx | Bin 0 -> 5908 bytes
 .../群星参考/《群星》（Stellaris）群星文明全设定汇总.docx | Bin 0 -> 29617 bytes
 .../群星参考/《群星（Stellaris）核心事件故事汇总》1.1.docx | Bin 0 -> 31255 bytes
 .../历史对标/大探索纪/群星参考/全新的事件和情节0403.csv |  12 ++
 .../历史对标/大探索纪/群星参考/群星文明起源表格0403-1.csv |  23 ++
 .../历史对标/大探索纪/群星参考/群星文明起源表格0403-2.csv |  23 ++
 .../素材/历史对标/大探索纪/群星参考/群星起源0403-1.docx | Bin 0 -> 22086 bytes
 ...（Stellaris）全飞升路径完整指南（含分支+科技+巨构+危机适配）.docx | Bin 0 -> 16128 bytes
 .../大繁荣纪/源稿/世界民族解放运动20位英雄人物梳理表.docx | Bin 0 -> 7145 bytes
 .../源稿/大唐崩溃史英雄人物整理（表格版，适配Excel）.docx | Bin 0 -> 12545 bytes
 .../源稿/大唐崩溃史英雄人物整理（表格版，适配Excel）.pdf | Bin 0 -> 317160 bytes
 .../大繁荣纪/源稿/西进运动相关10位英雄人物梳理表.docx | Bin 0 -> 11146 bytes
 .../源稿/北魏末年群雄（尔朱_贺拔_武川_怀朔）完整时间线总表.docx | Bin 0 -> 15757 bytes
 .../素材/历史对标/大衰退纪/源稿/十六国.csv         |  17 ++
 .../大衰退纪/源稿/十六国十六位雄主_英雄 时间线梳理表.docx | Bin 0 -> 6852 bytes
 .../源稿/十六国十六位雄主_英雄 时间线梳理表（含政权更迭节点）.docx | Bin 0 -> 5972 bytes
 .../历史对标/大衰退纪/源稿/南北朝时间线_20260404.csv |  12 ++
 .../源稿/南北朝最具一统潜力雄主对比表（含时间线·Word优化版）.docx | Bin 0 -> 11625 bytes
 .../大衰退纪/源稿/尔朱荣、贺拔岳武川系核心人物详细对照表.docx | Bin 0 -> 27260 bytes
 .../大衰退纪/源稿/日本战国史悲剧英雄及补充人物整理表.docx | Bin 0 -> 7031 bytes
 .../素材/历史对标/大衰退纪/源稿/欧洲中古史悲剧英雄.csv |   9 +
 .../历史对标/大衰退纪/源稿/欧洲近代悲剧英雄人物整理.docx | Bin 0 -> 8128 bytes
 .../源稿/罗马帝国崩溃史英雄人物整理（表格版，适配Excel）.docx | Bin 0 -> 11074 bytes
 .../源稿/人类主要哲学流派及代表人物（按时间线整理表）.docx | Bin 0 -> 6051 bytes
 .../源稿/人类主要宗教流派及代表人物（时间线整理表）.docx | Bin 0 -> 10154 bytes
 .../源稿/人类历史哲学_宗教_学术大师60人整理表（Excel可导出）.docx | Bin 0 -> 19943 bytes
 .../超canon/跨纪元-名词索引-v1.0.md                |  34 ++-
 .../超canon/银河遗纪-超世界观-v1.1.md              |  13 +-
 .../广播稿-银河遗纪政体派系入canon-20260529.md     |  87 ++++++++
 ...-faction-psyker-ascendphoenix-jade-20260529.png | Bin 0 -> 62446 bytes
 ...faction-psyker-ascendphoenix-white-20260529.png | Bin 0 -> 56642 bytes
 .../mnm-faction-psyker-preview-20260529.png        | Bin 0 -> 67036 bytes
 .../mnm-faction-symbiotic-coil-green-20260529.png  | Bin 0 -> 50933 bytes
 .../mnm-faction-symbiotic-coil-white-20260529.png  | Bin 0 -> 79672 bytes
 .../mnm-faction-trio-preview-20260529.png          | Bin 0 -> 113759 bytes
 .../mnm-faction-void-eclipse-blue-20260529.png     | Bin 0 -> 59854 bytes
 .../mnm-faction-void-eclipse-white-20260529.png    | Bin 0 -> 51905 bytes
 .../attachments/mnm-phoenix-compare-20260529.png   | Bin 0 -> 96655 bytes
 20_Members/marx/attachments/图片URL.md             |   3 +
 20_Members/marx/push-log.md                        |  63 ++++++
 20_Members/marx/银河遗纪-派系重设-试产预览.md      |  84 ++++++++
 .../队列/git-commit-helper/evals/gch-001.md        |   4 +-
 .../git-commit-helper/field-reports/20260527-090000.md |   2 +-
 .../队列/git-commit-helper/提案/进化提案-2026-05-27.md |  15 +-
 .../队列/lyric-writing/evals/check-assets.py       |  98 +++++++++
 .../队列/lyric-writing/evals/lw-001.md             |  33 +++
 .../队列/lyric-writing/field-reports/20260528-002817.md |   2 +-
 .../队列/lyric-writing/提案/进化提案-2026-05-28.md |  15 +-
 .../队列/obsidian-md-to-revealjs/evals/omr-001.md  |  30 +++
 .../队列/obsidian-md-to-revealjs/evals/omr-check.py |  47 ++++
 .../field-reports/20260528-002817.md               |   2 +-
 .../obsidian-md-to-revealjs/提案/进化提案-2026-05-28.md |  11 +-
 .../队列/transmodal-workstation/evals/tmw-001.md   |  33 +++
 .../队列/transmodal-workstation/evals/tmw-check.py |  63 ++++++
 .../transmodal-workstation/field-reports/20260528-002817.md |   2 +-
 .../transmodal-workstation/提案/进化提案-2026-05-28.md |  14 +-
 92 files changed, 1387 insertions(+), 88 deletions(-)
```

---

## 2026-05-29 17:44:34 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `2d8f3c8` Merge remote-tracking branch 'origin/main' — marx
- `ee4a809` docs(CLAUDE): 增治理改动语义 commit 预授权(AI 边做边提交) — marx

**Changes:**

```
 .../AI边做边语义commit-工作流优化提案-20260529.md  | 64 ++++++++++++++++++++++
 CLAUDE.md                                          | 15 +++++
 2 files changed, 79 insertions(+)
```

---

## 2026-05-29 17:45:55 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `98cee25` feat(skills-审核流): 建 skill 待审核区 + PR 飞书提醒提案 — marx

**Changes:**

```
 10_Submissions/skills-待审核/README.md             |  75 ++++++++++++++
 10_Submissions/skills-待审核/_待审核看板.md        |  61 +++++++++++
 10_Submissions/skills-待审核/_提交模板/提交说明.md |  65 ++++++++++++
 .../skills-审核流-提案-20260529/00-提案说明.md     |  93 +++++++++++++++++
 .../skill-submission-notify.yml                    |  40 ++++++++
 .../skill_submission_notify.py                     | 112 +++++++++++++++++++++
 6 files changed, 446 insertions(+)
```

---

## 2026-05-29 18:10:12 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**



---

## 2026-05-29 18:11:50 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `0dbc82d` feat(skills-审核流): 部署 PR 飞书提醒 Action — marx

**Changes:**

```
 .github/scripts/skill_submission_notify.py    | 112 ++++++++++++++++++++++++++
 .github/workflows/skill-submission-notify.yml |  40 +++++++++
 2 files changed, 152 insertions(+)
```

---

## 2026-05-29 18:13:42 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/test/skill-notify-e2e` → `refs/heads/test/skill-notify-e2e` (new branch, last 20 commits)

**Commits:**

- `2a25c5e` test(skills-审核流): 端到端验证飞书提醒(临时,勿合并) — marx
- `0dbc82d` feat(skills-审核流): 部署 PR 飞书提醒 Action — marx
- `e44adc8` Merge PR #38: jingle-master v0.1 skill + vault-media mirror_url_to_cos proposal — nbswgn100k-boop
- `2fb4e66` feat(jingle-master): v0.1 skill + vault-media mirror_url_to_cos proposal + onboarding 产物 — xingdonghao
- `98cee25` feat(skills-审核流): 建 skill 待审核区 + PR 飞书提醒提案 — marx
- `2d8f3c8` Merge remote-tracking branch 'origin/main' — marx
- `ee4a809` docs(CLAUDE): 增治理改动语义 commit 预授权(AI 边做边提交) — marx
- `f5d504a` feat(transmodal-workstation): 生成媒体标星功能（标星=保留/未标星=草稿） — q283hc
- `46ec245` feat(银河遗纪): 政体/派系/飞升入 canon 并轨收口 + 广播稿 — marx
- `5a32ab1` vault backup: 2026-05-29 17:06:12 — marx
- `1abd2e8` vault backup: 2026-05-29 16:36:11 — marx
- `dbc1003` chore(诗文图创作): 清理芒种题画诗中间产物 — marx
- `17704ef` feat(诗文图创作): 芒种题画诗定稿 — 真·瘦金体题画诗 + 登记 — marx
- `2e52a39` feat(transmodal-workstation): vault-file 支持 HTTP Range + mp3/音频内联播放器 — marx
- `afb9b99` vault backup: 2026-05-29 16:01:11 — marx
- `d648e37` feat(transmodal-workstation): 本地附件图/视频在网页里可渲染(新增 /api/vault-file) — marx
- `c68d167` vault backup: 2026-05-29 15:19:11 — marx
- `a3966aa` vault backup: 2026-05-29 14:49:10 — marx
- `6b8e3b3` vault backup: 2026-05-29 14:19:10 — marx
- `19a12d6` vault backup: 2026-05-29 13:49:10 — marx

---

## 2026-05-29 18:30:57 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/test/skill-approve-bot` → `refs/heads/test/skill-approve-bot` (new branch, last 20 commits)

**Commits:**

- `4a21811` test(skills-审核流): 验证飞书审批 bot(临时,勿合并/激活) — marx
- `0dbc82d` feat(skills-审核流): 部署 PR 飞书提醒 Action — marx
- `e44adc8` Merge PR #38: jingle-master v0.1 skill + vault-media mirror_url_to_cos proposal — nbswgn100k-boop
- `2fb4e66` feat(jingle-master): v0.1 skill + vault-media mirror_url_to_cos proposal + onboarding 产物 — xingdonghao
- `98cee25` feat(skills-审核流): 建 skill 待审核区 + PR 飞书提醒提案 — marx
- `2d8f3c8` Merge remote-tracking branch 'origin/main' — marx
- `ee4a809` docs(CLAUDE): 增治理改动语义 commit 预授权(AI 边做边提交) — marx
- `f5d504a` feat(transmodal-workstation): 生成媒体标星功能（标星=保留/未标星=草稿） — q283hc
- `46ec245` feat(银河遗纪): 政体/派系/飞升入 canon 并轨收口 + 广播稿 — marx
- `5a32ab1` vault backup: 2026-05-29 17:06:12 — marx
- `1abd2e8` vault backup: 2026-05-29 16:36:11 — marx
- `dbc1003` chore(诗文图创作): 清理芒种题画诗中间产物 — marx
- `17704ef` feat(诗文图创作): 芒种题画诗定稿 — 真·瘦金体题画诗 + 登记 — marx
- `2e52a39` feat(transmodal-workstation): vault-file 支持 HTTP Range + mp3/音频内联播放器 — marx
- `afb9b99` vault backup: 2026-05-29 16:01:11 — marx
- `d648e37` feat(transmodal-workstation): 本地附件图/视频在网页里可渲染(新增 /api/vault-file) — marx
- `c68d167` vault backup: 2026-05-29 15:19:11 — marx
- `a3966aa` vault backup: 2026-05-29 14:49:10 — marx
- `6b8e3b3` vault backup: 2026-05-29 14:19:10 — marx
- `19a12d6` vault backup: 2026-05-29 13:49:10 — marx

---

## 2026-05-29 18:32:08 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `d07260a` chore(skills-审核流): 清理飞书审批 bot 测试残留 (_test-approve-bot) — marx

**Changes:**

```
 .../skills-待审核/_test-approve-bot/SKILL.md          |  8 --------
 .../skills-待审核/_test-approve-bot/提交说明.md       | 19 -------------------
 2 files changed, 27 deletions(-)
```

---

## 2026-05-29 23:13:02 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `3ef65e8` docs(agents): AGENTS.md 重置为 codex/GPT 只读副审指令 — marx
- `d7be68f` docs(协作分工): 加 codex/GPT 工作指令 SSOT 源文件 — marx
- `63c538d` docs(协作分工): 新增多 agent 协作分工文档并强化第三方 AI 只读边界 — marx
- `3d677f9` vault backup: 2026-05-29 21:31:37 — marx

**Changes:**

```
 .../conv-1780039474223-z00tkaekp.meta.json         |  12 +-
 .../conv-1780041721020-8lev2e2qh.meta.json         |  12 +-
 .../conv-1780042173565-9ohc6ukgi.meta.json         |  12 +-
 .../conv-1780044963826-90082wnwd.meta.json         |  18 +-
 .../conv-1780046949220-cxm3srnpq.meta.json         |  23 ++
 .../conv-1780050635915-3i5knw9tc.meta.json         |  23 ++
 .../conv-1780052204458-854qxrmxg.meta.json         |  23 ++
 .../conv-1780059996555-e6nu1t9v2.meta.json         |   9 +
 .../conv-1780061055046-1uy7e7mix.meta.json         |  23 ++
 20_Members/marx/AI 协作分工.md                     | 127 ++++++++++
 ...团队知会-CLAUDE治理语义commit预授权-20260529.md |  53 +++++
 .../attachments/lap-directions-4up-20260529.png    | Bin 0 -> 357897 bytes
 .../attachments/lap-levers-compare-20260529.png    | Bin 0 -> 165911 bytes
 .../lap-ouroboros-base-probe-20260529.png          | Bin 0 -> 855247 bytes
 .../lap-ouroboros-evolution-strip-20260529.png     | Bin 0 -> 250348 bytes
 .../lap-ouroboros-g0-color-20260529.png            | Bin 0 -> 74188 bytes
 .../lap-ouroboros-g0-white-20260529.png            | Bin 0 -> 74240 bytes
 .../lap-ouroboros-g1-color-20260529.png            | Bin 0 -> 80226 bytes
 .../lap-ouroboros-g1-white-20260529.png            | Bin 0 -> 75268 bytes
 .../lap-ouroboros-g2-color-20260529.png            | Bin 0 -> 70326 bytes
 .../lap-ouroboros-g2-white-20260529.png            | Bin 0 -> 70467 bytes
 .../lap-ouroboros-g3-color-20260529.png            | Bin 0 -> 103252 bytes
 .../lap-ouroboros-g3-white-20260529.png            | Bin 0 -> 94217 bytes
 .../lap-ouroboros-g4-color-20260529.png            | Bin 0 -> 106559 bytes
 .../lap-ouroboros-g4-white-20260529.png            | Bin 0 -> 94717 bytes
 .../attachments/lap-step-base-to-g1-20260529.png   | Bin 0 -> 119560 bytes
 20_Members/marx/attachments/图片URL.md             |   5 +
 20_Members/marx/codex-GPT 工作指令.md              |  98 ++++++++
 20_Members/marx/push-log.md                        | 263 +++++++++++++++++++++
 20_Members/marx/skills-board/PORT-REGISTRY.md      |  10 +-
 20_Members/marx/skills-board/README.md             |   7 +-
 20_Members/marx/skills-board/serve.py              |   6 +-
 20_Members/marx/skills-board/skills-board.html     |   2 +-
 20_Members/marx/工具栈 README.md                   |   5 +-
 20_Members/marx/银河遗纪-拉普拉斯徽演化.md         |  93 ++++++++
 AGENTS.md                                          |  58 +++++
 36 files changed, 849 insertions(+), 33 deletions(-)
```

---

## 2026-05-29 23:32:19 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/governance/codex-onboarding-pr-rule` → `refs/heads/governance/codex-onboarding-pr-rule` (new branch, last 20 commits)

**Commits:**

- `db6ae09` docs(纪实): codex/GPT 副审接入完工纪实(2026-05-29) — marx
- `36b85ed` docs(governance): CLAUDE.md 补「治理改动 push 优先走 PR」 — marx
- `ecb0a84` chore(vault): 清理 6 个 0 引用孤儿媒体并补 .gitignore 止血 — marx
- `3ef65e8` docs(agents): AGENTS.md 重置为 codex/GPT 只读副审指令 — marx
- `d7be68f` docs(协作分工): 加 codex/GPT 工作指令 SSOT 源文件 — marx
- `63c538d` docs(协作分工): 新增多 agent 协作分工文档并强化第三方 AI 只读边界 — marx
- `3d677f9` vault backup: 2026-05-29 21:31:37 — marx
- `d07260a` chore(skills-审核流): 清理飞书审批 bot 测试残留 (_test-approve-bot) — marx
- `cd49396` merge: skill 提交 PR #41 _test-approve-bot（经飞书审批） — nbswgn100k-boop
- `0dbc82d` feat(skills-审核流): 部署 PR 飞书提醒 Action — marx
- `e44adc8` Merge PR #38: jingle-master v0.1 skill + vault-media mirror_url_to_cos proposal — nbswgn100k-boop
- `2fb4e66` feat(jingle-master): v0.1 skill + vault-media mirror_url_to_cos proposal + onboarding 产物 — xingdonghao
- `98cee25` feat(skills-审核流): 建 skill 待审核区 + PR 飞书提醒提案 — marx
- `2d8f3c8` Merge remote-tracking branch 'origin/main' — marx
- `ee4a809` docs(CLAUDE): 增治理改动语义 commit 预授权(AI 边做边提交) — marx
- `f5d504a` feat(transmodal-workstation): 生成媒体标星功能（标星=保留/未标星=草稿） — q283hc
- `46ec245` feat(银河遗纪): 政体/派系/飞升入 canon 并轨收口 + 广播稿 — marx
- `5a32ab1` vault backup: 2026-05-29 17:06:12 — marx
- `1abd2e8` vault backup: 2026-05-29 16:36:11 — marx
- `dbc1003` chore(诗文图创作): 清理芒种题画诗中间产物 — marx

---

## 2026-05-29 23:39:40 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `HEAD` → `refs/heads/chore/vault-slim-governance-20260529` (new branch, last 20 commits)

**Commits:**

- `db6ae09` docs(纪实): codex/GPT 副审接入完工纪实(2026-05-29) — marx
- `36b85ed` docs(governance): CLAUDE.md 补「治理改动 push 优先走 PR」 — marx
- `ecb0a84` chore(vault): 清理 6 个 0 引用孤儿媒体并补 .gitignore 止血 — marx
- `3ef65e8` docs(agents): AGENTS.md 重置为 codex/GPT 只读副审指令 — marx
- `d7be68f` docs(协作分工): 加 codex/GPT 工作指令 SSOT 源文件 — marx
- `63c538d` docs(协作分工): 新增多 agent 协作分工文档并强化第三方 AI 只读边界 — marx
- `3d677f9` vault backup: 2026-05-29 21:31:37 — marx
- `d07260a` chore(skills-审核流): 清理飞书审批 bot 测试残留 (_test-approve-bot) — marx
- `cd49396` merge: skill 提交 PR #41 _test-approve-bot（经飞书审批） — nbswgn100k-boop
- `0dbc82d` feat(skills-审核流): 部署 PR 飞书提醒 Action — marx
- `e44adc8` Merge PR #38: jingle-master v0.1 skill + vault-media mirror_url_to_cos proposal — nbswgn100k-boop
- `2fb4e66` feat(jingle-master): v0.1 skill + vault-media mirror_url_to_cos proposal + onboarding 产物 — xingdonghao
- `98cee25` feat(skills-审核流): 建 skill 待审核区 + PR 飞书提醒提案 — marx
- `2d8f3c8` Merge remote-tracking branch 'origin/main' — marx
- `ee4a809` docs(CLAUDE): 增治理改动语义 commit 预授权(AI 边做边提交) — marx
- `f5d504a` feat(transmodal-workstation): 生成媒体标星功能（标星=保留/未标星=草稿） — q283hc
- `46ec245` feat(银河遗纪): 政体/派系/飞升入 canon 并轨收口 + 广播稿 — marx
- `5a32ab1` vault backup: 2026-05-29 17:06:12 — marx
- `1abd2e8` vault backup: 2026-05-29 16:36:11 — marx
- `dbc1003` chore(诗文图创作): 清理芒种题画诗中间产物 — marx

---

## 2026-05-30 00:21:43 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `c5c55ff` feat(transmodal-workstation): 代码块加 Claude 式一键复制按钮 — marx
- `af45d9e` chore(skill进化): 4 提案标记已通过 + 起草落地确认 — marx
- `d5a7e60` docs(gitignore): 注释「8 人团队」改为「全员」避免人数过时 — marx

**Changes:**

```
 .../source/app/components/MessageBody.tsx          | 93 +++++++++++++++++++++-
 .../transmodal-workstation/source/app/globals.css  | 42 ++++++++++
 .gitignore                                         |  2 +-
 .../marx/Drafts/skill进化-落地确认-20260530.md     | 67 ++++++++++++++++
 .../队列/git-commit-helper/提案/进化提案-2026-05-27.md |  2 +-
 .../队列/lyric-writing/提案/进化提案-2026-05-28.md |  2 +-
 .../obsidian-md-to-revealjs/提案/进化提案-2026-05-28.md |  2 +-
 .../transmodal-workstation/提案/进化提案-2026-05-28.md |  2 +-
 8 files changed, 206 insertions(+), 6 deletions(-)
```

---

## 2026-05-30 00:50:19 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `1050777` feat(transmodal-workstation): 双向 merge v0.2 — 多工作台启动器 ↔ star 媒体功能 — marx
- `1a48e2b` feat(银河遗纪): 六派系图标补单色+徽章定稿(18图) — marx

**Changes:**

```
 .../source/app/api/chat/route.ts                   |  18 +
 .../source/app/api/launch/route.ts                 |  81 ++++
 .../source/app/api/open-folder/route.ts            |   4 +-
 .../source/app/api/sessions/route.ts               | 131 ++++++
 .../source/app/api/workstations/route.ts           | 108 +++++
 .../source/app/components/ChatView.tsx             |  63 ++-
 .../source/app/components/MediaLightbox.tsx        |   5 +-
 .../source/app/components/Sidebar.tsx              | 499 +++++++++++++++++++++
 .../transmodal-workstation/source/app/go/page.tsx  | 144 ++++++
 .../transmodal-workstation/source/app/layout.tsx   |  10 +-
 .../transmodal-workstation/source/lib/convNav.ts   |  39 ++
 .../transmodal-workstation/source/lib/launchers.ts |  72 +++
 .../transmodal-workstation/source/lib/runtime.ts   |  38 ++
 .../source/lib/workstations.ts                     |  88 ++++
 .../logo-assets/mnm-faction-iron-steel-badge-20260530.png | Bin 0 -> 106178 bytes
 .../mnm-faction-iron-steel-mono-dark-20260530.png  | Bin 0 -> 123167 bytes
 .../mnm-faction-iron-steel-mono-light-20260530.png | Bin 0 -> 123189 bytes
 .../mnm-faction-primal-ochre-badge-20260530.png    | Bin 0 -> 75682 bytes
 .../mnm-faction-primal-ochre-mono-dark-20260530.png | Bin 0 -> 90630 bytes
 .../mnm-faction-primal-ochre-mono-light-20260530.png | Bin 0 -> 90901 bytes
 .../mnm-faction-psyker-purple-badge-20260530.png   | Bin 0 -> 50303 bytes
 .../mnm-faction-psyker-purple-mono-dark-20260530.png | Bin 0 -> 77702 bytes
 .../mnm-faction-psyker-purple-mono-light-20260530.png | Bin 0 -> 77547 bytes
 .../mnm-faction-pure-platinum-badge-20260530.png   | Bin 0 -> 37222 bytes
 .../mnm-faction-pure-platinum-mono-dark-20260530.png | Bin 0 -> 42923 bytes
 .../mnm-faction-pure-platinum-mono-light-20260530.png | Bin 0 -> 42399 bytes
 .../mnm-faction-symbiotic-teal-badge-20260530.png  | Bin 0 -> 57191 bytes
 .../mnm-faction-symbiotic-teal-mono-dark-20260530.png | Bin 0 -> 63300 bytes
 .../mnm-faction-symbiotic-teal-mono-light-20260530.png | Bin 0 -> 64196 bytes
 .../mnm-faction-void-darkpurple-badge-20260530.png | Bin 0 -> 59674 bytes
 .../mnm-faction-void-darkpurple-mono-dark-20260530.png | Bin 0 -> 68549 bytes
 .../mnm-faction-void-darkpurple-mono-light-20260530.png | Bin 0 -> 68993 bytes
 .../素材/银河遗纪-Logo-视觉资产库.md               |  72 ++-
 33 files changed, 1354 insertions(+), 18 deletions(-)
```

---

## 2026-05-30 00:51:26 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `3509907` fix(transmodal-workstation): open-folder 注释 VAULT_PATH → VAULT_ROOT — marx

**Changes:**

```
 .../skills/transmodal-workstation/source/app/api/open-folder/route.ts   | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

---

## 2026-05-30 12:47:52 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/governance-cleanup-20260530` → `refs/heads/governance-cleanup-20260530` (new branch, last 20 commits)

**Commits:**

- `e8db115` docs(audit): Z 终局复盘 · 2026-05-30 Codex 全 vault 审查执行收官 — marx
- `25c5b2f` fix(links): xingdonghao 主题曲大师 README final dangling cleanup — marx
- `4320d91` fix(links): clear final 6 long-tail dangling (99.94% → 100%) — marx
- `6a12159` chore(transmodal-workstation): align ports version license and safer setup — marx
- `05d812a` fix(transmodal-workstation): harden local routes and media persistence — marx
- `97a4fa8` chore(links): extend placeholder_links to Inbox / AI工作流治理 / nested marx (24 files) — marx
- `62894ce` fix(links): clear 12 strict-zone dangling (AGENTS / marx README / Mnemosyne 历史对标 / IDB 化妆镜) — marx
- `f2a74ff` docs(audit): add PR execution handoff + PR body for marx push — marx
- `c435902` chore(skills): K3 P2 promote 8 skills to active in audit ledger — marx
- `d027d26` chore(skills): add MIT LICENSE to 11 an-batch skills (Copyright an) — marx
- `a4ef031` docs(skills-audit): draft K3 audit report for an batch 12 skills — marx
- `ce3a7c6` chore(skills): add risk/writes_paths/needs_user_confirmation frontmatter to 6 H-skills — marx
- `b5f8588` chore(skills): add MIT LICENSE to 5 marx-batch skills (pending-license → active) — marx
- `5bc640a` fix(links): clear 14 source-side false-positive dangling (lesson 标题 / 文件名 / mcp.example.json) — marx
- `1597b8f` docs(stubs): add 4 high-frequency dangling-target stubs (决议 5 §3 落地) — marx
- `10933d3` fix(check-links): v1.3.1 stop skipping attachments/ in target index — marx
- `9e07830` chore(idb): archive 跑鞋 _v*_backup directories to 4-归档 Archives/ — marx
- `5a91cd5` chore(links): inject placeholder_links:true into AI Digest / ai-course / marx Drafts (508 files) — marx
- `3c77e90` feat(scripts): add inject-placeholder-links cross-platform helper — marx
- `7bb9c69` chore(members): archive ff4551987 profile (out of org as of 2026-05-30) — marx

---

## 2026-05-30 13:17:53 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `21e73bd` chore(skills): align versions licenses and board metadata — marx
- `f1a89f1` fix(workstations): align ports and harden setup docs — marx
- `4ad1697` chore(skills-board): make port registry checks authoritative — marx

**Changes:**

```
 .claude/skills/README.md                           |   1 +
 .claude/skills/concept-designer/README.md          |   4 +-
 .claude/skills/concept-designer/SKILL.md           |  16 +-
 .claude/skills/concept-designer/scripts/start.sh   |  35 +-
 .claude/skills/poster-studio-web/SKILL.md          |  18 +-
 .claude/skills/poster-studio-web/setup.py          | 278 ++++++++
 .claude/skills/poster-studio-web/setup.sh          | 184 +-----
 .../source/app/api/generate/route.ts               |   4 +-
 .../source/app/api/promote/route.ts                |   2 +-
 .../skills/poster-studio-web/source/lib/config.ts  |  17 +-
 .../skills/poster-studio-web/source/lib/vault.ts   | 124 ++--
 .../skills/poster-studio-web/source/package.json   |   2 +-
 .claude/skills/skill-board/SKILL.md                | 130 ++--
 .claude/skills/skills-frontend/README.md           |   1 +
 .claude/skills/skills-frontend/SKILL.md            |  14 +-
 .claude/skills/skills-frontend/server.py           |  10 +-
 .claude/skills/video-studio-web/SKILL.md           |  30 +-
 .claude/skills/video-studio-web/setup.py           |  17 +-
 .claude/skills/video-studio-web/setup.sh           | 165 +----
 .../source/app/api/characters/route.ts             |   4 +-
 .../source/app/api/compose/route.ts                |   2 +-
 .../source/app/api/generate/route.ts               |   4 +-
 .../skills/video-studio-web/source/lib/config.ts   |  17 +-
 .../skills/video-studio-web/source/lib/vault.ts    |  95 ++-
 .../skills/video-studio-web/source/package.json    |   2 +-
 20_Members/marx/skills-board/PORT-REGISTRY.md      |   2 +-
 20_Members/marx/skills-board/README.md             |   8 +-
 20_Members/marx/skills-board/build_board.py        | 722 ++++++++++++++++-----
 20_Members/marx/skills-board/serve.py              |  61 +-
 20_Members/marx/skills-board/skills-board.html     |  19 +-
 30 files changed, 1246 insertions(+), 742 deletions(-)
```

---

## 2026-05-30 13:21:19 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/chore/workstations-skills-board-hardening-20260530` → `refs/heads/chore/workstations-skills-board-hardening-20260530` (new branch, last 20 commits)

**Commits:**

- `406d008` chore(workstations): migrate eslint to flat-config-only — marx
- `a81de86` fix(poster-studio-web): correct Studio.tsx kind reference — marx
- `21e73bd` chore(skills): align versions licenses and board metadata — marx
- `f1a89f1` fix(workstations): align ports and harden setup docs — marx
- `4ad1697` chore(skills-board): make port registry checks authoritative — marx
- `fd7daee` Governance cleanup batch · 2026-05-30 (Codex audit execution) (#45) — nbswgn100k-boop
- `3509907` fix(transmodal-workstation): open-folder 注释 VAULT_PATH → VAULT_ROOT — marx
- `1050777` feat(transmodal-workstation): 双向 merge v0.2 — 多工作台启动器 ↔ star 媒体功能 — marx
- `1a48e2b` feat(银河遗纪): 六派系图标补单色+徽章定稿(18图) — marx
- `c5c55ff` feat(transmodal-workstation): 代码块加 Claude 式一键复制按钮 — marx
- `af45d9e` chore(skill进化): 4 提案标记已通过 + 起草落地确认 — marx
- `d5a7e60` docs(gitignore): 注释「8 人团队」改为「全员」避免人数过时 — marx
- `e5814c2` Merge pull request #44 from swgn100k/chore/vault-slim-governance-20260529 — nbswgn100k-boop
- `db6ae09` docs(纪实): codex/GPT 副审接入完工纪实(2026-05-29) — marx
- `36b85ed` docs(governance): CLAUDE.md 补「治理改动 push 优先走 PR」 — marx
- `ecb0a84` chore(vault): 清理 6 个 0 引用孤儿媒体并补 .gitignore 止血 — marx
- `3ef65e8` docs(agents): AGENTS.md 重置为 codex/GPT 只读副审指令 — marx
- `d7be68f` docs(协作分工): 加 codex/GPT 工作指令 SSOT 源文件 — marx
- `63c538d` docs(协作分工): 新增多 agent 协作分工文档并强化第三方 AI 只读边界 — marx
- `3d677f9` vault backup: 2026-05-29 21:31:37 — marx

---

## 2026-05-31 14:04:55 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `HEAD` → `refs/heads/governance/claude-workflows-rule` (new branch, last 20 commits)

**Commits:**

- `63694cd` docs(handoff): 整夜工作交接 + 分支解缠指引 — marx
- `d0a4b23` vault backup: 2026-05-31 13:59:15 — marx
- `e07b776` docs(vault-delta-audit): 走查报告 + v0.3 落修记录 — marx
- `cdfa9b6` feat(vault-delta-audit): v0.3 rename 反链兜底 + 走查修复 — marx
- `be554d6` feat(video-studio): unified canvas core + manual pin (batch-2/3) — marx
- `4ad322a` feat(video-studio): harden media-bridge + canvas mirror provenance — marx
- `82ef49c` docs(governance): 草案状态对齐——patch 已应用(6770a1a)，仅剩 push 开 PR — marx
- `5fb4867` docs(governance): 起草 .claude/workflows/ 治理规则 PR 草案 — marx
- `6770a1a` docs(governance): 明确 .claude/workflows/ 写权限等级等同 .claude/skills/ — marx
- `137b77f` chore(video-studio): suppress 3 lint advisories in CanvasTab (canvas now committed) — marx
- `5b6c7aa` feat(video-studio): canvas persistence (P3) + character & concat nodes (P4) — marx
- `fcb53b5` feat(video-studio): headless canvas Agent API + daily budget cap — marx
- `064d2d8` chore(studios): suppress 5 accepted set-state-in-effect advisories — marx
- `ac309f5` feat(video-studio): add node-canvas tab with live MCP generation — marx
- `b21777d` comfyui-mcp: prefix tool names with comfyui_ to avoid generate_image collision — marx
- `e05441e` chore(attachments): consolidate 图片URL.md to one 登记表 + one 预览区 — marx
- `eced825` docs(onboarding): fix 生图生视频 §3 to CLAUDE.md COS-URL flow — marx
- `295d689` chore(studios): clear ESLint dead-code / naming / escaping findings — marx
- `1939c53` fix(video-studio): robust registry marker match (## 预览区 + ## 预览) — marx
- `80c4a0e` comfyui-mcp: rewrite server to FastMCP (real MCP Streamable HTTP) — marx

---

## 2026-05-31 16:54:57 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/governance/workflows-rule-clean` → `refs/heads/governance/workflows-rule-clean` (new branch, last 20 commits)

**Commits:**

- `e66f08d` docs(governance): 草案状态对齐——patch 已应用(6770a1a)，仅剩 push 开 PR — marx
- `c545bda` docs(governance): 起草 .claude/workflows/ 治理规则 PR 草案 — marx
- `72fae8b` docs(governance): 明确 .claude/workflows/ 写权限等级等同 .claude/skills/ — marx
- `137b77f` chore(video-studio): suppress 3 lint advisories in CanvasTab (canvas now committed) — marx
- `5b6c7aa` feat(video-studio): canvas persistence (P3) + character & concat nodes (P4) — marx
- `fcb53b5` feat(video-studio): headless canvas Agent API + daily budget cap — marx
- `064d2d8` chore(studios): suppress 5 accepted set-state-in-effect advisories — marx
- `ac309f5` feat(video-studio): add node-canvas tab with live MCP generation — marx
- `b21777d` comfyui-mcp: prefix tool names with comfyui_ to avoid generate_image collision — marx
- `e05441e` chore(attachments): consolidate 图片URL.md to one 登记表 + one 预览区 — marx
- `eced825` docs(onboarding): fix 生图生视频 §3 to CLAUDE.md COS-URL flow — marx
- `295d689` chore(studios): clear ESLint dead-code / naming / escaping findings — marx
- `1939c53` fix(video-studio): robust registry marker match (## 预览区 + ## 预览) — marx
- `80c4a0e` comfyui-mcp: rewrite server to FastMCP (real MCP Streamable HTTP) — marx
- `8c6317a` fix(video-studio): surface lost task on 404 poll instead of perpetual spinner — marx
- `f324f77` chore(claudian): 升级 Claudian 插件 2.0.16 → 2.0.18 — marx
- `3fe1510` vault backup: 2026-05-30 18:06:51 — marx
- `788fbd0` feat(transmodal): 主题曲大师 chat 壳 via /s/jingle-master + 多会话支持 — marx
- `079df12` feat(poster-studio-web): TopBar 加 + 新会话 / 清空当前 — marx
- `b377a13` feat(video-studio-web): TopBar 加 + 新会话 / 清空当前 — marx

---

## 2026-05-31 16:59:21 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/governance/claude-workflows-rule` → `refs/heads/governance/claude-workflows-rule`

**Commits:**

- `f3bbc8b` docs(copywriting-canvas): schema §4/§9 对齐 producedAt 确定性派生（非墙钟） — marx

**Changes:**

```
 20_Members/marx/Drafts/copywriting-canvas/schema.md | 7 ++++---
 1 file changed, 4 insertions(+), 3 deletions(-)
```

---

## 2026-05-31 18:01:38 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/feat/video-studio-canvas-play` → `refs/heads/feat/video-studio-unified-core`

**Commits:**

- `6431a9d` feat(video-studio): play overlay + lightbox for canvas video nodes — marx

**Changes:**

```
 .../source/app/components/CanvasTab.tsx              |  9 ++++++++-
 .../source/app/components/canvas/StudioNode.tsx      | 20 +++++++++++++++++---
 .../source/app/components/canvas/context.ts          |  4 ++++
 3 files changed, 29 insertions(+), 4 deletions(-)
```

---

## 2026-05-31 18:13:46 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/governance/claude-workflows-rule` — DELETE

---

## 2026-05-31 18:17:04 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/docs/video-studio-canvas` → `refs/heads/docs/video-studio-canvas` (new branch, last 20 commits)

**Commits:**

- `2374580` docs(video-studio): document canvas tab + video-node play button — marx
- `f73f77a` feat(video-studio): unified canvas core + 手动 pin 路由 (#58) — nbswgn100k-boop
- `bdf13af` Merge pull request #56 from swgn100k/feat/video-canvas-tab — nbswgn100k-boop
- `d27ca0f` chore(video-studio): sync PR branch to current source before merge — marx
- `b1e0cf1` feat(video-studio): canvas persistence (P3) + character & concat nodes (P4) — marx
- `9e3c0df` feat(video-studio): headless canvas Agent API + daily budget cap — marx
- `76d6b5e` feat(video-studio): add node-canvas tab with live MCP generation — marx
- `6bd7e5e` Merge pull request #54 from swgn100k/chore/workstations-skills-board-hardening-20260530 — nbswgn100k-boop
- `406d008` chore(workstations): migrate eslint to flat-config-only — marx
- `a81de86` fix(poster-studio-web): correct Studio.tsx kind reference — marx
- `21e73bd` chore(skills): align versions licenses and board metadata — marx
- `f1a89f1` fix(workstations): align ports and harden setup docs — marx
- `4ad1697` chore(skills-board): make port registry checks authoritative — marx
- `fd7daee` Governance cleanup batch · 2026-05-30 (Codex audit execution) (#45) — nbswgn100k-boop
- `3509907` fix(transmodal-workstation): open-folder 注释 VAULT_PATH → VAULT_ROOT — marx
- `1050777` feat(transmodal-workstation): 双向 merge v0.2 — 多工作台启动器 ↔ star 媒体功能 — marx
- `1a48e2b` feat(银河遗纪): 六派系图标补单色+徽章定稿(18图) — marx
- `c5c55ff` feat(transmodal-workstation): 代码块加 Claude 式一键复制按钮 — marx
- `af45d9e` chore(skill进化): 4 提案标记已通过 + 起草落地确认 — marx
- `d5a7e60` docs(gitignore): 注释「8 人团队」改为「全员」避免人数过时 — marx

---

## 2026-05-31 18:43:01 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/marx/wip-20260531` → `refs/heads/marx/wip-20260531` (new branch, last 20 commits)

**Commits:**

- `1e1a966` docs(vault-delta-audit): 标记 v0.3 Backlink 相 = 实跑验证通过 — marx
- `76d6943` chore(rename-verify): 移除 throwaway 夹具——v0.3 Backlink 相已实跑验证通过 — marx
- `58f61be` test(rename-verify): 临时夹具——验证 vault-delta-audit v0.3 Backlink 相 — marx
- `6cdd0aa` chore(drafts): 收尾前 wip 落定（自由区草稿 + 会话元数据） — marx
- `29f882d` vault backup: 2026-05-31 17:30:15 — marx
- `f3bbc8b` docs(copywriting-canvas): schema §4/§9 对齐 producedAt 确定性派生（非墙钟） — marx
- `63694cd` docs(handoff): 整夜工作交接 + 分支解缠指引 — marx
- `d0a4b23` vault backup: 2026-05-31 13:59:15 — marx
- `e07b776` docs(vault-delta-audit): 走查报告 + v0.3 落修记录 — marx
- `cdfa9b6` feat(vault-delta-audit): v0.3 rename 反链兜底 + 走查修复 — marx
- `be554d6` feat(video-studio): unified canvas core + manual pin (batch-2/3) — marx
- `4ad322a` feat(video-studio): harden media-bridge + canvas mirror provenance — marx
- `82ef49c` docs(governance): 草案状态对齐——patch 已应用(6770a1a)，仅剩 push 开 PR — marx
- `5fb4867` docs(governance): 起草 .claude/workflows/ 治理规则 PR 草案 — marx
- `6770a1a` docs(governance): 明确 .claude/workflows/ 写权限等级等同 .claude/skills/ — marx
- `137b77f` chore(video-studio): suppress 3 lint advisories in CanvasTab (canvas now committed) — marx
- `5b6c7aa` feat(video-studio): canvas persistence (P3) + character & concat nodes (P4) — marx
- `fcb53b5` feat(video-studio): headless canvas Agent API + daily budget cap — marx
- `064d2d8` chore(studios): suppress 5 accepted set-state-in-effect advisories — marx
- `ac309f5` feat(video-studio): add node-canvas tab with live MCP generation — marx

---

## 2026-06-01 00:46:12 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `6d57562` docs(工作技能沉淀): 交付清单 §6 改记按 marx 指示推送 — marx
- `d91b5ae` docs(工作技能沉淀): 交付清单补记 git/push 实际结果 — marx
- `0ab1c02` docs(工作技能沉淀): 媒体生成域落地 + 改名 手艺填报→工作技能沉淀 — marx
- `7f5da2e` docs(手艺填报): 全员手艺填报 campaign 脚手架(SOP+模板+看板+话术) — marx
- `387b278` Merge remote-tracking branch 'origin/main' — marx
- `66ac0c1` vault backup: 2026-05-31 21:42:58 — marx
- `b2b2e96` chore(drafts): 归位 governance 缠绕分支全部自由区工作到 main（收尾） — marx
- `9647919` docs(canvas): 文案画布 P0 实现保真走查（补语义 message） — marx
- `719f09d` docs(vault-delta-audit): 走查报告 + v0.3 落修记录 — marx
- `18a5a15` feat(vault-delta-audit): v0.3 rename 反链兜底 + 走查修复 — marx
- `6046f68` merge: reconcile origin/main into main (-s ours) — marx
- `137b77f` chore(video-studio): suppress 3 lint advisories in CanvasTab (canvas now committed) — marx
- `5b6c7aa` feat(video-studio): canvas persistence (P3) + character & concat nodes (P4) — marx
- `fcb53b5` feat(video-studio): headless canvas Agent API + daily budget cap — marx
- `064d2d8` chore(studios): suppress 5 accepted set-state-in-effect advisories — marx
- `ac309f5` feat(video-studio): add node-canvas tab with live MCP generation — marx
- `b21777d` comfyui-mcp: prefix tool names with comfyui_ to avoid generate_image collision — marx
- `e05441e` chore(attachments): consolidate 图片URL.md to one 登记表 + one 预览区 — marx
- `eced825` docs(onboarding): fix 生图生视频 §3 to CLAUDE.md COS-URL flow — marx
- `295d689` chore(studios): clear ESLint dead-code / naming / escaping findings — marx
- `1939c53` fix(video-studio): robust registry marker match (## 预览区 + ## 预览) — marx
- `80c4a0e` comfyui-mcp: rewrite server to FastMCP (real MCP Streamable HTTP) — marx
- `8c6317a` fix(video-studio): surface lost task on 404 poll instead of perpetual spinner — marx
- `f324f77` chore(claudian): 升级 Claudian 插件 2.0.16 → 2.0.18 — marx
- `3fe1510` vault backup: 2026-05-30 18:06:51 — marx
- `788fbd0` feat(transmodal): 主题曲大师 chat 壳 via /s/jingle-master + 多会话支持 — marx
- `079df12` feat(poster-studio-web): TopBar 加 + 新会话 / 清空当前 — marx
- `b377a13` feat(video-studio-web): TopBar 加 + 新会话 / 清空当前 — marx
- `e3595bf` feat(skills-frontend): 加 + 新会话按钮 + 引入 conv 维度 — marx

**Changes:**

```
 .battle/battle.md                                  |   53 +
 .../source/app/api/generate/route.ts               |    3 -
 .../source/app/components/GalleryDrawer.tsx        |    1 +
 .../source/app/components/MotionTab.tsx            |    1 +
 .../source/app/components/PromptPreview.tsx        |    1 +
 .../source/app/components/Studio.tsx               |   50 +-
 .../source/app/components/TopBar.tsx               |   35 +-
 .../skills/poster-studio-web/source/lib/config.ts  |    1 -
 .claude/skills/skills-frontend/index.html          |   59 +-
 .../source/app/components/ChatView.tsx             |    7 +-
 .../source/lib/workstations.ts                     |    8 +-
 .../skills/video-studio-web/source/lib/canvas.ts   |   34 +-
 .../video-studio-web/source/lib/media-bridge.ts    |   23 +-
 .../video-studio-web/source/lib/workflow-store.ts  |    2 +-
 .../claudian-settings.json.bak-20260530-165934     |   88 +
 .../conv-1780071123069-asjxxx3y6.meta.json         |    2 +-
 .../conv-1780071497943-xqpxlszu9.meta.json         |   18 +-
 .../conv-1780071876492-a8lcw85mt.meta.json         |  297 +-
 .../conv-1780071913248-6tnedoz3k.meta.json         |   17 +-
 .../conv-1780111028283-a34g0r6it.meta.json         |   13 +
 .../conv-1780111042255-w1zuutu3r.meta.json         |   23 +
 .../conv-1780112034967-5snpo8dx2.meta.json         |   23 +
 .../conv-1780112496660-cfe6kf8ku.meta.json         |   23 +
 .../conv-1780115614888-brq5ve2j0.meta.json         | 3118 ++++++++
 .../conv-1780118109288-ofxcpma3g.meta.json         |   23 +
 .../conv-1780123080055-djbizl0x9.meta.json         |   23 +
 .../conv-1780123530852-3kec9ss33.meta.json         |  499 ++
 .../conv-1780133162741-alwmgrafl.meta.json         |   23 +
 .../conv-1780144444790-wnthjupo2.meta.json         |  312 +
 .../conv-1780217362484-i7o6pso9o.meta.json         |   23 +
 .../conv-1780221402806-whiodgv6q.meta.json         |   23 +
 .../conv-1780223040226-b8g0aw1xt.meta.json         | 2196 ++++++
 .obsidian/plugins/claudian/main.js                 | 7455 +++++++++++---------
 .obsidian/plugins/claudian/manifest.json           |    2 +-
 .obsidian/plugins/claudian/styles.css              |   32 +
 00_Team/Onboarding/生图生视频-Claudian接入.md      |    6 +-
 .../marx/.video-studio/budget/2026-05-30.json      |   19 +
 .../marx/.video-studio/budget/2026-05-31.json      |   31 +
 20_Members/marx/.video-studio/gallery.jsonl        |    8 +
 .../marx/.video-studio/workflows/赛博雨夜分镜.json |   45 +
 20_Members/marx/Claudian-apiyi-兜底切换备忘.md     |   93 +
 .../Drafts/2026-05-30-obsidian-vault-battle-bus.md |  369 +
 .../AI-Film-Ops-post16-sidecar-v0-20260530.md      |  218 +
 ...lm-Ops-post16-sidecar-v0.2-实现细则-20260530.md |  247 +
 .../CLAUDE-md-workflows治理规则-PR草案-20260530.md |   86 +
 .../Claude-Dynamic-Workflows-辩论-20260530.md      |  136 +
 ...aude-GPT-worktree与AI电影全流程辩论-20260530.md |  334 +
 20_Members/marx/Drafts/Vault自动审查/.state.json   |   14 +
 ...obsidian-md-to-revealjs-mermaid竞态-20260531.md |  109 +
 .../marx/Drafts/[提案]AI味检测门与eval-20260530.md |  111 +
 ...entity_scan是否并入ip-canon-lint-决策-20260531.md |   65 +
 .../Drafts/[提案]作家风格大师-量化升级-20260530.md |  115 +
 .../marx/Drafts/[提案]实体出现扫描器-20260530.md   |   96 +
 .../[提案]故事state连续性快照模板-20260530.md      |  102 +
 .../2026-05-30-obsidian-vault-battle-review.html   |  325 +
 .../marx/Drafts/_battle-bus-review-out/style.css   |  511 ++
 20_Members/marx/Drafts/_测试流程说明-20260531.md   |   54 +
 .../marx/Drafts/ai_slop_gate-test/neg-干净.md      |    1 +
 .../marx/Drafts/ai_slop_gate-test/pos-堆砌.md      |    1 +
 .../marx/Drafts/ai_slop_gate-test/pos-翻译腔.md    |    1 +
 .../杀手锏四-AI味门实测findings-20260531.md        |   74 +
 20_Members/marx/Drafts/ai_slop_gate.py             |  206 +
 20_Members/marx/Drafts/comfyui-mcp-mvp/README.md   |  148 +
 .../Drafts/comfyui-mcp-mvp/client/mcp.json.snippet |   13 +
 .../Drafts/comfyui-mcp-mvp/docs/角色卡填写指南.md  |  165 +
 .../marx/Drafts/comfyui-mcp-mvp/docs/部署指南.md   |  278 +
 .../comfyui-mcp-mvp/server/comfyui_client.py       |   89 +
 .../Drafts/comfyui-mcp-mvp/server/comfyui_mcp.py   |  336 +
 .../comfyui-mcp-mvp/server/config.example.yaml     |   60 +
 .../Drafts/comfyui-mcp-mvp/server/cos_uploader.py  |   75 +
 .../Drafts/comfyui-mcp-mvp/server/requirements.txt |    6 +
 .../marx/Drafts/comfyui-mcp-mvp/server/run.py      |   36 +
 .../Drafts/comfyui-mcp-mvp/server/worker_pool.py   |  186 +
 .../comfyui-mcp-mvp/server/workflow_builder.py     |  358 +
 .../comfyui-mcp-mvp/templates/character_card.md    |   68 +
 .../comfyui-mcp-mvp/templates/lora_metadata.md     |   66 +
 .../Drafts/comfyui-mcp-mvp/templates/scene_card.md |   73 +
 .../comfyui-mcp-mvp/workers/install_comfyui.py     |  286 +
 .../workers/required_custom_nodes.txt              |   14 +
 .../workers/start_worker_service.md                |  111 +
 .../marx/Drafts/copywriting-canvas/README.md       |  181 +
 .../marx/Drafts/copywriting-canvas/p0-test-plan.md |  248 +
 .../marx/Drafts/copywriting-canvas/prototype.html  |  953 +++
 .../Drafts/copywriting-canvas/sample-export.canvas |  166 +
 .../Drafts/copywriting-canvas/sample-layout.json   |   49 +
 .../Drafts/copywriting-canvas/sample-workflow.json |  288 +
 .../marx/Drafts/copywriting-canvas/schema.md       |  398 ++
 .../Q3实测findings-充电宝-20260531.md              |   69 +
 .../充电宝-entities/AirPods Max 男.md              |    4 +
 .../entity_scan-test/充电宝-entities/充电宝.md     |    4 +
 .../entity_scan-test/充电宝-entities/林雯.md       |    5 +
 .../充电宝-entities/浅粉色西装姑娘.md              |    4 +
 .../entity_scan-test/充电宝-entities/父母.md       |    4 +
 .../entity_scan-test/充电宝-entities/男友.md       |    4 +
 .../entity_scan-test/充电宝-entities/老周.md       |    4 +
 .../entity_scan-test/充电宝-entities/老板.md       |    4 +
 .../entity_scan-test/充电宝-entities/老钱风男.md   |    4 +
 .../entity_scan-test/充电宝-entities/闺蜜.md       |    4 +
 .../entity_scan-test/充电宝-prose/充电宝小说.md    |  789 +++
 .../Drafts/entity_scan-test/充电宝-出现报告.md     |   81 +
 .../跑鞋-canon试点/_README试点说明.md              |   52 +
 .../Drafts/entity_scan-test/跑鞋-canon试点/医生.md |    9 +
 .../Drafts/entity_scan-test/跑鞋-canon试点/导师.md |    9 +
 .../Drafts/entity_scan-test/跑鞋-canon试点/师妹.md |   13 +
 .../Drafts/entity_scan-test/跑鞋-canon试点/林晓.md |   14 +
 .../Drafts/entity_scan-test/跑鞋-canon试点/父亲.md |   12 +
 .../Drafts/entity_scan-test/跑鞋-canon试点/跑鞋.md |    9 +
 .../Drafts/entity_scan-test/跑鞋-prose/跑鞋小说.md |  634 ++
 .../marx/Drafts/entity_scan-test/跑鞋-出现报告.md  |   55 +
 20_Members/marx/Drafts/entity_scan.py              |  340 +
 20_Members/marx/Drafts/run_tests.py                |  321 +
 .../Drafts/style_linter-test/style-card-跑鞋.txt   |    8 +
 .../杀手锏一-style_linter实测findings-20260531.md  |   60 +
 .../marx/Drafts/style_linter-test/翻译腔样例.md    |    1 +
 20_Members/marx/Drafts/style_linter.py             |  243 +
 .../marx/Drafts/vault-delta-audit-报告-20260530.md |   60 +
 .../Drafts/vault-delta-audit-试点设计-20260530.md  |  106 +
 .../marx/Drafts/vault-delta-audit-走查-20260530.md |   58 +
 .../vault数据外泄威胁模型与成员离场SOP-20260530.md |  132 +
 .../全员工作技能沉淀汇总-SOP-草稿-20260531.md      |  144 +
 .../Drafts/多机vault协作SOP-20260530/README.md     |  285 +
 .../canon-guard-pre-commit.py                      |   83 +
 .../marx/Drafts/媒体体系-修复提案-20260530.md      |   74 +
 .../媒体生产落盘制度/云端出图模型脾气手册-模板.md  |   77 +
 .../Drafts/媒体生产落盘制度/媒体工作日志-模板.md   |   51 +
 .../媒体生产落盘制度/本地出图产线-Runbook-模板.md  |   76 +
 .../媒体技巧卡片-图片-模板.md                      |   71 +
 .../媒体技巧卡片-视频-模板.md                      |   71 +
 .../Drafts/工作技能沉淀-交付与推行清单-20260531.md |   59 +
 .../Drafts/工作技能沉淀-发起话术-草稿-20260531.md  |   45 +
 .../Drafts/工作技能沉淀-汇总看板-草稿-20260531.md  |  101 +
 .../工作技能沉淀卡-模板-草稿-20260531.md.template  |   66 +
 .../提案-CLAUDE瘦身与lessons路径修正-20260531.md   |  171 +
 .../marx/Drafts/提案-lessons落点决策树-20260531.md |  154 +
 20_Members/marx/Drafts/整夜工作交接-20260531.md    |   84 +
 .../marx/Drafts/本地AI集群-启动前归档-20260530.md  |  521 ++
 20_Members/marx/Drafts/概念设计画布-第2轮走查.md   |  122 +
 .../Drafts/概念设计画布-辩论与评审-20260530.md     |  190 +
 .../P1-codex-review-hook/proposal.md               |   28 +-
 .../P2-governance-signature/CLAUDE.md.diff         |   88 +-
 .../P2-governance-signature/proposal.md            |  206 +-
 .../marx/Drafts/治理升级-P1P2-20260530/README.md   |   28 +
 .../Drafts/治理升级-P1P2-20260530/落地操作清单.md  |  126 +-
 20_Members/marx/Drafts/画布原型走查-20260531.md    |   58 +
 20_Members/marx/Drafts/视频画布-产品化proposal.md  |  227 +
 .../Drafts/视频画布-统一核与加固-patch-20260530.md |  967 +++
 ...�纪-Logo库-§4b-无派系四政体徽-增补草稿-20260530.md |  122 +
 ...��-名词索引-§VIII-无派系徽备注-增补草稿-20260530.md |   69 +
 .../marx/attachments/concept-designer-log.md       |   37 +
 20_Members/marx/attachments/图片URL.md             |   45 +-
 20_Members/marx/attachments/视频URL.md             |    5 +
 20_Members/marx/claudian-apiyi-fallback/README.md  |   92 +
 .../claude-apiyi-fallback.py                       |  206 +
 .../marx/prototypes/concept-canvas-prototype.html  |  635 ++
 .../marx/prototypes/vault-delta-audit.workflow.js  |  289 +
 .../marx/prototypes/video-canvas-prototype.html    |  581 ++
 20_Members/marx/push-log.md                        |  274 +
 20_Members/marx/scripts/run_video_workflow.py      |   87 +
 20_Members/marx/video-canvas-agent-api.md          |   81 +
 20_Members/marx/video-canvas/赛博雨夜分镜.canvas   |   10 +
 ...长篇小说AI工具-团队演示稿-20260530.reveal.js.html |  779 ++
 .../marx/中文长篇小说AI工具-图示方案-20260530.md   |  305 +
 .../marx/中文长篇小说AI工具-演示稿源-20260530.md   |  309 +
 ...�文长篇小说AI工具横评与vault融合方案-20260530.md |  238 +
 20_Members/marx/银河遗纪-无派系四政体徽-定调.md    |  306 +
 165 files changed, 30493 insertions(+), 3805 deletions(-)
```

---

## 2026-06-01 04:59:05 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `9afbaec` vault backup: 2026-06-01 03:10:01 — marx

**Changes:**

```
 .battle/battle.md                                  |  170 ++-
 .../conv-1780221402806-whiodgv6q.meta.json         |    2 +-
 .../conv-1780223040226-b8g0aw1xt.meta.json         |    2 +-
 .../conv-1780236450903-osz0idcgn.meta.json         |   23 +
 .../conv-1780236872411-541v369zk.meta.json         | 1227 ++++++++++++++++++++
 .../conv-1780236983765-2zzitaufd.meta.json         |   23 +
 .../marx/Drafts/P0-purge-candidates-20260531.txt   |  159 +++
 .../marx/Drafts/P0-仓库瘦身执行runbook-20260531.md |   65 ++
 20_Members/marx/Drafts/Vault自动审查/.state.json   |    4 +
 .../marx/Drafts/battle裁决-落地提案-20260531.md    |  104 ++
 20_Members/marx/Drafts/build_vault_skeleton.py     |  152 +++
 .../Drafts/chat-passthrough/chat_passthrough.py    |  116 ++
 20_Members/marx/push-log.md                        |  210 ++++
 13 files changed, 2248 insertions(+), 9 deletions(-)
```

---

## 2026-06-01 08:39:11 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `c067c4e` vault backup: 2026-06-01 06:10:03 — marx

**Changes:**

```
 20_Members/marx/push-log.md | 30 ++++++++++++++++++++++++++++++
 1 file changed, 30 insertions(+)
```

---

## 2026-06-01 11:43:40 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `8711a4c` vault backup: 2026-06-01 09:50:07 — marx

**Changes:**

```
 .../conv-1780236872411-541v369zk.meta.json         |  14 +--
 .../conv-1780274503127-1o3dt0uir.meta.json         |  22 ++++
 .../conv-1780274729094-ltaj17ven.meta.json         |  22 ++++
 .../conv-1780274761488-zudwo7ev0.meta.json         |  22 ++++
 .../conv-1780274872883-lhw004sbr.meta.json         |  23 ++++
 .../conv-1780275018151-ccr8c6g5z.meta.json         |  23 ++++
 .../conv-1780275154758-v2zsxcb7q.meta.json         |  23 ++++
 .../marx/.video-studio/budget/2026-06-01.json      |  13 ++
 20_Members/marx/.video-studio/gallery.jsonl        |   1 +
 20_Members/marx/push-log.md                        |  18 +++
 .../AI Digest/2026-06-01 AI Builders Digest.md     | 133 +++++++++++++++++++++
 ...ude_managed_agents-新增-dreaming-outcomes-与多.md |  44 +++++++
 ...��物_oriol_vinyals-谈世界模型-rl-的下一个领域.md |  53 ++++++++
 ...levie-ai-在创造岗位-而不只是省成本-ai-products.md |  31 +++++
 ...er-380-亿-token-与-56-小时的最长任务-ai-agents.md |  39 ++++++
 ...最好的产品-以及-ai-gateway-花费上限-ai-products.md |  32 +++++
 ...inberger-让-agent-跑得更久是一种技能-ai-agents.md |  34 ++++++
 ...ng-边玩边学-与两家实验室的内容气质-ai-products.md |  35 ++++++
 ...�_cursor-的-auto-review-让新手更易上手-ai-agents.md |  31 +++++
 ...tiaux-gpt-5-5-版本策略与五百万用户-ai-products.md |  34 ++++++
 ...��型_claude_opus_4-8-不再使用破折号-ai-products.md |  31 +++++
 Inbox/AI Digest/_Dashboard.md                      |  13 +-
 22 files changed, 678 insertions(+), 13 deletions(-)
```

---

## 2026-06-01 12:11:17 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `65e4180` feat(工作技能沉淀-工作台): 加文案/视觉/图片/视频四岗填报页 — marx

**Changes:**

```
 20_Members/marx/工作技能沉淀-工作台/server.py | 1056 +++++++++++++++++++++++++
 1 file changed, 1056 insertions(+)
```

---

## 2026-06-01 13:39:13 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `d2cf369` docs(工作技能沉淀): 推行清单v0.2 + 全员填报MVP路径 — marx
- `7f0ee1c` docs(成本): 新增火山引擎5月消费异常排查笔记 — marx

**Changes:**

```
 .../Drafts/工作技能沉淀-交付与推行清单-20260531.md |   3 +-
 .../Drafts/工作技能沉淀-交付与推行清单-20260601.md |  93 ++++++++++++++
 20_Members/marx/火山引擎消费排查-2026-05.md        | 142 +++++++++++++++++++++
 3 files changed, 237 insertions(+), 1 deletion(-)
```

---

## 2026-06-01 17:43:45 CST

- **remote**: `origin` (https://github.com/swgn100k/company-brain.git)
- **ref**: `refs/heads/main` → `refs/heads/main`

**Commits:**

- `6b0ad89` vault backup: 2026-06-01 16:38:33 — marx

**Changes:**

```
 .../conv-1780274872883-lhw004sbr.meta.json         |   2 +-
 .../conv-1780275018151-ccr8c6g5z.meta.json         |  12 +-
 .../conv-1780275154758-v2zsxcb7q.meta.json         |  12 +-
 .../conv-1780285133817-gw16vd4nz.meta.json         | 387 ++++++++++++++++
 .../conv-1780287050441-s93ks6buj.meta.json         | 507 +++++++++++++++++++++
 .../conv-1780288456825-ot1v5nveb.meta.json         |  23 +
 .../conv-1780294721752-x1k86n3so.meta.json         |  23 +
 .../conv-1780296892729-uep351rdr.meta.json         |  23 +
 .../Drafts/工作技能沉淀-发起话术-草稿-20260531.md  |  24 +-
 .../火山API调用整体优化-整改方案-20260601.md       | 247 ++++++++++
 20_Members/marx/Drafts/火山API防护/quota.db        | Bin 0 -> 12288 bytes
 20_Members/marx/Drafts/火山API防护/quota.py        | 330 ++++++++++++++
 20_Members/marx/push-log.md                        |  78 ++++
 20_Members/marx/skills-board/PORT-REGISTRY.md      |   1 +
 20_Members/marx/工作技能沉淀-工作台/README.md      |  58 +++
 15 files changed, 1703 insertions(+), 24 deletions(-)
```

---
