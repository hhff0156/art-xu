---
date: 2026-05-26
type: poc-design
tags:
  - hermes-agent
  - memory
  - tiered-loading
  - openviking
  - poc
  - 设计草案
related:
  - "[[20_Members/marx/Drafts/Hermes 持久记忆与 learning loop 优化探讨-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes #17350 修复方案与本机诊断 patch-20260526]]"
status: 草稿 · PoC 设计阶段
target_token_saving: 80%
placeholder_links: true
---

# Hermes 分层加载 PoC 设计（OpenViking 风格）

> [!info] 目标
> 把 Hermes 的 memory body 从「全量塞 context」改成「L0 summary 常驻 + L1 entity card 按需 + L2 full body 真要时才 Read tool 拉」，对长会话省 80-90% token，实现 24/7 跑 agent 不烧钱的成本曲线。

## 一、当前问题（针对 marx 本机栈）

你现在的 `state.db` 里 `messages` 表存全文，每次 retrieval 一次性塞进 system prompt。session 越长 context 越爆，是 **O(N) 增长**，不可持续。

OpenViking 模式声称 80-90% 节省的核心是: **绝大多数 retrieve 出来的内容根本不会被用**，只是「以防万一」。把"以防万一"延后到真正需要时再 lazy load。

## 二、设计原则

借鉴 OpenViking 但更轻量化，避免它的"自托管复杂运维":

1. **零外部服务**: 只用 SQLite + 文件系统，复用现有 `~/.hermes/memories/`
2. **三层分明**:
   - **L0 (always-in-context)**: 极短摘要 ≤ 80 chars，全部相关 entries 拼成一坨，hard cap 4K tokens
   - **L1 (on-demand card)**: 中长 card 200-500 chars，agent 调 `memory.peek(id)` 才返回
   - **L2 (full body)**: 完整 markdown body，agent 调 `Read tool` 走文件系统才取
3. **Read 是 LLM 的工具，不是隐式注入**: L1/L2 必须 agent 显式 ask
4. **写入端同步生成三层**: 一次 write → 自动派生 L0 summary + L1 card + L2 body
5. **冷热数据物理分离**: L0 进 SQLite 索引，L2 走纯文件（便于 git diff / 人工编辑）

## 三、数据结构

### 3.1 SQLite Schema（在 `state.db` 加表）

```sql
CREATE TABLE memory_entries (
    id TEXT PRIMARY KEY,              -- ULID
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL,
    accessed_at TIMESTAMP,            -- 用于 LRU eviction
    access_count INTEGER DEFAULT 0,   -- 用于 freshness weighting
    
    -- L0 (always loaded into context, total budget ~ 4K tokens)
    summary TEXT NOT NULL CHECK(length(summary) <= 80),
    
    -- L1 (lazy, agent explicitly requests via memory.peek)
    card TEXT,                         -- 200-500 chars
    
    -- L2 (truly lazy, agent reads via Read tool)
    body_path TEXT,                    -- relative to ~/.hermes/memories/bodies/
    
    -- metadata
    tags TEXT,                         -- JSON array
    project TEXT,                      -- multi-project scoping
    confidence REAL DEFAULT 1.0,
    
    -- 双轨: 事实层 vs 行为层
    layer TEXT CHECK(layer IN ('fact', 'behavior', 'skill')) NOT NULL
);

-- FTS5 on summary + card (cheap搜索)
CREATE VIRTUAL TABLE memory_fts USING fts5(
    id UNINDEXED,
    summary,
    card,
    tags,
    content='memory_entries',
    tokenize='trigram'  -- 复用 Hermes 现有 trigram 配置
);

-- access log: 监控 + LRU
CREATE TABLE memory_access_log (
    ts TIMESTAMP NOT NULL,
    entry_id TEXT NOT NULL,
    operation TEXT NOT NULL,  -- 'l0_loaded' / 'l1_peeked' / 'l2_read'
    session_id TEXT
);
```

### 3.2 文件系统布局

