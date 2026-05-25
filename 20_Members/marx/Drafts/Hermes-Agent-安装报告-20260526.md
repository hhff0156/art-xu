---
date: 2026-05-26
type: install-report
tags:
  - hermes-agent
  - 工具栈
  - 安装报告
related:
  - "[[3-资源 Resources/LLMWiki/wiki/sources/Hermes-Agent从入门到精通]]"
  - "[[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]]"
  - "[[20_Members/marx/工具栈 README]]"
  - "[[20_Members/marx/Drafts/OpenClaw 部署 checklist-20260525]]"
  - "[[20_Members/marx/Drafts/三工具协作-20260525.excalidraw]]"
status: 装完待填 key
---

# Hermes Agent 安装报告

> [!success] 一句话总结
> Hermes Agent v0.14.0 **已完整安装并可启动**。所有依赖、Python 3.11 venv、CLI 符号链接、90 个内置 Skills 都就位。**唯一阻挡你直接用的是：还没填任何 LLM 提供商的 API key**。下面第 4 节给了三条最小路径，挑一条 5 分钟内能跑 `hermes` 开始对话。

---

## 1. 安装产物清单（在哪儿）

| 资产 | 路径 | 说明 |
|---|---|---|
| **源码** | `~/Workspace/hermes-agent/` | git clone（depth=1），HEAD = `b62af47`，版本 v0.14.0 (2026.5.16) |
| **Python venv** | `~/Workspace/hermes-agent/venv/` | Python 3.11.15，uv 自动下载（你本机系统是 3.14，不动） |
| **CLI 入口** | `~/.local/bin/hermes` → `venv/bin/hermes` 软链 | `hermes` 命令可直接调用 |
| **配置目录** | `~/.hermes/` | hermes 运行时的主目录（私有 700） |
| **API key 文件** | `~/.hermes/.env` | 当前是模板，**所有 key 都注释着，等你填** |
| **Skills** | `~/.hermes/skills/` | 90 个内置 skill，已同步 |
| **SOUL.md（人格）** | `~/.hermes/SOUL.md` | 默认人格，可改 |
| **会话/记忆/cron** | `~/.hermes/sessions/`、`memories/`、`cron/` | 首次使用时自动填充 |
| **shell PATH** | `~/.zshrc` 末尾追加了 `export PATH="$HOME/.local/bin:$PATH"` | 新开终端自动生效；当前 shell 用绝对路径或 `source ~/.zshrc` |

---

## 2. 安装过程踩了什么坑、怎么填的

| 风险点 | 处理方式 |
|---|---|
| 本机 Python 3.14.5，但 Hermes 要求 3.11 | uv 自动下载 3.11.15 到 venv，**不动系统 Python** |
| `setup-hermes.sh` 有两处交互（装 ripgrep？跑 setup wizard？） | `printf 'n\nn\n'` 全跳过：ripgrep 跳过避免和你那两个龟速 brew 抢；setup wizard 跳过因为它要问 API key |
| Hermes 找的是 `~/.hermes/.env`，不是 repo 里的 `.env` | 把 `.env.example` 复制到 `~/.hermes/.env`，chmod 600 |
| 没装 ripgrep | hermes 自动用 grep fallback，能跑，只是搜索慢一点；想加速：`brew install ripgrep`（等你那两个 brew 跑完） |
| 没装 docker、agent-browser、telegram/discord SDK | 全是可选，不影响 CLI；用到时再装 |

---

## 3. 健康检查结果（`hermes doctor`）

✓ Python 3.11.15 + venv
✓ 所有必装包：OpenAI SDK / Rich / dotenv / PyYAML / HTTPX / Croniter
✓ `~/.hermes/.env` 存在
✓ `~/.local/bin/hermes` 软链正确
✓ 11 个 tools 全部可用：clarify / code_execution / cronjob / terminal / delegation / file / memory / session_search / skills / todo / tts
✓ git / Node.js 在 PATH

⚠ 等你处理的（都不是 blocker）：
- 没有任何 API key（**这是唯一阻挡你 `hermes` 跑起来的事**）
- `config.yaml` 没创建（默认行为就够用，要个性化再写）
- 各家 OAuth 都没登（Nous Portal / OpenAI Codex / Gemini / MiniMax / xAI）—— 你想用哪家就登哪家
- ripgrep / docker / agent-browser / telegram-bot SDK 未装（可选）

---

## 4. 现在怎么让它跑起来 — 三条最小路径

挑一条，5 分钟内能开始对话。

### 路径 A：用 OpenRouter（最快，一个 key 通 300+ 模型）

1. 去 https://openrouter.ai/keys 拿一个 key
2. 编辑 `~/.hermes/.env`，找到 `# OPENROUTER_API_KEY=` 这行，去掉 `#` 并填 key
3. 跑 `hermes`

成本：按 token 付，每个模型价钱不同；这个 key 也能用 Claude、GPT、Gemini。

### 路径 B：用 Anthropic 直连（如果你已有 Anthropic API key）

1. 编辑 `~/.hermes/.env`，找到 `# ANTHROPIC_API_KEY=`，填 key
2. 跑：
   ```bash
   hermes config set model.provider anthropic
   hermes config set model.default claude-opus-4.6
   hermes
   ```

### 路径 C：用 Nous Portal（一个订阅覆盖模型+工具网关）

```bash
hermes setup --portal
```

