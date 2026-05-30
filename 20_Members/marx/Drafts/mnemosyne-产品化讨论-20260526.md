---
tags: [product, mnemosyne, skill-manager, draft]
created: 2026-05-26
status: in-progress
topic: Obsidian+Claudian+OpenClaw 产品化方案
placeholder_links: true
---

# Mnemosyne Stack 产品化讨论草稿

> 本次对话于 2026-05-26 与 Claudian 讨论，记录关键结论供下次继续。

---

## 一、产品定位决策（已拍板）

| 维度 | 决策 |
|---|---|
| 目标用户 | B2B 企业部署 |
| 核心 IP 开放方式 | Claudian 开源 + OpenClaw 闭源 binary（open-core 模式） |
| 跨平台范围 | 全平台（含 Windows），macOS-first，Linux/Win 进 v2 |
| 下一步方向 | 产品设计层讨论，先不动盘 |

---

## 二、产品架构（5 层）

```
L1  客户端壳     Obsidian.app（第三方，提示用户下载）
L2  Plugin 层   Claudian（MIT 开源 → Obsidian community store）
L3  Vault 模板  PARA + CLAUDE.md.template + _templates + .gitignore
L4  Skill 库    .claude/skills/（23 个唯一 skill，MIT 开源）
L5  Host 守护   OpenClaw daemon（EULA 闭源 binary）+ Admin Web Console
```

### Open-core 切割线

| 开源 | 闭源 |
|---|---|
| Claudian plugin | OpenClaw daemon |
| vault-template | Admin 控制台 |
| 23 个 skills | License server |
| CLI installer | MCP servers（含商业逻辑） |

---

## 三、23 个 Skill 依赖矩阵（完整）

> 评分维度：跨平台(1-5)、零依赖(1-5)、数据本地(1-5)、B2B价值(1-5)，满分 20

| 排名 | Skill | 跨平台 | 零依赖 | 数据本地 | B2B价值 | 总分 | 主要问题 |
|---|---|---|---|---|---|---|---|
| 🥇 | mermaid-visualizer | 5 | 5 | 5 | 5 | **20** | 无 |
| 🥇 | obsidian-canvas-creator | 5 | 5 | 5 | 5 | **20** | 无 |
| 🥇 | obsidian-md-to-html | 5 | 5 | 5 | 5 | **20** | 无（parser SSOT） |
| 🥇 | obsidian-md-to-revealjs | 5 | 5 | 5 | 5 | **20** | 依赖 md-to-html parser |
| 🥈 | excalidraw-diagram | 5 | 5 | 5 | 4 | **19** | 与 mermaid 重叠 |
| 🥈 | skill-board | 5 | 5 | 5 | 4 | **19** | 名字太工程化，需改名 |
| 🥈 | tutor | 5 | 5 | 5 | 4 | **19** | StudyVault 概念需要市场教育 |
| 🥈 | tutor-setup | 5 | 5 | 5 | 4 | **19** | 同上 |
| 🥉 | api-documenter | 5 | 5 | 5 | 3 | 18 | 只对 dev team 有用 |
| 🥉 | frontend-design | 5 | 5 | 5 | 3 | 18 | marketing 价值 > 实用 |
| 🥉 | git-commit-helper | 5 | 5 | 5 | 3 | 18 | 同 api-documenter |
| 🥉 | readme-updater | 5 | 5 | 5 | 3 | 18 | 同上 |
| — | apikey-platformize | 5 | 5 | 5 | 2 | 17 | 商业逻辑参考，非产品功能 |
| — | pm-gantt-chart | 5 | 5 | 5 | 2 | 17 | 影视垂直 |
| — | dependency-auditor | 5 | 4 | 4 | 3 | 16 | npm/pip registry 网络读 |
| — | mercury-design | 5 | 5 | 5 | 1 | 16 | 单产品适配，案例性质 |
| — | follow-builders | 5 | 4 | 4 | 1 | 14 | 个人 AI 圈，非 B2B |
| — | scholar-skill | 5 | 3 | 4 | 2 | 14 | 学术垂直 + arxiv 依赖 |
| — | claudian-bridge | 1 | 5 | 5 | 1 | 12 | macOS-only，该方案应废弃 |
| ⚠️ | claudian-media-mcp-setup | 3 | 1 | 2 | 5 | **11** | 战略价值高但依赖重 |
| — | alipay-web-payment | 4 | 1 | 1 | 2 | 8 | 国内 only + 金融敏感 |
| ⚠️ | feishu-cc-bridge-deploy | 1 | 1 | 2 | 4 | **8** | 战略高但 macOS-only |
| — | tencent-cvm-deploy | 1 | 1 | 3 | 1 | 6 | Linux only，部署笔记 |

### MVP v0.1 最终 10 个

**Tier A（满分四件套，必装）**
1. `obsidian-md-to-html`
2. `obsidian-md-to-revealjs`（依赖 #1 parser，必须同时 ship）
3. `mermaid-visualizer`
4. `obsidian-canvas-creator`

