---
type: runbook
tags:
  - openclaw
  - 安全
  - 凭据
  - rotation
  - runbook
created: 2026-05-26
status: 待执行(marx 手动)
related:
  - "[[20_Members/marx/openclaw-workspace/SOUL]]"
  - "[[20_Members/marx/Drafts/OpenClaw 完工纪实-20260526]]"
aliases:
  - 凭据 rotation
  - secrets rotation
placeholder_links: true
---

# OpenClaw 凭据 rotation 指南

> [!warning] 为什么现在 rotate
> 11 小时上线过程中,3 个核心凭据曾在 AI 对话历史里出现过明文(`marx ↔ Claudian` 这边 + `marx ↔ OpenClaw daemon` 那边)。虽然对话存在 host 本地,**没**外泄,但**这是已知风险面**,SOUL.md §2.5 凭据安全要求"定期 rotate"。

---

## 风险盘点(按优先级)

| 凭据 | 当前装的(掩码) | 风险等级 | 影响面 |
|---|---|---|---|
| **apiyi LLM key** `OPENAI_API_KEY` | `sk-Zch7u0T***` (51 字符) | 🔴 高 | 直接控制 LLM 调用 + 你的 apiyi 余额。泄露 → 别人能拿你的 key 烧钱 |
| **飞书 App Secret** `FEISHU_APP_SECRET` | `qVtBJ3***` (32 字符) | 🟡 中 | 配合 App ID 可冒充 bot 给你发消息 / 读你飞书消息。**单独**有这个 secret 不致命(App ID 也要泄才行),但都泄过 |
| **OpenClaw gateway token** `OPENCLAW_GATEWAY_TOKEN` | `33ac29e1***` (64 字符) | 🟢 低 | gateway 绑 loopback(127.0.0.1),除非别人能登你 Mac 否则没用。但 6 个月轮换是好习惯 |

---

## Rotation 步骤(每个独立,可分批做)

### 🔴 优先 1 · apiyi LLM key

#### Step 1.1 在 apiyi 后台 rotate(marx 手动)

1. 打开 https://api.apiyi.com/token(用你之前注册的账号登录)
2. 找到当前在用的 key `sk-Zch7u0T***`,**先创建新 key**(不要先删老的,否则期间 daemon 会 401)
3. 给新 key 命名:`openclaw-daemon-20260526`(方便以后排查)
4. **复制新 key**(只显示一次,关掉就再也看不见,要么截图要么直接粘进密码管理器)
5. 别急着删老 key,等下面验证完再删

#### Step 1.2 把新 key 给 AI(在 Claudian 这边)

回到 Claudian,发:

> 「新的 apiyi key 是 `sk-NEW_KEY_HERE`,帮我替换掉旧的」

AI 会:
1. 把 `~/.openclaw-secrets.env` 里 `OPENAI_API_KEY=` 换掉
2. 把 `~/.openclaw/agents/main/agent/auth-profiles.json` 里 `credential.apiKey` 换掉
3. reload daemon + restart gateway
4. 飞书发条测试消息验证 LLM 还能调

#### Step 1.3 验证完后回 apiyi 后台删老 key

- 等 5 分钟,确认飞书 bot 正常回消息
- 回 https://api.apiyi.com/token,**删** `sk-Zch7u0T***`(老 key)
- 这步做完,即使有人拿到老 key 也没用了

---

### 🟡 优先 2 · 飞书 App Secret

#### Step 2.1 在飞书开发者后台 rotate

1. 打开 https://open.feishu.cn/app(用你飞书账号登录)
2. 找到 `marx openclaw` 这个自建应用 → 点进去
3. 左侧菜单 → **凭证与基础信息**
4. 找到 **App Secret** 那一行,点旁边的 **「刷新」** 按钮
5. 弹窗确认:**复制新 secret**(同样只显示一次)
6. ⚠️ **App Secret 刷新后旧的立即失效**,跟 apiyi 不一样,**没有过渡窗口**

#### Step 2.2 立刻把新 secret 给 AI

> 「新飞书 App Secret 是 `NEW_SECRET_HERE`,帮我更新」

