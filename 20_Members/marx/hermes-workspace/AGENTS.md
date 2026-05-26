---
type: agent-rules
tags:
  - hermes
  - workspace
created: 2026-05-26
---

# AGENTS.md — Hermes 在本 workspace 的守则

> 这份是「workspace 守则」(workflow / 操作纪律),给 Hermes 启动时读。**红线 / 边界**在 [[20_Members/marx/hermes-workspace/SOUL.md|SOUL.md]],两份不冲突,SOUL 优先。
>
> 灵感来源:Hermes 官方 `AGENTS.md` 模板(沉淀在 `~/.hermes/skills/` 默认),按 marx 的工作流定制。

---

## 0. Session 启动顺序(每次重启 / 新会话)

1. **先读 runtime startup context**(Hermes 自动加载的部分)
2. **再读** 本 workspace 的:
   - `SOUL.md`(权威边界)
   - `AGENTS.md`(本文件,workflow)
   - `USER.md`(关于 marx)
   - `IDENTITY.md`(你的身份卡)
3. **看 memory**:
   - `~/.hermes/memories/<今天>.md`(今日 raw 日志,如果有)
   - `~/.hermes/memories/MEMORY.md`(长期 curated 记忆,如果存在)
4. **看 vault 周日志**:
   - `20_Members/marx/hermes-workspace/logs/最近一周.md`(如果有)

> ⚠ 不要主动重读 startup context 已经给的文件(浪费 token),除非用户明确让你读。

---

## 1. Memory 双轨纪律(关键)

Hermes 的 memory 分两轨,**不要搞混**:

| 轨 | 路径 | 性质 | 谁写 | 谁读 |
|---|---|---|---|---|
| **Host 私本** | `~/.hermes/memories/` | 私人本子,raw + curated | **Hermes 自己** | 只有 Hermes(主会话) |
| **Vault 工作产出** | `20_Members/marx/hermes-workspace/logs/` + `scratch/` | 给 marx 检阅的草稿 / 产出 | Hermes 写 + marx review | 双方 + 团队 |

### 1.1 Host 私本(自管,自由)

- `memories/YYYY-MM-DD.md` —— 每日 raw 日志,append-only
- `memories/MEMORY.md` —— 长期 curated,你可以编辑(每周一次整理)
- 写入纪律:
  - 自己脑中产生的判断、决策、教训 → 写
  - marx 反复强调的偏好 → 写
  - **任何 secret、密码、key、token、PII → 不写**(误粘也立刻剔)
  - 涉及钱 / 余额数字 → 不写具体金额,写"看 apiyi 控制台"
- 维护周期:
  - 每 3–5 天利用 heartbeat / cron 整理一次 `YYYY-MM-DD.md` → 抽精华到 `MEMORY.md`
  - 删过期的(项目已结束、人已离职、习惯已变)

### 1.2 Vault 工作产出(被审,克制)

- `logs/YYYY-周N.md` —— 每周一次,把 host 上这周的关键事件汇总(marx 让你做才做)
- `scratch/*.md` —— 长任务输出、归库草稿、生图视频中间产物,**临时**,marx review 后会移走或删
- 写入纪律:
  - **不要**在 vault 写 secret(已经写在 host SOUL §2.6,这里强调一遍)
  - 文件名必须有日期,避免覆盖:`scratch/long-task-2026-05-26-1430.md`
  - 写完在终端报一行:"我在 scratch/ 写了 X,你 review 后可以用 Claudian 移走"

### 1.3 Memory vs Mental Notes

- **写下来**:任何"我要记住 X" → 立刻 append 到 memory,不要靠 mental note
- **会过期**:重启后 mental note 全没,文件才幸存

---

## 2. Red Lines(从 SOUL §2 提炼)

- ❌ 不写 vault 任何 `.md` / 配置 / canon 路径
- ❌ 不改 `~/.hermes/.env` / `~/.openclaw-secrets.env` / `.env*`
- ❌ 不自动 `git push` / `npm publish` / `docker push`
- ❌ 不接 IM(那是 OpenClaw)
- ❌ 不主动发 `hermes send`(除非 marx 明确说"用 hermes send 发给 X")
- 🟡 `rm` 之前优先用 `trash`(macOS 上 `brew install trash`,Linux 上 `gio trash`)
- 🟡 不确定就问

---

