---
name: apikey-platformize
description: 把已有 SaaS 改造成对外开放的 B2B API(sk- 密钥 + 余额扣费)。触发关键词:"API Key 平台化 / 开放 API / sk 密钥体系 / 对外 API 计费" 或 "api key platform / b2b api / usage-based billing". 不适用:OAuth 第三方登录;内部服务间认证。
owner: an
version: 0.1
cross-tool: true
---

# API Key 平台化 Skill（B2B SaaS 通用）

> 提炼自 NEXUS STUDIO（十万光年）实战。
> **适用场景**：已有用户体系（JWT 邮箱密码登录）+ 内部用账户余额扣费的 SaaS 产品，要对外开放成"客户用 `sk-xxx` 通过 HTTP 调用"的 B2B API。
> **典型代价**：1.5 人天（含前端管理页 + 加密存 + 测试）。

---

## 0. 什么时候需要这个 Skill

✅ **适合**：
- 已有 NEXUS / Studio / 工具型 SaaS，原生产品按 user 维度扣余额
- 想多收一类客户：开发者 / 自动化工具 / 第三方系统集成方
- 客户希望"按 key 限额、互不影响、扣完即停"

✅ **典型场景**：
- 把生图/翻译/语音/向量化 API 对外卖
- 给企业内部不同业务线/项目独立计费（哪个项目花了多少积分）
- 给 n8n / Coze / Dify / 自家 OA 系统做内嵌

❌ **不适合**：
- 用户走网页登录就够了 → 不要为了"看着像 OpenAI"硬上 sk-；JWT 已经够
- 仅 1-2 个客户、调用频次极低 → 直接给他们 JWT 就行，sk- 反而多一套维护
- 强 ACL / RBAC / 多组织协作的场景 → 升级到完整 IAM，sk- 只是其中一层

---

## 1. 核心架构决策（4 个必选项）

开干前先决定，否则中途返工。

### 决策 1：余额模型

| 模型 | 含义 | 适合 |
|------|------|------|
| **共享账户余额** | sk- 没有自己的钱包，扣的是创建者账户余额；只是"另一种鉴权方式" | 内部工具集成、不需要按 key 控量 |
| **独立钱包（推荐）** | 每条 sk- 自己一份 `credits`，跟账户余额完全隔离；扣完不能挪用账户 | 对外卖 / 多客户隔离计费 |

> **决策依据**：客户问 "我能不能给某条 key 限额 100 块、扣完就停？"——这是"独立钱包"才能做到的。共享余额做不到事前硬限。

### 决策 2：钱包颗粒度

| 颗粒 | 含义 | 复杂度 |
|------|------|--------|
| **每条 key 一个钱包** | sk-A 充 100，sk-B 充 200，互不影响 | 简单 |
| **每条 key × 每个模型 一个钱包（推荐）** | sk-A 的 gpt-4 钱包 / sk-A 的 dall-e 钱包独立 | 中等 |

> **决策依据**：如果你有多种"模型/能力/服务"且单价差距大（如生图 1 积分 vs 视频 10 积分/秒），按模型分钱包能让客户"只允许用便宜的、贵的禁用"。一开始就上更稳。

### 决策 3：明文存储 vs 单向 hash vs 可逆加密

| 方案 | DB 存 | 客户体验 | 安全 |
|------|-------|----------|------|
| **明文存** | 完整 sk- | 随时能查看 | DB 被盗 = 所有 key 裸奔。仅内部小范围用 |
| **SHA256 hash（OpenAI/Stripe 默认）** | 仅 hash | 创建时一次性展示，永远无法找回 | DB 泄漏也安全。客户体验差 |
| **AES-GCM 加密存（推荐）** | 密文 + master key 在 .env | 随时可解密查看 | DB + .env 同时泄漏才出事 |

> **决策依据**：如果客户经常忘记保存 key 来烦你，用 AES。若客户都是程序员/运维 → SHA256 也够。

### 决策 4：调用协议形态

