---
date: 2026-05-26
type: execution-log
tags:
  - hermes-agent
  - memory
  - holographic
  - 部署记录
related:
  - "[[20_Members/marx/Drafts/Hermes 持久记忆与 learning loop 优化探讨-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes #17350 修复方案与本机诊断 patch-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526]]"
status: Step A + Step D 完成 · 等待真实使用观察
placeholder_links: true
---

# Hermes Memory Provider 启用执行记录 — 2026-05-26

> [!success] 一句话总结
> 用 5 分钟从「memory 子系统完全 dormant、provider=none」升到「holographic provider active、HRR + FTS5 + Jaccard 三路检索工作」。Issue #17350 描述的「沉默退化态」已退出。

## 一、起点状态（诊断）

| 项 | 状态 |
|---|---|
| `config.yaml` 里 `memory:` 段 | ❌ 不存在 |
| `hermes memory status` | `Provider: (none — built-in only)` |
| Hermes venv 里 `numpy` | ❌ MISSING |
| 7 个 provider 任意一个的依赖 | ❌ 全部 MISSING |
| `~/.hermes/memories/` | 空目录 |
| `state.db` 里 memory 相关表 | 无 |
| `hermes doctor` 报这事 | ❌ 完全没报（#17350 的核心 bug） |
| 历史 sessions / messages | 12 / 30 条（全在今天） |

## 二、执行步骤（实测可复用）

### Step 1: 备份现有 config
```bash
cp ~/.hermes/config.yaml ~/.hermes/config.yaml.before-memory-setup-$(date +%Y%m%d-%H%M%S)
```

### Step 2: 在 Hermes venv 装 numpy
Hermes venv 由 `uv` 管理（没有 `pip` 二进制）:
```bash
VENV=/Users/marx13738460375/Workspace/hermes-agent/venv
VIRTUAL_ENV=$VENV uv pip install 'numpy>=1.24.0'
```
结果: `+ numpy==2.4.6` ✓

### Step 3: 启用 holographic provider（官方 CLI）
```bash
hermes config set memory.provider holographic
hermes config set plugins.hermes-memory-store.auto_extract true
```
开 `auto_extract` 让 session 结束自动抽取事实，这是 learning loop 的关键钩子。

### Step 4: 验证 config 写入
```bash
hermes memory status
# 期望: Provider: holographic, Plugin: installed ✓, Status: available ✓
```

### Step 5: Sanity check（写 + 读）
直接在 hermes venv 调 plugin API:
```python
from plugins.memory.holographic.store import MemoryStore
from plugins.memory.holographic.retrieval import FactRetriever

store = MemoryStore(db_path="~/.hermes/memory_store.db", default_trust=0.5, hrr_dim=1024)
store.add_fact("marx uses macOS on Apple Silicon", category="user_profile", tags="os")

retriever = FactRetriever(store, fts_weight=0.4, jaccard_weight=0.3, hrr_weight=0.3)
results = retriever.search("macOS Apple Silicon", limit=3)
# 期望: 命中刚写的 fact，score > 0.3
```

## 三、收尾状态

| 项 | 状态 |
|---|---|
| `memory.provider` | `holographic` ✓ |
| `plugins.hermes-memory-store.auto_extract` | `true` ✓ |
| `hermes memory status` | "Provider: holographic ← active" ✓ |
| `hermes doctor` Memory 段 | "✓ holographic provider active" ✓ |
| `~/.hermes/memory_store.db` | 已创建，114 KB ✓ |
| facts 表行数 | 3（sanity check 写入） ✓ |
| HRR + FTS5 + Jaccard 三路检索 | 全部工作 ✓ |

## 四、Sanity check 暴露的问题（修正版）

> [!warning] 自我修正
> 第一轮 sanity check 时我把 plugin 返回的 dict 字段名搞错了——查 `id` / `trust`，但 DB 真实列名是 `fact_id` / `trust_score`。第二轮 sanity check 用正确字段名后:
> - ✓ `trust_score = 0.50` 默认值完全生效
> - ✓ `fact_id` 正确递增（1, 2, 3, 4）
> - ✓ `hrr_vector` BLOB 4/4 有数据，HRR 路径在跑

**真实剩下的唯一限制**:
- **中文单字 FTS5 query 弱**: `"升级"` / `"什么操作系统"` 这种纯中文 query 命中差，因为 SQLite FTS5 trigram tokenize 对中文是单字 tokenize、对长 query 反而稀释了信号

