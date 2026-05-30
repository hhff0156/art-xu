---
type: proposal
tags:
  - openclaw
  - 飞书
  - ux
  - 提案
  - 草稿
  - zara-bridge
created: 2026-05-26
updated: 2026-05-26
status: 草稿待评审
source_reference: https://github.com/zarazhangrui/feishu-claude-code-bridge
related:
  - "[[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]]"
  - "[[20_Members/marx/openclaw-workspace/SOUL]]"
  - "[[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL]]"
aliases:
  - OpenClaw 飞书 plugin v2
  - 飞书 plugin UX 改进
placeholder_links: true
---

# OpenClaw 飞书 plugin v2 · 体验改进提案

> [!info] 这是什么
> 把 [zara zhang 的 `feishu-claude-code-bridge`](https://github.com/zarazhangrui/feishu-claude-code-bridge) 三个核心 UX 模式（**streaming card / 一群一 session / `/ws` 切换 workspace**）拆解为对 `@openclaw/feishu` 当前 plugin 的具体改进项。
> **不是要换掉** `@openclaw/feishu`，是要在它之上做体验对齐。
> Review 流程：你看完 → 确定优先级 → 提 Phase 2/3 实施 → 反馈给 OpenClaw upstream 或自己 fork。

---

## 0. 背景与对比基线

| 维度 | `@openclaw/feishu` 现状 | `feishu-claude-code-bridge` |
|---|---|---|
| **入口形态** | OpenClaw plugin（gateway 内嵌） | 独立 Node bot（外挂转发到 CC CLI） |
| **服务对象** | OpenClaw agent | Claude Code CLI |
| **WS 连接** | ✅ 已稳定（[[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526\|睡醒看清单第 6 项]]） | ✅ |
| **回复样式** | ⚠️ 分条文本（默认） | ✅ **streaming card 单卡片实时刷** |
| **Session 命名** | ⚠️ sessions.json UUID | ✅ **群名 = session 标签** |
| **Workspace 切换** | ⚠️ 改 config + 重启 | ✅ **`/ws <name>` 命令** |
| **人格内核** | ✅ SOUL.md | ❌（CC 用 CLAUDE.md，作用域不同） |
| **多 channel 复用** | ✅ 同 plugin 体系可加 Telegram/WhatsApp | ❌ 仅飞书 |

**结论**：架构上 `@openclaw/feishu` ≥ bridge，UX 上 `@openclaw/feishu` 落后 bridge 三档。本提案的目标 = **在不破坏 OpenClaw 架构优势的前提下补齐这三档 UX**。

---

## 1. 三个 UX 模式拆解

### 1.1 Streaming Card（单卡片实时刷新）

#### bridge 怎么做的
- 飞书消息收到 → 立即 reply 一张**交互卡片**（含 placeholder "Claude 正在思考..."）
- CC stdout 每来一段 → 用 `cardId` **PATCH 同一张卡**（飞书 API: `im/v1/messages/{message_id}` PATCH content）
- 工具调用进度作为卡片新增 section（`▶ Read file: foo.md`、`✓ Done`）
- final reply 时把卡片冻结为终态

#### `@openclaw/feishu` 现状
- 默认按 chunk 发独立消息文本，长任务刷屏
- 工具调用没有视觉反馈（只在 gateway.log 看得到）
- 已知有 `interactive_card` 能力（飞书 plugin 内置），但默认未开

#### 改进点（按实施成本排序）

| # | 改进项 | 成本 | 收益 |
|---|---|---|---|
| 1 | **开启 `interactive_card` 默认模式**（config `channels.feishu.responseStyle: "card"`） | 小 · 改 config | 即刻消除刷屏 |
| 2 | **工具调用进度纳入卡片** | 中 · 改 plugin 源码 | 用户能看见 agent 在干嘛 |
| 3 | **卡片底部加交互按钮**（"停止" / "继续" / "切换 workspace"） | 大 · 加按钮回调路由 | 不开终端就能控制 agent |
| 4 | **代码块单独 section 用等宽字体** | 小 · 模板调整 | 代码片段可读性 |

#### 风险
- 飞书卡片 PATCH 有频率限制（实测 ~10 次/秒上限），需要在 plugin 层做**节流合并**（每 200ms 合并 chunk 后 PATCH 一次）
- 长任务卡片内容超长（飞书单卡片有 size 限制），需要自动**滚动归档**（旧 section 折叠为"... 已隐藏 N 行，点击展开"）

---

### 1.2 一群一 Session（群名 = session 标签）

#### bridge 怎么做的
- 用户在新建群里 @bot → bridge 用 `group_chat_id` 作为 session key
- 该群之后所有对话都续在同一个 CC session
- 群名可以自定义（"剧本-IDB-第三幕"、"hermes-排查-20260525"），用户人脑就能找到上下文
- `/reset` 在群里清空当前 session、`/fork` 复制群+session 起新分支

#### `@openclaw/feishu` 现状
- sessions store 在 `~/.openclaw/agents/main/sessions/sessions.json`，UUID 命名
- 群 / 私聊都通用同一个 session（默认行为）或按 chat_id 独立，但**没有人类可读标签**
- 找上次对话只能翻 sessions.json 或飞书消息历史

#### 改进点

| # | 改进项 | 成本 | 收益 |
|---|---|---|---|
| 1 | **session metadata 增加 `displayName` 字段**，默认填 `group_name`（私聊则用 user_name） | 小 · 改 plugin + session schema | 找上次对话不再翻 UUID |
| 2 | **新建群即新建 session** 默认开（config `channels.feishu.sessionPolicy: "per-chat"`） | 小 · 改默认值 | 群名 = 上下文标签生效 |
| 3 | **`/reset` `/fork` `/list` 三命令** | 中 · 加命令路由 + handler | 在飞书内自助管 session |
| 4 | **session 列表导出为 vault 笔记**（每周一次 cron），落到 `20_Members/marx/openclaw-workspace/sessions/YYYY-WW.md` | 中 · 加导出 skill | session 进入 vault 知识链 |

#### 风险
- 群成员可见 session 内容，**不要把私聊 session 内容自动 fork 到群**（已知 OpenClaw 历史安全事件类型，见 [[OpenClaw完全指南]] §29）
- 改 schema 后老 sessions.json 要兼容（加 migration：缺 `displayName` 字段则用 chat_id 兜底）

---

### 1.3 `/ws` 切换 Workspace

#### bridge 怎么做的
- bridge 配置里声明多个 named workspace：
  ```jsonc
  {
    "workspaces": {
      "idb": "/Users/marx/Code/idb-screenplay",
      "vault": "/Users/marx/Documents/Obsidian Vault",
      "hermes": "/Users/marx/Code/hermes-experiments"
    }
  }
  ```
- 飞书发 `/ws idb` → bridge 切到 idb 目录后再起 CC session
- 每个 chat 记住自己最后用的 workspace
- `/ws` 不带参 → 列出所有 workspace 名 + 当前在哪个

#### `@openclaw/feishu` 现状
- workspace 是 OpenClaw 全局概念（容器挂载点）
- 切 workspace 需要改 plist + reload launchd
- 没有运行时切换能力

#### 改进点

| # | 改进项 | 成本 | 收益 |
|---|---|---|---|
| 1 | **OpenClaw 支持 multi-workspace 注册**（config `workspaces: { name: path }`） | **大 · 涉及 OpenClaw core，不只是 plugin** | 一台 Mac 跑多人格/多项目 |
| 2 | **飞书 plugin 实现 `/ws` 命令路由** | 中 · 依赖 #1 | UX 对齐 bridge |
| 3 | **简化版：单 workspace 内 sub-context 切换**（不动 core，只换 SOUL.md 加载） | 中 · plugin 层 hack | 不等 upstream 也能用 |
| 4 | **每个 chat 持久化 last workspace**（session metadata 加 `workspace` 字段） | 小 · 配合 1.2#1 | 群=workspace 的天然绑定 |

#### 风险
- 跨 workspace 共享 session 会**污染 SOUL.md 上下文**（人格混乱）→ 切 workspace 必须重启 session
- workspace 权限边界要重新审计（vault 只读 vs 代码仓可写，每个 workspace 一份 SOUL.md）

---

## 2. 实施优先级矩阵

| 优先级 | 工作量 | 改进项 | 立刻能用 | 备注 |
|---|---|---|---|---|
| **P0** | 改 config | 1.1#1 开 card 模式 | ✅ | 一行 config，今天可做 |
| **P0** | 改 config | 1.2#2 per-chat session 默认 | ✅ | 一行 config |
| **P1** | plugin 改源码 | 1.1#2 工具调用进度入卡片 | ⏳ 1 周 | 需要 fork 或提 upstream PR |
| **P1** | plugin 改源码 | 1.2#1 session displayName | ⏳ 3 天 | 含 migration |
| **P1** | plugin 改源码 | 1.2#3 三命令 | ⏳ 3 天 | |
| **P2** | OpenClaw core | 1.3#1 multi-workspace | ⏳ 等 upstream | 或 fork |
| **P2** | plugin + skill | 1.2#4 session 导出 vault | ⏳ 1 周 | 配合 [[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL\|feishu-zara-style-ux skill]] |
| **P3** | plugin 改源码 | 1.1#3 卡片按钮 | ⏳ 2 周 | 风险面大，最后做 |

---

## 3. P0 改完立刻能用的 config 片段

> [!warning] 等 OpenClaw upstream 确认参数名
> 下面的 config 字段名是**对照 zara bridge 行为意图**起的，OpenClaw `@openclaw/feishu 2026.5.22` 实际可能用别的字段名。落地前用 `openclaw plugins show @openclaw/feishu` 或翻 plugin README 校准。

```jsonc
// ~/.openclaw/openclaw.json
{
  "channels": {
    "feishu": {
      "enabled": true,
      // ...existing fields...
      "responseStyle": "card",          // P0 · 1.1#1
      "sessionPolicy": "per-chat",      // P0 · 1.2#2
      "card": {
        "throttleMs": 200,               // 1.1 风险缓解
        "maxSectionsBeforeCollapse": 20 // 1.1 风险缓解
      }
    }
  }
}
```

reload：

```bash
launchctl stop ai.openclaw.gateway && sleep 2 && launchctl start ai.openclaw.gateway
```

---

## 4. 与 SOUL.md 的衔接

UX 改进**不应**覆盖 SOUL.md 已有的硬性边界（vault 只读、写盘只许两处、代码任务走桥接）。

需要在 SOUL.md 增补的对应行为约束已经抽取到配套 skill：[[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL]] §"行为约束"。

如果 P0 落地后发现 UX 与 SOUL.md 冲突（比如卡片按钮触发了 vault 写操作），按 [[20_Members/marx/Drafts/openclaw-Phase2-红线-草稿]] 的 review 流程处理：草稿 → marx review → Claudian 编辑 SOUL.md → 重启。

---

## 5. 不做什么（明确边界）

| 不做 | 理由 |
|---|---|
| 直接装 zara 的 bridge 项目并存 | 与 `@openclaw/feishu` 抢消息，bot 身份冲突，得不偿失 |
| fork zara bridge 改造给 OpenClaw 用 | 架构倒挂——OpenClaw 是 gateway，bridge 是 CC 外挂，方向反了 |
| 等 OpenClaw upstream 自己上这些 feature | P0/P1 自己改 config + plugin fork 一周能完成，不必等 |
| 把 `/ws` 做成"切 SOUL 人格"的捷径 | SOUL 不可对话改（SOUL §2.3），workspace 切换只切目录上下文 |

---

## 6. 评审清单

- [ ] P0 两条 config 字段名向 OpenClaw doc 校准
- [ ] 决定走 fork 还是给 upstream 提 issue/PR（[[20_Members/marx/工具栈 README]] §"我现在最该决定的事"补一行）
- [ ] 评估卡片节流值 `throttleMs: 200` 在你飞书租户下是否触限
- [ ] 决定 P2 `multi-workspace` 走 OpenClaw core 还是 plugin 层 hack
- [ ] 配套 skill [[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL\|feishu-zara-style-ux]] 评审
- [ ] 落地后回写 [[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]] 「已知小毛病」节

---

## 7. 关联

- 上游灵感：https://github.com/zarazhangrui/feishu-claude-code-bridge
- 当前部署实况：[[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]]
- 人格内核：[[20_Members/marx/openclaw-workspace/SOUL]]
- 配套 skill：[[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL]]
- vault 适配大图：[[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526]]
- 同领域参考（多 agent 桥）：
  - https://github.com/chenhg5/cc-connect
  - https://github.com/MocA-Love/claude-code-lark

---

## 8. 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-26 | 初稿：3 模式拆解 + 8 改进项 + P0~P3 优先级 + config 片段 + 边界声明 |
