---
type: governance-audit-report
batch: K3
target_scope: .claude/skills/* (an 批次 12 个)
created: 2026-05-30
status: draft-for-marx-decision
audit_methodology: Phase 0 自动扫 + Phase 2 SKILL.md frontmatter 复读 + 业务用途分类
placeholder_links: true
---

# K3 · an 批次 12 个 skill 审计报告

> 起草草稿，**不擅自签 active**。本文给 marx 一次性 review 12 个 PR #26 admin-force-merge 进来的 skill，按风险分桶给出建议动作（补 LICENSE / 改 audit_status / 锁 dev-incomplete / 退给 an 改 / 维持 pending-review）。
>
> 5 个 H 级 + 1 个 dev-incomplete 已在 commit `ce3a7c6` 加 frontmatter 风险标签。其余 7 个非 H 级的在本文报告 + 待 marx 决定。

## 0. 数据来源

| 字段 | 来源 |
|---|---|
| 业务用途 | 各 SKILL.md description |
| writes_paths | 推断 + frontmatter `allowed-tools` |
| LICENSE 状态 | 文件系统扫描 |
| 自评 status | SKILL.md `owner` / `version` / `cross-tool` 字段 |

## 1. 12 个 skill 审计矩阵

### 1.1 已加 H 风险 frontmatter（commit ce3a7c6）

| # | Skill | 业务用途 | 风险点 | LICENSE | 建议 marx 动作 |
|---|---|---|---|---|---|
| 1 | claudian-bridge | macOS GUI 驱动 Obsidian Claudian 面板，回读 transcript JSONL | macOS 限定 + osascript GUI + 读 transcript | ❌ MISSING | 让 an 补 LICENSE → 然后改 active；或退给 an 改"装 Accessibility 权限"步骤 |
| 2 | claudian-media-mcp-setup | 装 vault-media MCP server + 配 API key | 装本机服务 + apiyi 计费 + macOS SSL cert hack | ❌ MISSING | 让 an 补 LICENSE → active；或合并到团队 [[00_Team/工具基线/MCP-配置同步指南]] |
| 3 | feishu-cc-bridge-deploy | macOS launchd 飞书 polling bot + 落 vault attachments | launchd + 飞书 OAuth + apiyi 计费 + 写本机 .openclaw | ❌ MISSING | **markmaerk 本人在用,优先级高,建议先 active**;补 LICENSE 由 an 或 marx 补 |
| 4 | readme-updater | 改 README 文件 | Write/Edit/Grep 全能;可写团队区 README | ❌ MISSING | 让 an 明示"默认只改自己 owner 的 README"；marx 审 |
| 5 | transmodal-workstation | 本机 Next.js dashboard 跑 claude CLI | 起 localhost:3000;继承所有 Claude Code 凭据 | ✅（commit f344f44 由 marx 补） | active（marx 自己写） |

### 1.2 dev-incomplete

| # | Skill | 业务用途 | 当前状态 | 建议 marx 动作 |
|---|---|---|---|---|
| 6 | tencent-cvm-deploy | 腾讯云 CVM Node+Postgres+Vite+HTTPS+pg-boss 部署 | owner=an, version=0.1, marx 标 dev-incomplete | **(a) 移出团队 skill 区** → an 个人 ~/.claude/skills/；OR **(b) 让 an 写完整 v0.2+ + 走真审** |

### 1.3 业务 / 设计类（M 或 L 级）

| # | Skill | 业务用途 | 风险评估 | LICENSE | 建议 marx 动作 |
|---|---|---|---|---|---|
| 7 | alipay-web-payment | Node.js 接支付宝电脑网站支付 | M（含 sk 密钥 + 计费集成代码示例） | ❌ MISSING | 让 an 补 LICENSE → 然后 review 业务（marx 不开支付业务则可以归"参考资料"） |
| 8 | apikey-platformize | SaaS 改造成对外开放 B2B API | M（含密钥生成 + 余额扣费方案） | ❌ MISSING | 同上，让 an 补 LICENSE → review 业务 |
| 9 | api-documenter | 从代码生成 OpenAPI/Swagger 文档 | M（Write 权限 + 写 .yaml/json） | ❌ MISSING | 让 an 补 LICENSE → 加 `writes_paths` 明示输出位置 → active |
| 10 | dependency-auditor | npm audit / pip-audit | L（只读 Bash + Read） | ❌ MISSING | 让 an 补 LICENSE → active（低风险） |
| 11 | git-commit-helper | 从 staged diff 生成 conventional commit | L | ❌ MISSING | 让 an 补 LICENSE → active（低风险，自己已经被 marx 用过几次） |
| 12 | frontend-design | upstream design guide | L | ⚠️ 内部声明 LICENSE.txt 引用 | 已 active；可加 `risk: L` frontmatter |
| 13 | mercury-design | Mercury Bank 设计语言（DNS_fast 项目专用） | L | ❌ MISSING | 让 an 补 LICENSE → active（marx 自己用过） |

> 注: K3 表格里第 13 行是 12+1，因为 frontend-design 在 audit 时显示 "⚠️ 内部声明"，已经基本符合 active。把它单独列出来便于追踪。

## 2. 行动 backlog（按优先级）

### P0 · 立即可做（marx 单独 OK）

1. **删除 tencent-cvm-deploy** 或锁 dev-incomplete 永不 active
   - 当前已锁 dev-incomplete（commit ce3a7c6）→ 不主动用，**可暂保持**
   - 长期建议：移出团队 skill 区到 an 个人

2. **补 11 个 LICENSE**（除 frontend-design 已声明）
   - marx 可代 an 补一次性 11 个 MIT；或让 an 自己来一次 PR

### P1 · 业务 review（需 an 配合）

3. an 12 个 skill 业务深度 review
   - alipay-web-payment：marx 不开支付业务，归"参考资料"还是删？
   - apikey-platformize：同上
   - readme-updater：写盘范围明示 + 是否限制只能改自己 owner README
   - api-documenter：明示输出路径 + 是否限制 schema 文件位置

### P2 · 一次性审 active

4. claudian-bridge / claudian-media-mcp-setup / feishu-cc-bridge-deploy / api-documenter / dependency-auditor / git-commit-helper / mercury-design / frontend-design → 补完 LICENSE 后 active

## 3. 待 marx 拍板

| Q | 选项 |
|---|---|
| Q1 | 是否由 marx 代 an 补 11 个 LICENSE？（MIT, Copyright 2026 an, 1 个 commit） |
| Q2 | tencent-cvm-deploy 是 (a) 永久锁 dev-incomplete 留作参考 / (b) 移出团队 skill 区 / (c) 让 an 写完 v0.2 后 active |
| Q3 | alipay-web-payment + apikey-platformize 跟 marx 业务无关，是 (a) 维持 pending-review / (b) 移出团队区 / (c) 转为"参考资料"类（只读触发） |
| Q4 | readme-updater 加约束："默认只可改 owner 自己的 README，团队区 README 必须人工确认" 是否要写入 SKILL.md 正文（不只 frontmatter） |
| Q5 | 本批 review 后剩余 active 列表（推测 8-10 个）是否需 marx 跑一次 review 仪式 / 直接默认 active |

## 4. 影响范围 + 回滚

| 维度 | 评估 |
|---|---|
| 是否影响 skill 触发 | 否（本报告纯审计 + 建议） |
| 是否影响 SKILL.md | 否（commit ce3a7c6 已加 6 个 H 级 frontmatter；本报告不再改） |
| 回滚 | 删除本文件即可 |

## 5. 触发语

| 你说 | 我做 |
|---|---|
| "K3 P0-1 锁 tencent" | 已锁 dev-incomplete，无需进一步 |
| "K3 P0-2 marx 代 an 补 11 LICENSE" | 创建 11 个 LICENSE（MIT Copyright 2026 an）+ 1 commit |
| "K3 P2 一次性 active" | 把对应 skill 在 .claude/skills/README.md 审计表里改 status |
| "K3 退给 an 全部 review" | 不做改动，但通知策略由 marx 决定 |
