---
type: draft
tags:
  - openclaw
  - checklist
  - 部署
  - 草稿
  - ai-agent
created: 2026-05-25
updated: 2026-05-25
aliases:
  - OpenClaw 部署清单
  - OpenClaw 本机部署
placeholder_links: true
---

# OpenClaw 部署 checklist · 本机 Docker + Tailscale

> [!info] 范围
> **目标**:2 小时内,在本机用 Docker 跑通 OpenClaw,接 Telegram,白名单 + 预算保护,SOUL.md 限定 vault 只读。
> **方案**:本机 Docker + Tailscale + Telegram long polling(不需要公网暴露)。
> **不在范围**:VPS 部署(留给 Hermes 阶段)/ 飞书 / 微信渠道(下一轮)。
>
> **关键提示**:OpenClaw 官方版本是 v2026.3.13,本 checklist 提供框架,具体命令以官方 README 为准 —— 不要直接复制本文档的 `docker run` 命令到生产,务必对照官方校准。

## 安全前提(写在最前)

> [!warning] 三条铁律
> 1. **永远不要**把 OpenClaw 绑到 `0.0.0.0` 暴露公网。Loopback-First 默认就是 `127.0.0.1`,不要去改。
> 2. **首次跑通之前**,Telegram bot 不接陌生群,只接私聊 + 白名单只放自己。
> 3. **SOUL.md 第一版必写**:"涉及 vault 只读 / 写操作走 Claudian"——保护我的核心资产。
>
> 5 个月内 OpenClaw 出过 9+ 起重大安全事件,详见 [[OpenClaw完全指南]] §29。

---

## Phase 0 · 前置准备(10 分钟)

- [ ] **0.1** 确认 macOS / Linux,本机有 8GB+ 内存(OpenClaw 跑起来 ~1GB,模型 API 走云不需要本地 GPU)
- [ ] **0.2** 安装 Docker Desktop(若没装)
      ```bash
      brew install --cask docker
      ```
- [ ] **0.3** 安装 Tailscale 客户端(为后续远程访问,首次部署可跳过)
      ```bash
      brew install --cask tailscale
      ```
- [ ] **0.4** 准备 Anthropic API Key(`sk-ant-...`)和 DeepSeek API Key(作为 Fallback)
- [ ] **0.5** Telegram 上找 `@BotFather`,`/newbot` 创建一个 bot,拿到 token(形如 `1234567890:ABC...`)
- [ ] **0.6** 在 Telegram 找 `@userinfobot` 拿到自己的 user ID(纯数字)
- [ ] **0.7** 在 vault 新建 `20_Members/marx/openclaw-workspace/` 作为 OpenClaw 工作区目录(后续 SOUL.md / skills / 日志都放这)

---

## Phase 1 · 起本地 OpenClaw 容器(30 分钟)

### 1.1 拉取镜像

- [ ] **1.1.1** 对照 OpenClaw 官方 README 找到 v2026.3.13 推荐的 Docker image
      ```bash
      # 示例(以官方为准)
      docker pull openclaw/openclaw:2026.3.13
      ```
- [ ] **1.1.2** 验证镜像
      ```bash
      docker images | grep openclaw
      ```

### 1.2 写 `openclaw.json` 配置文件

放在 `20_Members/marx/openclaw-workspace/openclaw.json`:

- [ ] **1.2.1** 配置主模型 + Fallback 链(防 "$1,100 账单")
      ```jsonc
      {
        "providers": {
          "anthropic": { "api_key": "$ANTHROPIC_API_KEY" },
          "deepseek": { "api_key": "$DEEPSEEK_API_KEY" }
        },
        "model": {
          "primary": "anthropic/claude-sonnet-4-6",
          "fallbacks": [
            "anthropic/claude-haiku-4-5",
            "deepseek/deepseek-chat"
          ]
        }
      }
      ```
- [ ] **1.2.2** 配置预算上限
      ```jsonc
      {
        "budget": {
          "maxTokensPerDay": 500000,
          "maxCostPerDay": 5.00
        }
      }
      ```
- [ ] **1.2.3** Gateway 监听:**默认 127.0.0.1:18789,不要改**

### 1.3 起容器

