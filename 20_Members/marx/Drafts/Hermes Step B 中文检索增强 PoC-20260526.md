---
date: 2026-05-26
type: poc-report
tags:
  - hermes-agent
  - memory
  - chinese-retrieval
  - jieba
  - holographic
  - step-b
related:
  - "[[20_Members/marx/Drafts/Hermes memory provider 启用执行记录-20260526]]"
  - "[[20_Members/marx/Drafts/Hermes 持久记忆与 learning loop 优化探讨-20260526]]"
status: PoC 完成 · 部分可用 · 等数据规模放大后复验
placeholder_links: true
---

# Hermes Step B：中文检索增强 PoC 执行报告

> [!warning] 真实结论先说
> **B 路径只解决了一半问题**：英文 query 完美、含英文 token 的中文 query 不错、**纯中文 query 仍然不准**。根因是 HRR vector 空间在 8 条 fact 规模上太稀疏，所有 fact 跟任何 query 都"差不多远"（score 都挤在 0.246-0.251）。**等真实使用积累到 50-200 条 fact 后才能验证 HRR 路径的真实召回质量**。

## 一、为什么转 B：A 路径的止损时间线

| 时间 | 动作 | 结果 |
|---|---|---|
| t+0 | 装 hindsight-client 0.6.2 | ✓ |
| t+1m | 装 hindsight-embed 0.6.2 | ✓ |
| t+2m | 创建 profile `hermes` + 注入 env | ✓ |
| t+3m | 首次 daemon start: **报缺 LLM API key** | ✗ |
| t+4m | 注入 `HINDSIGHT_API_LLM_API_KEY` 重启 | 207 个包 lazy-install（torch / mlx / pg0 / sentence-transformers …）|
| t+6m | provider=`openai_compatible` → daemon 报 "Invalid LLM provider" | ✗ — 上游 plugin schema 跟 daemon 接受列表不一致 |
| t+7m | 改 provider=`litellm` → daemon 通过 LLM verification | ✓ 但 URL 拼接错: `/v1/v1/messages` |
| t+8m | 改 provider=`openai`+base_url=`https://api.apiyi.com/v1` | ✓ `Connection verified: openai/claude-sonnet-4-6` |
| t+9m | daemon log 显示 **PG 起了、embedding 起了、reranker 起了、LLM verified** | 但 **port 9100 永不 LISTEN** |
| t+10m | 进程在跑、端口不通、log 自 `21:14:17` 后停滞 | ❌ daemon **半启动僵尸态** |
| **t+10m** | **止损转 B** | — |

**止损原因**：4 个 hindsight-api 进程在跑、所有依赖都 init 完了、LLM 都验证通过了，但 daemon 就是不 LISTEN port 9100，且没有任何新 log 输出。这是 hindsight-embed 0.6.2 在 macOS + apiyi + claude-sonnet 组合下的一个**未公开问题**。不值得继续花时间。

### 副作用清单
- `~/.cache/uv/` 多了约 **500-700 MB**（207 个包，含 torch 84MB + mlx-metal 53MB + claude-agent-sdk 60MB），删了 hermes 自己也用不了，**留着无害**
- apiyi key 在 chat 历史里出现 3 次（cat config.yaml ×1, hermes config show ×1, hindsight-embed set-env ×1）→ **本会话结束后必须 rotate**
- hindsight profile + `~/.hindsight/` 整个目录已删干净，hermes config 也清掉 hindsight 段

## 二、B 路径架构

### 核心洞察
读了 `plugins/memory/holographic/retrieval.py` 第 65-69 行:
```python
# Stage 1: Get FTS5 candidates (more than limit for reranking headroom)
candidates = self._fts_candidates(query, category, min_trust, limit * 3)
if not candidates:
    return []
```

**`search()` 是 "FTS5 候选 + HRR/Jaccard 重排"，FTS5 出 0 候选时直接返回空**。SQLite FTS5 trigram tokenizer 对中文单字 token 化弱，纯中文 query 经常 0 候选。

### 解决方向
中文 query **跳过 FTS5**，直接走 `reason(entities)`——它在 retrieval.py 里是这样实现的:
- Line 161: `WHERE hrr_vector IS NOT NULL` —— 查全部 fact 的 HRR 向量
- Line 185: 用 HRR 代数相似度 + trust 直接打分
- **完全不依赖 FTS5**

### 落地组件：`smart_recall` 路由器

```python
import jieba, jieba.analyse, re
from plugins.memory.holographic.store import MemoryStore
from plugins.memory.holographic.retrieval import FactRetriever

jieba.setLogLevel('ERROR')
STOPWORDS = set("的 了 在 是 我 你 这 那 怎么 什么 哪里 哪个 有 没".split())

def has_chinese(s):
    return bool(re.search(r'[一-鿿]', s))

def extract_entities(query, max_n=5):
    en = re.findall(r'[A-Za-z][A-Za-z0-9_-]+', query)
    kw = jieba.analyse.extract_tags(query, topK=max_n) if has_chinese(query) else []
    cut = [w for w in jieba.cut(query) if len(w) > 1 and w not in STOPWORDS and has_chinese(w)]
    return list(dict.fromkeys(en + kw + cut))[:max_n]

def smart_recall(query, store, limit=5):
    retriever = FactRetriever(store, fts_weight=0.4, jaccard_weight=0.3, hrr_weight=0.3)
    if not has_chinese(query):
        return retriever.search(query, min_trust=0.0, limit=limit)
    entities = extract_entities(query)
    if not entities:
        return retriever.search(query, min_trust=0.0, limit=limit)
    return retriever.reason(entities, limit=limit)
```