| 方案 | 路径 | 含义 |
|------|------|------|
| **复用现有 /api/* + 双轨鉴权** | 同一接口接受 JWT 或 Bearer sk- | 改动最小，但请求格式跟自家产品强耦合 |
| **单独 /v1/* + OpenAI 兼容协议（推荐）** | 客户用 openai-sdk 改 base_url 就能跑 | 工作量翻倍，但客户接入成本最低 |

> **决策依据**：客户喜欢"5 分钟接入"。OpenAI SDK 已经吃掉了所有客户端语言的市场，**直接对齐它的 spec** 让 Python / JS / Go / Curl 都能开箱即用。

---

## 2. 数据模型（PostgreSQL）

完整的 schema：3 张新表 + 1 个 ALTER。

```sql
-- 2.1 sk- 注册表
CREATE TABLE api_keys (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id         UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  name            VARCHAR(100) NOT NULL,        -- 用户起的名字（"客户A-电商"）
  -- 前 11 字明文 "sk-XXXXXXXX"，列表展示给运维识别
  prefix          VARCHAR(16) NOT NULL,
  -- SHA256(完整 key) 的 hex，64 字符。鉴权热路径走 UNIQUE 索引秒查
  key_hash        CHAR(64) NOT NULL,
  -- 可选：AES-GCM 密文（含 nonce + ciphertext + tag），base64 编码
  -- 决策 3 选 hash-only 模式则不需要这一列
  key_ciphertext  TEXT,
  status          VARCHAR(20) NOT NULL DEFAULT 'active'
                  CHECK (status IN ('active', 'disabled', 'revoked')),
  last_used_at    TIMESTAMPTZ,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE UNIQUE INDEX api_keys_key_hash_uniq ON api_keys (key_hash);
CREATE INDEX api_keys_user_id_idx ON api_keys (user_id) WHERE status != 'revoked';

-- 2.2 (key, model) 钱包流水（事件溯源 —— 不存余额列，SUM(delta) 即余额）
CREATE TABLE api_key_credit_txns (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  api_key_id      UUID NOT NULL REFERENCES api_keys(id) ON DELETE CASCADE,
  model_id        VARCHAR(64) NOT NULL,        -- 决策 2 用"模型钱包"时必填
  delta           BIGINT NOT NULL,             -- 正 = 充值，负 = 消费
  reason          VARCHAR(64) NOT NULL,        -- topup:from_account / image / video / refund:* / withdraw:to_account
  generation_id   UUID,                        -- 关联到业务调用记录（可空，FK 视项目而定）
  created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX api_key_credit_txns_key_model_idx
  ON api_key_credit_txns (api_key_id, model_id, created_at DESC);

-- 2.3 业务调用记录关联到 sk-（已有 generations / requests / jobs 表的话加列即可）
-- 让审计能问"这次调用是哪个 sk- 触发的"
ALTER TABLE generations
  ADD COLUMN api_key_id UUID REFERENCES api_keys(id) ON DELETE SET NULL;
-- 如果原来 session_id 是 NOT NULL，外部调用没有 session 概念，要放开
ALTER TABLE generations ALTER COLUMN session_id DROP NOT NULL;
```

**为什么事件溯源（不存 credits 列）**：避免"余额列 + 流水表"双写漂移；高并发下任何写入都靠 `SELECT SUM` + advisory_xact_lock 串行化。性能足够（百万行流水 `SUM(delta) WHERE api_key_id=$1 AND model_id=$2` <5ms）。

---

## 3. 后端实现（5 个文件）

### 3.1 Key 生成 + Hash + 加密（lib/apiKeyAuth.js）

```js
import { randomBytes, createHash, createCipheriv, createDecipheriv } from 'node:crypto';

const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
const KEY_BODY_LEN = 22;            // sk-<22 字符> 共 25 字 = ~130-bit 熵
const PREFIX_LEN = 11;              // "sk-" + 8 字

// base62 拒绝模偏置：丢掉 >= 248 的字节避免 256/62 不整除导致的偏置
function randomBase62(len) {
  let out = '';
  while (out.length < len) {
    const buf = randomBytes(len * 2);
    for (let i = 0; i < buf.length && out.length < len; i++) {
      if (buf[i] < 248) out += ALPHABET[buf[i] % 62];
    }
  }
  return out;
}

export function generateApiKey() {
  const full = 'sk-' + randomBase62(KEY_BODY_LEN);
  return {
    full,                          // sk-xxx 仅本次返客户端
    prefix: full.slice(0, PREFIX_LEN),
    hash: createHash('sha256').update(full).digest('hex'),
  };
}

export function hashApiKey(fullKey) {
  return createHash('sha256').update(fullKey).digest('hex');
}

export function looksLikeApiKey(s) {
  return typeof s === 'string' && /^sk-[A-Za-z0-9]{22}$/.test(s);
}

// AES-256-GCM 加密存（决策 3 选可逆加密时启用）
function getMasterKey() {
  const hex = process.env.API_KEY_ENC_KEY;
  if (!hex || hex.length !== 64) throw new Error('API_KEY_ENC_KEY missing (need 64 hex chars)');
  return Buffer.from(hex, 'hex');
}
export function encryptApiKey(plaintext) {
  const iv = randomBytes(12);
  const cipher = createCipheriv('aes-256-gcm', getMasterKey(), iv);
  const enc = Buffer.concat([cipher.update(plaintext, 'utf8'), cipher.final()]);
  const tag = cipher.getAuthTag();
  return Buffer.concat([iv, enc, tag]).toString('base64');
}
export function decryptApiKey(blob) {
  const buf = Buffer.from(blob, 'base64');
  const iv = buf.subarray(0, 12);
  const tag = buf.subarray(buf.length - 16);
  const enc = buf.subarray(12, buf.length - 16);
  const decipher = createDecipheriv('aes-256-gcm', getMasterKey(), iv);
  decipher.setAuthTag(tag);
  return Buffer.concat([decipher.update(enc), decipher.final()]).toString('utf8');
}
```

生成 master key：
```bash
node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"
```
写进 `.env` 的 `API_KEY_ENC_KEY=`。**一旦生产开始发 key 给客户，这个值不能轮换**（轮换会让所有已发 key 的 reveal 功能失效，但 hash 鉴权仍工作）。

### 3.2 鉴权中间件（接到现有 preHandler）

```js
// app.js 全局 preHandler 里加 /v1/ 分支
if (path.startsWith('/v1/')) {
  const authHeader = req.headers.authorization;
  if (!authHeader?.startsWith('Bearer ')) {
    return reply.code(401).send({ error: { message: 'Missing API key', type: 'invalid_request_error' } });
  }
  const fullKey = authHeader.slice(7).trim();
  if (!looksLikeApiKey(fullKey)) {
    return reply.code(401).send({ error: { message: 'Invalid API key format' } });
  }
  const apiKey = await db.oneOrNone(
    `SELECT id, user_id, name FROM api_keys WHERE key_hash = $1 AND status = 'active'`,
    [hashApiKey(fullKey)],
  );
  if (!apiKey) {
    return reply.code(401).send({ error: { message: 'Invalid API key' } });
  }
  req.apiKey = { id: apiKey.id, userId: apiKey.user_id };
  req.user = { id: apiKey.user_id };  // 复用现有 user 维度逻辑
  // fire-and-forget 打时间戳
  db.none(`UPDATE api_keys SET last_used_at = NOW() WHERE id = $1`, [apiKey.id]).catch(() => {});
  return;
}
// 否则走原有 JWT 鉴权...
```

### 3.3 余额扣减 / 退款（db/apiKeys.js）

```js
// 扣 (key, model) 钱包。advisory lock hash 带 model_id 后缀，让不同模型并行扣不阻塞。
export async function deductKeyCredits(db, { apiKeyId, modelId, generationId, type, params }) {
  const cost = calcCost(type, params);  // 你自己的定价函数，返负数
  await db.tx(async (t) => {
    if (cost < 0) {
      const lockKey = `${apiKeyId}:${modelId}`;
      await t.any('SELECT pg_advisory_xact_lock(hashtext($1::text))', [lockKey]);
      const row = await t.one(
        `SELECT COALESCE(SUM(delta), 0)::bigint AS balance
           FROM api_key_credit_txns WHERE api_key_id = $1 AND model_id = $2`,
        [apiKeyId, modelId],
      );
      if (Number(row.balance) + cost < 0) {
        const err = new Error('INSUFFICIENT_CREDITS');
        err.code = 'INSUFFICIENT_CREDITS';
        err.balance = Number(row.balance); err.required = -cost;
        throw err;
      }
    }
    await t.none(
      `INSERT INTO api_key_credit_txns (api_key_id, model_id, generation_id, delta, reason)
       VALUES ($1, $2, $3, $4, $5)`,
      [apiKeyId, modelId, generationId, cost, type],
    );
  });
}

// 幂等退款：按 generation_id 反查原扣款行，反向写一笔
export async function refundKeyCredits(db, generationId) {
  const already = await db.oneOrNone(
    `SELECT id FROM api_key_credit_txns
      WHERE generation_id = $1 AND reason LIKE 'refund:%' LIMIT 1`,
    [generationId],
  );
  if (already) return 0;
  const orig = await db.oneOrNone(
    `SELECT api_key_id, model_id, delta, reason FROM api_key_credit_txns
      WHERE generation_id = $1 AND delta < 0 ORDER BY created_at LIMIT 1`,
    [generationId],
  );
  if (!orig) return 0;
  await db.none(
    `INSERT INTO api_key_credit_txns (api_key_id, model_id, generation_id, delta, reason)
     VALUES ($1, $2, $3, $4, $5)`,
    [orig.api_key_id, orig.model_id, generationId, -orig.delta, `refund:${orig.reason}`],
  );
}
```

### 3.4 账户 ↔ key 钱包划拨（关键）

```js
// 账户 → (key, model)。单事务：先扣账户、再加 key 钱包
export async function transferFromAccount(db, { userId, apiKeyId, modelId, amount }) {
  return db.tx(async (t) => {
    // 验 key 归属
    const key = await t.one(
      `SELECT id, status FROM api_keys WHERE id = $1 AND user_id = $2`,
      [apiKeyId, userId],
    );
    if (key.status === 'revoked') throw new Error('KEY_REVOKED');
    // 账户余额校验（advisory lock 防并发超扣）
    await t.any('SELECT pg_advisory_xact_lock(hashtext($1::text))', [userId]);
    const acct = await t.one(
      'SELECT COALESCE(SUM(delta), 0)::int AS balance FROM credit_txns WHERE user_id = $1',
      [userId],
    );
    if (acct.balance < amount) {
      const err = new Error('INSUFFICIENT_CREDITS');
      err.balance = acct.balance; err.required = amount;
      throw err;
    }
    await t.none(
      `INSERT INTO credit_txns (user_id, delta, reason) VALUES ($1, $2, $3)`,
      [userId, -amount, `transfer:to_key:${apiKeyId}:${modelId}`],
    );
    await t.none(
      `INSERT INTO api_key_credit_txns (api_key_id, model_id, delta, reason)
       VALUES ($1, $2, $3, $4)`,
      [apiKeyId, modelId, amount, 'topup:from_account'],
    );
  });
}

// Revoke：把所有钱包余额汇总退回账户 + 状态置 revoked
export async function revokeAndRefundAll(db, { userId, apiKeyId }) {
  return db.tx(async (t) => {
    // ...遍历所有非零钱包写退款 + 写账户充值 + UPDATE status = 'revoked'
  });
}
```

### 3.5 管理接口（routes/apiKeys.js）

走 JWT 鉴权（创建者管理自己的 key）。最少要 7 个端点：

```
GET    /api/keys/billed-models           # 暴露可计费的模型清单
GET    /api/keys                          # 列出我的 key（含每个钱包余额）
POST   /api/keys                          # 新建：返回完整 sk-（仅此一次）
GET    /api/keys/:id                      # 单条详情
GET    /api/keys/:id/reveal               # 解密返完整 sk-（加密存模式下用）
DELETE /api/keys/:id                      # Revoke + 自动退款
PATCH  /api/keys/:id/status               # disable / enable
POST   /api/keys/:id/topup                # body: { modelId, amount }
POST   /api/keys/:id/withdraw             # body: { modelId, amount }
```

### 3.6 对外 /v1 路由（OpenAI 兼容）

```js
// POST /v1/images/generations 文生图（同步等结果，5min 超时）
fastify.post('/v1/images/generations', { schema: ... }, async (req, reply) => {
  const apiKey = req.apiKey;
  const { model, prompt, n = 1, size = '1024x1024' } = req.body;
  // 1) 创建业务记录（generations.api_key_id = apiKey.id，user_id 也带）
  const gen = await createGeneration({ userId: apiKey.userId, apiKeyId: apiKey.id, ... });
  // 2) 扣 (key, model) 钱包
  await deductKeyCredits(db, { apiKeyId: apiKey.id, modelId: model, generationId: gen.id, type: 'image', params: { n, model } });
  // 3) 投递队列 + 同步轮询等终态（5min 上限）
  await enqueueImageJob({ ... });
  const final = await awaitGenerationDone(gen.id, { timeoutMs: 300_000 });
  // 4) 拉结果转 b64_json，OpenAI 严格格式返
  return { created: Date.now() / 1000 | 0, data: [{ b64_json: ... }] };
});

// 视频走 jobs 异步模型（生成时间 > 5min 不能同步等）：
//   POST /v1/videos/generations  → { id, status: 'queued', created_at }
//   GET  /v1/videos/jobs/:id     → { id, status, video?: { url }, error? }
```

**worker 失败退款链路**：worker catch 块反查 `generations.api_key_id`，非空走 `refundKeyCredits`，空走原账户 `refundCredits`。

---

## 4. 前端管理页（最少 1 个页面）

```
[ + 新建 Key ]                                              账户余额: 5000

┌─ smoke-test  [ACTIVE]                                         钱包合计  ┐
│  sk-AbCdEfGh...                                                   100  │
│  创建于 2026-05-16 22:30  ·  最近使用 23:15                              │
│                                                                       │
│  IMG  GPT-Image-2   gpt-image-2          100  [充值] [回收]            │
│  IMG  Banana 2      nano-banana            0  [充值] [回收]            │
│  IMG  Banana Pro    banana-pro             0  [充值] [回收]            │
│  VID  Seedance 2.0  doubao-seedance-2.0    0  [充值] [回收]            │
│                                                                       │
│  [查看完整 Key]  [禁用整条 Key]                          [撤销并退款]    │
└───────────────────────────────────────────────────────────────────────┘
```

3 个模态框：
1. **CreateModal** — 输入名字 → POST /api/keys → 弹 RevealKeyModal
2. **RevealKeyModal** — 一次性大字展示 sk-xxx + 复制按钮 + ⚠ 警告
3. **TransferModal** — 选钱包 + 输金额 → POST /api/keys/:id/topup 或 /withdraw

> **关键交互**：创建后**立即**弹 RevealKeyModal，**全屏遮罩、强制点击关闭**。客户体验上"一次性展示"必须明显，否则他点完没看就关掉，回头找不到 key 来烦你。

---

## 5. 测试链路（必跑 3 步）

```bash
# Step 1: 创建 key → 后端打出完整 sk-xxx（仅本次）
curl -X POST http://localhost:3001/api/keys \
  -H "Authorization: Bearer <JWT>" -H "Content-Type: application/json" \
  -d '{"name":"smoke"}'
# → { "id": "...", "key": "sk-AbCdEfGh...", "wallets": [{"modelId":"...","credits":0}, ...] }

# Step 2: 划拨 10 积分进 gpt-image-2 钱包
curl -X POST http://localhost:3001/api/keys/<id>/topup \
  -H "Authorization: Bearer <JWT>" -H "Content-Type: application/json" \
  -d '{"modelId":"gpt-image-2","amount":10}'

# Step 3: 用 sk-xxx 调对外接口（注意是 Bearer sk-xxx，不是 JWT）
curl -X POST http://localhost:3001/v1/images/generations \
  -H "Authorization: Bearer sk-AbCdEfGh..." -H "Content-Type: application/json" \
  -d '{"model":"gpt-image-2","prompt":"a cat","n":1,"size":"1024x1024"}'
# → { "created": ..., "data": [{"b64_json": "iVBOR..."}] }

# Step 4: 验证扣费
psql -c "SELECT model_id, SUM(delta) FROM api_key_credit_txns WHERE api_key_id='<id>' GROUP BY model_id"
# → gpt-image-2 | 9   ✓ 扣了 1
```

也可以用 Python 一句话验证（openai-sdk 兼容性测）：
```python
from openai import OpenAI
client = OpenAI(api_key="sk-AbCdEfGh...", base_url="http://localhost:3001/v1")
resp = client.images.generate(model="gpt-image-2", prompt="a cat", n=1, size="1024x1024")
```

---

## 6. 部署前 checklist

- [ ] **`API_KEY_ENC_KEY` 在生产环境用 `openssl rand -hex 32` 重新生成**（**不能跟开发环境用同一个**）
- [ ] `.env` 文件权限收到 `chmod 600`，避免同机其它进程读到 master key
- [ ] 数据库 backup 加密存储（备份里包含 key_ciphertext，泄漏即 = .env 泄漏）
- [ ] `/v1/*` 路径加入 nginx rate limit（防恶意刷量打爆队列）
- [ ] 监控：`api_key_credit_txns` 日增长率突增 → 可能某客户 key 被滥用
- [ ] 文档：把 base_url、模型清单、错误码给客户看（直接对齐 OpenAI 文档省心）
- [ ] **同步接口 5min 超时的语义**：客户必须知道 "504 后 key 余额可能已扣"——文档明示别让客户重试

---

## 7. 容易踩的坑

### 7.1 余额双写漂移
**别在 api_keys 表加 `credits` 列**。强诱惑：列表查询快。但任何 INSERT 流水都要同时 UPDATE 这一列，事务内一旦失败就漂移。统一走 `SUM(api_key_credit_txns.delta)`。

### 7.2 advisory lock 锁错粒度
`pg_advisory_xact_lock(hashtext('<api_key_id>'))` 会让同 key 不同模型的并发扣全部串行 —— 性能损失。锁的 hash key 一定要带 model_id：`hashtext('<api_key_id>:<model_id>')`。

### 7.3 SDK 多传字段被 schema 拒
OpenAI SDK 在请求体里偷偷塞 `output_format` / `user` 等字段。后端 schema 写 `additionalProperties: false` 会 400。**白名单要包容**或 set `additionalProperties: true`。

### 7.4 5min 同步超时 + 扣费已发生
客户拿到 504 后会重试 → 又扣一次 + worker 又跑 → 双倍扣费。文档警告 + 加 idempotency_key 字段去重（按 prompt 内容 hash 30s 内查重）。

### 7.5 删用户时 cascade race
generations 表有 user_id ON DELETE CASCADE，加 api_key_id ON DELETE SET NULL 后，删 user 时多 FK 同时触发顺序未定。**不要在 generations 上加 CHECK 约束（如 "session_id 和 api_key_id 至少有一个非空"）**——应用层在 INSERT 时强制即可。

### 7.6 revoke 没有自动退款
客户撤销不活跃的 key 后，钱包剩余的积分如果留在 api_key_credit_txns 表里"挂账"，他要"退到账户"还得手动操作。**revoke 接口必须遍历所有非零钱包、汇总退账户、单事务完成**。

### 7.7 prefix 长度太短
前 8 字 prefix 不够运维识别。建议 11 字（"sk-" + 8 字），列表显示 "sk-AbCdEfGh..." 一眼能区分多条 key。

---

## 8. 工作量分块（参考 NEXUS 实战）

| Block | 范围 | 工时 |
|-------|------|------|
| A | migration + db helper + 鉴权中间件 | 1 h |
| B | /api/keys CRUD + 划拨/回收 | 1 h |
| C | 前端管理页 + 3 个模态 | 2 h |
| D | /v1/* 对外接口（最少 generations） | 2 h |
| E | /v1/* 补齐（edits + videos jobs） | 2 h |
| F | 加密存 + reveal 接口 + UI 按钮 | 0.5 h |

共 ~8.5 h（1 工作日）。

---

## 9. 扩展点

完成核心后按需加：

- **周期性额度重置**：daily_quota / monthly_quota 字段 + cron 重置（适合"每月给客户 X 积分"模式）
- **QPS / 并发限速**：Redis ZSET 滑动窗口，按 key 维度
- **IP 白名单**：api_keys 加 allowed_ips 字段，鉴权时 INET 比对
- **Webhook 通知**：客户的 sk- 调用完成后回调他的 URL（异步任务必需）
- **多组织 / 团队共享 key**：sk- 不再归个人 user，归 team_id（需配套组织体系）

---

## 一句话总结

把现有 SaaS 的"按 user 扣余额"复制成"按 (sk, model) 扣余额"，多加一个鉴权分支 + 一套钱包流水 + 一个管理页面。客户用 openai-sdk 改 base_url 就能跑通。
