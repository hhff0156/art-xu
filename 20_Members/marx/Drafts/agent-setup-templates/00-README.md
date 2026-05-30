---
type: draft-template-bundle
tags:
  - draft
  - agent-setup
  - openclaw
  - hermes
  - template
  - team-asset-candidate
created: 2026-05-26
owner: marx
status: 草稿 · 待 marx review 后 Move 到 `00_Team/agent-setup/`
related:
  - "[[20_Members/marx/工具栈 README]]"
  - "[[20_Members/marx/openclaw-workspace/SOUL]]"
  - "[[20_Members/marx/hermes-workspace/SOUL]]"
  - "[[CLAUDE.md]]"
placeholder_links: true
---

# 团队级 Agent 部署模板包（草稿）

> [!info] 这是什么
> 把 [[20_Members/marx/openclaw-workspace]] 和 [[20_Members/marx/hermes-workspace]] 里**与 marx 个人无关的部分**（部署脚本骨架、RUNBOOK、skills 选用方法论）抽出来做成团队级模板，让新成员能照着搭自己的 OpenClaw / Hermes，不用重新踩坑。
>
> 现在的位置（`20_Members/marx/Drafts/agent-setup-templates/`）是**草稿区**，按 [[CLAUDE.md]] §"写入团队区的标准流程"，由 marx review 后再 Move 到目标位置。

---

## 文件清单

| 序号 | 文件 | 来源（marx 版） | 用途 |
|---|---|---|---|
| 00 | `00-README.md`（本文） | — | 索引 + 使用说明 |
| 01 | `01-openclaw-deploy.template.sh` | [[20_Members/marx/openclaw-workspace/config/deploy.sh]] | OpenClaw 部署脚本骨架（占位符化） |
| 02 | `02-hermes-deploy.template.sh` | [[20_Members/marx/hermes-workspace/config/deploy.sh]] | Hermes 部署脚本骨架（占位符化） |
| 03 | `03-RUNBOOK-诊断五板斧-Mac.md` | [[20_Members/marx/openclaw-workspace/RUNBOOK-诊断五板斧-Mac]] | Mac 上 agent 卡死时的 30 秒抓数据手册（已通用，去掉 marx 路径） |
| 04 | `04-RUNBOOK-agent-behind-proxy.md` | [[20_Members/marx/openclaw-workspace/RUNBOOK-agent-behind-proxy]] | 本地 TUN 代理下跑 agent 的避坑指南（v0.2，原文已通用） |
| 05 | `05-skills-选用方法论.md` | [[20_Members/marx/hermes-workspace/skills/README]] + [[20_Members/marx/openclaw-workspace/skills/README]] | "怎么从一堆 skill 里挑出自己要用的"方法论（不含 marx 的具体选择） |

---

## 抽取原则（marx 决定什么进模板 / 什么留在私人 workspace）

| 进模板（团队共享） | 留在私人 workspace（per-user） |
|---|---|
| 脚本结构、step 编号、健康检查逻辑 | 绝对路径（`/Users/marx13738460375/...`） |
| 五板斧顺序、判读表 | marx 的 feishu user ID（`ou_4e1a...471d`） |
| skill 分层方法（核心 / 按需 / 不用） | marx 的具体 skill 取舍（哪个开哪个关） |
| 通用的安全红线（永不连 prod、secrets 不进 vault） | marx 的项目偏好（IDB / Mnemosyne / L-014 / L-023） |
| 部署 checklist 步骤名 | 飞书 `allowFrom` 名单 |

---

## 标准 Move 流程（marx 操作）

```
review 草稿 → 在 Obsidian 用 Move file 移到目标 → 保留反向链接
```

**目标位置（建议）**：

```
00_Team/agent-setup/
├── README.md                          ← 本 README，但加目录索引
├── openclaw-deploy.template.sh
├── hermes-deploy.template.sh
├── RUNBOOK-诊断五板斧-Mac.md
├── RUNBOOK-agent-behind-proxy.md
└── skills-选用方法论.md
```

**按 [[CLAUDE.md]] §0 写权限规则**，`00_Team/**` 是"默认禁止 AI 写入"区，所以 Move 必须 marx 在 Obsidian 里**用 Move file 命令**操作（不能 AI 代劳）。Move file 会自动更新反向链接，比 AI 改文件路径安全。

---

## 新成员使用方式（Move 落位后）

1. **读** `00_Team/agent-setup/README.md` 决定要不要装（也许 Claudian 单机就够了）
2. **读** [[CLAUDE.md]] §0 + §6 了解团队写权限边界
3. **在自己的 `20_Members/{自己名字}/` 下** 起 workspace 目录（仿 marx 的结构，但 SOUL.md 全部自填）
4. **复制** 部署脚本模板到自己目录，替换占位符
5. **自己** 申请 API key（apiyi 或别的中转），写进自己的 `~/.hermes/.env` / `~/.openclaw-secrets.env`
6. **自己写** SOUL.md（用 marx 的当结构参考，但 ID / 项目 / 审美都换成自己的）
7. 跑各自的 deploy.sh，验证 `hermes gateway status` / `launchctl list | grep openclaw`

---

## 占位符约定

模板里所有 marx 个人字段用 `{{XXX}}` 占位，新成员需替换：

| 占位符 | 含义 | 示例 |
|---|---|---|
| `{{VAULT_PATH}}` | vault 绝对路径 | `/Users/zhang/Documents/Obsidian Vault` |
| `{{MEMBER_NAME}}` | 你在 `20_Members/` 下的目录名 | `zhang` |
| `{{WORKSPACE_PATH}}` | 你自己的 workspace 路径 | `$VAULT/20_Members/zhang/openclaw-workspace` |
| `{{FEISHU_USER_ID}}` | 飞书用户 ID（OpenClaw `allowFrom`） | `ou_xxx...` |
| `{{HOMEBREW_PREFIX}}` | brew 前缀（Intel: `/usr/local`，ARM: `/opt/homebrew`） | `/opt/homebrew` |

> 用 sed 一把替换（示例）：
>
> ```bash
> sed -i.bak 's|{{VAULT_PATH}}|/Users/zhang/Documents/Obsidian Vault|g; s|{{MEMBER_NAME}}|zhang|g' deploy.sh
> ```

---

## 与 marx 版的对比

读这套模板时，对照 [[20_Members/marx/openclaw-workspace/]] 和 [[20_Members/marx/hermes-workspace/]] 的实际部署文件能看到「模板 → marx 个人版」的演化逻辑。**模板是骨架，私人版是骨架 + 个人选择**。

---

## 不在本模板包里的东西（明确边界）

| 不收 | 不收原因 |
|---|---|
| SOUL.md 模板 | SOUL 是"人格内核"，必须**完全个性化**，给模板反而误导新成员照抄 |
| API key / token | secrets 永远不进 vault（见 [[CLAUDE.md]] §2.1） |
| 飞书 App ID / Secret | 同上 |
| 具体的 cron job 列表 | 因人/因项目而异，新成员自定 |
| `~/.openclaw/`、`~/.hermes/` 的全部内容 | host 上的本地状态，不该共享 |

---

## 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-26 | 初稿：6 个模板文件 + 抽取原则 + Move 流程说明 |
