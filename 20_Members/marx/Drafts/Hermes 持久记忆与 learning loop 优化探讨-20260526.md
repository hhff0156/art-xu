---
date: 2026-05-26
type: analysis
tags:
  - hermes-agent
  - memory
  - learning-loop
  - agent-architecture
  - 探讨
related:
  - "[[20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes #17350 修复方案与本机诊断 patch-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes 分层加载 PoC 设计-OpenViking 风格-20260526]]"
status: 草稿 · 探讨
sources:
  - https://github.com/NousResearch/hermes-agent/issues/17350
  - https://vectorize.io/articles/hermes-agent-memory-providers-compared
  - https://nicolasbustamante.com/blog/agent-memory-engineering
  - https://hermes-agent.nousresearch.com/docs/
placeholder_links: true
---

# Hermes 持久记忆 & Learning Loop 优化探讨

> [!info] 上下文
> 这份是 marx 与 AI 在 2026-05-26 探讨"Hermes 的 learning loop 和持久记忆怎么更有效"的整理稿。当前 marx 跑的是 Hermes v0.14.0 + apiyi + claude-sonnet-4-6，**memory 层是裸 SQLite + FTS5 trigram**（没启用任何插件 provider）。

## 一、当前问题诊断

### 1. 你的本机其实已经在「沉默退化态」
- `~/.hermes/config.yaml` 没有 `memory:` 段 = 走默认
- `state.db` 的表只有 `messages` + `messages_fts*`（FTS5 trigram）—— **没有任何向量索引、没有 HRR、没有 graph**
- `~/.hermes/memories/` 是空目录 —— fact store 路径存在但从没被写过
- 这正是 GitHub Issue #17350 描述的「silent degradation」的本机版：**你以为有 learning loop 在跑，实际只有 keyword search**

### 2. Issue #17350 的本质教训
- 现象: numpy 缺失 → HRR 静默回退到 FTS5-only，`retrieval_count=0` 但无任何 WARN
- 代码路径: `plugins/memory/holographic/retrieval.py` 里 `if hrr_weight > 0 and not hrr._HAS_NUMPY: ... hrr_weight = 0.0`
- 这是一类更广泛的反模式: **memory 子系统不应该 "graceful degrade"**——退化结果用户感知不到，但每天都在污染 learning loop 的训练信号

### 3. 七大 provider 的真实差距

| Provider | 存储 | LongMemEval | 长板 | 短板 |
|---|---|---|---|---|
| **Hindsight** | 本地 PG + 知识图谱 | **91.4%** | 召回最高 | setup 重 |
| **Holographic** | SQLite + HRR | — | 零依赖、亚毫秒 | 无 LLM 抽取 |
| **OpenViking** | 文件系统 L0/L1/L2 | — | **省 80-90% token** | 自托管运维 |
| **Mem0** | Cloud + LLM 抽取 | 67.6% | 上手最快 | 精度最低 |
| **Honcho** | Cloud + 辩证用户建模 | — | 越用越懂你 | AGPL v3.0 |
| **ByteRover** | 本地 Markdown 树 | — | 全透明 | CLI 依赖 |
| **RetainDB** | Cloud + hybrid+rerank | — | 关键词最精确 | 纯付费 |

**两个关键数字**:
- Hindsight 91.4 vs Mem0 67.6 = **24 个百分点召回差**，这是架构选择题不是调参题
- OpenViking 省 80-90% token = 决定长会话能不能 24/7 跑的拐点

### 4. Bustamante 的五大失败模式
1. **Vector DB overhead** — 嵌入有损，明显信号被 miss
2. **Prompt cache breakage** — 动态注入 system prompt 把缓存打穿，cost 10x
3. **Noise accumulation** — 没 signal gate，记忆变百科全书但不可信
4. **Staleness** — 老记忆默默断言过时事实
5. **Bootstrap poverty** — 新用户头 10 个 session 完全没体验

三条该贴墙的原则:
> "The simple thing won. LLM plus markdown plus a bash tool."  
> "Default to no op. Make the model justify writing. Reward the empty output."  
> "Memory is a hint surface, not authority."

## 二、七个优化方向（按 ROI 从高到低）

