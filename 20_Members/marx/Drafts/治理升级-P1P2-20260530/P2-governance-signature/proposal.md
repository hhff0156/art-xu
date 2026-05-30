---
type: 设计
tags:
  - 治理
  - 签名
  - hook
  - 待审
status: 草稿（已按 marx 2026-05-30 决策收口）
created: 2026-05-30
updated: 2026-05-30
---

# P2 · canon 实名签名机制 · 设计

> **本文档已于 2026-05-30 按 marx 决策收口为"只对 canon 一档强制"**。
> 早期"弱档/强档双层"设计已废弃。完整决策见 ../README.md「marx 决策收口」节。

## 问题陈述

CLAUDE.md 多处依赖 honor-system：

| 现有 | 问题 |
|---|---|
| 「晋升 lesson」要求 AI 复述 + 用户回"确认" | 任何 agent（飞书桥 / claudian-bridge / 外部 LLM）能模仿 marx 回"确认" |
| 「治理改动 commit」要求逻辑单元清晰，但**谁触发**不可验证 | git 看到 author=marx，但实际是哪个 agent 写的不可知 |
| 「canon 改动需 IP 团队 review」靠 PR + 人 review | commit 前没拦截，commit 后才发现已污染 |

**核心缺口**：无法证明「这次 canon 改动真是 marx 本人当场授权」。

## 目标（决策收口后）

**只对 canon 一档强制实名签名**：

| 路径模式 | 验签策略 |
|---|---|
| `**/canon/**` | 必须 HMAC-SHA256 强档 |
| `**/超canon/**` | 必须 HMAC-SHA256 强档 |
| `**/_canon-*/**` | 必须 HMAC-SHA256 强档 |
| `**/方法论银行/**` | 必须 HMAC-SHA256 强档 |
| 其他治理类（CLAUDE.md / SOUL.md / .claude/ / .obsidian/ / 团队共享配置 / `_templates/` / `task/lessons/` / `00_Team/`...） | **不验签**，继续走 honor-system + P1 副审 hook |
| 非治理路径 | 直接放行 |

**为什么这样砍**（marx 2026-05-30 决策依据）：
- 普通治理改动 marx 高频做（CLAUDE.md 每月 5-10 次、SOUL.md 不定期），每次都签会变成肌肉记忆而非有意识防伪 → 反而失去防伪意义
- canon 类污染代价**指数级**高于其他治理（一条假 canon 会污染所有依赖它的剧本/分镜/世界观，恢复成本远超 CLAUDE.md 错改）
- P1 副审 hook 仍兜底其他治理路径——AI 改 CLAUDE.md 会被 codex 看一眼出意见，已经比纯 honor-system 强一层

## token 格式（仅一档：HMAC 强档）

JSON，单对象，文件路径 `~/.openclaw/governance.token`：

```json
{
  "op": "edit",
  "target": "2-领域 Areas/IDB-IP/canon/world.md",
  "issued_at": 1733846400,
  "expires_at": 1733846580,
  "nonce": "a1b2c3d4e5f6...32hex",
  "strong": true,
  "signature": "hex(HMAC-SHA256(secret, 'edit|<target>|<issued>|<exp>|<nonce>'))",
  "signed_by": "marx@local-mac"
}
```

| 字段 | 说明 |
|---|---|
| `op` | `edit` / `write` / `delete` / `move` |
| `target` | vault 相对路径（精确到文件，不接受目录通配） |
| `issued_at` / `expires_at` | UNIX timestamp，默认 TTL 180s（3 min） |
| `nonce` | 32 hex chars，防重放 |
| `strong` | 永远 `true`（弱档 flag 仅 sign CLI 接受，hook 不消费弱档） |
| `signature` | HMAC-SHA256(`~/.openclaw/governance.secret`, "op\|target\|issued\|expires\|nonce") |
| `signed_by` | `whoami@hostname`（非防伪，仅 audit 用） |

## 验签流程（hook 视角）

```
1. PreToolUse(Edit|Write|NotebookEdit) 触发 governance_signature_verify.py
2. 读 vault_rel = 相对路径
3. 若不匹配 canon 4 条 pattern → exit 0（放行，不检查）
4. 若 GOVERNANCE_SIGNATURE_BYPASS=1 → 留 audit、放行
5. 读 ~/.openclaw/governance.token
   - 不存在 → exit 2「未签名，跑 sign_governance.py」
   - JSON 坏 → exit 2「token 损坏」
6. 验 op：必须 ∈ {edit, write}（按 tool_name 推断）
7. 验 target：必须 == vault_rel
8. 验时间：now ∈ [issued_at, expires_at]
9. 验 nonce 未重放（~/.openclaw/governance-nonces.log）
10. 验 strong=true（弱档直接拒）
11. 读 ~/.openclaw/governance.secret，算 HMAC，对比
12. 全部通过：删 token、记 nonce、记 audit、exit 0
```