**Tier B（19 分组，完整体验）**
5. `excalidraw-diagram`（画图三件套）
6. `tutor` + `tutor-setup`（6. 7. onboarding 杀手）
8. `skill-board`（改名 `mnemosyne-skill-manager`，见下方）

**Tier C（战略追加）**
9. `frontend-design`（demo 转化率武器）
10. `claudian-media-mcp-setup`（改造后，差异化演示杀手锏）

#### ⚠️ claudian-media-mcp-setup 的 3 个前置改造
- ① provider 可插拔（不绑 apiyi，支持官方 OpenAI key）
- ② macOS `sips` 替换成跨平台 `Pillow`
- ③ 图存盘逻辑内置到 plugin，不依赖 CLAUDE.md 硬规则

---

## 四、skill-board → skill-manager 深度评估

### 现状（skill-board）
- **本质**：个人开发者的电子记账本，不是产品功能
- **存储**：frontmatter in `.md`，无 DB，无运行时
- **操作**：5 个命令式动作（扫描登记/升版/改状态/记优化项/刷仪表盘）
- **渲染**：73 行 Python 脚本生成静态 HTML 看板

### 8 项 B2B Capability Gap

| # | Capability | 现状 | Gap 严重度 |
|---|---|---|---|
| 1 | 目录浏览/搜索/筛选 | 有5列看板，无搜索 | 🟡 中 |
| 2 | 详情查看（作者/版本历史/用量） | 靠点开 .md | 🟠 较重 |
| 3 | **一键安装/卸载** | 完全没有 | 🔴 致命 |
| 4 | **权限/可见性** | 完全没有 | 🔴 致命 |
| 5 | **用量统计** | 完全没有 | 🔴 致命 |
| 6 | 版本管理（lock/回滚） | 版本号靠手写 | 🟠 较重 |
| 7 | 上下架 lifecycle | 有"已弃用"状态 | 🟡 中 |
| 8 | **多租户隔离** | 完全没有 | 🔴 致命 |

**核心结论：skill-board 不是 skill-manager 的 MVP，它是灵感来源。**
能复用的只有 frontmatter 数据模型 + 看板布局思想，代码基本要重写。

### Web 控制台 6 个页面（已设计）

1. **`/skills`** — 看板首页（搜索/筛选/状态栏/卡片）
2. **`/skills/<id>`** — 详情页（5 tab：Overview/Usage/Versions/Permissions/Logs）
3. **`/skills/install`** — 3 步安装向导（来源→预览→权限）
4. **`/audit`** — 审计日志（时间线 + 过滤 + CSV 导出）
5. **`/quota`** — 配额管理（防止媒体 skill 烧爆账户）
6. **`/settings/skill-sources`** — 自定义 marketplace 来源 + 更新策略

### 后端数据模型（7 张表）

`tenants / users / skills / skill_versions / skill_executions / audit_log / skill_quotas`

完整 schema 见对话历史（太长不贴这里）。

### 工程量

| 全功能版 | 砍半版（v0.1） |
|---|---|
| 105 人天，13 周 | ~50 人天，6 周 |
| 2 人全职 3 个月 | 2 人全职 6 周 |

**砍掉的 4 项**：详细审计日志、精细配额、Custom marketplace sources、版本回滚

### ⚠️ 两个致命风险

1. **skill 执行是 RCE 入口**（skill 含 Python/Bash 脚本，v0.1 必须确定沙盒方案）
2. **多租户隔离做错会数据泄露**（每个 endpoint 强制 `tenant_id` filter + row-level security）

### 我的最终建议

> **v0.1 不做完整 skill-manager，先做 4 件事**：权限 + 用量统计 + 审计 + 配额。
> 改名 + 这 4 件事就够 B2B 客户买单。完整 web console 留 v0.5（有真实客户反馈后再做）。

---

## 五、关键架构决策（待拍板）

待下次对话继续讨论的 open questions：

```
□ 废弃 claudian-bridge，改用 Claudian plugin 内置 WebSocket IPC（这决定 OpenClaw 通信层设计）
□ OpenClaw 是 Python+PyInstaller 还是长期用 Go 重写
□ skill 执行沙盒方案（Firecracker / seccomp / 禁脚本）
□ 7 个重叠 skill 的 SSOT 统一（vault 版 or host 版？建议用 vault）
□ claudian-media-mcp-setup 改造的 3 件事，排期放 S1 还是 v0.5？
```

---

## 六、v0.1 之后的产品路线（概览）

```
v0.1 (~3m)  10 个 skill + skill-manager 最小版 + vault 模板 + installer
v0.2 (~+2m) Dev Team Pack（api-doc + git-commit + readme + dep-audit 打包）
v0.3 (~+3m) IM Bridge Pack（feishu 跨平台重写 + Slack/Teams）
v0.5 (~+6m) 完整 Web Admin Console + SSO(OIDC) + air-gapped 模式
v1.0        SOC2 Type I 路径 + 渠道合作
```

---

*下次继续从「§五 关键架构决策」的 open questions 开始。*
