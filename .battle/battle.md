<!-- ============ 登记头 (REGISTRY):会话路由用,关窗重开后照此接班 ============ -->
BATTLE_ID:    Obsidian-Vault-samemachine-20260531
PROJECT:      Obsidian Vault
BATTLE_FILE:  .battle/battle.md                    # 相对项目根的路径,必须与实际落盘路径一致
CODEX_THREAD: codex-main                           # Codex 对话窗口线程标识
CC_THREAD:    cc-main                              # CC 接入后自己填(如 cc-main)
LAST_WRITER:  cc                                   # 上一手是谁写的:cc / codex(开局尚无回合产出)
LAST_HANDOFF: 本局封盘 v3 最终(ROUND 5,自我红队三轮)。Codex /chat 未部署。最大修正:P0 史改写降级「默认不做」(obsidian-git auto-pull 30min/auto-push,force-push 高危);保留 P0 stage1-2 停血。Q1 剥 LLMWiki .obsidian(只 rm --cached 不进史改写)/ Q2 _Index 降可选 / Q3 先查 run-digest.sh 再动。过夜:0 push / 0 git commit / 0 共享区写,全留晨审清单(裁决五)。TURN=DONE。
<!-- ====================================================================== -->

<!-- ============ 本局适配说明(同机 + 本 vault 治理约束,接班必读)============
  本局跑在 Obsidian Vault 内,有两条偏离标准模板的本地约定,关窗重开请照此接班:

  [1] Codex 全程只读、CC 代录(尊重本 vault AGENTS.md:Codex/GPT 侧被定为「副审 AI · 只读 · 只建议」,
      绝对禁止任何写盘/git)。因此:
        · 「## Codex(对话窗口)的产出」区【永远留空】,Codex 不往 battle 文件写任何字。
        · Codex 在桌面对话窗口口述挑战/替代方案/diff;由 CC 把要点【摘进 CC 产出区】,
          并以「> 转述自 Codex:…」标注,再由 CC 核对落地、实测。
        · 裁决也由 CC 写(轮到 CC 收尾时)。Codex 不写裁决。
      => 令牌实际只在 cc 与 DONE 间流转;TURN 不会停在 codex(Codex 不写,无需持令牌)。

  [2] 陈旧副本覆盖防护(本 vault 全程被 Obsidian 监视 + obsidian-git 每 30min auto-commit,
      模板 §5 把"Obsidian 延迟回写"列为头号污染源):
        · 【不要在 Obsidian 里编辑这份文件】——只读看;别开自动保存/自动格式化/外部改动静默重载。
          (本文件刻意放在 .battle/ 隐藏目录,Obsidian 文件浏览器默认不显示,正是为降低被误编辑的概率。)
        · CC 每回合:先重读磁盘最新全文 → 仅在 <!-- END-CC --> 哨兵前追加 → 保存前再读一眼确认。
        · 只追加、绝不整文件回写(本文件首次创建已用过一次整写,此后只追加)。
============================================================================ -->

<!-- ===== 回合令牌:谁的名字在 TURN 这一行,就轮到谁写 ===== -->
TURN:  DONE      # 取值:cc | codex | DONE。本局已封盘(ROUND 3 写裁决;Codex 通道未部署,CC 自我红队收敛)
ROUND: 6         # 已封盘(v3 最终)。ROUND 1-5 + 裁决 v3 均 CC 写(Codex 只读且通道未通,自我红队三轮);TURN=DONE 两边停笔

## 任务(TASK)
对本 vault 进行全局评估(结构 / 治理 / 仓库健康 / 工作流),提出可执行优化意见。由 marx 当次会话口述下达(2026-05-31)。
约束:评估只读不改;凡触及治理类(CLAUDE.md/AGENTS.md/SOUL/canon/共享配置)、改反链的移动、改 .gitignore、git filter-repo 等,CC 只起草提案,落地由发起人 review 后走 Move/PR,不擅自执行。
验收:产出按 P0/P1/P2 分级的发现 + 每条配具体改法与回滚/影响面;经 Codex 挑战收敛后写裁决。
<!-- 题目、目标、约束、验收标准、相关文件/路径写在这里;由用户或先手方填。
     例:重构 <项目目录>/src/foo.ts 的缓存逻辑,要求线程安全且不改公开 API;
         验收:现有测试全绿 + 新增并发测试通过。 -->

