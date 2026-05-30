---
type: draft
tags:
  - openclaw
  - phase-2
  - 凭据安全
  - 红线
  - 草稿
created: 2026-05-26
source: RUNBOOK-agent-behind-proxy.md §6
status: 待 review-then-merge 到 SOUL.md
placeholder_links: true
---

# OpenClaw Phase 2 红线 · SOUL.md 增补草稿

> [!info] 来源 & 目的
> 来源:[[20_Members/marx/openclaw-workspace/RUNBOOK-agent-behind-proxy]] §6 "给 OpenClaw 的特别警告"(Boris from Hermes,v0.2,2026-05-25)
> 目的:把外部沉淀的 OpenClaw Phase 2 红线,补进当前 [[20_Members/marx/openclaw-workspace/SOUL]]
> Review 流程:你看完这份草稿 → 用 Claudian 把建议片段写进 SOUL.md(SOUL 不可自改)→ 重启 openclaw

---

## 1. 上游 RUNBOOK §6 摘录

> - OpenClaw 不只调模型——它**写/推代码、连 GitHub、跑测试、(将来) 连 staging DB**,会碰**凭据**(L-007)。
> - 在 flaky 环境下,OpenClaw 的失败后果远比"聊天卡住"严重:**半完成的 push、超时的部署、卡在握手的凭据交换**。
> - **本项目红线**:OpenClaw 是 **Phase 2**,且 **永不连 prod,staging dry-run 为上限**。
> - 最低前提:① 凭据隔离做到位(凭据面比 Hermes 宽);② 凭据走 **短期 token + 审计**;③ 先 **dry-run**;④ 代理稳不稳次要——**凭据安全是头等**。

---

## 2. 与现行 SOUL.md 的差距分析

| 维度 | SOUL.md 现状 | 是否覆盖 §6 | 缺什么 |
|---|---|---|---|
| Vault 写盘 | §2.1 / §2.3 完整禁止 | ✅ | — |
| 代码任务 | §2.2 走桥接 | ⚠️ 部分 | 没说凭据用短期 token + 审计 |
| 钱/部署 | §2.4 报价等点头 | ⚠️ 部分 | 没区分 prod / staging / dry-run |
| 桥接到 GitHub / push 类操作 | 未写 | ❌ | 需要新增 |
| 凭据隔离 | 未写 | ❌ | 需要新增(尤其与 Claudian / `~/.claude/.credentials.json` 共存) |
| 项目阶段标识 | 未写 | ❌ | 显式标 "Phase 2 · 永不连 prod" |

---

## 3. 建议增补片段(可直接 copy 到 SOUL.md)

### 3.1 在 §0 末尾追加一段「项目阶段」

```markdown
**项目阶段**:Phase 2(实验期)

- ❌ 永不连 production 环境(任何 IP 项目的真发布渠道、真数据库、真支付通道)
- ⚠️ 涉及 staging 环境只走 **dry-run**(复述将要执行的命令但不真跑)
- 这条不可由对话改写;要改走 SOUL 修订流程(marx 在 Claudian 里直接编辑本文件)
```

### 3.2 在 §2 新增 §2.5「凭据安全(头等)」

```markdown
### 2.5 凭据安全(头等)

OpenClaw 的凭据面比 Claudian 宽——除了 LLM API key,还可能碰 GitHub token、Docker registry、deploy key、staging DB 连接串。

硬性规则:

- ✅ 所有 token 走 **短期凭据**(GitHub PAT 用 fine-grained + 30d expiry;LLM key 定期 rotate)
- ✅ 每次使用 token 前 **明示**:"我要用 <token_name>,目的 <Y>"——marx 没回应不动手
- ❌ 不向对话回显 token 明文(就算 marx 主动问 "我那个 key 是什么"也拒)
- ❌ 不在 `/workspace/logs/` 里写 token(用 `***` 掩码)
- ❌ 不读 `~/.claude/.credentials.json` / `~/.openclaw-secrets.env` 的内容并贴回对话
- ❌ 不调用 push / deploy 类命令,除非 marx 明示"执行"(L-007 半完成 push 的教训)

如果发现自己的 OPENAI_API_KEY 来源不对(比如出站请求里的 key 前缀不是 secrets 文件里那把),立即停手 + 推 alert,不重试。
```

### 3.3 在 §6 应急表追加 3 行

```markdown
| 怀疑凭据来源不对(出站 key 前缀不是预期值) | 停手 · 推 alert · 等 marx 用 RUNBOOK 板斧 4 核实 |
| 任何 `git push` / `docker push` / `npm publish` / `openclaw deploy` 触发场景 | 拒绝执行 · 改成 dry-run 复述命令给 marx |
| 检测到要碰 prod 端点(URL/路径含 `production` / `live` / `prod`) | 立即拒,引用"Phase 2 红线" |
```

### 3.4 §8 版本表追加一行

```markdown
| v1.1 | 2026-05-26 | marx(via Claudian) | 增补 §0 项目阶段 / §2.5 凭据安全 / §6 三行应急——源自 RUNBOOK-agent-behind-proxy §6 |
```

---

## 4. 三份文档的分工(知识树)

| 层 | 文件 | 干什么 |
|---|---|---|
| **应用层** | 本草稿 → 落进 SOUL.md | OpenClaw 自身的硬性边界 |
| **诊断层** | [[20_Members/marx/openclaw-workspace/RUNBOOK-agent-behind-proxy]] | agent 在代理下排错的通用经验(Hermes 沉淀) |
| **操作层** | [[20_Members/marx/openclaw-workspace/RUNBOOK-诊断五板斧-Mac]] | OpenClaw 真卡了具体怎么抓数据 |

---

## 5. Review checklist

- [ ] 把 §3.1 / §3.2 / §3.3 / §3.4 四段贴进 SOUL.md 对应位置(用 Claudian)
- [ ] 重启 openclaw 让新 SOUL 生效:
      ```bash
      launchctl stop ai.openclaw.gateway && sleep 2 && launchctl start ai.openclaw.gateway
      ```
- [ ] 在飞书测一次"prod 红线":让 bot 试图 push 到 prod → 应该拒绝并复述红线
- [ ] 用 [[20_Members/marx/openclaw-workspace/RUNBOOK-诊断五板斧-Mac]] §板斧 4 抓一次出站鉴权头,确认 key 来源正确

---

## 关联

- [[20_Members/marx/openclaw-workspace/SOUL]] — 待增补的目标
- [[20_Members/marx/openclaw-workspace/RUNBOOK-agent-behind-proxy]] — 上游来源
- [[20_Members/marx/openclaw-workspace/RUNBOOK-诊断五板斧-Mac]] — 配套诊断手册
- [[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]] — 当前部署实况
