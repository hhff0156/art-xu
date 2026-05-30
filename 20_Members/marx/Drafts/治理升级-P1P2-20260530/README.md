---
type: 执行包
tags:
  - 治理
  - hook
  - 签名
  - claudian
  - 待审
status: 草稿待 marx review
created: 2026-05-30
aliases:
  - 治理升级 P1+P2
  - Codex hook + 签名机制
placeholder_links: true
---

# 治理升级 · P1 Codex hook + P2 签名机制 · 执行包

> Claudian 起草于 2026-05-30。**全部是草案**，落到 `.claude/`、`CLAUDE.md`、`~/.openclaw/` 需 marx 亲自 review + Move + 测试。

## ⚠️ 2026-05-30 marx 决策收口（覆盖下文一切早期表述）

| # | 决策 | 落到代码的状态 |
|---|---|---|
| ① | **签名只对 canon 一档强制**（CLAUDE.md / SOUL.md / .claude/ / .obsidian/ / 团队共享配置等普通治理**不验签**，继续 honor-system + P1 副审） | `governance_signature_verify.py` 的 `GOVERNANCE_PATTERNS` 已砍到 4 条 canon；sign CLI 加了 `--weak` 但 hook 不验弱档 |
| ② | **副审阈值保持**（verdict=block 才硬拦） | 不动 |
| ③ | **审计私有即可**（`20_Members/marx/.governance-reviews/`，未来 marx 落盘优化后再 git push） | 不动 |
| ④ | **审计 hook 默认只走 codex CLI**，apiyi 通道**不可级联**（工作台对 apiyi 的调用与审计 token 严格隔离） | `governance_codex_review.py` 默认 `order=["codex"]`；apiyi 代码保留但需 `GOVERNANCE_REVIEW_CHANNEL=apiyi` 显式打开 |
| ⑤ | **P3 双服务器 quorum 暂缓 1 个月**：先跑 P1/P2 一个月，看 audit log 有无真实事故，再决定要不要做 P3（档 1 软 quorum / 档 2 双机 / 档 3 BFT） | 无代码改动 |

### P3 一个月后复盘清单（2026-06-30 翻这里）

到时按这几条决定 P3 走不走：

- [ ] P1/P2 audit log（`~/.openclaw/governance.log`）一个月跑下来，有没有真撞过 AI 想绕过治理写盘的事故？
- [ ] `score-mcp` 在 gate 2 实际跑过几次？三模型有没有撞过明显不一致 / 服务器挂 / apiyi 抽风？
- [ ] IP 创作有没有进入 gate 2 binding 决策阶段（成稿出版 / 投资人看）？若没有 → 继续推迟 P3
- [ ] codex CLI 审计的命中率 / 假阳性率 / 延迟 体感如何？决定 P3 是否复用 codex 通道

若三个里有 ≥ 2 个"是" → 起 P3 档 2 草稿；否则继续推迟另一个月。

**衍生结论**：
- **codex CLI 从"可选"变"必装"**（落地清单 ② 已升级）
- P2 摩擦大幅下降：日常改 CLAUDE.md/SOUL.md 不再要签名，只 canon 触发（每月 1-2 次）
- README 下文"包结构"中 P2 双层签名描述已陈旧——以本节为准
- "P2 验收"中"试在 token 过期后再改 → 被拦"的测试对象改为 canon 路径


## 背景

发起人 2026-05-30 让 Claudian 评估「obsidian+claudian+openclaw+Hermes / Codex+gpt 副审」这套 AI 治理方案是否完美。Claudian 提了三块缺口：

1. **Codex/GPT 副审是 out-of-band 人工 loop，没有进 Hermes 闭环** ← 本包 P1
2. **Honor-system 在多 agent 时代会塌**（用户回"确认"无法实名签字） ← 本包 P2
3. Hermes scorecard 单服务器 quorum ← 本次**暂缓**，marx 考虑中

发起人决定按 1 → 2 顺序执行；3 后续。

## 现状摸底（先读，避免重造）

| 项 | 现状 | 影响本包决策 |
|---|---|---|
| `codex` CLI | **本机未装**，只有 `/Applications/Codex.app`（GUI） | hook 不能直接 shell 调 `codex`；需 fallback 通道 |
| `.claude/settings.json` | **不存在**，只有 `settings.local.json`（含两条 Bash allow） | 本包新建 settings.json = 团队共享 = 纯治理类 |
| `~/.openclaw/identity/` | 已有 `device-auth.json` / `device.json` | P2 签名挂这里，目录已就绪 |
| `~/.openclaw/credentials/` | 已有 `feishu-pairing.json` | P1 副审 key 可放这（不进 git） |
| Codex 现状 | 已是 `sandbox_mode=read-only` 只读副审，**绝不写盘**（[[codex-GPT副审接入-完工纪实-20260529]]） | P1 不破坏现状，只是让 Claude 主动调它 |
| Hermes `score-mcp` | 服务器 `mcp.swgn100k.com`，握 apiyi key，提供 `score_draft`/`improve_skill` | 未来 P1 可加 `review_governance` 端点收口（v2） |