## 签名 CLI（marx 用的 sign_governance.py）

用法：

```bash
# 改 canon（默认就是强档）
python ~/.openclaw/scripts/sign_governance.py --op edit \
    --target "2-领域 Areas/IDB-IP/canon/world.md"

# 自定义 TTL（默认 180s）
python ~/.openclaw/scripts/sign_governance.py --op edit \
    --target "2-领域 Areas/IDB-IP/canon/x.md" --ttl 600

# 查看当前 token
python ~/.openclaw/scripts/sign_governance.py --status

# 撤销当前 token
python ~/.openclaw/scripts/sign_governance.py --revoke

# 轮换 secret（所有过往签名作废）
python ~/.openclaw/scripts/sign_governance.py --rotate-secret
```

首次跑会自动生成 `~/.openclaw/governance.secret`：
- 32 字节随机（`secrets.token_bytes(32)`）→ hex 编码
- 权限 0600
- **CLI 会强提示：立刻离线备份；丢失 = 所有过往签名作废 + 须重置**

## 重放攻击防御

- token 验完立刻删（一次性）
- `nonce` 写进 `~/.openclaw/governance-nonces.log`，hook 拒绝相同 nonce 重用
- TTL 180s（极短，给攻击者抓 token 的窗口很小）

## ENV 控制

| ENV | 默认 | 含义 |
|---|---|---|
| `GOVERNANCE_SIGNATURE_BYPASS` | unset | 跳过验签（会 audit 留 bypass + 当前 whoami） |
| `GOVERNANCE_SIG_VERBOSE` | unset | 打印验签详情到 stderr |

## 与 P1 的协同

P1 副审 hook + P2 签名 hook 都挂在 `PreToolUse Edit|Write|NotebookEdit`，**串行**执行：

```
Edit canon/foo.md
   ↓
P1 副审 hook（codex 审）        ← 治理路径全部触发，canon 也触发
   ↓ exit 0
P2 签名 hook（验 token）        ← 只有 canon 4 条 pattern 触发
   ↓ exit 0
真正执行 Edit
```

```
Edit CLAUDE.md
   ↓
P1 副审 hook（codex 审）        ← 触发（CLAUDE.md 在治理路径）
   ↓ exit 0
P2 签名 hook（验 token）        ← 跳过（不在 canon 4 条），直接 exit 0
   ↓
真正执行 Edit                   ← honor-system + P1 副审兜底
```

任一 exit 2 → 直接拦。

## 摩擦评估（决策收口后）

| 场景 | 频率 | 加签名代价 |
|---|---|---|
| 改 canon | 每月 1-2 次 | +5s（跑 sign CLI） |
| 改 CLAUDE.md / SOUL.md / .claude/ | 每月 ~10 次 | **0**（不验签） |
| 改普通笔记 / IP 内容 | 每天数十次 | **0** |

总体：marx 一个月多花 ~10s。换 canon 实名签字。

## 已知限制

1. **不防 host 被入侵**：攻击者能 cat secret 就能伪造（任何签名方案的共同极限，需 mac FileVault 兜底）
2. **不防 marx 自己摆烂**：`GOVERNANCE_SIGNATURE_BYPASS=1` 一直开就完蛋——但 audit 留痕迹
3. **不防"签 A 改 B"**：token 绑定 target，AI 改不同文件直接失败；但 AI 可能让你"再签一次"（你要警觉）
4. **`signed_by` 非实名**：本机 `whoami@hostname` 字符串，伪造容易；防的是 agent 假装 marx，不是 root 攻击者

## 实操路径（落地清单详见 ../落地操作清单.md）

```
1. mkdir -p ~/.openclaw/scripts
2. Move sign_governance.py 到 ~/.openclaw/scripts/
3. mkdir -p .claude/hooks
4. Move governance_signature_verify.py 到 .claude/hooks/
5. 编辑 .claude/settings.json 加签名 hook 块
6. 跑一次 python ~/.openclaw/scripts/sign_governance.py --op edit --target "test-canon-path"
   → 第一次生成 ~/.openclaw/governance.secret，按提示离线备份
7. 测试：让 Claude 改 vault 内任意 canon/*.md，不签名应被拦
8. 签名后再让 Claude 改，应通过
9. 改 CLAUDE.md 不应被 P2 拦（只走 P1 副审）
```