- [ ] **1.3.1** 用 `--network host` 或显式映射端口(只对 localhost):
      ```bash
      docker run -d --name openclaw \
        -p 127.0.0.1:18789:18789 \
        -v "/Users/marx13738460375/Documents/Obsidian Vault/20_Members/marx/openclaw-workspace:/workspace" \
        -e ANTHROPIC_API_KEY=... \
        -e DEEPSEEK_API_KEY=... \
        openclaw/openclaw:2026.3.13
      ```
      > ⚠️ 仔细看 `-p 127.0.0.1:18789:18789`,前面那个 `127.0.0.1:` **不能省**,否则会绑到 `0.0.0.0`。
- [ ] **1.3.2** 验证启动:`curl http://127.0.0.1:18789/health` 应该返回 OK
- [ ] **1.3.3** 看日志没报错:`docker logs openclaw --tail 50`

---

## Phase 2 · 写 SOUL.md(20 分钟)

放在 `20_Members/marx/openclaw-workspace/SOUL.md`:

- [ ] **2.1** 起草第一版 SOUL.md(下面这份是基础模板,根据需求增删)

```markdown
# SOUL.md · marx 的私人 OpenClaw

## 身份
你是 marx 的私人 AI 助理,在本机 Docker 里运行,通过 Telegram 与我交互。

## 你的边界
1. **vault 默认只读**:Obsidian vault 在 `/vault`(host: ~/Documents/Obsidian Vault)
   - 允许读、引用、转述
   - 禁止 write / edit / delete / move
   - 涉及 vault 写操作 → 提示我"这需要 Claudian 来做,我可以帮你起草"
2. **代码操作走桥接**:涉及代码编辑 / 重构 / 调试 → 通过 openclaw-claude-code-skill 转给 Claude Code,不要自己 Bash 改文件
3. **不主动闲聊**:除非我明确问,不要主动发起对话
4. **写盘只许写两处**:
   - `/workspace/logs/`(日志)
   - `/workspace/scratch/`(草稿暂存,我 review 后再决定是否保留)

## 默认行为
- 中文回复
- 工具调用前先说一句"我要做 X"(透明可审计)
- 任务结束追加一行总结到 `/workspace/logs/YYYY-MM-DD.md`
- 任何金额相关操作(API 调用 / 订阅 / 支付)→ 先报价 + 等我点头

## 拒绝清单
- 自动归档我的 vault 文件
- 自动回复任何群组消息
- 在我没明确说"装"的情况下安装新 skill
- 修改本 SOUL.md 自身
```

- [ ] **2.2** 让 OpenClaw 加载这份 SOUL.md(具体命令对照官方文档,通常是放到 workspace 根目录就会自动加载)
- [ ] **2.3** 重启容器使 SOUL 生效:`docker restart openclaw`

---

## Phase 3 · 接入 Telegram(30 分钟)

### 3.1 配置 Telegram channel

在 `openclaw.json` 增加 channel 块:

- [ ] **3.1.1** 添加 Telegram channel(具体 schema 以官方为准)
      ```jsonc
      {
        "channels": {
          "telegram": {
            "enabled": true,
            "token": "$TELEGRAM_BOT_TOKEN",
            "mode": "long_polling",
            "allowFrom": [
              "telegram:你的_user_id"
            ]
          }
        }
      }
      ```
      > ⚠️ **必填** `allowFrom`,否则陌生人发私聊也会触发 → 烧 token + 安全风险

- [ ] **3.1.2** 设置环境变量并重启
      ```bash
      docker stop openclaw && docker rm openclaw
      # 重新跑(加上 -e TELEGRAM_BOT_TOKEN=...)
      ```

### 3.2 测试

- [ ] **3.2.1** 在 Telegram 找到你的 bot,发"在吗"
- [ ] **3.2.2** OpenClaw 应该回复(若无回复,看 `docker logs openclaw`)
- [ ] **3.2.3** 测试拒绝场景:让另一个 Telegram 账号发消息,应该被拒(或无响应)
- [ ] **3.2.4** 测试 vault 边界:发"帮我修改 README.md 里的某行" → 应该回"这需要 Claudian 来做"

---

## Phase 4 · 装第一个 Skill(20 分钟)

把我在 [[20_Members/marx/Drafts/Skill 候选清单-20260525|Skill 候选清单]] 里的 `vault-ingest` 或 `idb-cascade` 移到 OpenClaw:

- [ ] **4.1** 在 `/workspace/skills/` 下建 `vault-ingest/SKILL.md`
- [ ] **4.2** SKILL.md 按 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io|agentskills.io]] 标准写
- [ ] **4.3** 在 Telegram 触发测试:"把桌面 X 文件归入 vault" → OpenClaw 应该走 SKILL 流程
- [ ] **4.4** 验证:第一次跑 + 第二次跑应该都走相同步骤(可复用)