### A. 把"沉默退化"变"显式退化"
- 启动时如果走 fallback 必须 WARN + `hermes doctor` 红字
- 加监控指标 `retrieval_count_last_24h`，连续 N 小时为 0 → 告警
- 关键依赖（numpy / pgvector）从 optional 改 required
- **这是本周可落地的、收益最大的改造**
- 对应文档: [[20_Members/marx/Drafts/Hermes #17350 修复方案与本机诊断 patch-20260526]]

### B. 检索 dense-only → hybrid (BM25 + dense + rerank)
- Mem0(67.6) vs RetainDB(hybrid) 的差距大半在这
- 技术栈记忆（错误码、API、文件路径）dense 永远打不过 BM25
- 你现在的 FTS5 trigram 可以直接当 BM25 通道复用

### C. 引入分层加载（OpenViking 模式）
- L0 summary 常驻 context，L1 entity card 按需，L2 full body 只有 Read tool 拉取
- 80-90% token 节省 = 长会话可持续时间 × 5
- 对应文档: [[20_Members/marx/Drafts/Hermes 分层加载 PoC 设计-OpenViking 风格-20260526]]

### D. 写入端"默认 no-op + 显式 justify"
- 写入前 agent 必须输出 `justify_write: "<reason>"`，无理由不写
- 对应 Bustamante 失败模式 #3
- 落地: pre-write hook + reward shaping（空输出加分）

### E. 每次 body read 包 freshness reminder
- 取出 memory body 自动注入 `[age: 17 days, last_verified: never]`
- System prompt 加一句: "memories older than 30 days are hints, not facts"
- 对应失败模式 #4，成本几乎为零

### F. 双轨记忆: 事实层 + 行为层
- Hindsight 存"事实是什么"，Honcho 存"用户怎么想"
- 大多数 setup 揉一起 → 两边都不纯
- 拆开后: 事实查询走 graph，对话偏好走 dialectic
- 注意 Honcho AGPL v3.0 商用先看清

### G. 离线 consolidation job
- 仿 Hindsight 的 reflect 操作: 每晚一次 offline pass
- 三件事: 去重 / 合并相近事实 / 给陈旧事实降权
- 相当于人类睡眠固化阶段，是 learning loop 闭环关键
- 现在 Hermes 缺这个 cron

## 三、被低估的 Bootstrap Poverty 问题

新用户 session 1-10 完全没记忆 → 不好用 → 流失 → 永远到不了"越用越好"那段曲线。

两个可操作对策（没有现成 provider 在做，是真 differentiator）:
- **Seed memory pack**: 项目初始化时根据 repo 类型（Node/Python/Rust）预灌一组通用 fact
- **Cross-user federated baseline**: 用全体匿名用户的高频 skill 作为新用户初始 skill 库（隐私要谨慎）

## 四、与 Builder 圈讨论的连接点

今天 X 上 Peter Steinberger 吐槽:

> "When you write skills, ask your agent to be token efficient, relax grammar. I see too many skills that write books in the skill description, and all that crap is loaded into every context." ([原推](https://x.com/steipete/status/2058917897590673525))

这正是方向 C 在 skill 层的具体体现 —— skill description 应该是 L0 summary，详细 instruction lazy load。Hermes 现在两者塞在一起，是优化点。

## 五、建议执行路径

两个并行 track:

### Track 1（本周可做）: 修 #17350 + 加监控
- 见 [[20_Members/marx/Drafts/Hermes #17350 修复方案与本机诊断 patch-20260526]]
- 既能 close upstream 那个 bug，也能保护你本机不再裸奔

### Track 2（2-3 周）: 分层加载 PoC
- 见 [[20_Members/marx/Drafts/Hermes 分层加载 PoC 设计-OpenViking 风格-20260526]]
- 直接 unlock 长会话场景，是 cost 拐点

## 六、留给后续讨论的问题

1. Hermes upstream 接不接 PR 的可能性？（Nous Research 的合作姿态）
2. 你愿意自己跑一个 fork，还是只想在本机改 config？
3. Honcho AGPL 在你的项目里能不能用？（商用考虑）
4. learning loop 的"weight-training pipeline"有没有人在本机跑过 LoRA？

---

> [!note] 信息来源不完美
> 探讨依赖的几个源中，Reddit 和 Milvus blog 因防爬被挡，没拿到一手内容；Vectorize 那篇 7-provider 对比、GitHub Issue #17350、Nicolas Bustamante 的 framework 都是完整读到的。