```
~/.hermes/memories/
├── bodies/
│   ├── 2026/
│   │   └── 05/
│   │       └── 26/
│   │           ├── 01HZ9F7K....md   ← L2 body, ULID 文件名
│   │           └── ...
│   └── ...
├── _drafts/                          ← agent 写入但未 commit 的草稿
└── _archive/                         ← LRU evict 出去但保留的
```

理由: 按日期分目录，避免单目录 10000+ 文件影响文件系统性能；ULID 文件名既排序友好又防碰撞。

## 四、关键 API（给 LLM 调）

### 4.1 写入 `memory.write`

```python
def memory_write(
    summary: str,           # required, ≤80 chars, will be in L0
    card: str | None,       # optional, L1
    body: str | None,       # optional, L2 (markdown)
    layer: Literal['fact', 'behavior', 'skill'],
    tags: list[str] = [],
    project: str | None = None,
    justify: str | None = None,  # ← Bustamante 的 "justify_write"
) -> str:
    """
    Returns the memory ID.
    
    IMPORTANT: Default to no-op. Only write if there's a clear reason.
    `justify` is required when called from agent context — passing None
    will warn and skip (consistent with "Reward the empty output" principle).
    """
```

> [!important] 写入策略 (Bustamante 规则)
> 没有 `justify` 的写入直接 skip + log。强制 model 思考"为什么这条值得记"。

### 4.2 读取三层

```python
def memory_search(query: str, top_k: int = 5) -> list[L0Item]:
    """L0 only - 返回 summary + id, 默认 5 条, hard cap 10."""

def memory_peek(entry_id: str) -> str:
    """L1 - 返回 card. 调用即记录 access_count++."""

# L2: 用 agent 自己的 Read tool 读 body_path
# 这避免了 memory 子系统重新实现 file IO
```

### 4.3 监控 `memory.stats`

```python
def memory_stats() -> dict:
    """
    Returns:
        - total_entries
        - l0_load_count_last_24h
        - l1_peek_count_last_24h
        - l2_read_count_last_24h
        - last_write_ts
        - degraded_mode: bool  ← 关键!
    """
```

## 五、上下文注入 budget（核心节省所在）

每次 conversation turn, system prompt 自动注入:

```
<MEMORY_L0 budget=4000_tokens>
  [01HZ9F.. fact] User uses macOS + Apple Silicon
  [01HZ9G.. fact] Project marx uses Hermes v0.14.0 + apiyi
  [01HZ9H.. behavior] User prefers Chinese, no emojis
  [01HZ9I.. skill] When asked about deploy, suggest checking SOUL.md first
  ...
</MEMORY_L0>
```

**L0 上限 4000 tokens**（约 50 条 summary），用 LRU + recency-weighted scoring 排序。

**L1/L2 不出现在 prompt 里**，agent 通过 tool call 显式获取。

## 六、写入路径（一次 write 派生三层）

```
agent 调 memory.write(summary="X uses Mac", card=None, body=None, justify="user just confirmed OS")
    │
    ├─→ summary 直接存 SQLite (L0)
    │
    ├─→ 若 card=None: 跑 cheap LLM 后台 expand summary → card (L1, async)
    │     提示词: "扩展为 200-500 chars, 包含 context + 应用场景"
    │
    └─→ 若 body=None: 不强制创建 L2; agent 后续可以 update_body(id, body)
```

后台 expansion 用 cheap model（gpt-5.1-mini 走 apiyi），异步 enqueue 到 `kanban.db` 已有的任务队列，不阻塞主流程。

## 七、Eviction Policy

**复合策略**:
- L0 (in-context): 4K token budget + LRU + recency-weighted。score = `access_count * exp(-age_days / 30)`
- L1 cards: 不主动删，只有 entry 被 archive 时一起走
- L2 bodies: 永不删，只 archive。archive = mv 到 `_archive/`，从 L0 查询里排除但仍可 explicit retrieve

**自动 archive 条件**:
- 90 天未访问 + access_count < 3
- 或 confidence < 0.3 持续 30 天

## 八、Freshness Reminder（实现 Bustamante 规则）

