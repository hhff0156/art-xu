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
status: 全链路打通可用
---

# Hermes Agent 安装报告（含 OpenClaw 模型升级）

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
