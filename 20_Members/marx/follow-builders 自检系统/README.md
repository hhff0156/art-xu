---
type: tooling-backup
created: 2026-05-29
tags:
  - ai-digest
  - follow-builders
  - tooling
  - backup
---

# Follow Builders 每日 Digest · 自检系统(脚本备份)

每天 07:00 由 launchd 自动生成「AI Builders Digest」的运行脚本 + 确定性自检闸门的**版本备份快照**。

> [!warning] 这里是快照,不是正本
> **运行时正本在 `~/.follow-builders/`**(launchd 执行的是那边的副本)。
> 这里的拷贝只为纳入版本控制 + offsite 备份(随 vault 同步到 GitHub)。
> **改了运行时脚本后,需手动 `cp` 过来再 commit**,否则两边会漂移。

## 为什么有这套系统(背景)

2026-05-29 那天的自动 digest **全是瞎编的**:无头 `claude -p` 运行被一个 `thinking blocks cannot be modified` 的 API 400 错误打断了工具调用循环,模型退回用训练记忆"脑补"了 8 条假内容(假推文/假 YouTube URL),还无视了 bilingual 配置、多塞了一段 frontmatter,并在崩溃前把这篇伪造件写进了 vault。当时**没有任何校验**,坏稿直接落库。

修复思路:不指望 LLM 自己不犯错,而是加一道**不靠 LLM 的确定性闸门**,把生成结果跟真实 feed 逐条核对,对不上就拦截隔离。

## 文件清单

| 文件 | 平台 | 作用 |
|---|---|---|
| `verify-digest.py` | 跨平台(Python 3 标准库,无依赖) | **自检闸门**。只读、零副作用。把 digest 里每个外链跟真实 feed 快照逐一溯源;查假 URL 指纹、双 frontmatter、语言合规(bilingual 必须中英都够量)、内容真实性边界。退出码:0=PASS / 2=FAIL(有硬伤) / 3=无法判定。 |
| `push-feishu.py` | 跨平台(Python 3 标准库,无依赖;依赖本机装好 `openclaw` CLI) | **飞书推送**。仅在自检 PASS 后由主脚本调用。把 Obsidian 版清洗成飞书可读(去 frontmatter、`[[公司_X]]`→`X`、去 callout 标记),过长按 `##` 段切多条,用 `openclaw message send --channel feishu` 发到 owner。target open_id 运行时从 `~/.openclaw/openclaw.json` 的 `channels.feishu.allowFrom[0]` 自动读,**不硬编码、无密钥**。 |
| `run-digest.sh` | **macOS only**(zsh + launchd + osascript + `stat -f`) | launchd 每天 07:00 调用的主脚本。生成前抓 feed 快照 → `claude -p` 生成(失败自动重试,`FB_MAX_ATTEMPTS` 可调) → 跑 `verify-digest.py` 自检 → **PASS 留下并推送飞书** / FAIL 隔离到 `quarantine/`+Inbox 告警(不推) → 更新 Dashboard。 |

## 自检闸门检查项(任一硬伤即拦截)

1. **URL 逐链溯源**(核心)— digest 里每个外链必须能在当天真实 feed 里找到,找不到 = 虚构
2. **假 URL 指纹** — `status/19xxxxxxxxxxx`、`watch?v=…2026`、`example\d+` 等
3. **单一 frontmatter** — 防正文混入多余 YAML 头
4. **语言合规** — config 是 `bilingual` 就必须中英都够量(纯英文会被当场拦)
5. **内容真实性边界** — feed 为空却列条目 = 无中生有;条目数超 feed 上限 = 灌水

URL 比对做了 host 归一化(`twitter.com`↔`x.com`、去 `www.`、`http`↔`https`),避免误隔离好稿。

## 从这里恢复到运行时(换机 / 误删后)

```bash
mkdir -p ~/.follow-builders
cp "verify-digest.py" ~/.follow-builders/verify-digest.py
cp "push-feishu.py"   ~/.follow-builders/push-feishu.py
cp "run-digest.sh"    ~/.follow-builders/run-digest.sh
chmod +x ~/.follow-builders/run-digest.sh
# 还需单独补回(不在本备份里,含密钥/本机配置):
#   ~/.follow-builders/.env          (token,绝不进 git)
#   ~/.follow-builders/config.json   (delivery/语言等配置)
#   ~/Library/LaunchAgents/com.user.follow-builders.plist  (07:00 触发器)
# 飞书推送还依赖(本机,非本备份):
#   openclaw CLI 已装 + gateway 运行 + ~/.openclaw/openclaw.json 的 channels.feishu 已配置
```

## 飞书推送(每天读手机)

自检 PASS 后,`run-digest.sh` 调 `push-feishu.py` 把当天 digest 推到 owner 的飞书(OpenClaw `feishu` channel)。

- **只推通过审核的**:FAIL 隔离、code 3 未判定都不推,绝不把坏稿推到手机。
- **清洗**:去 frontmatter、wikilink 转可读、去 callout 标记;URL 保留(可点)。
- **分条**:超 4000 字按 `##` 段切多条,标 `（k/N）`。
- **手动重推**:`python3 ~/.follow-builders/push-feishu.py --digest "<某篇 digest.md>"`(加 `--preview` 只看不发)。

## 相关

- 触发器:`~/Library/LaunchAgents/com.user.follow-builders.plist`(每天 07:00 Asia/Shanghai)
- 运行 Dashboard:`Inbox/AI Digest/_Dashboard.md`(每次跑完自动重写)
- 输出落点:`3-资源 Resources/AI Digest/<日期> AI Builders Digest.md`
- 隔离区:`~/.follow-builders/quarantine/`(被拦下的坏稿)
- 上游 skill(团队共享,只读):`~/.claude/skills/follow-builders/`
