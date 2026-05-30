---
type: 设计
tags:
  - 治理
  - 签名
  - hook
  - 待审
status: 草稿
created: 2026-05-30
placeholder_links: true
---

# P2 · 治理操作实名签名机制 · 设计

## 问题陈述

CLAUDE.md 多处依赖 honor-system：

| 现有 | 问题 |
|---|---|
| 「晋升 lesson」要求 AI 复述 + 用户回"确认" | 任何 agent（飞书桥、claudian-bridge、外部 LLM）都能模仿 marx 回"确认" |
| 「治理改动 commit」要求逻辑单元清晰，但**谁触发**不可验证 | git 看到的 author 是 marx，但实际是哪个 agent 写的不可知 |
| 「治理 push」靠 `GOVERNANCE_PUSH_OK=1` ENV | ENV 是本机变量，任何能写本机 shell 的 agent 都能设 |
| 「canon 改动需 IP 团队 review」靠 PR + 人 review | 但 commit 前没拦截，commit 后才发现 |

**核心缺口**：无法证明「这次治理操作真是 marx 本人当场授权」。

## 目标

引入**双层签名**，把"AI 看到用户说确认"升级到"AI 看到 marx 本人当场签了名"：

| 档位 | 适用场景 | 机制 | 摩擦 |
|---|---|---|---|
| **弱档（token）** | 普通治理改动（CLAUDE.md、SOUL.md、.claude/、.obsidian/、settings.json、_templates/） | 一次性 token 文件 `~/.openclaw/governance.token`，AI 验完即删 | 跑一次 1s CLI |
| **强档（HMAC）** | 高危（canon / 超canon / `_canon-*` / 方法论银行 / 治理 push） | HMAC-SHA256(secret, op+target+nonce+ts) | 跑一次 1s CLI（同弱档但签内容更严） |

设计哲学：弱档防"agent 随手模仿"，强档防"恶意 agent 主动伪造"。真的攻击者能拿到本机 shell 还想签 canon——他要拿到 `~/.openclaw/governance.secret`（0600，只有 marx 用户能读），不是不可能但已经是「攻击者 = root 用户」的极端场景，到那一档 vault 治理已不是主战场。

## token 格式

JSON，单对象，文件路径 `~/.openclaw/governance.token`：

```json
{
  "op": "edit",
  "target": "CLAUDE.md",
  "issued_at": 1733846400,
  "expires_at": 1733846700,
  "nonce": "a1b2c3d4e5f6",
  "strong": false,
  "signature": null,
  "signed_by": "marx@local"
}
```

| 字段 | 弱档 | 强档 |
|---|---|---|
| `op` | `edit` / `write` / `delete` / `move` / `commit` / `push` | 同左 |
| `target` | vault 相对路径（精确到文件，不接受目录通配） | 同左 |
| `issued_at` | UNIX timestamp | 同左 |
| `expires_at` | 默认 `issued_at + 300`（5 min TTL） | 默认 `issued_at + 180`（3 min，更短） |
| `nonce` | 16 hex chars | 32 hex chars |
| `strong` | `false` | `true` |
| `signature` | `null` | `hex(HMAC-SHA256(secret, "{op}|{target}|{issued_at}|{expires_at}|{nonce}"))` |
| `signed_by` | `whoami@hostname` | 同左 |

## 验签流程（hook 视角）

```
1. PreToolUse(Edit|Write|NotebookEdit) 触发 governance_signature_verify.py
2. 读 vault_rel = 相对路径
3. 若不是治理路径 → exit 0（放行，不检查）
4. 若 GOVERNANCE_SIGNATURE_BYPASS=1 → 留 audit、放行
5. 读 ~/.openclaw/governance.token
   - 不存在 → exit 2「未签名」
   - JSON 坏 → exit 2「token 损坏」
6. 验 op：必须 ∈ {edit, write}（按 tool_name 推断）
7. 验 target：必须 == vault_rel
8. 验时间：now ∈ [issued_at, expires_at]
9. 若 high_risk_path(vault_rel) → 必须 strong=true，否则 exit 2「canon 必须强档」
10. 若 strong：
    - 读 ~/.openclaw/governance.secret（0600）
    - 算 HMAC-SHA256(secret, "{op}|{target}|{issued_at}|{expires_at}|{nonce}")
    - 不匹配 token.signature → exit 2「HMAC 不匹配」
11. 全部通过：
    - audit 落 ~/.openclaw/governance.log（含 nonce 防重放）
    - 删 token 文件
    - exit 0
```

## 签名 CLI（marx 用的 sign_governance.py）

用法：

```bash
# 弱档：改 CLAUDE.md
python ~/.openclaw/scripts/sign_governance.py --op edit --target CLAUDE.md

# 强档：改 canon
python ~/.openclaw/scripts/sign_governance.py --op edit --target "2-领域 Areas/IDB-IP/canon/world.md" --strong

# 自定义 TTL（默认弱 300s / 强 180s）
python ~/.openclaw/scripts/sign_governance.py --op write --target "20_Members/an/SOUL.md" --ttl 600

# 列当前是否有未消耗的 token
python ~/.openclaw/scripts/sign_governance.py --status
```