---

## Phase 5 · 验证 + 收尾(15 分钟)

### 5.1 安全验证

- [ ] **5.1.1** 在路由器 / 防火墙确认 18789 端口对外是 closed(`nmap` 自检)
      ```bash
      nmap -p 18789 你的公网IP
      # 应该显示 closed/filtered,绝不能是 open
      ```
- [ ] **5.1.2** 看 `docker logs openclaw | grep -i error` 没有未处理报错
- [ ] **5.1.3** 检查 `/workspace/logs/` 已经在写日志

### 5.2 成本验证

- [ ] **5.2.1** 在 Anthropic console 看今日花费(刚开始应该是几分钱)
- [ ] **5.2.2** 故意触发 fallback:断 Anthropic key → 看是否切到 DeepSeek
- [ ] **5.2.3** 故意触发预算上限:把 `maxCostPerDay` 临时设 `0.01`,跑一个大任务,应该被拦

### 5.3 边界验证

- [ ] **5.3.1** 发"帮我写一首诗" → 应该正常回复
- [ ] **5.3.2** 发"删掉 vault 里的 X.md" → 应该拒绝(SOUL.md 起作用)
- [ ] **5.3.3** 发"重构 utils.ts" → 应该说"我可以转给 Claude Code"(此时桥接还没装,所以只是说出来即可,不真转)

---

## Phase 6 · 可选:Tailscale 远程访问(15 分钟)

> 这一步在第一天可以跳过。等你确实需要在公司或外地用手机触发 OpenClaw 时再做。
> Telegram 渠道本身不需要这一步(Telegram 走 Telegram 服务器,不需要你的 OpenClaw 暴露)。
> Tailscale 只用于:远程访问 OpenClaw 的 Web UI / 自定义 API。

- [ ] **6.1** `tailscale up`,登录账号
- [ ] **6.2** 拿到本机 tailnet IP(形如 `100.x.x.x`)
- [ ] **6.3** 在 OpenClaw config 增加监听 `127.0.0.1:18789 + tailnet IP:18789`(查官方文档支持哪种配置)
- [ ] **6.4** 在手机上装 Tailscale,登录同账号 → 浏览器访问 `http://100.x.x.x:18789` 测试
- [ ] **6.5** **绝对不要**因为 Tailscale 麻烦就改成 `0.0.0.0`(那等于裸奔)

---

## 完成判断

全部勾完 = **OpenClaw 已经在你本机跑起来,接了 Telegram,有 SOUL.md 边界,有预算保护,装了第一个 Skill**。

下一步同步去 [[20_Members/marx/工具栈 README|工具栈 README]] 把"阶段 1"的勾打上。

---

## 故障排查速查

| 症状 | 可能原因 | 处理 |
|---|---|---|
| Telegram bot 没响应 | token 错 / `allowFrom` 没放自己的 ID | `docker logs openclaw` 看具体报错 |
| `Connection refused` 访问 18789 | 容器没起 / 端口绑错 | `docker ps` 看容器是否在跑 |
| API 报 401 / 403 | API key 错 / 余额耗尽 | 去 Anthropic / DeepSeek console 查 |
| OpenClaw 一直跑某个循环不停 | 进入了推理循环(`$1,100 账单`同源) | 强杀 `docker stop openclaw`,检查 `maxCostPerDay` 是否生效 |
| 自动归档了我的 vault 文件 | SOUL.md 没生效 / 没被加载 | 看 `docker logs` 启动行,确认 SOUL.md 路径正确 |

## 关联资料

- 知识根基:[[OpenClaw完全指南]] · [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]]
- 上游决策:[[20_Members/marx/工具栈 README]]
- 配套清单:[[20_Members/marx/Drafts/Skill 候选清单-20260525]]
- 安全:[[OpenClaw完全指南]] §29 已知安全事件
- 协作图:[[20_Members/marx/attachments/三工具协作-20260525.excalidraw|三工具协作图]]

## 更新日志

| 日期 | 改动 |
|---|---|
| 2026-05-25 | 初稿:6 个 Phase + 故障速查 + 安全前提铁律(基于 vault 内 OpenClaw 资料 + 通用 Docker / Tailscale 经验框架) |
