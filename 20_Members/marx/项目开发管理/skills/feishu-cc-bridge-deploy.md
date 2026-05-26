---
type: skill
skill: feishu-cc-bridge-deploy
version: 2.0
status: 已上线
location: .claude/skills/feishu-cc-bridge-deploy
owner: an
source: marx 自研 polling-bot (~/.openclaw/feishu-polling-bot.py)
cross-tool: false
updated: 2026-05-26
next: "v2.0 SKILL.md 对齐 marx 自研 polling-bot;后续按 polling-bot.py 实际行为继续同步"
tags: [skill-registry]
---

# 📝 feishu-cc-bridge-deploy

**用途**:飞书 ↔ Claude(任意 OpenAI 兼容 LLM)桥接的部署包(launchd polling daemon + 8 个 vault 工具 + 图片双向接入 + inbox 索引)

- 版本 `v2.0` · 状态 已上线 · owner an · SKILL.md 维护 marx
- 位置:`.claude/skills/feishu-cc-bridge-deploy/SKILL.md`
- 实际部署形态:marx 机器上自研 `~/.openclaw/feishu-polling-bot.py`
  (**不是 upstream `lark-channel-bridge` npm 包** — v1.0 描述的那套已弃用)

## 版本日志

- **v2.0** (2026-05-26) marx 重写 SKILL.md,对齐自研 polling-bot 实际行为:
  - 加图片入向(自动下载/落盘到 vault attachments/多模态喂 LLM)
  - 加 inbox 索引(`20_Members/marx/Drafts/_feishu-inbox.md`)+ manifest 反查表
  - 明确 8 个 vault 工具(read / list / search + Mermaid / 飞书 doc / reveal.js / HTML / Canvas)
  - 删除 v1.0 npm 时代 helper `scripts/setup-launchd-proxy.sh`
  - 旧版备份:`20_Members/marx/archives/feishu-cc-bridge-deploy-SKILL.md.npm-version-bak-20260526.md`
- **v1.0** (2026-05-26) an 通过 PR #26 装入团队(描述 upstream lark-channel-bridge npm 部署,跟 marx 实际机器部署不一致 — v2.0 已纠正)
