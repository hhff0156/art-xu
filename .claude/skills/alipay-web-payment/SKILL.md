---
name: alipay-web-payment
description: 支付宝「电脑网站支付」集成实战(Node.js)。触发关键词:"接支付宝 / 电脑网站支付 / 网页扫码付款 / alipay 集成" 或 "alipay web payment / pc website payment integration". 不适用:App 支付 / 当面付 / 微信支付(另一套)。
owner: an
version: 0.1
cross-tool: true
---

# 支付宝「电脑网站支付」集成 Skill（Node.js 通用）

> 提炼自 NEXUS STUDIO 实战集成。
> **适用场景**：Node.js 后端、SPA 前端、用户在浏览器扫码/登录付款的网页支付场景（不是 App / 不是当面付）。

---

## 0. 适用范围 & 不适合的场景

✅ **适合用本 Skill**：
- 「网页充值」「订单支付」「购买虚拟商品」这类同步下单 → 跳支付宝 → 异步通知到账
- 单次支付金额 1 ~ 50000 元区间
- 用户在 PC / 移动浏览器付款（手机扫桌面端二维码也行）

❌ **不适合**：
- App 内拉起支付宝 → 走「APP 支付」（用 `sdkExecute` 不是 `pageExec`）
- 线下扫码枪扫商家二维码 → 走「当面付」（要单独签约）
- 国际信用卡 → 支付宝不能用，走 Stripe / PayPal
- 订阅扣款 → 走「周期扣款」产品（单独签约）

---

## 1. 4 件套准备（开始前必须齐的）

