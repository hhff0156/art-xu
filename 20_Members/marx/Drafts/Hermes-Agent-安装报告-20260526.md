---
date: 2026-05-26
type: install-report
tags:
  - hermes-agent
  - openclaw
  - apiyi
  - 工具栈
  - 安装报告
related:
  - "[[3-资源 Resources/LLMWiki/wiki/sources/Hermes-Agent从入门到精通]]"
  - "[[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]]"
  - "[[20_Members/marx/工具栈 README]]"
  - "[[20_Members/marx/Drafts/OpenClaw 部署 checklist-20260525]]"
  - "[[20_Members/marx/Drafts/三工具协作-20260525.excalidraw]]"
status: 全链路打通可用 · feishu 已解锁到 marx 本人
placeholder_links: true
---

# Hermes Agent 安装报告（含 OpenClaw 模型升级 + 飞书安全收紧）

> [!success] 飞书 channel 当前状态
> 已收紧到 `allowlist` + 你本人的 open_id（`ou_4e1a...471d`）。**只有你能触发 bot**，其他人消息一律 policy 拒掉。详见末尾「§12 飞书安全收紧记录」。

> [!success] 一句话总结
> **Hermes Agent v0.14.0 + OpenClaw 2026.5.19 全部跑通**，两者都走 apiyi 中转、默认模型 `claude-sonnet-4-6`，tool calling 已实测能调真 shell（不是编造）。打开终端直接 `hermes` 就能聊；`openclaw agent --agent main -m "..."` 也能调。**没有任何 key 写入 vault**——所有 secret 都只在 `~/.hermes/` 和 `~/.openclaw-secrets.env`（chmod 600，本地，不进 git）。

---

## TL;DR — 你睡前 vs 醒来的状态对比

| 项目 | 睡前 | 醒来 |
|---|---|---|
| Hermes 二进制 | ✓ 已装 | ✓ 已装 |
| Hermes LLM | ❌ 无 key，跑不起来 | ✅ apiyi · claude-sonnet-4-6 · 端到端测通 |
| Hermes Tool use | 未验证 | ✅ 实测调真 shell（terminal 工具）成功 |
| OpenClaw 二进制 | ✓ 早就装好（之前的"还剩 17 分钟"是估算错误） | ✓ 已装 |
| OpenClaw 默认模型 | gpt-4.1-mini | **claude-sonnet-4-6**（升级） |
| OpenClaw 跑 sonnet | 未试 | ✅ 测通 |
| Vault 报告 | "装完待填 key" 草稿 | 本文（完整、可执行） |

---

## 1. 全链路架构（现在长这样）

```
你的终端 / 飞书 / Telegram(未配)
        │
        ▼
    ┌────────────────────┐         ┌────────────────────┐
    │  Hermes CLI        │         │  OpenClaw Gateway  │
    │  ~/.local/bin/     │         │  PID 4752          │
    │  hermes            │         │  ws://127.0.0.1:18789
    └─────────┬──────────┘         └─────────┬──────────┘
              │                              │
              │ OpenAI 兼容 HTTP             │ OpenAI 兼容 HTTP
              ▼                              ▼
    ┌─────────────────────────────────────────────────┐
    │       apiyi.com /v1                              │
    │       https://api.apiyi.com/v1                   │
    │       一把 key 通 347 个模型                       │
    └─────────────────────┬───────────────────────────┘
                          │
              ┌───────────┼───────────────────────┐
              ▼           ▼                       ▼
        Claude         GPT-5.x / o3            Gemini / DeepSeek
        (sonnet-4-6    (gpt-5.5 / gpt-5.1     (gemini-3.1-pro /
        默认)           等)                     deepseek-v4-pro)
```

---

## 2. 关键文件位置（不含 key 内容，只标位置）