强档第一次跑时若 `~/.openclaw/governance.secret` 不存在，CLI 自动生成：
- 32 字节随机（`secrets.token_bytes(32)`）→ hex 编码
- 权限 0600
- 路径 `~/.openclaw/governance.secret`
- 提示 marx「secret 已生成，请离线备份；丢失即所有强档签名失效，需重生成」

## 高危路径定义（强档强制）

```python
HIGH_RISK_PATTERNS = [
    r".*/canon/.*",
    r".*/超canon/.*",
    r".*/_canon-[^/]+/.*",
    r".*/方法论银行/.*",
]
```

与 P1 的 HIGH_RISK 一致——理由相同：污染代价极高。

## 重放攻击防御

- token 验完立刻删（一次性）
- `nonce` 字段 + 写进 `~/.openclaw/governance.log`，hook 拒绝相同 nonce 重用（即使 token 文件没删干净）
- `expires_at` 短 TTL

## ENV 控制

| ENV | 默认 | 含义 |
|---|---|---|
| `GOVERNANCE_SIGNATURE_BYPASS` | unset | 跳过验签（会 audit 留 bypass + 当前 whoami） |
| `GOVERNANCE_SIG_VERBOSE` | unset | 打印验签详情到 stderr |

`GOVERNANCE_SIGNATURE_BYPASS` 不被 hook 默认信任过高——它**仍要求 token 文件包含一句话 confirm**（防误开）。具体见 `governance_signature_verify.py` 实现。

## 与 P1 的协同

P1 副审 hook + P2 签名 hook 都挂在 `PreToolUse Edit|Write|NotebookEdit`，**串行**执行（Claude Code 按 settings.json 顺序）：

```
Edit/Write/NotebookEdit
   ↓
P1 副审 hook（codex / apiyi 审）
   ↓ exit 0
P2 签名 hook（验 token）
   ↓ exit 0
真正执行 Edit/Write
```

任一 exit 2 → 直接拦。

**例外**：marx 可在 settings.json 里调换顺序——先验签再副审（省 API 调用）。当前默认副审在前，原因：副审给的意见可能让 marx 决定不要这个改动，从而不浪费一个 token。

## CLAUDE.md 增补（diff 详见 CLAUDE.md.diff）

在 §"治理类改动的执行边界" 后插入新节：

```markdown
### 治理改动的实名签名（机制层强制）

为防止多 agent 模仿 owner 回"确认"绕过 honor-system，治理类改动需先用 `~/.openclaw/scripts/sign_governance.py` 生成一次性 token，AI 写盘时由 hook 验签后才执行。机制：

- **弱档 token**：CLAUDE.md / SOUL.md / .claude/ / .obsidian/ / 团队共享 settings / _templates/ 等改动
- **强档 HMAC**：canon / 超canon / `_canon-*` / 方法论银行（污染代价极高）

具体协议见 `~/.openclaw/scripts/sign_governance.py --help` 与 `.claude/hooks/governance_signature_verify.py`。
紧急 bypass：`GOVERNANCE_SIGNATURE_BYPASS=1`（会留 audit）。

honor-system 仍是 fallback（多人协作 / agent 临时操作场景）；签名是**额外一道防伪**，不替代复述确认习惯。
```

## 摩擦评估

| 场景 | 频率 | 加一次签名的代价 |
|---|---|---|
| 改 CLAUDE.md | 每月 5-10 次 | +5s（跑 CLI + AI 写） |
| 改 SOUL.md | 每月 1-2 次 | +5s |
| 改 .claude/settings.json | 每月 1-3 次 | +5s |
| 改 canon | 每月 1-2 次 | +10s（强档 + 思考"我要不要签") |
| 改普通笔记 / IP 内容 | 每天数十次 | 0（非治理路径不触发） |

总体：marx 一周多花 ~1 分钟，换实名签字。

## 已知限制

1. **不防 host 被入侵**：攻击者能 cat 你的 secret 就能伪造强档（任何签名方案都是这样，需配合 mac FileVault / SSH key passphrase 等）。
2. **不防 marx 自己摆烂**：你可以一直 `GOVERNANCE_SIGNATURE_BYPASS=1`——但 audit log 会留下，事后可查。
3. **不防"我已签 A，AI 趁机改 B"**：token 绑定 `target`，AI 改不同文件即失败；但 AI 可读 token 然后**先报错**让 marx 重签——这需要 marx 自己警觉（任何 AI 让你"再签一次"都要怀疑）。
4. **`whoami` 是本机字符串，不是实名**：弱档 `signed_by` 字段不防伪；如要实名，需要 GPG / Yubikey，本期不做。

## 实操路径（落地清单详见 ../落地操作清单.md）

```
1. mkdir -p ~/.openclaw/scripts
2. Move sign_governance.py 到 ~/.openclaw/scripts/
3. mkdir -p .claude/hooks
4. Move governance_signature_verify.py 到 .claude/hooks/
5. 编辑 .claude/settings.json 加第二个 hook 块（已在 P1/settings.json.diff 里包含）
6. 跑一次 python ~/.openclaw/scripts/sign_governance.py --strong --op edit --target test
   → 第一次会生成 ~/.openclaw/governance.secret，按提示离线备份
7. 测试：让 Claude 改 CLAUDE.md（小改），不签名应被拦
8. 签名后再让 Claude 改，应通过
9. （可选）应用 CLAUDE.md.diff 增补新节
```
