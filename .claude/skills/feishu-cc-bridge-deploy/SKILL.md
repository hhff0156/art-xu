---
name: feishu-cc-bridge-deploy
description: 在 macOS 上把 Feishu/Lark ↔ Claude 桥接部署成 launchd 后台轮询服务,让单一 owner 在飞书私聊里跟一个 LLM(默认 claude-sonnet-4-6 经 apiyi)对话,并自动接住 owner 发来的图片(下载/落盘到 vault attachments/喂多模态 LLM/写 inbox 索引)。同时提供 8 个工具:vault read / list / search、Mermaid 渲图、飞书云文档、reveal.js 演示、HTML 站、Obsidian Canvas。**这不是 upstream `lark-channel-bridge` npm 包**,是自研 Python polling bot,适合单设备私人 assistant 场景。触发关键词:"部署飞书 bot / marx openclaw 智能体 / 飞书私人助理 / 配 polling daemon"。
platform: macOS only
risk: H
writes_paths:
  - "20_Members/{user}/attachments/**"     # 飞书来图落盘
  - "Inbox/**"                              # 图索引
writes_external:
  - launchd 服务 ai.openclaw.feishu-polling
  - ~/.openclaw/feishu-polling-bot.py + 配置
  - 调用飞书 Open API + apiyi LLM (计费)
needs_user_confirmation: true
can_touch_canon: false
rollback: "launchctl unload + rm -rf ~/.openclaw"
audit_status: pending-review
---

# Deploy: Feishu polling-bot (macOS, always-on, single-owner)

> 本 skill 取代 2026-05 前的版本(那一版描述的是 `lark-channel-bridge` npm 包,跟 marx 机器上实际部署不一致)。如需 upstream 那一套,见 `zarazhangrui/feishu-claude-code-bridge` 原仓库。

你在 macOS 上部署一个**自研 Python polling bot**(`~/.openclaw/feishu-polling-bot.py`)作为 launchd 服务 `ai.openclaw.feishu-polling`,它直接调:

- **飞书 Open API**:polling 拉消息 / 回发文字/图/文件 / 上传媒体
- **OpenAI 兼容 LLM 代理**(默认 apiyi → `claude-sonnet-4-6`,可换):function calling + multimodal

## 跟 upstream lark-channel-bridge 的对比

| 维度 | lark-channel-bridge(upstream npm) | polling-bot(本 skill) |
|---|---|---|
| 触发方式 | Websocket event-driven | HTTP polling(每 5s) |
| 安全模型 | 任意用户/群可接入,需 `/config` 加白名单 | **硬编码单一 owner + chat_id**,网络层无入侵面 |
| LLM 后端 | 自己 spawn `claude` CLI(Anthropic 直连) | 直调 OpenAI 兼容 API(apiyi 默认 → claude-sonnet-4-6) |
| 代理依赖 | 必需(国内访问 Anthropic) | 不需要(apiyi 在国内可直连) |
| 工具集 | claude CLI 全套(危险面也大) | 自定义 8 个安全工具(只读 vault + 渲染/导出) |
| **图片接收** | 不接 | ✅ 自动下载 + 落盘到 vault attachments + 多模态喂 LLM + manifest 反查表 + inbox 索引 |
| 适用场景 | 多用户群组 / 团队工具 | 单设备 / 私人 assistant / 高隐私要求 |

## 你能自动化的 vs 人必须做的

| Step | Who |
|---|---|
| 写脚本、写 plist、launchctl load、日志检查、syntax check | **You (agent)** |
| 飞书开放平台 web UI 操作:创建 Custom App / 启用 IM 能力 / 拿到 App ID + Secret | **Human** |
| 给 agent 提供 owner 的 `open_id` 和目标 `chat_id` | **Human**(怎么抓见 Phase 1) |
| apiyi 注册 / 充值 / 拿 `OPENAI_API_KEY` 和 `OPENAI_BASE_URL` | **Human** |
| Mac 上 grant Full Disk Access(可选,如果要写真 vault attachments) | **Human** |

---

## Phase 0 — Preflight

```bash
sw_vers                          # 确认 macOS
python3 --version                # 3.9+ 即可(标准库够用)
which python3                    # 一般是 /usr/bin/python3,daemon plist 会硬引这条
ls ~/.openclaw/ 2>/dev/null && echo "openclaw 已存在(可能是升级)" || echo "全新安装"
launchctl list | grep openclaw.feishu  # 若已跑,先 stop 再装
```

依赖:Python 3 标准库即可,**不需要** node / npm / claude CLI / 代理。

## Phase 1 — 飞书 app(HUMAN)