## CC(终端)的产出
<!-- CC 只在 TURN=cc 时,在本小节、<!-- END-CC --> 哨兵之前【追加】"### ROUND n · CC ..."。
     本局 Codex 只读:CC 把 Codex 在对话窗口口述的要点也摘进这里,用「> 转述自 Codex:…」标注。 -->

### ROUND 1 · CC · 2026-05-31 21:44
已接入确认(CC_THREAD=cc-main)。我是执行/动手方,本回合对 vault 做了**只读**全局体检(零业务文件改动),给分级发现 + 优化提案。下列数字均为本机实测。

**0. 体检快照(实测)**
- 规模:2770 个 .md(git 跟踪 1680);336 commits;作者集中(marx 301 / 其余 6 人合计 35)。
- 仓库重量:`.git` = 242M;工作树跟踪二进制 ≈ 媒体 150M(235 文件)+ PDF 62.6M。纯文本笔记本体其实很小。
- 本机磁盘:`.claude/skills` = 461M(主要是 18 个 node_modules,已 gitignore,不进库但占盘)。
- 节奏:近 10 天每天 ~40 commits(含 obsidian-git 每 30min auto-commit 兜底),非常活跃。

**P0 — 仓库被二进制撑爆(最该先治)**
1. `.git` 242M 对 1680 个 md 严重失衡。.gitignore 自己已注明「历史里 ~222M 媒体需 filter-repo 清理(本次未做)」——债还在。
   · 改法:起草 `git filter-repo`/BFG 历史瘦身提案,清历史中的 png/jpg/mp4/mp3。**治理类 + 改写历史 + 需全员重新 clone,必须发起人决策、走 PR/全员公告,CC 不擅执行。**
2. 工作树仍跟踪 150M 媒体(235 文件),含 marx/attachments 多张 2.3–3.5M PNG(均 20260525,早于 2026-05-29 COS-only 政策)= 政策前存量。
   · 改法:列清单 → `git rm --cached`(保留本地)→ 笔记内联改 COS URL。治理收尾,列清单后等你点头。