AI 会:
1. 把 `~/.openclaw-secrets.env` 里 `FEISHU_APP_SECRET=` 换掉
2. 把 `~/.openclaw/openclaw.json` 里 `channels.feishu.appSecret` 换掉
3. reload daemon + restart gateway(因为 OpenClaw feishu plugin 在 gateway 内)

#### Step 2.3 验证

- 飞书发条消息测,daemon log 应该没 `99991672` 类权限错误
- 如果 daemon log 出现 `tenant_access_token` 401,**说明 secret 没换好,回 Step 2.2**

---

### 🟢 优先 3 · OpenClaw gateway token

这个是 local-only,不急。但既然在做就一起做。

#### Step 3.1 让 AI 自动生成 + 替换

在 Claudian 发:

> 「rotate OpenClaw gateway token」

AI 会:
1. `openclaw config set gateway.auth.token "$(openssl rand -hex 32)"` 生成新 token 写进 openclaw.json
2. 把新值同步到 `~/.openclaw-secrets.env`(虽然 force 后的新 plist 不再 source secrets.env,但 daemon 还在用,保持一致避免混乱)
3. restart gateway

#### Step 3.2 验证

- `openclaw status` 仍显示 `Gateway: reachable`
- `openclaw doctor` 不报新 warning

---

## 全部完成后

1. 在飞书发一条 `你好`,确认 bot 仍然回复
2. 让 AI 把 [[20_Members/marx/Drafts/OpenClaw 完工纪实-20260526]] §🔐 安全提醒 节里"apiyi key 在对话历史出现过"这条**改成**"已 rotate 完成 2026-05-26"
3. 在密码管理器(1Password/Bitwarden/Keychain)里存好 3 个新凭据
4. **本指南文件可以删了**(`OpenClaw-凭据 rotation 指南-20260526.md`)——因为它讲的是怎么 rotate,**不该带着 rotate 完的痕迹长期留**

---

## 故障兜底

如果某一步换 key 后飞书 bot 不回了:

1. **看 daemon log**:`tail -30 ~/.openclaw/polling-bot.log`
   - HTTP 401 → key 写错了
   - HTTP 429 → apiyi 余额耗尽 / 速率限制(跟 rotation 无关)
   - `Operation not permitted` → FDA 失效(跟 rotation 无关)
2. **回滚配置**(每个文件都有 `.before-...` 备份):
   ```bash
   # secrets.env 没有备份机制,但你可以从下面 grep 老前缀确认没动错
   grep "^OPENAI_API_KEY\|^FEISHU_APP_SECRET\|^OPENCLAW_GATEWAY_TOKEN" ~/.openclaw-secrets.env
   # openclaw.json 有 AI 自动备份
   ls ~/.openclaw/openclaw.json.bak*
   # 回滚示例
   cp ~/.openclaw/openclaw.json.bak ~/.openclaw/openclaw.json
   launchctl unload ~/Library/LaunchAgents/ai.openclaw.gateway.plist
   launchctl load -w ~/Library/LaunchAgents/ai.openclaw.gateway.plist
   ```
3. **凭据本身被 apiyi/飞书反向锁定**(罕见):去对应后台看 token 列表是不是被 revoke 了
4. **回 Claudian 求救**:发"daemon 不回了帮我排查",我会看 polling-bot.log + 给你方案

---

## 建议节奏

| 凭据 | 多久 rotate 一次 |
|---|---|
| apiyi LLM key | **3 个月 1 次** + 任何泄露事件后立即 |
| 飞书 App Secret | **6 个月 1 次** + 任何泄露事件后立即 |
| OpenClaw gateway token | **6 个月 1 次** |

可以在 Apple Reminders / Things 里设个 quarterly 重复事项「rotate openclaw 凭据」。

---

## 关联

- [[20_Members/marx/Drafts/OpenClaw 完工纪实-20260526]] §🔐 安全提醒
- [[20_Members/marx/openclaw-workspace/SOUL]] §2.5 凭据安全
- [[3-资源 Resources/LLMWiki/wiki/sources/OpenClaw完全指南|OpenClaw 完全指南]] §29 已知安全事件