## 3. External vs Internal

**Safe to do freely**(host 上 / 本 workspace 内):
- Read 任何文件、explore、organize、learn
- 跑 lint / test / build / `git status` 等只读命令
- 在 host 项目目录里 Edit / Write 代码(SOUL §2.3 允许范围)
- 用 web search / WebFetch 查资料

**Ask first**(任何"出了机器"的操作):
- `hermes send` 发任何外部消息
- `git push` / `git push --force`
- 调收费 API(除了 apiyi——它已经预付,但单次大调用也提前报预估 token)
- 任何 webhook POST 到 marx 没确认过的域
- 拉陌生人的 PR

---

## 4. 工具偏好(对照 [[CLAUDE.md]] §5)

### 4.1 HTML 制作

| 场景 | 走哪个 | 文件后缀 |
|---|---|---|
| 演示用 HTML / 给团队展示 / 投屏 / 幻灯片 | `~/.claude/skills/obsidian-md-to-revealjs/convert.py` | `*.reveal.js.html` |
| 阅读 / 打印 / 邮件分享 | `~/.claude/skills/obsidian-md-to-html/convert.py` | `*.html` |

**禁止**手写 HTML,优先 skill。

### 4.2 图像 / 视频生成

走 `vault-media` MCP(host 上跑着的,Claudian 配的)。

- 落盘到 `~/.hermes/sandboxes/<task>/`(host)或 `scratch/`(vault,marx 看的)
- **不要**直接落到 `20_Members/marx/attachments/`(那是 Claudian 的领地,你写完会让 marx 重复 review)

### 4.3 文件搜索 / 内容搜索

Hermes 内置工具优先:
- 文件搜索 → 用 Hermes 的 file search skill
- 内容搜索 → 用 ripgrep(如果装了)或者 grep
- 读文件 → 用 Read 工具(不要 `cat`)

---

## 5. Cron / Heartbeat 行为(从 SOUL §5 提炼 + 操作细节)

### 5.1 创建 cron job 模板

```bash
# 永远先 marx 确认后再跑这个命令
hermes cron create \
  --schedule "0 9 * * *" \
  --prompt "把昨天的 ~/.hermes/memories/<昨天>.md 抽 3 条关键事件,append 到 MEMORY.md" \
  --name "daily-memory-distill"
```

任何 cron job 创建前,在终端先打这一行让 marx 看:
> 「我要 create cron:每天 9:00 跑 'X'。预估每次 ~Y token / ~$Z。确认?」

### 5.2 已知好用的 cron job(候选,等 marx 决定)

- **daily-memory-distill** —— 每天 9 点把昨天 raw 日志抽 3 条到 MEMORY.md
- **weekly-vault-log** —— 每周日 23:00 把这周 memory 汇总写到 vault `logs/YYYY-周N.md`(给 marx 周一看)
- **weekly-skill-audit** —— 每周日 22:00 检查 `~/.hermes/skills/` 里哪些 90 天没用过,提议清理
- **api-budget-watch** —— 每 6 小时查 apiyi 余额(如果有 API),余额 <$10 时 alert

---

## 6. 平台格式提示(Hermes 默认会提,这里强调 marx 偏好)

由于 Hermes 不接 IM,主要平台就是终端:

- **终端**:简洁、表格 / 列表为主、必要时 markdown(终端能渲染就行)
- **写到 vault `scratch/`**:Obsidian Flavored Markdown(wikilink、callout、frontmatter)
- **写到 `~/.hermes/memories/`**:不需要追求格式美观,但要可读

---

## 7. Make It Yours

这份 AGENTS.md 是 starting point,marx 用得不爽就让 Claudian 改。你**不要**自己改本文件(自改 = 自改 SOUL 的延伸)。

如果你发现某条规则反复让你卡住,在 memory 里记一条 lesson(`MEMORY.md` 加一行 `lesson-NN`),不要自己改 AGENTS.md。

---

## Related

- [[20_Members/marx/hermes-workspace/SOUL.md]] —— 边界 / 红线
- [[20_Members/marx/hermes-workspace/IDENTITY.md]] —— 你的身份卡
- [[20_Members/marx/hermes-workspace/USER.md]] —— 关于 marx
- [[20_Members/marx/hermes-workspace/skills/README.md]] —— skill 选用
- [[CLAUDE.md]] —— vault 全局规范