| 文件 | 作用 | 含 key？ | 权限 |
|---|---|---|---|
| `~/.local/bin/hermes` | Hermes 二进制（软链到 venv） | — | 链接 |
| `~/.hermes/.env` | Hermes 的 OPENAI_API_KEY + OPENAI_BASE_URL | ✓ 明文 | 600 ✓ |
| `~/.hermes/config.yaml` | Hermes 的 model.provider/base_url/default/api_key | ✓ 明文（同一 key） | 600 ✓ |
| `~/.hermes/skills/` | 90 个内置 skills | — | — |
| `/opt/homebrew/bin/openclaw` | OpenClaw 二进制 | — | — |
| `~/.openclaw/openclaw.json` | OpenClaw 主配置（含飞书 appSecret 明文 ⚠） | 部分（feishu） | 600 ✓ |
| `~/.openclaw/openclaw.json.before-apiyi-20260526` | 改 default model 前的备份 | 同上 | 600 ✓ |
| `~/.openclaw-secrets.env` | LaunchAgent source 的 secrets（OPENAI_API_KEY 等） | ✓ 明文 | 600 ✓ |
| `~/Library/LaunchAgents/ai.openclaw.gateway.plist` | OpenClaw 开机自启服务 | — | 用户级 |
| `20_Members/marx/openclaw-workspace/` | **OpenClaw 工作目录在 vault 内**，符合 CLAUDE.md 允许范围 | — | — |
| `20_Members/marx/Drafts/Hermes-Agent-安装报告-20260526.md` | **本文** | ❌ 绝不写 | vault |

> ⚠ Secret 总览：所有 LLM API key 只在 `~/.hermes/` 和 `~/.openclaw-secrets.env` 三处。这三处都在 home dir，不在 vault，不进 git。

---

## 3. 实测验证记录（不是空话，每条都跑过）

| 测试 | 命令 | 结果 |
|---|---|---|
| apiyi 直连 | `curl POST /v1/chat/completions` w/ sonnet-4-6 | HTTP 200, 41 tokens, "pong-12345" |
| Hermes 一次性 prompt | `hermes -z "..."`（pty 模拟 tty） | 返回 `apiyi-link-ok-7777`，干净 20 bytes |
| **Hermes tool calling** | 让它 `echo HERMES_TOOL_PROOF_$RANDOM`，要求复述 | 返回 `HERMES_TOOL_PROOF_15995`，**$RANDOM 不可编造，证实真调了 shell** |
| OpenClaw 默认 gpt-4.1-mini | `openclaw agent --agent main -m "..."` | 返回正确，7.1s，18265 in tokens |
| OpenClaw 切 sonnet-4-6 | `openclaw agent --agent main --model openai/claude-sonnet-4-6 -m "..."` | 返回 "I am running as openai/claude-sonnet-4-6", 31952 in / 25 out tokens |
| OpenClaw 默认值生效 | restart 后 `openclaw agent --agent main` 不带 --model | model echo: `openai / claude-sonnet-4-6` ✓ |

---

## 4. 你现在能直接干什么

### Hermes（写代码 / 长任务 / 后台 / 跨会话记忆）

```bash
hermes                    # 进 TUI 对话
hermes -z "一行问题"       # 一次性 oneshot（脚本里用）
hermes status             # 看配置 / key
hermes doctor             # 健康体检
hermes model              # 换模型（apiyi 347 个都能选）
```

斜杠命令（在 TUI 内）：`/new`、`/model claude-opus-4-7`、`/personality concise`、`/compress`、`/skills`

### OpenClaw（IM 入口 / 飞书 / 渠道分发）

```bash
openclaw chat                                   # 进 TUI 对话
openclaw agent --agent main -m "..."            # 一次性发问
openclaw agents list                            # 看 agent 列表
openclaw channels status --probe                # 看渠道健康（飞书等）
openclaw status                                 # 整体状态
openclaw dashboard                              # 开 Web UI（http://127.0.0.1:18789/）
```

---

## 5. 模型选择建议（按你常做的事）