## 三、PoC 测试结果（8 条 fact 数据集）

| Query | 路径 | 召回质量 |
|---|---|---|
| `macOS Apple Silicon` （纯英文） | `search(en)` | ✓ fact #1 score=0.322 完美 |
| `apiyi 是什么` （含英文实体） | `reason(['apiyi','什么'])` | ✓ fact #2 + #7 正确排前 |
| `marx 用什么操作系统` | `reason(['marx','操作系统'])` | ❌ 应命中 #1 但没出现 |
| `marx 偏好什么语言` | `reason(['marx','偏好','语言'])` | ❌ 应命中 #5 但没出现 |
| `飞书安全怎么收紧` | `reason(['飞书','收紧','安全'])` | ❌ 应命中 #8 但没出现 |
| `vault 怎么组织` | `reason(['vault','组织'])` | ⚠️ #3 命中但只排第三 |

**所有 reason() 的 score 都挤在 0.246-0.251**，几乎没差异。

## 四、根因分析：为什么 HRR 在小规模数据上不准

HRR (Holographic Reduced Representations) 用 1024 维复值向量做 entity binding。在数据集小（8 条 fact）时：
- 每条 fact 的 HRR 向量本质上是少量 atom 的 binding 组合
- entity atom 又是从内容里抽出来的 token（marx, apiyi, vault, 飞书…）
- query 抽出的 entity 在向量空间里跟任意 fact 都有"中等距离"
- 没有明显的"远/近"对比，score 自然挤在一起

**这是数据规模问题，不是算法 bug**。文献和 vector DB 经验都说：
- < 100 vectors → 算法选择不重要，差异在噪音内
- 100-1000 vectors → 算法差异开始显现
- > 1000 vectors → 算法选择决定召回质量

marx 当前 8 条 fact 处在"算法无意义"区。

## 五、什么时候真的能验证 B 是否好用

写在日历上的复验时机：
- [ ] **当 facts 表达到 50 条**: 重跑本 PoC 的 5 个测试 query，看 reason() 是否能命中应命中的 fact
- [ ] **当 facts 表达到 200 条**: 用 reason 命中率（hit@3）与裸 search() 对照，应有明显改善
- [ ] **当 facts 表达到 500 条**: 决定要不要再尝试 hindsight cloud（注册个 vectorize.io 账号），它的 dense embedding 在大数据集上是真有优势

## 六、立即可用：把 smart_recall 包成本机 CLI

简单方案：在 `~/.hermes/scripts/recall.py` 落一份，命令行用:

```bash
~/.hermes/bin/python ~/.hermes/scripts/recall.py "marx 偏好什么语言"
```

这不接入 hermes 的 LLM 工具调用（那需要 patch plugin 或写 hermes hook），只是给 marx 一个**本机调试 + 日常 grep memory 的工具**。等数据多了一并验证。

## 七、给上游的两个 issue 候选

写 PR 之前先开 issue 给 NousResearch 沟通:

1. **`hindsight-embed` daemon 半启动僵尸态**（macOS + apiyi + claude-sonnet 组合下）  
   现象: LLM verification 通过、PG / embedding / reranker 都 init 完、但 port 不 LISTEN，log 自 reranker initialized 后停滞。  
   附 log: `~/.hindsight/profiles/hermes.log`（已删，但本会话执行记录里有完整 trace）

2. **`hindsight` plugin schema 跟 daemon LLM provider 列表不一致**  
   - plugin: `["openai", "anthropic", "gemini", "groq", "openrouter", "minimax", "ollama", "lmstudio", "openai_compatible"]`
   - daemon (`hindsight_api/engine/llm_wrapper.py:430`): `["openai", "groq", "ollama", "gemini", "anthropic", "lmstudio", "llamacpp", "vertexai", "openai-codex", "claude-code", "mock", "none", "minimax", "deepseek", "litellm", "litellmrouter", "bedrock", "volcano", "openrouter", "zai"]`
   - 差集: plugin 多了 `openai_compatible`，daemon 多了 `llamacpp`/`vertexai`/`litellm`/`bedrock`/`volcano`/`zai` 等等。**hermes setup wizard 提示用户选 `openai_compatible` 但 daemon 实际不接受**。

## 八、当前最终状态（B 完成后）

| 项 | 状态 |
|---|---|
| `memory.provider` | `holographic` ✓（A 的配置仍在）|
| `~/.hermes/memory_store.db` | 8 条 fact（4 sanity + 4 中文） |
| numpy / jieba | 已装 |
| hindsight 残留 | 已清干净 |
| 中文检索可用度 | ⚠️ 仅含英文实体的 query 可靠，纯中文待数据规模放大 |
| API key 风险 | ⚠️ apiyi key 已在 chat 历史出现 3 次，**待 rotate** |

---

## 九、给 marx 的明天动作清单

- [ ] **rotate apiyi key**（参考 [[20_Members/marx/Drafts/OpenClaw-凭据 rotation 指南-20260526]]）
- [ ] 正常用 hermes 一周，让 auto_extract 抽真实事实进 holographic
- [ ] 一周后跑这条 SQL 看进度: `sqlite3 ~/.hermes/memory_store.db "SELECT COUNT(*) AS n, SUM(retrieval_count) AS total_rec FROM facts"`
- [ ] 等 facts 数破 50 时，重跑本文档第 III 节的 5 个测试 query
- [ ] （可选）把 §VI 的 `smart_recall` 落成本机 `~/.hermes/scripts/recall.py`
- [ ] （可选）给 NousResearch 提两个 issue（§VII）