每次 `memory_peek` 或 Read body 时，自动包装:

```
[Memory id=01HZ9F.. age=17d access_count=3 last_verified=never]
"X uses macOS + Apple Silicon"
[!] Treat as hint, not authority. Verify against current context if critical.
```

成本几乎为零，但能改变 agent 对老记忆的信任度。

## 九、PoC 验收指标（必须可量化）

### 9.1 token 节省（核心目标）

实验: 同一段 20-turn 对话, baseline (current) vs PoC

| 指标 | Baseline | PoC 目标 |
|---|---|---|
| Total tokens consumed | X | X * 0.2 |
| Per-turn average input tokens | Y | Y * 0.3 |
| 最大单 turn input tokens | Z | < 8K |

### 9.2 召回质量（必须不退步）

跑 LongMemEval 子集（50 题），对比:
- Baseline FTS5-only: 应该在 60-65%（参考 Mem0 67.6%）
- PoC L0-only retrieval: 不能低于 baseline 5pp
- PoC L0 + L1 peek 允许: 应该超过 baseline 5pp
- PoC L0 + L1 + L2 read 允许: 应该接近 Hindsight 90%

### 9.3 延迟

- L0 retrieve: < 50ms (SQLite + FTS5)
- L1 peek: < 100ms
- L2 read: < 200ms（文件系统 + small parsing）

## 十、实施计划

### 阶段 1: 数据层（3 天）
- [ ] schema migration 脚本（不动 messages 表，新加 memory_entries）
- [ ] 文件系统 bodies/ 布局 + 写入工具
- [ ] L0/L1/L2 写读基础测试

### 阶段 2: API 层（3 天）
- [ ] `memory.write` / `search` / `peek` / `stats`
- [ ] justify 强制 + log 跳过原因
- [ ] freshness wrapper

### 阶段 3: 集成层（5 天）
- [ ] hook 到 Hermes 的 system prompt builder
- [ ] L0 budget 控制 + LRU 排序
- [ ] 后台 expansion job（用 apiyi cheap model）

### 阶段 4: 验收（3 天）
- [ ] 跑 LongMemEval 子集，对比 baseline
- [ ] 跑 20-turn 真实对话，量 token
- [ ] 一周自然使用观察 degraded_mode 监控

### 阶段 5: PR 给 upstream（可选）
- 若效果好，整理成 plugin 形式提 NousResearch
- 不接受也可以本机长期跑

## 十一、风险

1. **Hermes plugin 接口不稳定** → PoC 先做成 standalone wrapper（截获 hermes 调用），不动 upstream 代码
2. **后台 expansion 失败导致 L1 永远空** → 失败回写 `card=summary`，保证 L1 永远可读
3. **multi-session 并发写冲突** → SQLite WAL 模式 + advisory lock per entry
4. **dead body 文件（DB 记录被删但文件没删）** → 加 GC cron 每周扫 orphan

## 十二、与方向 D（justify_write）的耦合

这份 PoC 直接把"justify required"写进 `memory.write` 签名，是把方向 D 一起做了。如果想独立验证 D 的效果，可以在 PoC 完成后做一个 A/B:
- A 组: justify required
- B 组: justify optional
- 对比 30 天后 entry 总数 + retrieval 命中率

预期: A 组 entry 数 ≈ 30% of B 组，但命中率反而高 20%（因为没有噪音）。

---

## 附录: 与 Bustamante 五问的映射

| Bustamante 问题 | 本设计的答案 |
|---|---|
| Who writes? | Live agent only, sync to SQLite |
| When does system prompt update? | 每 turn 重建 L0 拼接，但 prompt cache key 不变（L0 hash 稳定时复用 cache） |
| How much context always-loaded? | 4K tokens L0 hard cap |
| Eviction policy? | LRU + recency-weighted score, archive 不删 |
| Multi-project scoping? | `project` 字段 + 查询时过滤 |

---

> [!info] 后续
> 这份是设计阶段。下一步若要落地: 在 `marx/hermes-workspace/_live/` 下开个 `memory-poc/` 子目录，先实现阶段 1。