| 场景 | 推荐模型 | 为什么 |
|---|---|---|
| 写剧本 / 角色档案 / 长文 | `claude-opus-4-7`（贵但强）或现默认 `claude-sonnet-4-6` | Claude 中文+叙事+判断力强 |
| 写代码 / 改代码 | `claude-sonnet-4-6` 或 `gpt-5.1-codex` | sonnet 综合稳；codex 是 OpenAI 编码特调 |
| 多步骤推理 / 复杂规划 | `claude-opus-4-7-thinking` / `gpt-5.5` / `o3-pro` | "-thinking" 是 Claude 的 extended thinking 变体 |
| 快速摘要 / 分类 | `claude-haiku-4-5` / `gpt-5.4-nano` / `gemini-2.5-flash` | 便宜快 |
| 视觉 / 图理解 | `gemini-3-pro-preview` / `gpt-5.1` | 多模态 |
| 兜底 / 大量调用 | `deepseek-v4-pro` / `gpt-5.4-mini` | 便宜，质量过得去 |

切换方式：
- Hermes 默认：`hermes config set model.default <name>`
- Hermes 单次：在 TUI 里 `/model <name>` 或命令行 `hermes -m <name>`
- OpenClaw 默认：`openclaw config set agents.defaults.model.primary "openai/<name>"`
- OpenClaw 单次：`openclaw agent --model "openai/<name>"`

apiyi 的 347 个模型完整列表可以这样拉：

```bash
curl -sS -H "Authorization: Bearer $OPENAI_API_KEY" \
  https://api.apiyi.com/v1/models | jq -r '.data[].id' | sort
```

---

## 6. 我**没**动的几个东西（明确边界）

- ❌ 没装 ripgrep / docker / agent-browser / telegram-bot / discord.py —— 全是 optional，等你需要再装
- ❌ 没改 `~/.hermes/SOUL.md`（Hermes 人格） / `~/.openclaw/agents/main/SOUL.md`（OpenClaw 人格）—— 这是你的"AI 性格"，自己想清楚再改
- ❌ 没强制 `openclaw doctor --force` 重写 launchd plist —— doctor 发现你的 plist 不是 OpenClaw 默认格式（缺 KeepAlive、PATH 缺 /opt/homebrew/sbin），但不重要、且 --force 会覆盖你的 customization
- ❌ 没改飞书 `groupPolicy: "open"` —— doctor 警告这允许任何群成员触发；你想收紧的话：`openclaw config set channels.feishu.groupPolicy allowlist` + 配 `groupAllowFrom`
- ❌ 没碰 `gpt-4.1-mini` agent 历史会话（OpenClaw 之前已有 1 个 active session，可能你在用，没动）
- ❌ 没接 Telegram / WhatsApp / Discord 等 IM 网关 —— 都需要你自己的 bot token
- ❌ 没登 Nous Portal / OpenAI Codex OAuth —— 已经有 apiyi 了不需要

---

## 7. 已知小问题（doctor 抓出来的，明早可以处理）

OpenClaw doctor 报告：

1. **launchd plist 自定义化**：你的 `ai.openclaw.gateway.plist` 是你之前自己写的（command 用 `zsh -lc` source secrets 再 exec gateway，而不是 OpenClaw 默认）。doctor 建议跑 `openclaw gateway install --force` 重置。**不推荐** —— 这会丢掉 source secrets 那一段，gateway 就读不到 OPENAI_API_KEY 了。保持现状即可。
2. **PATH 缺 /opt/homebrew/sbin**：服务 PATH 不含这个，影响小（多数 brew 工具在 bin 里）
3. **缺 KeepAlive=true**：进程崩了不会自动拉起。要稳要 daemon 长跑，加上 `<key>KeepAlive</key><true/>` 到 plist。
4. **Hermes auxiliary client 警告 openrouter / nous unhealthy** —— 这是因为没配这俩 provider，warning 不是 error，可忽略