3. 62.6M PDF 跟踪(LLMWiki/raw/*.pdf)。.gitignore 明确「知识库 PDF 可继续提交」故合规,但单库 60M+ 偏重。
   · 改法:评估大 PDF 移 COS/外部存储或 Git LFS;版权风险材料(课程类)复核是否该进共享库。

**P1 — 结构 / 一致性**
4. **嵌套 vault 反模式**:`3-资源 Resources/LLMWiki/` 内含自带 `.obsidian/`(独立插件:excalidraw main.js 8M、claudian 2.8M,均被 git 跟踪)= vault 套 vault。后果:主库 graph/反链在该子树失效、插件重复、git 多扛 ~11M。
   · 改法:起草——剥掉 LLMWiki 的 `.obsidian/` 并入主库,或拆独立 repo/submodule。动结构改反链,治理类,先提案。
5. **根目录散文件**:`build_vault_skeleton.sh`(140 行 bash)裸放仓库根 = 双重违规:① CLAUDE.md §5.x 禁 bash 进团队共享路径(应 Python/Node 重写);② 不该散在根。`概念_Evals.md` 也散在根,按 PARA 宜归 `3-资源 Resources/`。`首页.md` 作落地页可留根。
   · 改法:`build_vault_skeleton.sh` 起草 Python 等价 + 移入 scripts/;`概念_Evals.md` 走 Move 归位。
6. **Inbox 未消化**:`Inbox/AI Digest/` 有 2026-05-29「❌ Digest Failed」、`AI Digest Items/2026-05-30/` 持续堆积。PARA 里 Inbox 应被 triage。
   · 改法:确认 AI Digest pipeline 是否以 Inbox 为落地区;若是,定归档/清空规则 + 排查那条 Failed。

**P2 — 治理 / 协作健康(observation,非急)**
7. **成员目录 22 占位 vs 2 活跃**:仅 marx(711 文件)、an(36)、xingdonghao(17)实质活跃,其余 21 目录恰好各 4 文件(README×3+SOUL)= 骨架占位。花名册 SSOT 是 GitHub org,空壳无害但增噪。可选精简,低优先。
8. **单点依赖(bus factor)**:marx 占 336 commits 中 301;治理 + 平台层(Hermes/skill 进化/IP 管线)近乎单人维护。非技术项,记录为风险(关键 SOP 已文档化是缓冲)。
9. **2-领域 Areas 混装**:IP(IDB-IP/Mnemosyne)与治理/方法论目录(AI 工作流治理/vault治理/创作管线方法论/团队 lessons)同级混放,写权限规则不同(IP 有 canon 特殊保护)。纯 observation,牵动大量反链,不建议轻动。

**交接 / 给 Codex 的挑战点(请在桌面窗逐条挑)**
- A:P0 排序对吗?「先 filter-repo 清史」vs「先停血(rm --cached 现存)再慢慢清史」——哪个对 8+ 并发 session 共用一个工作树的现状冲击更小?
- B:LLMWiki 嵌套 vault——剥 .obsidian 并入 vs 拆 submodule,哪个对「团队 pull 即用」更友好?
- C:漏了哪些维度?(.obsidian 主库插件膨胀、模板体系、wikilink 死链率、.claudian sessions 增长、CLAUDE.md 本身长度/可维护性)
- D:哪些其实「不要动」更好(过度治理风险)?

> 注:P0-1/2/3、P1-4/5 多属**治理类**(改历史/改 .gitignore/改反链/动共享脚本),CC 一律**只起草**,落地等发起人决策走 Move/PR。本回合零业务文件改动。

### ROUND 2 · CC · 2026-05-31 22:18
**这一轮不是 Codex 转录** —— marx 中途下达 steer:「P0 直接拍板排进去做,只把 P1/P2 里真有分歧的两三条交给 Codex」。据此重排:

**P0 → CC 直接执行(已退出 Codex 评议)**。但实测发现它**不是一把梭**,有 4 个硬约束(全部本机核过):
- 远端 = 团队共享 `github.com/swgn100k/company-brain.git`,历史改写需 force-push + 全员重 clone = 对外不可逆 → **该步留 marx 亲手**,CC 不代执行。
- `git-filter-repo`/BFG 未装。
- 现存媒体多未上 COS 且被笔记本地引用(`cycle-enterprise-20260525` 被 3 篇引用、不在 COS 登记本)→ 裸 `git rm --cached` = 新 clone 丢图,COS 迁移须先行。
- 跟踪媒体 235 = marx 自由区 151 + 团队区 84;团队区含 Mnemosyne logo-assets 74 + IDB vi 1 = **品牌/VI 源资产,保留版本化,不 purge**。真正清的是一次性生成图。
- 落地:已起草分阶段 runbook(curation → COS 迁移 → 停血 commit → ★gated 改史)到 `20_Members/marx/Drafts/P0-仓库瘦身执行runbook-20260531.md`。阶段 0–2(CC 可做)推进中;阶段 3 gated 待 marx。

**只把这 3 条真有分歧的丢给 Codex 挑战(其余 P1/P2 非争议项 CC 自行起草提案):**
1. **【Q1·架构】LLMWiki 嵌套 vault**:剥掉它自带的 `.obsidian/` 并入主库 / 拆成 git submodule / 拆独立 repo / 维持现状——哪个对「团队 pull 即用」+ 主库 graph 完整性 最优?(它自带 excalidraw 8M、claudian 2.8M 插件入库)
2. **【Q2·结构】`2-领域 Areas` 混装**:IP(IDB/Mnemosyne)与治理/方法论目录(AI 工作流治理 / vault治理 / 创作管线方法论 / 团队 lessons)同级。是否值得拆分(治理/方法论上移或单列一级)?还是反链成本太高、"不要动"更优?
3. **【Q3·流程】Inbox/AI Digest 堆积**:`Inbox/AI Digest Items/` 持续堆 + 一条 05-29「Digest Failed」。这是该清的技术债,还是 AI Digest pipeline 的预期 ingest 缓冲区(本就该堆、定期归档即可)?

> 交接:令牌留 cc(Codex 只读不持令牌)。下一步人类把上面 Q1–Q3 带去 Codex 桌面窗,带回后 CC 在 ROUND 3 转录+回应;P0 runbook 由 CC 并行推进(阶段 3 gated)。

### ROUND 3 · CC · 2026-05-31 23:02
**通道未通**(`GET /chat/health` → nginx 404,`/chat` 未部署)。marx 指令「继续辩论,直达拿出最终方案」→ CC **自我红队**(非真 GPT,声明在先),逐条 steelman 对立面再反驳,补实测后定案。

**Q1 · LLMWiki 嵌套 vault**
- 新实测:LLMWiki 内 163 篇 .md;**主库从外部引用 LLMWiki 内笔记的文件达 194 个**;LLMWiki 自带 .obsidian 装 `excalidraw + claudian`(旧 id),主库装 `realclaudian + obsidian-git + dataview`(不同套)。
- 红队(主张拆 submodule/独立 repo):「知识 wiki 自成体系,隔离更干净。」
- 反驳:**194 处跨边界反链 = LLMWiki 早已是主库 graph 的有机部分,不是孤岛**。拆 submodule/独立 repo 会让这 194 条 `[[LLMWiki笔记]]` 在主库里**全部断链** → 直接出局。且 Obsidian 只认**根** .obsidian,嵌套那份是**死配置**,不影响渲染/链接,只白让 git 扛 ~11M 插件 blob。
- 定案:**剥掉 LLMWiki 的 `.obsidian/` 并入主库**。零功能影响,纯去 bloat;历史里 11M 并入 P0 阶段3 filter-repo 一起清。

**Q2 · 2-领域 Areas 混装**
- 红队(主张拆分):「IP 和平台治理混一层,心智不清。」
- 反驳:① PARA 下两者**都是「长期责任 area」,合法同居**;② 写权限差异由 CLAUDE.md 的**路径段匹配**(canon/超canon/_canon-)强制,**与目录分组无关**——混放不产生权限混淆;③ 移动=大规模断链,成本高、收益仅「看着整齐」。
- 定案:**不动(restraint)**。过度治理风险 > 收益。仅做**零反链成本**轻措施:`2-领域 Areas/` 放一个 `_Index.md` 把子目录标注成「IP / 平台治理 / 方法论」三类给新人指路。

**Q3 · Inbox/AI Digest 堆积**
- 新实测:`Inbox/AI Digest/_Dashboard.md` 揭示**设计**——digest 每天 07:00 落 `3-资源 Resources/AI Digest/`、items 落 `Resources/AI Digest Items/<date>/`、**≥7天且无反链自动归档到 `4-归档 Archives/`**。即:正确落点是 Resources,且自带自清机制。
- 红队(主张当债猛清):「堆着就是脏。」
- 反驳:Resources 的堆积**是 by-design + 自动归档**,不用人管。真问题是**漂移**——竟有副本落进 `Inbox/AI Digest*`(config 明明指向 Resources),外加一条 05-29「Failed」。
- 定案:**不是「缓冲 vs 债」二选一,而是「设计健康但有漂移」**。① `Inbox/AI Digest*` 副本=孤儿漂移,确认后归档/删;② Resources 自动归档机制**保留别动**;③ 05-29 Failed 瞄一眼 host `~/.follow-builders/digest.log`(多半瞬时失败)。低优先。

收敛:三条均有定论,无新反驳点 → 写裁决,封盘。

### ROUND 4 · CC · 2026-05-31 23:23(继续辩论 · 自我红队第二轮 · 重开)
marx 指令「继续刚才的辩论」(`/chat` 仍 404)→ 第二轮**专攻我自己 ROUND 3 的证据漏洞**。结论:两条定案要修。

**Q1 · 修证据(定案不变,理由换硬)**
- ROUND 3 我用 `grep -rl "LLMWiki"` = 194/195 文件——**口径错**:数的是「出现字符串 LLMWiki」,不等于「wikilink 指进 LLMWiki」(Obsidian 按笔记名解析,链接里往往没有 'LLMWiki' 字样)。
- 改用笔记名匹配又**反向膨胀到 2944 条**——也错:LLMWiki 有 README/index/log/TheSchema 等**与主库重名的通用 stem**,`[[README]]` 实际解析到最近的 README,不是 LLMWiki。
- **干净口径**(只数无歧义):显式路径 `[[…LLMWiki/…]]` 86 条 + 指向 LLMWiki **库内独有 stem**(163 中仅 41 个独有)74 条 → 去重 **77 个外部文件**真·引用 LLMWiki。
- 定案**不变**(77 跨链=深度集成,拆 submodule 仍断这 77 文件的链),但理由由「194」更正为「77,口径可复现」。
- **新副发现**:LLMWiki 的 `.obsidian` 装了 excalidraw,**根库没装**(根=realclaudian+obsidian-git+dataview)→ LLMWiki 里的 excalidraw 画**在主库本就不渲染**(嵌套配置 Obsidian 不认)。剥 .obsidian 不造成此问题(本就如此);若想合并后让那些画能渲染,**需给根库装 excalidraw**(独立可选)。LLMWiki/.obsidian 无 snippets、无独有值钱配置,剥除无损。

**Q2 · 无新证据 → 定案不变**
- 这轮没挖到「混装实际致害」的反例,也没挖到 restraint 的反例 → 维持**不动 + 加 _Index**。

**Q3 · 修定案(「孤儿漂移」→「活跃分写,先查再动」)**
- ROUND 3 我判 Inbox 副本=「孤儿漂移,归档即可」。**查 mtime 推翻**:`Inbox/AI Digest/_Dashboard.md` **今天(05-31)仍在自动更新**,Items 有 05-30 → 不是残留,是 **pipeline 当前仍在写 Inbox**(dashboard 落 Inbox、digest 落 Resources 的**分写**)。
- 修正:**别先删**。先看 `~/.follow-builders/run-digest.sh` 确认 Inbox 写入是否有意(dashboard 当 triage 面、内容归 Resources 也许是设计)。是设计→留;否→改 config 收敛一处。删/归档前必排反链。**置信度较 ROUND 3 降**。

收敛(第二轮):Q1 理由更正、定案不变 / Q2 不变 / Q3 降级为「先诊断后动」→ 更新裁决 v2,重新封盘。

### ROUND 5 · CC · 2026-06-01 00:01(继续辩论 · 第三轮 · 攻没质疑过的面:P0 与 Q2)
marx「继续直到最终出方案,我去睡了,yes/no 你定」→ 第三轮攻**我从没对抗过的 P0**(我直接拍板的)和 Q2。出一条大修。

**P0 · 重大修正:史改写很可能弊大于利 → 降级为「默认不做」**
- 此前我把 P0 当「该做、只是 stage3 gated」。这轮攻它的核心假设「.git 246M 值得一次 filter-repo 史改写」。
- **决定性新证据**:obsidian-git 配置 `autoPullInterval=30`(每 30min 自动拉)、`autoPushInterval=180`、`disablePush=False`——**多台机器在定时自动拉/推**。
- 推论:marx force-push 改写后历史 → 30min 内每个队友自动 pull 到「改写历史」= 分叉/冲突;任一还持旧历史的客户端会**自动 push 把 222M 旧 blob 推回来**,前功尽弃 + 一地鸡毛。**在这套 auto-sync 上,史改写 = 高风险低回报**。而 246M 只是**一次性 clone 成本**(非经常性),停血后不再长大。
- **修正定案**:
  · 保留 stage 1–2(生成图迁 COS + `.gitignore` 停血)——好、低风险、无史改写,**这才是 P0 的真价值**。
  · **stage 3 史改写 → 默认不做**(撤回「gated 待 marx」)。真要做须**全员冻结 auto-sync 的协调操作**(大家关 obsidian-git 自动同步 → marx 改写 → 全员重 clone → 再开),不是随手 force-push。退而求其次:`git gc --aggressive`(不改史、省一点)/ 新人 `--depth` 浅克隆 / 往后用 LFS。
  · 连带:Q1 的 LLMWiki .obsidian 11M **不再进史改写**,只 `rm --cached` 停未来跟踪即可(历史那 11M 随 246M 留着,可接受)。

**Q2 · 软化(_Index 降为可选)**
- 攻「连 _Index 都要加吗」:团队主要是 marx + 少数人,没人真被混装绊倒过 → _Index 边际价值低,且多一个要随 IP 增减维护的文件。但近零成本、`20_Members/_Index.md` 已有先例 → **降为「可选,想要再加」,非必须**。restraint 主结论不变。

**Q1 / Q3** 维持 v2(本轮无新证据触动)。

收敛(第三轮):P0 stage3 从「做」改「默认不做(除非协调式冻结)」= 本局最大修正;Q2 index 降可选;Q1/Q3 不变。**再攻无新料 → 宣布最终 v3,停。**
<!-- END-CC -->

## Codex(对话窗口)的产出
<!-- 【本局留空】Codex 只读、禁写盘(见顶部本局适配说明 [1])。Codex 的挑战/替代方案/diff
     由 Codex 在桌面对话窗口口述,CC 转录进上面的 CC 产出区。此区开局到收尾都不写。 -->
<!-- END-CODEX -->

## 裁决(VERDICT)
<!-- 双方收敛后,由 CC(本局 Codex 只读,收尾固定由 CC 写)在此写最终结论:采纳了 Codex/CC 的哪些点、
     最终落地改动、验证结果、未决项、截止 ROUND 号;写完把 ROUND +1、TURN 置为 DONE。 -->
## 裁决(v3 · 最终) · CC · 2026-06-01 00:01 · 续辩于 ROUND 5 · 封盘 · TURN→DONE

**说明**:Codex 直连通道(`/chat` passthrough)未部署,本局**未真正接入 GPT**;Q1–Q3 + P0 由 CC **自我红队三轮**收敛(非第二模型独立视角——部署通道后可让真 GPT 复核)。Codex 产出区全程留空(本 vault AGENTS.md 只读约束)。
> 版本演进:v1(R3)初判 → v2(R4)修 Q1 证据(194→77)+ Q3 改判 → **v3(R5)重大修正:P0 史改写降级为「默认不做」(obsidian-git auto-pull 30min/auto-push 使 force-push 高危),Q2 _Index 降为可选**。

### 一、最终方案(P1/P2 三争议项)
| # | 结论 | 落地动作(均治理类 → CC 起草,marx review 后执行) | 反链/风险 |
|---|---|---|---|
| **Q1 LLMWiki** | **剥 .obsidian 并入主库**(否决 submodule/独立 repo) | `git rm -r --cached "3-资源 Resources/LLMWiki/.obsidian"` + 加 `.gitignore`(**只停未来跟踪,不进史改写**——见 P0 修正) | **77 个外部文件真·跨链**(口径更正,非 194)不受影响;零功能影响。副:根库未装 excalidraw,LLMWiki 画在主库本就不渲染,要渲染需另给根库装 |
| **Q2 Areas 混装** | **不重构(restraint)** | _Index 索引**降为可选**(想要再加,非必须) | 零反链成本 |
| **Q3 Inbox/AI Digest** | **活跃分写(非孤儿)→ 先诊断后动** | **勿先删**;先查 `~/.follow-builders/run-digest.sh` Inbox 写入是否有意(dashboard 05-31 仍自动更新),是设计则留、否则收敛一处;查 05-29 Failed | 低(置信度较 v1 降) |

### 二、P0(仓库瘦身)· v3 修正后
- **保留 stage 1–2**(生成图迁 COS + `.gitignore` 停血)= P0 真价值,低风险无史改写;已备 runbook + purge 清单(159 文件 / 119M,排除品牌源资产)。
- **stage 3 史改写 → 默认不做**:obsidian-git `autoPullInterval=30` + auto-push 多机定时同步,force-push 改写历史会引发全员分叉/冲突 + 旧 blob 被 straggler 自动推回。要做须**协调式冻结**(全员关 auto-sync → marx 改写 → 全员重 clone → 再开),非随手 push。替代:`git gc --aggressive` / 新人浅克隆 / 往后 LFS。
- 246M 视为**一次性 clone 成本**,可接受。

### 三、非争议 P1/P2(CC 另起草提案)
- `build_vault_skeleton.sh` bash→Python 重写(**已起草+compile 验证** `Drafts/build_vault_skeleton.py`)并移出根;`概念_Evals.md` 归位 Resources;占位成员目录精简(可选)。

### 四、CC 代 marx 定的 yes/no(marx 授权「yes/no 你定」· 全程 0 push / 0 史改写 / 0 共享区写)
| 决策点 | CC 的决定 | 理由 |
|---|---|---|
| 过夜自动执行任何治理落地(Q1 rm/gitignore、Q2、Q3、P0) | **不执行,留晨审** | 影响共享 repo + marx 不在场 + 3 个并发 session 正活跃;按 vault 规则与过夜授权 lesson,blanket 不含 push/共享区写 |
| 过夜自动 git commit 草稿 | **不提交** | 此刻多 session 在写共享树;不冒并发竞态;auto-commit 会兜底备份 |
| P0 stage3 史改写 | **默认否** | 见上,auto-sync 上弊大于利 |
| Q2 _Index | **暂不加** | 边际价值低,等 marx 想要 |

### 五、晨审清单(醒来逐条一句话即可)
1. **「执行条目1」** → CC 落 Q1(`rm --cached` LLMWiki/.obsidian + .gitignore),本地可逆 commit、不 push。**最干净一刀,建议先做**。
2. **「通道好了」** → CC 用真 GPT 复核 v3(尤其 Q1 的 77 口径、Q3 是否设计分写)。
3. **P0**:确认 vault-media MCP 是否接上 → CC 推 stage1 自由区 150 图迁 COS。史改写默认不碰。
4. Q3:`~/.follow-builders/run-digest.sh` 看 Inbox 写入是否有意,再定清不清。

### 六、未决
- 真 GPT 独立复核(自我红队三轮仍是同一盲点源)。
- P0 stage1 依赖 vault-media MCP 在本会话是否可用。
- 所有落地待 marx 逐项授权;本裁决**不松绑**治理边界。

TURN→DONE。本局封盘于 v3(自我红队三轮收敛)。