| 项 | 来源 | 备注 |
|---|---|---|
| **AppID** | open.alipay.com 创建应用后分配 | 16 位数字串，正式 `2088xxx` 或 `2021xxx` |
| **应用私钥（RSA2）** | 你**自己生成**或用[支付宝密钥工具](https://opendocs.alipay.com/common/02kipl)生成 | base64 字符串，不带 `-----BEGIN/END-----` |
| **支付宝公钥（不是应用公钥！）** | 支付宝控制台「应用公钥」**登记你的公钥后**会显示「支付宝公钥」给你 | 这是支付宝用来签响应/通知的公钥，**只读** |
| **公网 HTTPS 域名** | 你买的并 ICP 备案的域名 + Let's Encrypt | 支付宝不接受 IP / localhost / 自签证书 |

### 5 件套（含商务）
- 已**签约「电脑网站支付」产品**（控制台「能力管理」里申请，需要营业执照）

> **三种公钥/私钥之间的关系**（这是最容易乱的部分）：
> - **应用私钥** = 你自己保管，签请求用，**不能泄漏**
> - **应用公钥** = 应用私钥配对的公钥，**你上传到支付宝控制台**让支付宝知道你是谁
> - **支付宝公钥** = 支付宝自己的公钥，**你用来验支付宝响应的签**，控制台展示给你抄走
>
> 即：你签请求用「应用私钥」，支付宝用「应用公钥」验你；支付宝签响应用「支付宝私钥（你看不到）」，你用「支付宝公钥」验它。

---

## 2. 后端实现（最小可用代码）

### 2.1 装 SDK
```bash
npm install alipay-sdk@^4
```

### 2.2 driver 文件 `src/services/payment/alipayProvider.js`

```js
import { AlipaySdk } from 'alipay-sdk';

const GATEWAY_PROD = 'https://openapi.alipay.com/gateway.do';
const GATEWAY_SANDBOX = 'https://openapi-sandbox.dl.alipaydev.com/gateway.do';

// time_expire 必须 'YYYY-MM-DD HH:mm:ss' Asia/Shanghai 时区（不是 ISO 8601）
function formatShanghaiTimestamp(date) {
  const sh = new Date(date.getTime() + 8 * 3600 * 1000);
  const pad = (n) => String(n).padStart(2, '0');
  return `${sh.getUTCFullYear()}-${pad(sh.getUTCMonth()+1)}-${pad(sh.getUTCDate())} ${pad(sh.getUTCHours())}:${pad(sh.getUTCMinutes())}:${pad(sh.getUTCSeconds())}`;
}

export class AlipayPaymentProvider {
  constructor() {
    const appId = process.env.ALIPAY_APP_ID;
    const privateKey = process.env.ALIPAY_APP_PRIVATE_KEY;
    const alipayPublicKey = process.env.ALIPAY_PUBLIC_KEY;
    if (!appId || !privateKey || !alipayPublicKey) {
      throw new Error('ALIPAY 4 件套缺一不可');
    }
    const gateway = process.env.ALIPAY_GATEWAY
      ?? (process.env.ALIPAY_SANDBOX === 'true' ? GATEWAY_SANDBOX : GATEWAY_PROD);

    this.sdk = new AlipaySdk({
      appId,
      privateKey,
      alipayPublicKey,
      signType: 'RSA2',
      gateway,
      timeout: 8000,
    });
  }

  // 生成「auto-submit form HTML」，由 backend 路由吐 text/html 给浏览器
  buildPageHtml({ orderNo, amountFen, description, returnUrl, notifyUrl, expireAt }) {
    return this.sdk.pageExec('alipay.trade.page.pay', {
      method: 'POST',
      bizContent: {
        out_trade_no: orderNo,                  // ≤ 32 字符，全局唯一
        product_code: 'FAST_INSTANT_TRADE_PAY', // 电脑网站支付固定值
        total_amount: (amountFen / 100).toFixed(2),  // 元为单位的字符串
        subject: description.slice(0, 256),
        time_expire: formatShanghaiTimestamp(expireAt),
      },
      returnUrl,
      notifyUrl,
    });
  }

  // 异步通知验签 + 提取关键字段
  async verifyNotify(rawBody) {
    if (!rawBody) return { valid: false };
    const params = Object.fromEntries(new URLSearchParams(rawBody));
    let valid = false;
    try {
      valid = this.sdk.checkNotifySignV2(params);
    } catch (err) {
      return { valid: false, error: err.message };
    }
    if (!valid) return { valid: false };
    return {
      valid: true,
      orderNo: params.out_trade_no,
      channelTradeNo: params.trade_no,
      amountFen: Math.round(parseFloat(params.total_amount ?? '0') * 100),
      paid: params.trade_status === 'TRADE_SUCCESS' || params.trade_status === 'TRADE_FINISHED',
    };
  }

  // 主动查单（兜底：webhook 漏了 / 延迟时使用）
  async queryOrder(orderNo) {
    try {
      const res = await this.sdk.exec('alipay.trade.query', {
        bizContent: { out_trade_no: orderNo },
      });
      const tradeStatus = res?.tradeStatus ?? res?.trade_status;
      return {
        paid: tradeStatus === 'TRADE_SUCCESS' || tradeStatus === 'TRADE_FINISHED',
        channelTradeNo: res?.tradeNo ?? res?.trade_no ?? null,
      };
    } catch (err) {
      return { paid: false, error: err.message };
    }
  }
}
```

### 2.3 下单路由 `routes/orders.js`（核心片段）

```js
// POST /api/orders/create —— 业务方发起下单
fastify.post('/api/orders/create', { schema: createSchema }, async (req, reply) => {
  const { packageId } = req.body;
  const pkg = findPackage(packageId);
  if (!pkg) return reply.code(400).send({ error: 'INVALID_PACKAGE_ID' });

  const orderNo = 'ord_' + randomUUID().replace(/-/g, '').slice(0, 24);  // ≤ 32 字符
  const expireAt = new Date(Date.now() + 15 * 60 * 1000);

  await insertOrder({ orderNo, userId: req.user.id, ...pkg, expireAt });

  // 不直接返支付宝 URL，返自家后端的 /api/orders/:orderNo/pay
  // 因为电脑网站支付协议是 form-POST，浏览器需要先拿到 HTML 才能跳
  return {
    orderNo,
    redirectUrl: `/api/orders/${orderNo}/pay`,
    expireAt,
    amountFen: pkg.amountFen,
  };
});

// GET /api/orders/:orderNo/pay —— 真正吐 auto-submit form HTML
fastify.get('/api/orders/:orderNo/pay', async (req, reply) => {
  const order = await findOrderForUser({ orderNo: req.params.orderNo, userId: req.user.id });
  if (!order) return reply.code(404).type('text/plain').send('Not found');
  if (order.status !== 'PENDING') return reply.code(409).type('text/plain').send('Bad state');
  if (order.expire_at < new Date()) return reply.code(410).type('text/plain').send('Expired');

  const provider = getPaymentProvider();
  const html = provider.buildPageHtml({
    orderNo: order.order_no,
    amountFen: order.amount_fen,
    description: order.description,
    returnUrl: `https://YOUR_DOMAIN/orders/${order.order_no}`,
    notifyUrl: `https://YOUR_DOMAIN/webhooks/order/alipay`,
    expireAt: order.expire_at,
  });
  return reply.type('text/html; charset=utf-8').send(html);
});
```

### 2.4 异步通知 webhook `routes/orderWebhooks.js`

```js
// POST /webhooks/order/alipay —— 支付宝异步通知
// ⚠️ 这个路由必须在 PUBLIC_PREFIXES 白名单里（不走 JWT），鉴权靠 RSA2 签名
fastify.post('/webhooks/order/alipay', async (req, reply) => {
  const rawBody = req.rawBody;  // app.js 里要给 application/x-www-form-urlencoded 加 parser 留 rawBody
  if (!rawBody) return reply.type('text/plain').code(400).send('fail');

  const provider = getPaymentProvider();
  const verdict = await provider.verifyNotify(rawBody);
  if (!verdict.valid) return reply.type('text/plain').code(400).send('fail');

  // 验签通过但未支付（WAIT_BUYER_PAY 等）—— ack 不结算，避免支付宝重发
  if (!verdict.paid) return reply.type('text/plain').send('success');

  // 金额一致性检查（防 trade_no 被改包冒充其他订单）
  const order = await findOrderByOrderNo(verdict.orderNo);
  if (!order) return reply.type('text/plain').send('success');  // 脏数据，吞掉避免重发
  if (order.amount_fen !== verdict.amountFen) {
    return reply.type('text/plain').code(400).send('fail');
  }

  // 幂等结算（CAS PENDING→PAID + credit_txns.ref_order_no UNIQUE）
  try {
    await settleOrder({
      orderNo: verdict.orderNo,
      channelTradeNo: verdict.channelTradeNo,
      amountFen: verdict.amountFen,
    });
  } catch (err) {
    const benign = ['ORDER_ALREADY_PAID', 'ORDER_EXPIRED', 'ORDER_BAD_STATE'];
    if (benign.includes(err.code)) {
      return reply.type('text/plain').send('success');  // 已结算/已过期，吞重发
    }
    return reply.type('text/plain').code(500).send('fail');  // DB 抖动，让支付宝重发
  }

  return reply.type('text/plain').send('success');  // ⚠️ 必须 plaintext "success"，不是 JSON
});
```

### 2.5 form-urlencoded parser（注册一次即可）

```js
// app.js
app.addContentTypeParser(
  'application/x-www-form-urlencoded',
  { parseAs: 'string' },
  (req, body, done) => {
    req.rawBody = body;  // 验签需要原始字节
    try {
      done(null, body.length === 0 ? {} : Object.fromEntries(new URLSearchParams(body)));
    } catch (err) {
      err.statusCode = 400;
      done(err, undefined);
    }
  },
);
```

### 2.6 前端调用

```js
// RechargeModal.jsx
const order = await fetch('/api/orders/create', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
  body: JSON.stringify({ packageId }),
}).then(r => r.json());