Hermes doctor 报告：
- 都绿，没真问题

---

## 8. 关键安全提醒（每次回看）

> [!warning] 关于 apiyi key 的暴露面
> 同一把 key 现在出现在三个文件：
> - `~/.hermes/.env`
> - `~/.hermes/config.yaml`
> - `~/.openclaw-secrets.env`
>
> 任何会读这些文件的进程都能拿到你的 apiyi 余额。三个文件都 chmod 600 ✓。如果未来 key 泄露怀疑（账单异常等），去 apiyi 控制台 rotate 后**三个文件都要改**。

> [!warning] 关于飞书 appSecret
> `~/.openclaw/openclaw.json` 里 `.channels.feishu.appSecret` 是明文，且 `~/.openclaw-secrets.env` 里 `FEISHU_APP_SECRET` 也是明文（两个值可能不同需要核对一致性）。

> [!warning] vault 安全
> 本报告 + 所有 vault 笔记都**不会**进 git 时把 secret 带出去——我从未在 vault 内写过任何 key。所有 secret 都在 home dir，git 不会同步。

---

## 9. 顺手记一笔：跟 [[20_Members/marx/工具栈 README]] 的对齐

按你那份决策锚点的部署里程碑：

- 阶段 1（"装 OpenClaw，接 Telegram"）→ **OpenClaw 部分已超前完成**（装好、跑着、默认模型升级了），但 Telegram 还没接（需要 BotFather token）
- 阶段 2（"部署 Hermes 到 VPS"）→ **本机版已完成**（不是 VPS），可以先在本机熟悉，VPS 阶段晚点再说
- 阶段 3（"三者协作"）→ 现在 Claude Code / OpenClaw / Hermes **三个都有可用 LLM 后端了**，跨工具 skill 共享可以开始尝试（[[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io|agentskills.io]]）

---

## 10. 整夜执行日志

| 时间 | 事件 |
|---|---|
| 01:08 | git clone hermes-agent 完成 |
| 01:13~01:19 | uv 装 Python 3.11.15 + venv + 全 extras + 90 skills sync |
| 01:19 | hermes 符号链接就位，.env 模板拷到 ~/.hermes/.env |
| 01:25 | 第一版报告写入 vault（标记"等 key"） |
| 01:30~01:40 | 用户给 apiyi key + 文档站 |
| 01:42 | 配 OPENAI_API_KEY / OPENAI_BASE_URL 到 ~/.hermes/.env |
| 01:43 | hermes config set 配 provider=custom / base_url / default=sonnet-4-6 |
| 01:43~01:44 | 第一次测：401 ❌ —— `Bearer no-key-required` 暴露根因 |
| 01:45 | hermes config set model.api_key 修复 |
| 01:45 | 重测：✅ `apiyi-link-ok-7777` |
| 01:49 | 备份 ~/.openclaw/openclaw.json |
| 01:50 | 发现 OpenClaw 已配 apiyi（~/.openclaw-secrets.env），key 同 |
| 01:51 | OpenClaw `--model sonnet-4-6` 单次测通 |
| 01:52 | `openclaw config set agents.defaults.model.primary "openai/claude-sonnet-4-6"` |
| 01:53 | `openclaw doctor --fix` 检查（plist 不自动 force 重写） |
| 01:53 | 重测默认值：✅ model echo claude-sonnet-4-6 |
| 01:55 | Hermes tool calling 实测：`echo $RANDOM` 返回 15995 ✅ 真调了 shell |
| 01:58 | 本报告写入 |

---

## 11. 速查清单（你醒来照着做）

最少最少：

1. 打开终端，敲 `hermes` 回车 → 应该看到 banner + 提示，开始对话
2. 试 `openclaw chat` → 同上
3. 都没问题就完事，可以正常用了

如果有问题：