让用户在 [飞书开放平台](https://open.feishu.cn) 做:

1. **创建企业自建应用**(Custom App)
2. 启用能力:**机器人** + **消息卡片**
3. **权限申请**(必须勾这几个,缺一个 polling 就拿不到消息):
   - `im:message`(获取消息内容)
   - `im:message:send_as_bot`(发消息)
   - `im:resource`(下载图片/文件 — **这是图片接入的关键**)
   - `im:message.group_at_msg` / `im:message.p2p_msg`(订阅事件)
4. 创建版本 + 发布 + 内部管理员审批通过
5. **抓 3 个 ID**:
   - `APP_ID` / `APP_SECRET`(开放平台凭证页)
   - `MARX_OPEN_ID` = 你的 open_id(在跟 bot 私聊一次后,从 `/im/v1/messages` 拿 sender.id)
   - `CHAT_ID` = bot 与你的私聊会话 ID(同上 API 拿 message.chat_id,格式 `oc_xxx`)

> 抓 ID 的偷懒办法:先把 polling-bot 跑起来,看 `~/.openclaw/polling-bot.log` 里"⚠️ 非主人 ignored: sender=ou_xxx"和"chat=oc_xxx"两行 — 把这两个值填回 secrets 再重启即可。

## Phase 2 — Secrets

写 `~/.openclaw-secrets.env`(**chmod 600**,不能进 git):

```ini
FEISHU_APP_ID=cli_a1b2c3...
FEISHU_APP_SECRET=...
MARX_OPEN_ID=ou_4e1aa7fc8a69f96e988c0e1a4780471d
OPENAI_API_KEY=sk-...
OPENAI_BASE_URL=https://api.apiyi.com/v1
```

> apiyi 是国内 OpenAI 兼容代理(也支持 Claude),`OPENAI_BASE_URL` 末尾不要带 `/chat/completions`,polling-bot 自己拼。

## Phase 3 — Bot 主脚本

把 `feishu-polling-bot.py` 放到 `~/.openclaw/feishu-polling-bot.py`(`chmod +x`)。脚本特性(2026-05-26 状态):

- **单循环 polling**:每 5s 拉一次 `/im/v1/messages`,按 `last_seen` ts 去重
- **双层 owner 白名单**:`sender_type == 'user'` AND `sender.id == MARX_OPEN_ID`,非 owner 消息**日志记录后**直接丢弃
- **历史持久化**:每天一个 `~/.openclaw/sessions/<YYYY-MM-DD>.jsonl`,启动时加载最后 N 条
- **LLM call**:OpenAI 兼容 chat/completions + `tools` function calling + 429/5xx 指数退避重试 + 连续失败告警
- **8 个工具**:
  - `read_vault_file(path)` — Read vault 内 .md
  - `list_vault_dir(path)` — ls 子目录
  - `search_vault(glob)` — 按 glob 找文件
  - `make_mermaid_diagram(code, caption?)` — 渲染 PNG 回发飞书
  - `create_feishu_doc(title, lines)` — 调飞书云文档 API 建文档,返回 share link
  - `make_revealjs_deck(vault_path, title)` — 调 vault 内 reveal.js skill 转 HTML 发附件
  - `make_html_doc(vault_paths, title)` — 调 vault 内 md-to-html skill 合并多文件
  - `make_obsidian_canvas(nodes, edges, title)` — 生成 .canvas 文件发附件
- **图片入向**(2026-05-26 加):
  - 识别 `msg_type=image` / `post`(图文混排)
  - 调 `/im/v1/messages/{mid}/resources/{fk}?type=image` 下载
  - 落盘到 `20_Members/marx/attachments/feishu-{ts}-{msgid_后12位}.{ext}`(失败 fallback `~/.openclaw/incoming-images/`)
  - 当前轮以 multimodal `image_url` 喂 LLM,历史只存路径文字防爆
  - 同步写 `~/.openclaw/feishu-attachments-manifest.jsonl`(反查 message_id → 文件)
  - 同步 append 到 `20_Members/marx/Drafts/_feishu-inbox.md`(任意 Claudian session 说"看下 feishu inbox"就能拿到全部上下文)

> 文件大小约 50KB(2026-05-26),具体结构见脚本头部注释。

## Phase 4 — launchd 服务

写 `~/Library/LaunchAgents/ai.openclaw.feishu-polling.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>ai.openclaw.feishu-polling</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/<USERNAME>/.openclaw/feishu-polling-bot.py</string>
  </array>
  <key>WorkingDirectory</key><string>/Users/<USERNAME></string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key>
  <dict>
    <key>SuccessfulExit</key><false/>
    <key>Crashed</key><true/>
  </dict>
  <key>StandardOutPath</key><string>/Users/<USERNAME>/.openclaw/polling-bot.log</string>
  <key>StandardErrorPath</key><string>/Users/<USERNAME>/.openclaw/polling-bot.log</string>
  <key>EnvironmentVariables</key>
  <dict>
    <key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
    <key>HOME</key><string>/Users/<USERNAME></string>
  </dict>
  <key>ThrottleInterval</key><integer>30</integer>
</dict>
</plist>
```

替换 `<USERNAME>` 后:

```bash
launchctl load ~/Library/LaunchAgents/ai.openclaw.feishu-polling.plist
sleep 3
launchctl list | grep openclaw.feishu   # 看到 PID(非 -) + exit 0(非负数)
tail -20 ~/.openclaw/polling-bot.log    # 看到 "=== v4 启动 ===" 行
```

## Phase 5 — Hand off(HUMAN test)

在飞书私聊里跟 bot 说几句话:

```
你好,自我介绍下
列下 20_Members/marx/ 有哪些文件
画一张 fork join 的 mermaid 流程图
```

期望:文字回复 + Mermaid PNG 自动渲染推送。**测图片**:发一张照片,bot 应该看图回答 + 告诉你图存到了 `20_Members/marx/attachments/feishu-...`,同时 `_feishu-inbox.md` 自动多一条记录。

## Phase 6 — Full Disk Access(可选)

如果 daemon 写 `~/Documents/Obsidian Vault/...` 报 PermissionError(launchd sandbox),给 `/usr/bin/python3` 加 FDA:

*System Settings → Privacy & Security → Full Disk Access → 加 `/usr/bin/python3`*

加完后 `launchctl unload && load` 重启 daemon。

> daemon 有自动 fallback:写真 vault 失败会落到 `~/.openclaw/incoming-images/`,所以不给 FDA 也不会丢图,只是图不在 Obsidian 视野里。

---

## 日常运维

```bash
# 重启 daemon(改 secrets / 改 .py / 升级后必做)
launchctl unload ~/Library/LaunchAgents/ai.openclaw.feishu-polling.plist
launchctl load ~/Library/LaunchAgents/ai.openclaw.feishu-polling.plist

# 看日志
tail -f ~/.openclaw/polling-bot.log

# 反查"某张飞书图来自哪条消息"
grep '<message_id 后 12 位>' ~/.openclaw/feishu-attachments-manifest.jsonl | python3 -m json.tool

# 看 inbox(任意 Claudian session 也能 Read)
cat "<vault>/20_Members/marx/Drafts/_feishu-inbox.md"

# 改完代码 syntax check
python3 -m py_compile ~/.openclaw/feishu-polling-bot.py && echo OK
```

## 备份策略

改 `feishu-polling-bot.py` 前先 cp 一个时间戳备份(`feishu-polling-bot.py.bak-YYYYMMDD-purpose`),出问题 `mv` 回去 + 重启即可。当前(2026-05-26)已有 3 级备份:`bak-image` / `bak-pre-binding` / `bak-pre-inbox`,分别对应"加图前 / 加 msg-id 绑定前 / 加 inbox 前"。

---

## Gotchas / 真踩过的坑

1. **只读 `body.text` 会丢图**:飞书 image 消息的 body 是 `{"image_key":"..."}`,没 text 字段;**也别只在 if txt 时推 `last_seen`**,否则被丢的消息会被下一轮重新拉、无限循环丢。两个 bug 在 2026-05-26 一起修了,新代码全消息类型都推 `last_seen`。
2. **OpenAI multimodal 历史会爆**:同一张图反复进 history 的 base64 会迅速撑爆 sessions JSONL。daemon 的做法:**当前轮**传 `image_url`(LLM 看得见),**history**只存 `[附图: vault相对路径]` 文字标注。跨轮失忆是有意取舍。
3. **fetch_messages 用 `sort_type=ByCreateTimeDesc`**:飞书 API 默认 Asc 永远返回最早的几条历史消息,会卡在过去。
4. **size 偶发 400**(make_mermaid_diagram 间接相关):部分图片 API 对非标准 size 返 400,fallback 到 `1024x1024` 最稳。
5. **macOS launchd 不继承 shell 环境**:`PATH`、`HOME` 必须在 plist 的 `EnvironmentVariables` 里显式给出,否则 daemon 找不到 `/opt/homebrew/bin` 下的工具。
6. **真 vault 写权限**:launchd 跑的 `/usr/bin/python3` 默认**没有** FDA。要么给 FDA,要么靠 fallback 路径(见 Phase 6)。
7. **secrets 文件别提交**:`~/.openclaw-secrets.env` 含 token,放 `$HOME` 而不是 vault 内,且 `chmod 600`。

## 治理边界

- daemon 落盘的 inbox 和图片在 vault 内,**已通过 `.gitignore`** 排除(见 vault 根的 `.gitignore` 中"Feishu polling-bot"两段),不进 git。
- 跨 session 的 inbox 是 daemon **append-only**,**任何 Claudian session 不要手改**,要清理就整个删,daemon 下次自动重建。
- 所有 vault read tool 都是只读,daemon 写盘只发生在 attachments(图)+ Drafts(inbox)这两个路径,均在 owner 自由区,**不会触及团队共享区**。

## Companion skill(本机也部署的)

- **`claudian-bridge`** — 从 daemon 反向驱动 Obsidian 里的 Claudian 面板。但飞书 → polling-bot → Claudian 的真转发**没有走这条路**:实际架构是 polling-bot 把图落到 vault attachments + 写 inbox 索引,任意 Claudian session 读 inbox 就能拿到上下文,**不需要** GUI 自动化。`claudian-bridge` 留作"想真转发到特定 session 输入框"的高阶选项,但不推荐(权限/语义/IME 多个坑)。
- **`claudian-media-mcp-setup`** — 在 Obsidian/Claudian 里部署生图/生视频的 MCP 服务。跟本 skill 解耦但常一起出现。
