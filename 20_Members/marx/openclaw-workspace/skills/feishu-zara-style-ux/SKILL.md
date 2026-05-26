---
name: feishu-zara-style-ux
description: 让 OpenClaw 在飞书 channel 里采用 zara zhang feishu-claude-code-bridge 风格的三种 UX 模式 —— streaming card 单卡片实时刷新、一群一 session 群名当上下文标签、/ws 命令运行时切换 workspace。Use when 用户在飞书里与 OpenClaw 交互、或评估飞书 plugin 行为。本 skill 是声明性行为约束 + 配套提案，不内嵌可执行 bridge 代码。
tags: [feishu, ux, openclaw, zara-bridge, skill]
version: 1.0
created: 2026-05-26
status: draft
license: MIT
source_inspiration: https://github.com/zarazhangrui/feishu-claude-code-bridge
related_proposal: "[[20_Members/marx/Drafts/OpenClaw-飞书plugin-v2体验改进提案-20260526]]"
required_plugins:
  - "@openclaw/feishu >= 2026.5.22"
loaded_by: OpenClaw agent（飞书 channel 会话时自动生效）
---

# Skill · feishu-zara-style-ux

> [!info] 一句话
> 装载这个 skill 后，OpenClaw 在飞书里回复时会自觉用 streaming card 而非分条文本、按"群=session"组织上下文、识别 `/ws` 切换 workspace 的指令。
>
> 灵感来自 [zarazhangrui/feishu-claude-code-bridge](https://github.com/zarazhangrui/feishu-claude-code-bridge)，但实现路径不同（见 §0）。

---

## 0. 为什么不直接装 zara 的 bridge

| 选项 | 结论 |
|---|---|
| **A · 装 zara bridge 原项目** | ❌ 会跟 `@openclaw/feishu` 抢同一个飞书 bot 的消息流，bot 身份冲突；且丢掉 SOUL.md、预算控制、launchd 持久化等 OpenClaw 原生能力 |
| **B · fork bridge 改成给 OpenClaw 用** | ❌ 架构倒挂——OpenClaw 是 gateway，bridge 是 CC 的外挂，方向反了 |
| **C · 抽取 bridge 的 UX 哲学做成 skill**（本 skill） | ✅ 保留 OpenClaw 架构优势，只在行为层对齐 zara 的 UX 长处 |

所以这个 skill 不带 bridge 项目代码，**它是一份行为约束 + 一组提示词 + 一份配套提案**。真正的实现拆分在：

- **行为约束**（本 SKILL.md §2）：让 OpenClaw agent 装载后知道飞书会话该怎么回应
- **plugin 改造**：见 [[20_Members/marx/Drafts/OpenClaw-飞书plugin-v2体验改进提案-20260526]] §1~§3
- **vault 适配**：见 [[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526]]

---

## 1. 触发条件

本 skill 在以下任一情境自动激活：

| 触发 | 说明 |
|---|---|
| 用户消息来自 `channels.feishu` | 任何飞书私聊或群聊 |
| 用户消息含 `/ws` `/reset` `/fork` `/list` 命令前缀 | 命令路由（即使不在飞书） |
| 用户提到"streaming card / 单卡片 / 一群一会话 / workspace 切换" | 语义触发 |
| SOUL.md §3.1 输出风格生效时 | 与 SOUL §3.1 表格列表风格叠加 |

---

## 2. 行为约束（三个 UX 模式）

### 2.1 Streaming Card · 单卡片实时刷新

#### 你（OpenClaw）该做什么

| 情境 | 行为 |
|---|---|
| 收到飞书消息且预期回复 > 1 屏 | **先发一张交互卡片占位**（标题 = 用户原话前 30 字，内容 = "我在想..."） |
| 推理 / 工具调用过程中 | **PATCH 同一张卡片** 追加新 section，不要发新消息 |
| 工具调用（read_file / web_fetch / bash） | 卡片新增一行 `▶ <动作摘要>`，调用结束后改为 `✓ <动作摘要>` 或 `✗ <失败原因>` |
| final reply | 卡片末尾追加 final 文本 + 时间戳 + token 消耗（估算） |
| 长输出（卡片超 20 section） | 自动折叠老 section 为 "... 已隐藏 N 行，点击展开" |

#### 你不该做什么

- ❌ 发"思考中..."的独立消息再追加 final（双消息浪费屏幕）
- ❌ 每个 chunk 立即 PATCH（飞书 API ~10次/秒上限，必须节流 200ms 合并）
- ❌ 在卡片里贴超过 50 行的代码块（拆 attachment 或写到 `/workspace/scratch/` 再贴 wikilink）

#### 节流伪代码

```
buffer = []
last_patch_at = now()

on stream_chunk(c):
    buffer.append(c)
    if now() - last_patch_at >= 200ms:
        flush()

def flush():
    patch_card(card_id, ''.join(buffer))
    buffer = []
    last_patch_at = now()
```

---

### 2.2 一群一 Session · 群名当上下文标签

#### 你该做什么

| 情境 | 行为 |
|---|---|
| 新建群 + @bot 第一次 | **新建 session**，`displayName = group_name`，写入 sessions store |
| 同群后续消息 | **续在该 session**，不要新开 |
| 私聊消息 | 续在以 `user_id` 为 key 的私聊 session |
| 跨群提到上下文（"上次那个剧本的事"） | 不要跨群续 session，让用户给 wikilink 或直接复述 |
| 用户在群里发 `/list` | 列出该群（不是全部）的最近 5 个对话片段 + session_id |
| 用户在群里发 `/reset` | 软清空当前 session（保留 history 文件，新对话从空上下文起） |
| 用户在群里发 `/fork <新名>` | 用当前 session 做 base，创建一个新 session，提示用户改群名匹配 |

#### 你不该做什么

- ❌ 把私聊 session 内容 fork 到群（已知 OpenClaw 安全事件类型，私聊→群泄漏）
- ❌ 看到 group_name 含 "勿存"/"private"/"测试" 就把 session 标 deprecated（用户口头才生效）
- ❌ 自动把 sessions.json 同步到 vault（要走 §2.4 的导出机制，不是实时同步）

#### Session 元数据 schema 建议

```jsonc
{
  "id": "ses_abc123",
  "displayName": "剧本-IDB-第三幕",   // = group_name，覆写默认 UUID 展示
  "channel": "feishu",
  "chatId": "oc_xxx",
  "workspace": "openclaw-default",    // 见 §2.3
  "createdAt": "2026-05-26T11:30:00+08:00",
  "lastUsedAt": "2026-05-26T18:42:00+08:00",
  "messageCount": 23,
  "tokenSpent": 18420
}
```

---

### 2.3 `/ws` · 运行时切换 Workspace

#### 你该做什么

| 情境 | 行为 |
|---|---|
| 用户在群里发 `/ws` | 列出所有已注册 workspace + 当前在哪个，格式：`▶ openclaw-default (当前)` / `  hermes-experiments` |
| 用户在群里发 `/ws <name>` | 切到 `<name>` workspace，**新开 session**（不复用旧的，避免人格污染），回 "已切到 <name>，新 session 已起" |
| 用户在群里发 `/ws <name>` 但 `<name>` 不存在 | 列出可选 + 提示"workspace 在 ~/.openclaw/openclaw.json 的 `workspaces` 节注册" |
| 同群下次启动 | **记住该群最后用的 workspace**（写到 session metadata 的 `workspace` 字段） |
| `/ws` 切换涉及 SOUL.md 改变 | **必须重启 session**，且回提一句："不同 workspace 可能有不同 SOUL.md，注意人格切换" |

#### 你不该做什么

- ❌ 把 `/ws` 解释为切人格捷径（SOUL §2.3 SOUL 不可对话改 —— `/ws` 切的是目录上下文，不是人格 override）
- ❌ 跨 workspace 继续同一 session（上下文会混人格）
- ❌ 在没在 config 里注册的目录上"猜"是 workspace（必须显式注册）

#### Workspace 注册 schema 建议（OpenClaw config 增补）

```jsonc
// ~/.openclaw/openclaw.json
{
  "workspaces": {
    "openclaw-default": {
      "path": "/Users/marx13738460375/Documents/Obsidian Vault/20_Members/marx/openclaw-workspace",
      "soul": "SOUL.md"
    },
    "hermes-experiments": {
      "path": "/Users/marx13738460375/Documents/Obsidian Vault/20_Members/marx/hermes-workspace",
      "soul": "SOUL.md"
    }
    // 不挂 vault 主仓 —— vault 写需走 Claudian（SOUL §2.1）
  }
}
```

---

## 3. 与 SOUL.md 的关系

本 skill **不覆盖** SOUL.md 任何硬性边界。冲突时一律 **SOUL.md 优先**。

| SOUL.md 条款 | 本 skill 的呼应 |
|---|---|
| §2.1 vault 默认只读 | `/ws` 不允许把 vault 主仓注册为 workspace |
| §2.2 代码任务走桥接 | streaming card 显示桥接调用进度，不要自己 git commit |
| §2.3 写盘只许两处 | session 元数据写 sessions.json（plugin 标准位置），不写 vault；导出走 §2.4 cron |
| §3.1 输出风格 | streaming card 仍然遵循"中文为主 / 简洁 / 表格列表 / 不闲聊总结" |
| §4 拒绝清单 | 飞书群聊默认 `requireMention=true`（SOUL.md 已有约束） |
| §6 应急 | 卡片 PATCH 失败 5 次以上 → 降级为纯文本回复 + 推 alert |

---

## 4. 启用 checklist

落地这个 skill 需要的事（按依赖顺序）：

- [ ] **Step 0**：评审 [[20_Members/marx/Drafts/OpenClaw-飞书plugin-v2体验改进提案-20260526]] 的 P0 config 字段名是否对得上 `@openclaw/feishu 2026.5.22` 的实际字段
- [ ] **Step 1**（P0，今天可做）：改 `~/.openclaw/openclaw.json` 加 §2.1 §2.2 的 config，reload launchd
- [ ] **Step 2**（P1，1 周）：fork `@openclaw/feishu` 或提 upstream issue，加 `displayName` 字段 + `/reset` `/fork` `/list` 命令路由
- [ ] **Step 3**（P2，等 upstream 或自己做）：OpenClaw core 支持 multi-workspace 注册
- [ ] **Step 4**：本 skill 装载到 OpenClaw 的 SKILL store
      ```bash
      # OpenClaw 实际 skill 装载命令以官方 doc 为准
      openclaw skills register /workspace/skills/feishu-zara-style-ux
      ```
- [ ] **Step 5**：飞书里实测 `/ws` 三种场景（无参 / 有效名 / 无效名）
- [ ] **Step 6**：观察一周，把实际触发偏差写回本 SKILL.md §6 学习日志

---

## 5. 不做什么（明确边界）

| 不做 | 理由 |
|---|---|
| 实现完整的 zara bridge 项目（启动飞书 webhook server / OAuth 流） | OpenClaw 已有 `@openclaw/feishu` plugin 干这些事 |
| 自动把 sessions.json 实时同步到 vault | 写盘频次会触发 git status 噪声 + 与 SOUL §2.3 冲突；走每周一次 cron 导出 |
| 在 SKILL.md 里硬编码飞书 API 凭据 | 走 `~/.openclaw-secrets.env`（与现有部署一致） |
| 把 `/ws` 做成切 SOUL 的捷径 | SOUL 不可对话改 |
| 装这个 skill 同时再装 zara bridge 原项目 | 双 bot 抢消息 |

---

## 6. 学习日志（实测后回填）

> 这一节留空，等 §4 落地后回填实际行为偏差、UX 主观评价、需要调整的地方。

| 日期 | 实测情境 | 偏差 | 调整 |
|---|---|---|---|
| _待填_ | _待填_ | _待填_ | _待填_ |

---

## 7. 关联

- 灵感来源：https://github.com/zarazhangrui/feishu-claude-code-bridge
- 同领域参考（如果以后扩到多 IM）：
  - https://github.com/chenhg5/cc-connect
  - https://github.com/op7418/Claude-to-IM
  - https://github.com/MocA-Love/claude-code-lark
- 主提案：[[20_Members/marx/Drafts/OpenClaw-飞书plugin-v2体验改进提案-20260526]]
- vault 适配大图：[[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526]]
- OpenClaw 人格内核：[[20_Members/marx/openclaw-workspace/SOUL]]
- 当前部署实况：[[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]]
- skills 总目录：[[20_Members/marx/openclaw-workspace/skills/README]]
- Skill 标准：[[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]]

---

## 8. 版本

| 版本 | 日期 | 改了什么 |
|---|---|---|
| 1.0 | 2026-05-26 | 初稿：三个 UX 模式行为约束 + 触发条件 + SOUL 关系矩阵 + 启用 checklist |