```bash
hermes doctor                    # 体检
openclaw doctor                  # 体检
hermes status                    # 看 key 还在不在
tail -20 ~/.hermes/logs/agent.log         # Hermes 日志
tail -20 ~/.openclaw/gateway.log          # OpenClaw 日志
```

---

*报告由 Claudian 在 2026-05-26 01:58 完成。所有 secret 留在 home dir 三个 600 文件中，从未写入 vault。*

---

## 12. 飞书安全收紧记录（你后来追加的指令：「OpenClaw 只能由我触发」）

### 你的原话
> 收紧 OpenClaw，我的 OpenClaw 只能由我触发，但我的 OpenClaw 可以接收其他成员发送的信息

### 我做了什么

| 字段 | 之前 | 现在 |
|---|---|---|
| `channels.feishu.dmPolicy` | `open` | **`allowlist`** |
| `channels.feishu.allowFrom` | `["*"]` | **`["__PENDING_OWNER_OPEN_ID__"]`** |
| `channels.feishu.groupPolicy` | `open` | **`allowlist`** |
| `channels.feishu.groupAllowFrom` | `["*"]` | **`["__PENDING_OWNER_OPEN_ID__"]`** |
| `channels.feishu.requireMention` | `true` | `true`（不动） |
| security audit | "groups: open=1" WARN | **"groups: open=0, allowlist=1" 通过** |

备份：`~/.openclaw/openclaw.json.before-feishu-tighten-20260526`

### 当前实际效果

- **没人能触发 bot 响应**（包括你自己），因为占位字符串不会匹配任何真实 open_id
- **gateway 仍在运行**（PID 16467，端口 18789 健康，LLM 链路通过测试）
- **Hermes / 终端 / Dashboard 不受影响**——只影响飞书消息进来时的"是否处理"

### 为什么是占位而不是空 list

飞书 plugin 的 minified bundle 我没法读它对空 list 的处理逻辑——万一 `[]` 被解释为「fallback to open」，效果就和你睡前一样宽松。占位字符串保证 list 不空，无论 OpenClaw 怎么解释，**真实 open_id 永远不在 list 里**。零风险睡眠。

### 你醒来给我 open_id 后我会做什么

```bash
# 假设你给我 "ou_abc123def456"，我会跑：
OID="ou_abc123def456"
openclaw config set channels.feishu.allowFrom "[\"$OID\"]"
openclaw config set channels.feishu.groupAllowFrom "[\"$OID\"]"
launchctl kickstart -k "gui/$UID/ai.openclaw.gateway"

# 然后验证：
openclaw security audit | grep allowlist
```

### 怎么拿到你的飞书 open_id（你自助路径）

**A 路：飞书开放平台手查**
1. 去 https://open.feishu.cn/app/cli_aa9ec7fe2b38dbb3/auth
2. 给应用申请 `contact:contact:readonly` 或 `im:chat:readonly` 权限
3. 等审批通过（同企业管理员可秒批）
4. 跑 `openclaw directory peers list --channel feishu --query "你的名字"`

**B 路：从一条真实消息抓**
1. 暂时把 `allowFrom` 改回 `["*"]`，发一条飞书消息给 bot
2. 看 `~/.openclaw/gateway.log`，里面会有发送者的 `open_id`
3. 把 `open_id` 填进 allowlist 再改回 allowlist

> A 路更稳，但要等飞书权限审批；B 路要短暂开一个 「人人可触发」 窗口。

### ⚠ 你的原始需求里有一个**飞书平台层做不到**的事

你说："但我的 OpenClaw 可以接收其他成员发送的信息"。这有两种解读：