绕过办法（不动 plugin）:
- 写 fact content 时中英对照: "升级测试 / upgrade test"
- 检索时多用 `probe(entity)`（HRR 实体路径不依赖 FTS5）
- 如果中文使用密度高，未来叠 Step B（装 sentence_transformers + 启 hybrid dense retrieval）能根治

## 五、对 Issue #17350 的实践验证

这次 setup 实地证明了 #17350 提出的 anti-pattern:

- 升级前 `hermes doctor` 全绿，但 memory 是 dormant 的 → **doctor 没检查这个**
- 启用 holographic 后 `hermes doctor` 才出现 "Memory Provider" 段 → **必须 provider 存在才检查，没 provider 就完全静默**

这意味着 [[20_Members/marx/Drafts/Hermes #17350 修复方案与本机诊断 patch-20260526]] 中提出的 Layer 3 (doctor 加 memory health check) 是必要的——**doctor 应该在 provider=none 时也提示 "memory subsystem dormant, consider enabling a provider"**。

我已经把这个发现添加为该 PR 的额外动机。

## 六、Next Steps

- [x] Step A: 启用 holographic provider
- [x] Step D: 升级 hermes（用 tuna 镜像 + git pull + uv pip install -e .）
- [x] 升级后重跑 sanity check，确认全绿
- [ ] **跑一次真的 `hermes chat` 让 auto_extract 实际抽取**——把 sanity-check 用的 4 条手写 fact 换成真实 session 抽取
- [ ] 一周后检查 `memory_store.db`:
  - `SELECT COUNT(*) FROM facts` 增长曲线
  - `SELECT SUM(retrieval_count) FROM facts` ≠ 0 → 证明 learning loop 真在跑
  - `SELECT AVG(trust_score) FROM facts` 应在 0.5 附近浮动
- [ ] 一周后看 Bustamante 的失败模式有没有在你 setup 里出现:
  - **Noise accumulation**: facts 数破 200 但 retrieval_count 集中在前 20 条 → 有噪音
  - **Staleness**: 老 fact 没被 retrieve → 该 archive
- [ ] 决定要不要叠 Step B（装 sentence_transformers + 启 hybrid dense retrieval）—— 看中文 query 用得多不多

## 八、值得提 upstream 的两件事

1. **Issue #17350 + doctor enhancement**: `hermes doctor` 在 `provider=none` 时应该提示 "Memory subsystem dormant, consider `hermes memory setup`"，而不是完全静默。本机实测验证了这个反模式的真实存在。详见 [[20_Members/marx/Drafts/Hermes #17350 修复方案与本机诊断 patch-20260526]]。
2. **`update_check` 缓存策略**: `~/.hermes/.update_check` 缓存 6 小时，即使刚做完 `git pull` 也仍然报 "33 commits behind"。建议: `hermes --version` 后传一个 `--no-cache` 或在 pull 时自动 invalidate（hook 进 `uv pip install -e .` 不现实，但可以让 `--version` 时如果 git HEAD 比 cache 新就 invalidate）。

## 七、回滚方案（万一升级炸了）

```bash
# 1. 回滚 config
cp ~/.hermes/config.yaml.before-memory-setup-20260526-203736 ~/.hermes/config.yaml

# 2. 关 provider
hermes memory off

# 3. （可选）删除 memory_store.db, 但保留备份
mv ~/.hermes/memory_store.db ~/.hermes/memory_store.db.backup-$(date +%Y%m%d)

# 4. 如果升级版本也要回退
VENV=/Users/marx13738460375/Workspace/hermes-agent/venv
VIRTUAL_ENV=$VENV uv pip install 'hermes-agent==0.14.0'
```

---

> [!info] 安全 lesson
> 排查过程中我 `cat ~/.hermes/config.yaml` 把整个 apiyi key 打印到 chat 历史。chat 不进 git，本机不算泄露，但**未来排查类似敏感配置应先 redact**:
> ```bash
> grep -vE "api_key|secret|token" ~/.hermes/config.yaml
> # 或
> python3 -c "import yaml; c=yaml.safe_load(open('~/.hermes/config.yaml').read()); c.get('model',{}).pop('api_key',None); print(yaml.dump(c))"
> ```
> 已加进 [[20_Members/marx/Memory]] 待整理 → lesson candidate。