// 浏览器顶层导航发不了 Authorization 头，token 走 query.token 让后端兜底
const target = `${order.redirectUrl}?token=${encodeURIComponent(token)}`;
window.location.href = target;  // 浏览器跳到 /api/orders/:orderNo/pay
// 后端吐 form HTML，浏览器自动 submit 到 openapi.alipay.com，进入收银台
```

---

## 3. 数据库 schema 要求

`orders` 表至少要这些字段：

```sql
CREATE TABLE orders (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  order_no        TEXT NOT NULL UNIQUE,        -- 业务订单号，≤ 32 字符
  user_id         UUID NOT NULL REFERENCES users(id),
  channel         TEXT NOT NULL,                -- 'alipay' / 'wechat' / 'mock'
  amount_fen      INTEGER NOT NULL,             -- 金额（分），永远整数，避免浮点
  description     TEXT NOT NULL,
  status          TEXT NOT NULL DEFAULT 'PENDING',  -- PENDING / PAID / EXPIRED / CANCELLED
  channel_trade_no TEXT,                        -- 支付宝 trade_no（结算后写入）
  expire_at       TIMESTAMPTZ NOT NULL,
  paid_at         TIMESTAMPTZ,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 关键索引
CREATE INDEX idx_orders_user_created ON orders(user_id, created_at DESC);
CREATE INDEX idx_orders_pending_expire ON orders(expire_at) WHERE status = 'PENDING';
```

积分到账表，**幂等约束**：
```sql
CREATE TABLE credit_txns (
  id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id       UUID NOT NULL,
  delta         INTEGER NOT NULL,
  reason        TEXT NOT NULL,
  ref_order_no  TEXT UNIQUE,  -- ⚠️ 同一订单只能记一次充值流水，防 webhook 重发重复加积分
  created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

---

## 4. 关键技术要点（踩过的坑总结）

### 4.1 「missing-signature-config」错误的解
原因：你应用私钥能签出表单，但**支付宝控制台没登记你应用的公钥**，导致它拿不到你公钥来验签。

修复：
1. 用[密钥工具](https://opendocs.alipay.com/common/02kipl)生成 RSA2 密钥对
2. 把**应用公钥**贴到控制台「开发设置」→「接口加签方式」→「应用公钥」
3. 控制台保存后会显示「支付宝公钥」，**复制到你 `.env` 的 `ALIPAY_PUBLIC_KEY`**

### 4.2 base64 密钥必须裸字符串
`.env` 里**不带** `-----BEGIN RSA PRIVATE KEY-----` 头尾包裹，**不带** 换行。alipay-sdk v4 内部自动加 PKCS#8 / X.509 包裹。

### 4.3 electric website pay = form POST，不是 URL 跳转
- **错**：`window.location.href = 'https://openapi.alipay.com/gateway.do?app_id=...&sign=...'`
- **对**：后端用 `pageExec` 生成 HTML，里面是 `<form action="..." method="POST">` + auto-submit script，浏览器渲染后自动 submit

### 4.4 异步通知 body 是 form-urlencoded
**不是** JSON。必须用 raw body 字节做 RSA2 验签，**不能信 Fastify/Express parse 后的对象**（字段顺序可能丢）。

### 4.5 异步通知响应必须 plaintext `"success"`
- **错**：`reply.send({ ok: true })` → 支付宝认为没收到，**会重发最多 8 次**（按 1m/5m/10m/30m/1h/2h/6h/15h 节奏）
- **对**：`reply.type('text/plain').send('success')`

### 4.6 `out_trade_no` ≤ 32 字符
推荐格式：`ord_` + 24 字符 hex = 28 字符。**全局唯一**，**不能复用**。

### 4.7 `time_expire` 格式必须 `YYYY-MM-DD HH:mm:ss` Asia/Shanghai
**不是** ISO 8601。如果你的服务器跑在 UTC（Docker 默认），需要手动 +8h 偏移：
```js
const sh = new Date(date.getTime() + 8 * 3600 * 1000);
return `${sh.getUTCFullYear()}-${pad(sh.getUTCMonth()+1)}-${pad(sh.getUTCDate())} ${...}`;
```

### 4.8 改私钥必须 PM2 restart，不能 reload
SDK 在 constructor 里 init 一次，私钥已签进 sdk 实例。`pm2 reload` 是优雅替换工作进程，子进程的 SDK 实例**复用**老进程，导致新密钥不生效。
```bash
pm2 restart <app> --update-env  # ✓
pm2 reload <app>                 # ✗ 改私钥时无效
```

### 4.9 幂等性靠 DB 约束兜底
不要在 webhook 处理里靠"检查 status 再 UPDATE"做幂等。**两个并发 webhook 同时来**会双扣双加积分。
- 用 CAS：`UPDATE orders SET status='PAID' WHERE order_no=$1 AND status='PENDING' RETURNING id` → 抢到 1 行的进程才结算
- 用 UNIQUE：`credit_txns.ref_order_no UNIQUE` → 第二次 INSERT 失败

### 4.10 金额一致性检查
异步通知里**必须**验证 `verdict.amountFen === order.amount_fen`。否则攻击者可能：
1. 拿到你 form HTML
2. 改 total_amount 为 0.01 元
3. 真的付 0.01 元
4. 你按通知里的金额给加 100 积分 → 损失

代码示例：
```js
if (order.amount_fen !== verdict.amountFen) {
  log.error({ expected: order.amount_fen, got: verdict.amountFen }, '金额不匹配');
  return reply.type('text/plain').code(400).send('fail');
}
```

### 4.11 浏览器顶层导航不能发 Authorization 头
`window.location.href = '/api/orders/xxx/pay'` 这种顶层跳转，浏览器**不会**带 `Authorization: Bearer ...` 头。
**解决**：让后端鉴权 middleware 支持 `?token=` query 兜底（跟 SSE 一样的处理）：
```js
let token = req.headers.authorization?.slice(7) || req.query.token;
```

### 4.12 沙箱 vs 正式
- 沙箱网关：`https://openapi-sandbox.dl.alipaydev.com/gateway.do`
- 正式网关：`https://openapi.alipay.com/gateway.do`
- **沙箱专用 AppID** 跟正式不互通。沙箱 AppID 跟密钥都从 [沙箱页面](https://open.alipay.com/develop/sandbox/account)单独拿。
- 沙箱有 100 万虚拟余额买家账号可付款测试

---

## 5. 支付宝控制台必做的几件事（按顺序）

1. **创建应用**：`open.alipay.com` → 我的应用 → 创建。审核 1~3 天。
2. **签约「电脑网站支付」产品**：应用详情页 → 能力管理 → 添加产品 → 电脑网站支付。需要营业执照。审核 1~3 天。
3. **设置应用公钥**：开发设置 → 接口加签方式 → 应用公钥 → 粘你的公钥。立即生效。
4. **拿支付宝公钥**：上一步保存后会显示「支付宝公钥」，复制走存到 `.env`。
5. **配应用网关**：开发设置 → 应用网关 = `https://YOUR_DOMAIN/webhooks/order/alipay`
6. **配授权回调地址**：开发设置 → 授权回调地址 = `https://YOUR_DOMAIN/orders`
7. **应用上线**：在「应用信息」里点「上线」（沙箱阶段可跳过）

---

## 6. 故障排查表

| 现象 | 原因 / 解 |
|---|---|
| 跳转后落到 `支付宝/error` 页 500 | 通常是 AppID 跟环境不匹配（沙箱号打到正式网关） |
| `missing-signature-config` | 控制台没登记应用公钥（或登记的不是当前私钥配对的） |
| `应用 APP_ID xxx 不存在或未签约` | 没签约电脑网站支付产品，去控制台「能力管理」加 |
| `sign_type 错误` | 你 SDK 用了 RSA1，把 `signType: 'RSA2'` 加上 |
| webhook 一直被支付宝重发 | 你没返 plaintext `"success"`，检查 Content-Type 和 body |
| webhook 验签 `valid: false` | rawBody 跟 parse 顺序不一致；用 `URLSearchParams(rawBody)` 重新 parse |
| 用户付完跳回前端但显示"未支付" | `queryOrder` 兜底没接好；前端轮询 `status` 时后端漏了主动查 |
| 改私钥后还报老 key 的错 | `pm2 restart` 不是 reload |

---

## 7. 测试方法

### 7.1 单元测试（不发外部请求）
```js
// 验证 SDK 能成功签出 form HTML
const provider = new AlipayPaymentProvider();
const html = provider.buildPageHtml({
  orderNo: 'test_' + Date.now(),
  amountFen: 100,
  description: 'unit test',
  returnUrl: 'https://example.com/return',
  notifyUrl: 'https://example.com/notify',
  expireAt: new Date(Date.now() + 15*60*1000),
});
assert(html.includes('alipay.trade.page.pay'));
assert(html.match(/action="([^"]+)"/));  // 含 form action
```

### 7.2 沙箱端到端
1. `.env` 切沙箱 AppID + 沙箱网关
2. 用沙箱买家账号付款（[沙箱页面](https://open.alipay.com/develop/sandbox/account)里有测试账号 + 100 万余额）
3. 验证异步通知正常打到你 webhook
4. 验证积分到账

### 7.3 生产小额验证
正式环境第一次走通流程时，**用 1 元小额订单**测试，确认到账后再开放真实金额。**别第一次就 100 元**，万一 webhook 异常你得手动对账。

---

## 8. 安全 checklist

- [ ] 应用私钥**永远不进 git**（.gitignore 排除 .env）
- [ ] 应用私钥**轮换流程**：生成新密钥对 → 控制台换应用公钥 → 改 .env → pm2 restart（5 分钟流程，写进文档）
- [ ] webhook 路由**必须验签**，不能因为 body 长得像合法字段就信
- [ ] 金额来源**只信服务端套餐表**，前端传 packageId，金额从 DB 查
- [ ] webhook 验金额一致性（`order.amount_fen === verdict.amountFen`）
- [ ] 订单过期 cron（PENDING 超时改 EXPIRED，防数据库越积越多）
- [ ] 退款流程接好（`alipay.trade.refund`，本 Skill 没涉及但生产必备）

---

## 9. 这套 Skill 复用到其它项目

最小迁移成本：

1. **抄 4 个文件**：`alipayProvider.js` / `orders.js` / `orderWebhooks.js` / `app.js` 的 parser 片段
2. **`.env` 加 4 个字段**：`ALIPAY_APP_ID` / `ALIPAY_APP_PRIVATE_KEY` / `ALIPAY_PUBLIC_KEY` / `ALIPAY_GATEWAY`
3. **migration 加 2 张表**：`orders` + `credit_txns`（或类似的"业务到账记录表"）
4. **前端**：在充值/购买入口调 `/api/orders/create` 拿 redirectUrl，跳转
5. **控制台**：登记新项目的应用公钥 + 签约「电脑网站支付」

业务相关的：
- 套餐表（`RECHARGE_PACKAGES`）按自己业务定
- 结算函数 `settleOrder` 里业务侧动作（加积分 / 解锁会员 / 发货）按自己业务写

---

## 10. WeChat Pay 的差异（顺手记一笔）

如果未来要加微信支付，**核心差异**：

| 维度 | Alipay | WeChat Pay |
|---|---|---|
| 验签方式 | RSA2 | HMAC-SHA256 (V2) 或 RSA-SHA256 (V3) |
| 应用证书 | 只需密钥对 | V3 必须 `apiclient_cert.p12` 商户证书文件 |
| 异步通知 body | application/x-www-form-urlencoded | application/xml (V2) 或 JSON (V3) |
| 沙箱 | 有 | V3 已经废弃沙箱，只能在正式环境用 1 分钱测 |
| SDK | `alipay-sdk` 官方维护 | V3 推荐 `wechatpay-node-v3`，社区维护 |

实现路径同 Alipay：driver + create order route + webhook，挂在 `PaymentProvider` 抽象后面，业务无感切换。

---

> **关键经验**：支付集成的难点不是代码，是**控制台配置 + 密钥关系 + 异步通知幂等**这三件事。
> - 控制台配错（公钥没登记 / 没签约产品）→ 跳转就报错，**5 分钟能定位**
> - 密钥关系搞混（应用公钥 vs 支付宝公钥）→ 通常导致 `sign verify fail`，**翻文档 30 分钟搞清楚**
> - 异步通知没幂等（重发导致重复加积分）→ **生产环境踩到才会发现，损失实打实的钱**
>
> 三件事里最重要的是**幂等性**，代码上线前务必走一次「同一订单 webhook 触发两次」的压力测试。