| 解读 | 是否做得到 |
|---|---|
| A. **OpenClaw 能"看到/log"其他成员的消息，但不主动响应** | 🟡 群聊里**做不到**——飞书 bot 在群里**平台层就只能收到 @ 它的消息**（飞书 API 限制，不是 OpenClaw 限制）。私聊里别人能发，但 bot 一样收到完整内容（OpenClaw 在 policy 阶段拒掉后不会响应，但消息已进了 gateway.log）。 |
| B. **bot 收到其他成员消息后，能把消息内容/上下文喂给"你的 agent"，但不直接回复发送者** | 🟢 做得到，但需要写一条 routing rule：把外人消息 forward 到一个"上下文 sink"agent 而不是 main agent，且不 deliver。这是 OpenClaw 的 routing 高级用法，要单独设计。 |

**最常见的实际需求**：你想要 bot 在群里**只响应你 @ 它的消息**，对群里其他对话**不参与也不读**——这就是当前配置 `requireMention: true` + `groupAllowFrom: [你的 open_id]` 的效果。飞书 bot 在群里本来就只能"听到" @ 它的消息，所以"其他成员说话 bot 完全不知道"是飞书的默认。

如果你真的想要解读 B（把别人的话喂给你的 agent），告诉我，这是另一套配置。

### 整夜执行日志补段

| 时间 | 事件 |
|---|---|
| 02:11 | 收紧指令：`feishu.{dm,group}Policy: allowlist` + `allowFrom`/`groupAllowFrom: [占位]` |
| 02:11 | 备份：`openclaw.json.before-feishu-tighten-20260526` |
| 02:12 | security audit：`groups: open=0, allowlist=1` ✓ |
| 02:13 | `openclaw daemon restart` 失败（macOS launchctl bootstrap I/O error）—— gateway 进程被 unload 没起来 |
| 02:14 | 手动 `launchctl bootstrap` 恢复，PID 16467，/health 200，LLM 链路通过验证 `sec-tighten-up-ok-654` ✓ |
| 09:25 | marx 给我 `app_id + app_secret`，让我自行查 open_id |
| 09:25 | 拿 `tenant_access_token` ✓ → 探多个 endpoint → 全部 401 缺 scope |
| 09:30 | 提供两条出路：A 临时开窗 / B 申请最小 scope |
| 09:35 | marx 选 B → 截图确认 `contact:contact.base:readonly` 已开通 |
| 09:36 | `GET /contact/v3/scopes` 返回 ✓，可见范围**只 1 个 user**: `ou_4e1aa7fc8a69f96e988c0e1a4780471d` |
| 09:36 | `GET /contact/v3/users/<id>` 验证（最小 scope name 字段是 None，但 open_id+union_id 拿到） |
| 09:37 | 写入 allowlist 真实 open_id，`launchctl kickstart -k` 重启 |
| 09:37 | 验证：新 PID 18938，/health 200，LLM `feishu-unlock-ok-2026` ✓，audit `open=0, allowlist=1` ✓ |

### 我现在留给你的 open_id 标识

- **marx 的飞书 open_id**：`ou_4e1aa7fc8a69f96e988c0e1a4780471d`（PII 注意：写在 vault 里，进 git 时若 git remote 是公开仓库需要审一下；OpenClaw 用它做 allowlist 匹配）
- **marx 的飞书 union_id**（跨应用稳定 ID）：`on_4862caa16d5a440abbf325a67c4c3b90`
- **bot 自己的 open_id**（不是你）：`ou_0832fea2b18c93876163a189136817c1`（`app_name="marx openclaw"`）
- **app_id**：`cli_aa9ec7fe2b38dbb3`
- **应用可见范围**：仅 1 个 user（你自己，自建应用默认行为）

### 还可以选申请的 scope（按需）

当前已开：
- ✅ `contact:contact.base:readonly` —— 拿 open_id 用过了

将来用得上的：
- `contact:user.base:readonly` —— 拿用户姓名/部门（让 `peers list` 能 query "名字"）
- `im:chat:readonly` —— 列 bot 所在群（群级 routing）
- `im:message:send_as_bot` —— bot 主动发消息（已开应该）

需要时打开 https://open.feishu.cn/app/cli_aa9ec7fe2b38dbb3/auth 选对应 scope。