## 包结构

```
治理升级-P1P2-20260530/
├── README.md                              ← 本文件
├── P1-codex-review-hook/
│   ├── proposal.md                        ← 设计 / 选型 / 阻断策略
│   ├── governance_codex_review.py         ← 跨平台 hook 脚本（Python 3 标准库）
│   └── settings.json.diff                 ← .claude/settings.json 精确 diff（含新建）
├── P2-governance-signature/
│   ├── proposal.md                        ← 双层签名设计（token 弱档 + HMAC 强档）
│   ├── sign_governance.py                 ← 用户签名 CLI（生成 token / HMAC）
│   ├── governance_signature_verify.py     ← Claude 验签 hook
│   └── CLAUDE.md.diff                     ← CLAUDE.md 精确 diff（增「实名签名条款」）
└── 落地操作清单.md                         ← marx 你要手动做的 N 件事
```

## 设计原则（贯穿 P1+P2）

1. **跨平台**：所有脚本 Python 3 标准库；入口写 `python`（mac 同学自己 `alias python=python3`），符合 CLAUDE.md §5.x。
2. **软失败优先**：hook 配置坏 / 副审通道全挂 / 签名密钥丢失 → 出 warning 而非死锁所有治理操作（避免 marx 被自己的 hook 锁在门外）。**例外**：canon / 超canon / `_canon-*` 仍硬阻断（污染代价极高，宁可手动修 hook）。
3. **审计可追溯**：每次副审/签名都留日志到 `~/.openclaw/governance.log` + vault 内 `20_Members/marx/.governance-reviews/`（前者本机、后者随 git）。
4. **零外部依赖**：不装 npm 包、不装 pip 包；apiyi 通道用 `urllib.request`，token 用 `secrets` + `hmac` + `hashlib`。
5. **可回滚**：所有 hook 都能通过删 `.claude/settings.json` 对应块禁用；签名机制可通过 ENV `GOVERNANCE_SIGNATURE_BYPASS=1` 临时跳过（紧急场景）。

## 验收标准（落地后 marx 跑这几步算通过）

### P1 验收
- [ ] 让 Claude 改 `CLAUDE.md`，hook 触发，stdout 出现副审意见
- [ ] 让 Claude 改 `2-领域 Areas/<某 IP>/canon/<file>`，hook 拦截（exit 2）
- [ ] 让 Claude 改 `20_Members/marx/test.md`（非治理路径），hook 不触发
- [ ] 副审通道挂时（断网）软失败，warning 显示，非治理改动正常走

### P2 验收
- [ ] 不签名直接让 Claude 改 `CLAUDE.md` → 被拦
- [ ] 跑 `python ~/.openclaw/scripts/sign_governance.py --op edit --target CLAUDE.md` 生成 token → Claude 改成功 → token 自动消失
- [ ] 试在 token 过期后（>5min）再改 → 被拦
- [ ] 改 canon 路径，token 弱档无效，必须用 `--strong` HMAC

## 跟 P3（双服务器 quorum）的衔接

P2 签名 + P1 hook 落地后，P3 复用同一套 hook 框架：
- P1 hook 升级为「调 score-mcp 的 `review_governance`」（服务器端聚合 codex + GPT + Claude 三家）
- P3 再加 quorum 时只改服务器端 `score_mcp.py`，client hook 不动

所以 P3 暂缓不影响 P1/P2 设计。

## 风险与坦白

| 风险 | 缓解 |
|---|---|
| Codex CLI 没装 → fallback 走 apiyi 直调，相当于绕开了"Codex"这个具体产品 | 文档清楚标明：本包 P1 真正提供的是「**第二意见模型 hook 框架**」，通道可选 codex CLI / apiyi GPT-5.5 / 未来 score-mcp |
| 一次性 token 在多 agent host 上仍能被其他本机 agent 读 | 弱档承认「信任本机」；canon / SOUL.md 等高危走 HMAC 强档（secret 文件 0600，AI 看不到原文只看签名结果） |
| Hook 会拖慢每次治理写盘 ~3-10s | 同会话同文件 30s 内缓存；非治理路径不触发；可 `GOVERNANCE_REVIEW_BYPASS=1` 临时跳过 |
| `python` vs `python3` 在 marx mac 上找不到 | 落地清单第一步就是 `alias python=python3` + 写进 `~/.zshrc` |

## marx 你 review 的重点

按重要度排：

1. **签名机制是否过重**：每次改 CLAUDE.md / SOUL.md 都要先跑一次 sign CLI 才能让 AI 动手——你能接受这个摩擦吗？还是只对 canon 一档强制？
2. **副审拦截阈值**：当前设计 `verdict=block` 才硬拦，`warn` 只提示。你想更严还是更松？
3. **审计落盘位置**：`20_Members/marx/.governance-reviews/` 是私有还是想升级到团队共享 `00_Team/governance-audit/`？后者需先开 PR 改 §0 默认禁止。
4. **codex CLI 是否要装**：装了 hook 默认走 codex，不装走 apiyi——你想保持 apiyi 一档就行吗？