会开 OAuth 浏览器登录，自动配置好 Nous 为推理服务商 + Tool Gateway（网页搜索 / 图像生成 / TTS / 云浏览器）。这是 README 最推荐的路径，适合不想到处申请 5 个 key 的人。

---

## 5. 启动后的常用命令

```bash
hermes                  # 启动交互式 CLI（TUI），开始对话
hermes status           # 查看当前配置 / 已装 key
hermes doctor           # 全面体检（任何时候踩坑先跑这个）
hermes model            # 切换 LLM 提供商和模型
hermes tools            # 配 CLI 里能用哪些工具
hermes setup            # 跑完整向导（需要 TTY）
hermes claw migrate     # 从 OpenClaw 迁移（SOUL / MEMORY / skills / API keys）
hermes update           # 升级到最新版
```

在交互对话里的斜杠命令：

| 操作 | 命令 |
|---|---|
| 开新对话 | `/new` 或 `/reset` |
| 换模型 | `/model anthropic:claude-opus-4.6` |
| 换人格 | `/personality kawaii` / `concise` / `technical` ... |
| 压缩历史 | `/compress` |
| 看用量 | `/usage` |
| 浏览 skills | `/skills` |
| 中断 | `Ctrl+C` |

---

## 6. 跟 OpenClaw 的关系（你之前装 OpenClaw 那个项目）

如果 OpenClaw 装完了且你想搬过来：

```bash
hermes claw migrate --dry-run    # 先预览要搬什么
hermes claw migrate              # 真搬
```

会带过来：SOUL.md / MEMORY.md / USER.md / 用户创建的 skills / 命令白名单 / 平台配置 / 白名单 API key（Telegram / OpenRouter / OpenAI / Anthropic / ElevenLabs）/ TTS 资产 / AGENTS.md。

> 注意：你那个 OpenClaw 还没装完（之前 `brew install openclaw-cli` 那个 curl 现在大约 56%，剩 17 分钟）。等它装完再迁移。

---

## 7. 推荐配置（可选，等你想精调时改）

写一个 `~/.hermes/config.yaml`，从模板拷：

```bash
cp ~/Workspace/hermes-agent/cli-config.yaml.example ~/.hermes/config.yaml
```

常调的几项：

```yaml
model:
  default: "anthropic/claude-opus-4.6"    # 改成你想要的默认
  provider: "auto"                          # 让 hermes 按已有 key 自动选

agent:
  max_turns: 60                             # 复杂任务上 100；轻任务降到 30
  reasoning_effort: "medium"                # xhigh / high / medium / low / minimal / none

compression:
  enabled: true                             # 长对话自动压缩历史，省 token
  threshold: 0.50                           # 上下文用到 50% 就触发压缩

display:
  skin: default                             # 也可以 ares / mono / slate / daylight / poseidon ...
  show_reasoning: false                     # 想看模型"思考过程"就 true
```

---

## 8. 工具栈集成位置建议

参考你 vault 里已有的 [[20_Members/marx/工具栈 README]] 和 [[20_Members/marx/Drafts/三工具协作-20260525.excalidraw]]：

Hermes 在你三工具协作里的位置是 **「自主后台 + 自改进」**，跟 Claude Code（交互编码）和 OpenClaw（配置即行为）互补。它的独特价值是：
- **跨会话记忆**（MEMORY.md / USER.md / FTS5 会话搜索）
- **学习循环**（用得越多 skill 越好）
- **多平台投递**（Telegram / Discord / Slack / WhatsApp / Signal 一个网关搞定）
- **cron 调度**（内置，不用 launchd）

它的工作目录不在 vault 里，是 `~/.hermes/`。但 skills 是可以双向引用 `~/.claude/skills/` 的，等你想统一管理再说。

---

## 9. 我**没做**的事（明确边界）

- ❌ 没填任何 API key —— 这是 secret，必须你来
- ❌ 没跑 `hermes setup` 交互向导 —— 需要 TTY，且会问你 key
- ❌ 没装 ripgrep —— 避免和你那两个龟速 brew 互相干扰
- ❌ 没装 docker / agent-browser / telegram-bot / discord.py —— 都是 optional，用到再装
- ❌ 没改 `~/.hermes/SOUL.md` —— 这是 Hermes 的人格文件，你自己想清楚再改
- ❌ 没创建 `~/.hermes/config.yaml` —— 默认就够用，你想精调时按第 7 节拷模板

---

## 10. 那两个龟速 brew 的现状

你之前让我别管的 openclaw-cli 和 Docker.dmg 还在跑：

| 任务 | 当时进度 | 当时预计剩余 |
|---|---|---|
| openclaw-cli | 56% | 约 17 分钟 |
| Docker.dmg | 13% | 约 2.5 小时 |

数据是 01:09 采的，你早上看到时 openclaw 应该早完事，Docker 看运气。Docker 那个直连境外 CDN 是真的慢，醒来想干掉重挂代理就：

```bash
ps aux | grep "Docker.dmg" | grep -v grep    # 找 PID
kill <PID>                                    # 杀掉 curl
rm /Users/marx13738460375/Library/Caches/Homebrew/downloads/*Docker.dmg.incomplete
# 然后挂代理或换源重跑 brew install --cask docker
```

---

## 11. 如果你想看完整安装日志

```bash
cat /tmp/hermes-setup.log
```

---

*报告生成时间：2026-05-26 01:25*
*生成者：Claudian（按 CLAUDE.md §0 写在 `20_Members/marx/Drafts/`）*
