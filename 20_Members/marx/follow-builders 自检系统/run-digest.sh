#!/bin/zsh -l
# Follow Builders 每日自动 digest 脚本
# 由 launchd 在每天 07:00 触发
# 用 #!/bin/zsh -l 让 .zshrc 自动加载(fnm 管理 node 必需)
#
# v2 (2026-05-26):
#   - log rotation (digest.log > 1MB 时归档)
#   - 通知失败兜底:在 vault 写 ⚠️ 提示文件
#   - 每次跑完更新 Inbox/AI Digest/_Dashboard.md

# 兜底 PATH(防 .zshrc 没加载到关键路径)
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/opt/homebrew/sbin:/usr/local/bin:/usr/bin:/bin:$PATH"

LOG_DIR="$HOME/.follow-builders"
LOG_FILE="$LOG_DIR/digest.log"
ERROR_LOG="$LOG_DIR/digest.error.log"
VAULT_ROOT="$HOME/Documents/Obsidian Vault"
VAULT_INBOX="$VAULT_ROOT/Inbox/AI Digest"
VAULT_RES="$VAULT_ROOT/3-资源 Resources/AI Digest"
DASHBOARD="$VAULT_INBOX/_Dashboard.md"

mkdir -p "$LOG_DIR" "$VAULT_INBOX" "$VAULT_RES"

# ---- Log rotation: 启动时检查 digest.log,>1MB 归档为 .1 ----
if [ -f "$LOG_FILE" ]; then
    LOG_SIZE=$(stat -f%z "$LOG_FILE" 2>/dev/null || echo 0)
    if [ "$LOG_SIZE" -gt 1048576 ]; then
        mv "$LOG_FILE" "${LOG_FILE}.1"
        echo "[$(date '+%Y-%m-%d %H:%M:%S')] rotated old log (${LOG_SIZE} bytes) -> digest.log.1" > "$LOG_FILE"
    fi
fi

TS=$(date "+%Y-%m-%d %H:%M:%S")
DATE=$(date "+%Y-%m-%d")
echo "" >> "$LOG_FILE"
echo "===== Run at $TS =====" >> "$LOG_FILE"
echo "[$TS] PATH=$PATH" >> "$LOG_FILE"
echo "[$TS] which claude=$(which claude 2>&1)" >> "$LOG_FILE"
echo "[$TS] which node=$(which node 2>&1)" >> "$LOG_FILE"

# ---- 通知函数:osascript 失败时(权限关 / DND 等)在 vault 写兜底文件 ----
notify() {
    local title="$1"
    local message="$2"
    local sound="${3:-}"
    local notif_cmd

    if [ -n "$sound" ]; then
        notif_cmd="display notification \"$message\" with title \"$title\" sound name \"$sound\""
    else
        notif_cmd="display notification \"$message\" with title \"$title\""
    fi

    # osascript 通知 + 捕获错误(不再吞到 /dev/null)
    if ! osascript -e "$notif_cmd" 2>>"$LOG_FILE"; then
        # 通知挂了,写 vault 兜底文件,让用户在 Obsidian 里能看到
        local fallback="$VAULT_INBOX/⚠️ Notification Failed - $(date +%Y-%m-%d_%H%M).md"
        cat > "$fallback" <<EOF
---
type: notification-fallback
created: $(date -u +"%Y-%m-%dT%H:%M:%SZ")
tags: [ai-digest, notification-failure]
---

# ⚠️ macOS 通知失败兜底

osascript 通知没能发出。可能原因:
- macOS 通知权限被关(系统设置 → 通知 → Script Editor / osascript)
- 系统处于"勿扰模式"
- 系统升级后权限被重置

**原本要通知的内容**:

- **标题**: $title
- **内容**: $message
- **时间**: $TS

排查后请手动删除本文件。修复权限的方法:打开"系统设置 > 通知",找到 Script Editor (或 osascript),开启"允许通知"。
EOF
    fi
}

# 切到 skill 目录
cd "$HOME/.claude/skills/follow-builders" || {
    echo "[$TS] FAILED: cannot cd to skill dir" | tee -a "$LOG_FILE" "$ERROR_LOG"
    notify "Follow Builders ❌" "无法进入 skill 目录" "Basso"
    exit 1
}

# 调用 Claude Code 跑 skill
PROMPT="请用 follow-builders skill 生成今天的 AI Builders Digest,投递到我的 Obsidian vault(配置已经在 ~/.follow-builders/config.json 里,delivery.method 是 obsidian)。请严格按 SKILL.md 里的指引完整执行,包括 No fabrication 规则。"

# ---- 路径(重试循环与自检闸门共用) ----
DIGEST_FILE="$VAULT_RES/${DATE} AI Builders Digest.md"
SNAPSHOT="$LOG_DIR/feed-snapshot.json"
VERIFY_SCRIPT="$LOG_DIR/verify-digest.py"
mkdir -p "$LOG_DIR/quarantine"

# ---- 自检用 feed 快照:生成前抓一次(整轮重试共用),供 verify-digest.py 逐链溯源 ----
# prepare-digest.js 只读(写 seen 的是中央 generate-feed.js),重复跑幂等安全
(cd "$HOME/.claude/skills/follow-builders/scripts" && node prepare-digest.js) > "$SNAPSHOT" 2>/dev/null \
    || echo "[$TS] WARN: feed 快照抓取失败,verify 将回退到现跑" >> "$LOG_FILE"

# ---- 调用 Claude Code,失败自动重试 ----
# 今早是 thinking-block API 偶发错误打断 agent → 退回瞎编;重试通常能拿到一次干净运行。
# 闸门(下方 verify)是兜底:即便重试后仍是坏稿也会被拦截隔离,不污染 vault。
MAX_ATTEMPTS=${FB_MAX_ATTEMPTS:-2}
attempt=1
EXIT_CODE=1
while :; do
    echo "[$TS] Calling Claude Code... (attempt $attempt/$MAX_ATTEMPTS)" >> "$LOG_FILE"
    claude -p --dangerously-skip-permissions "$PROMPT" >> "$LOG_FILE" 2>> "$ERROR_LOG"
    EXIT_CODE=$?
    if [ $EXIT_CODE -eq 0 ]; then
        echo "[$TS] attempt $attempt 返回 exit 0" >> "$LOG_FILE"
        break
    fi
    if [ $attempt -ge $MAX_ATTEMPTS ]; then
        echo "[$TS] attempt $attempt 仍失败(exit=$EXIT_CODE),已达上限 $MAX_ATTEMPTS,停止重试" >> "$LOG_FILE"
        break
    fi
    echo "[$TS] attempt $attempt 失败(exit=$EXIT_CODE),清理崩溃残件后重试..." >> "$LOG_FILE"
    # onConflict=append:重试前清掉上次崩溃残留的半成品,否则下次写入会"追加"到坏稿后面
    [ -f "$DIGEST_FILE" ] && mv "$DIGEST_FILE" "$LOG_DIR/quarantine/${DATE} crashed-attempt${attempt}.$(date +%H%M%S).md" 2>>"$LOG_FILE"
    attempt=$((attempt + 1))
    sleep 10
done

# ---- 解析 digest 状态 + 自检闸门(2026-05-29 瞎编事故后新增) ----
# (DIGEST_FILE / SNAPSHOT / VERIFY_SCRIPT 已在重试循环前定义)
TODAY_STATUS="❓ Unknown"
TODAY_SIZE="-"
TODAY_BUILDERS="-"
DIGEST_PRODUCED=0
VERIFY_FAILED=0
VERIFY_CODE=0

if [ -f "$DIGEST_FILE" ]; then
    # 关键:只要文件在就自检,不看 claude 退出码。
    # (2026-05-29:claude 退出码=1 崩溃,但伪造件已在崩溃前落库,旧逻辑因退出码非0而漏检)
    DIGEST_PRODUCED=1
    TODAY_SIZE="$(du -h "$DIGEST_FILE" | cut -f1 | xargs)"
    TODAY_BUILDERS="$(grep -c '^### ' "$DIGEST_FILE" 2>/dev/null || echo 0)"

    echo "[$TS] ===== 自检闸门 verify-digest.py =====" >> "$LOG_FILE"
    if [ -f "$VERIFY_SCRIPT" ]; then
        VERIFY_OUT="$(python3 "$VERIFY_SCRIPT" --digest "$DIGEST_FILE" --feed "$SNAPSHOT" --config "$LOG_DIR/config.json" --skill-dir "$HOME/.claude/skills/follow-builders" 2>&1)"
        VERIFY_CODE=$?
    else
        VERIFY_OUT="(verify-digest.py 不存在,跳过自检)"
        VERIFY_CODE=0
    fi
    echo "$VERIFY_OUT" >> "$LOG_FILE"

    if [ "$VERIFY_CODE" -eq 0 ]; then
        TODAY_STATUS="✅ Success (verified)"
    elif [ "$VERIFY_CODE" -eq 2 ]; then
        # 硬伤(虚构/语言/格式)→ 隔离,绝不留在 Resources 污染笔记与 Dashboard
        VERIFY_FAILED=1
        TODAY_STATUS="🚫 Quarantined"
        mkdir -p "$LOG_DIR/quarantine"
        QUAR="$LOG_DIR/quarantine/${DATE} AI Builders Digest.$(date +%H%M%S).md"
        mv "$DIGEST_FILE" "$QUAR" 2>>"$LOG_FILE"
        QNOTE="$VAULT_INBOX/${DATE} 🚫 Digest Quarantined.md"
        {
            echo "---"
            echo "date: $DATE"
            echo "type: ai-digest-quarantine"
            echo "tags:"
            echo "  - ai-digest"
            echo "  - quarantine"
            echo "generated_at: $(date -u +"%Y-%m-%dT%H:%M:%SZ")"
            echo "---"
            echo ""
            echo "# 🚫 今日 Digest 未通过自检,已隔离 — $TS"
            echo ""
            echo "确定性自检闸门 \`verify-digest.py\` 判定今天生成的 digest 有硬伤(虚构外链 / 语言不合规 / 格式错误),已将其移出 \`3-资源 Resources/AI Digest/\`,以免污染笔记与 Dashboard。"
            echo ""
            echo "- **已隔离到**: \`$QUAR\`"
            echo "- **自检退出码**: $VERIFY_CODE"
            echo ""
            echo "## 自检报告"
            echo ""
            echo '```text'
            echo "$VERIFY_OUT"
            echo '```'
            echo ""
            echo "## 手动重新生成"
            echo ""
            echo '```bash'
            echo "~/.follow-builders/run-digest.sh"
            echo '```'
        } > "$QNOTE"
    else
        # 无法判定(feed 抓取失败等)→ 保留文件,标记待人工核对,不隔离(避免误删好稿)
        TODAY_STATUS="⚠️ Unverified (code $VERIFY_CODE)"
        echo "[$TS] WARN: 自检无法判定(code $VERIFY_CODE),保留 digest 待人工核对" >> "$LOG_FILE"
    fi
elif [ $EXIT_CODE -ne 0 ]; then
    TODAY_STATUS="❌ Failed (code $EXIT_CODE)"
fi

# ---- 失败处理:仅当"完全没产出文件"才算彻底失败(伪造件已被自检隔离并单独告警) ----
if [ $EXIT_CODE -ne 0 ] && [ "$DIGEST_PRODUCED" -eq 0 ]; then
    echo "[$TS] FAILED with exit code $EXIT_CODE" >> "$LOG_FILE"

    notify "Follow Builders ❌" "今天的 digest 失败 (code $EXIT_CODE),查看 ~/.follow-builders/digest.error.log" "Basso"

    FAIL_NOTE="$VAULT_INBOX/${DATE} ❌ Digest Failed.md"
    cat > "$FAIL_NOTE" <<EOF
---
date: $DATE
type: ai-digest-failure
tags:
  - ai-digest
  - failure
generated_at: $(date -u +"%Y-%m-%dT%H:%M:%S.%3NZ")
---

# ❌ Digest 失败 — $TS

今天的 AI Builders Digest 没能成功生成。

- **退出码**: $EXIT_CODE
- **触发时间**: $TS
- **尝试次数**: $attempt / $MAX_ATTEMPTS(已自动重试仍失败)

## 运行日志最后 40 行(digest.log)

> claude -p 的报错(如 thinking-block API 400)走 stdout,落在 digest.log;digest.error.log 常为空。

\`\`\`
$(tail -40 "$LOG_FILE" 2>/dev/null || echo "(no log)")
\`\`\`

完整日志:\`~/.follow-builders/digest.log\` 和 \`~/.follow-builders/digest.error.log\`

可以在终端跑这条手动重试:
\`\`\`
~/.follow-builders/run-digest.sh
\`\`\`
EOF
fi

# ---- 更新 Dashboard (无论成功失败都要更新) ----
# 注意: 必须 export 后 Python 才能通过 os.environ 读取
# <<'PYEOF' (单引号) 阻止 shell 展开 heredoc 内的反引号/$ 变量,
# 防止 Python f-string 里的反引号被 shell 当成命令执行(原 bug: 自触发循环)
export VAULT_INBOX VAULT_RES DASHBOARD LOG_FILE VAULT_ROOT DATE TODAY_STATUS TODAY_SIZE TODAY_BUILDERS
python3 - <<'PYEOF' 2>>"$LOG_FILE"
import os, re, json
from datetime import datetime, timedelta
from pathlib import Path

VAULT_INBOX = Path(os.environ['VAULT_INBOX'])
VAULT_RES   = Path(os.environ['VAULT_RES'])
DASHBOARD   = Path(os.environ['DASHBOARD'])
LOG_FILE    = Path(os.environ['LOG_FILE'])
RES_DIGEST  = VAULT_RES
TODAY         = os.environ['DATE']
TODAY_STATUS  = os.environ['TODAY_STATUS']
TODAY_SIZE    = os.environ['TODAY_SIZE']
TODAY_BUILDERS= os.environ['TODAY_BUILDERS']
NOW_ISO = datetime.now().strftime("%Y-%m-%dT%H:%M:%S%z") or datetime.now().isoformat()

# ---- 解析 digest.log,找最近 7 天的 run 状态 ----
runs = {}  # date -> (timestamp, success/fail)
try:
    log_text = LOG_FILE.read_text(encoding='utf-8', errors='replace')
    # 匹配 "===== Run at YYYY-MM-DD HH:MM:SS =====" 以及后续的 SUCCESS / FAILED
    blocks = re.split(r'===== Run at (\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) =====', log_text)
    # blocks: [pre, date1, time1, body1, date2, time2, body2, ...]
    for i in range(1, len(blocks), 3):
        date = blocks[i]
        time = blocks[i+1]
        body = blocks[i+2] if i+2 < len(blocks) else ""
        if 'SUCCESS' in body and 'FAILED' not in body.split('SUCCESS')[0]:
            status = "✅"
        elif 'FAILED' in body:
            code_match = re.search(r'FAILED with exit code (\d+)', body)
            status = f"❌ ({code_match.group(1)})" if code_match else "❌"
        else:
            status = "❓ in-progress?"
        runs[date] = (time, status)
except Exception as e:
    runs = {}

# 最近 7 天(含今天)的状态行
today_dt = datetime.strptime(TODAY, "%Y-%m-%d")
recent_rows = []
for i in range(7):
    d = (today_dt - timedelta(days=i)).strftime("%Y-%m-%d")
    if d in runs:
        time, status = runs[d]
        # 找文件大小
        f = VAULT_INBOX / f"{d} AI Builders Digest.md"
        if not f.exists():
            f = RES_DIGEST / f"{d} AI Builders Digest.md"
        size = f"{f.stat().st_size/1024:.1f} KB" if f.exists() else "-"
        loc = "Resources" if (VAULT_RES / f"{d} AI Builders Digest.md").exists() else ("Inbox" if (VAULT_INBOX / f"{d} AI Builders Digest.md").exists() else "—")
        # builders 数
        if f.exists():
            try:
                bcount = sum(1 for line in f.read_text(encoding='utf-8', errors='replace').splitlines() if line.startswith('### '))
            except:
                bcount = "-"
        else:
            bcount = "-"
        recent_rows.append(f"| {d} | {status} | {time} | {size} | {bcount} | {loc} |")
    else:
        recent_rows.append(f"| {d} | ⚠️ no run | - | - | - | - |")

# ---- 自动归档:Resources/AI Digest/ 里 ≥7 天的 digest 自动 move 到 Archives ----
# 规则:第 8 天到了就把最旧的归档 → 列表始终保持最近 7 天
# Safety check:归档前 grep 反链,有反链则跳过(保护反链,符合 CLAUDE.md §1.1 精神)
import subprocess, shutil
VAULT_ROOT_PATH = Path(os.environ['VAULT_ROOT'])
RES_DIGEST_DIR  = VAULT_RES  # 活跃列表:Resources/AI Digest
RES_ITEMS_DIR   = VAULT_ROOT_PATH / "3-资源 Resources" / "AI Digest Items"
ARCHIVE_DIGEST_DIR = VAULT_ROOT_PATH / "4-归档 Archives" / "AI Digest"
ARCHIVE_ITEMS_DIR  = VAULT_ROOT_PATH / "4-归档 Archives" / "AI Digest Items"
ARCHIVE_DIGEST_DIR.mkdir(parents=True, exist_ok=True)
ARCHIVE_ITEMS_DIR.mkdir(parents=True, exist_ok=True)

archive_log = []  # list of (filename, action, note)

def find_backlinks(stem, self_file):
    """返回引用 [[stem]] 的笔记列表(排除自己 + dashboard + AI Digest Items 子目录)。失败时返回 None。"""
    pattern = f"[[{stem}"
    try:
        result = subprocess.run(
            ['grep', '-rlF', pattern, str(VAULT_ROOT_PATH), '--include=*.md',
             '--exclude-dir=.obsidian', '--exclude-dir=.git', '--exclude-dir=.claude',
             '--exclude-dir=.claudian', '--exclude-dir=node_modules', '--exclude-dir=.trash'],
            capture_output=True, text=True, timeout=15
        )
        files = [Path(l) for l in result.stdout.splitlines() if l.strip()]
        return [p for p in files
                if p.resolve() != self_file.resolve()
                and "_Dashboard" not in p.name
                and "AI Digest Items" not in str(p)]
    except Exception:
        return None

if RES_DIGEST_DIR.exists():
    for f in sorted(RES_DIGEST_DIR.glob("*.md")):
        if f.name.startswith("_") or f.name.startswith("⚠️"):
            continue
        m = re.match(r'(\d{4}-\d{2}-\d{2})', f.name)
        if not m:
            continue
        digest_date = m.group(1)
        fd = datetime.strptime(digest_date, "%Y-%m-%d")
        age_days = (today_dt - fd).days
        if age_days < 7:  # 保留最近 7 天;age≥7 → 第 8 天到了,归档
            continue

        bl = find_backlinks(f.stem, f)
        if bl is None:
            archive_log.append((f.name, "⏸️ skipped", "反链检查失败,安全起见跳过"))
            continue
        if bl:
            preview = ', '.join(p.name for p in bl[:3])
            more = '...' if len(bl) > 3 else ''
            archive_log.append((f.name, "⏸️ skipped", f"有 {len(bl)} 个反链: {preview}{more}"))
            continue

        target = ARCHIVE_DIGEST_DIR / f.name
        if target.exists():
            archive_log.append((f.name, "⏸️ skipped", "Archives 已有同名文件"))
            continue
        try:
            shutil.move(str(f), str(target))
            archive_log.append((f.name, "📦 archived", f"年龄 {age_days} 天 → Archives"))
        except Exception as e:
            archive_log.append((f.name, "❌ failed", str(e)))
            continue

        items_src = RES_ITEMS_DIR / digest_date
        items_dst = ARCHIVE_ITEMS_DIR / digest_date
        if items_src.exists() and not items_dst.exists():
            try:
                shutil.move(str(items_src), str(items_dst))
                archive_log.append((f"  └─ items/{digest_date}/", "📦 archived", "拆分笔记一并归档"))
            except Exception as e:
                archive_log.append((f"  └─ items/{digest_date}/", "❌ failed", str(e)))

# ---- 异常检测 ----
warnings = []
# 通知失败兜底文件
for f in VAULT_INBOX.glob("⚠️ Notification Failed*.md"):
    warnings.append(f"- ⚠️ 通知失败兜底:`{f.name}`(请修复 macOS 通知权限后删除此文件)")
# 失败 digest
for f in VAULT_INBOX.glob("*❌ Digest Failed*.md"):
    warnings.append(f"- ❌ Digest 生成失败:`{f.name}`")
# log 过大
try:
    log_size = LOG_FILE.stat().st_size
    if log_size > 800 * 1024:
        warnings.append(f"- 📜 digest.log 已 {log_size//1024} KB,接近 1 MB 自动 rotation 阈值")
except:
    pass

warnings_section = "\n".join(warnings) if warnings else "_(无)_"

# ---- 上次归档摘要 ----
if archive_log:
    archive_rows = "\n".join(f"| `{name}` | {action} | {note} |" for name, action, note in archive_log)
    last_archive_section = "| 文件 | 动作 | 备注 |\n|---|---|---|\n" + archive_rows
else:
    last_archive_section = "_(今天没有需要归档的文件 · 自动归档规则:age≥7 天 且 无反链 → Archives)_"

dashboard_content = f"""---
type: ai-digest-dashboard
auto_updated: true
last_updated: {NOW_ISO}
tags: [ai-digest, dashboard, do-not-edit-manually]
---

# 📊 AI Digest Dashboard

> [!warning] 自动更新文件
> 本文件每次 `run-digest.sh` 跑完后**整体重写**,手动改的内容会丢失。
> 如需调整布局,改 `~/.follow-builders/run-digest.sh` 里的 Python heredoc。

## 🔧 当前配置

| 项目 | 值 |
|---|---|
| 触发时间 | **每天 07:00 Asia/Shanghai**(由 launchd plist 控制) |
| Digest 落点 | `3-资源 Resources/AI Digest/`(`config.json` subfolder) |
| 拆分笔记落点 | `3-资源 Resources/AI Digest Items/<YYYY-MM-DD>/` |
| 归档目的地(自动 · ≥7 天且无反链) | `4-归档 Archives/AI Digest/` + `4-归档 Archives/AI Digest Items/` |
| 配置文件 | `~/.follow-builders/config.json` |
| Launchd plist | `~/Library/LaunchAgents/com.user.follow-builders.plist` |
| 运行脚本 | `~/.follow-builders/run-digest.sh` |
| 完整日志 | `~/.follow-builders/digest.log` |

> [!tip] 修改触发时间的正确流程
> `config.json` 的 `deliveryTime` **只是注释**,真正的触发时间在 plist 里。改时间必须同时改两边并执行 `launchctl unload && launchctl load ~/Library/LaunchAgents/com.user.follow-builders.plist`。

## 📈 最近 7 天运行状态

| 日期 | 状态 | 时间 | 文件大小 | items 数 | 位置 |
|---|---|---|---|---|---|
{chr(10).join(recent_rows)}

> items 数 = 主 digest 里 `### H3` 标题数(每个 builder 推文 / 每篇 blog / 每集 podcast 算一个)

## ⚠️ 当前异常

{warnings_section}

## 🗄️ 上次自动归档({TODAY})

{last_archive_section}

## 📦 待归档候选(实时 · Dataview)

> [!tip] 自动归档规则
> 每天 `run-digest.sh` 跑完后，**第 8 天到了（age≥7）且无反链** 的 digest 自动从 Resources move 到 Archives，列表始终保持最近 7 天。
> 想立刻提前归档：在 Obsidian 里用 **Move file**(`Cmd+P` → "Move current file") 把它拖到 `4-归档 Archives/AI Digest/`。

```dataview
TABLE WITHOUT ID
  file.link AS "文件",
  (date(today) - date(file.frontmatter.date)).days AS "年龄(天)",
  choice((date(today) - date(file.frontmatter.date)).days >= 7, "🟡 将在今日脚本归档", "⏳ 还需 " + (7 - (date(today) - date(file.frontmatter.date)).days) + " 天") AS "状态"
FROM "3-资源 Resources/AI Digest"
WHERE file.frontmatter.type = "ai-digest"
SORT file.frontmatter.date ASC
```

> 注:Dataview 块需要 vault 装了 Dataview 插件。看不到表格 = 插件未启用 / `type: ai-digest` frontmatter 缺失。

## 🛠️ 手动操作速查

- **立即重新生成今天的 digest**: `~/.follow-builders/run-digest.sh`
- **查看完整日志**: `tail -100 ~/.follow-builders/digest.log`
- **查看错误日志**: `cat ~/.follow-builders/digest.error.log`
- **重载 launchd 任务**: `launchctl unload ~/Library/LaunchAgents/com.user.follow-builders.plist && launchctl load ~/Library/LaunchAgents/com.user.follow-builders.plist`
- **看下次触发时间**: `launchctl print gui/$(id -u)/com.user.follow-builders | grep -i 'next'`

## 🔗 关联

- [[2-领域 Areas/AI 工作流治理/AI Digest 链接命名规范]] · wikilink 命名规范 + 死链处理
"""

DASHBOARD.write_text(dashboard_content, encoding='utf-8')
print(f"[dashboard] updated: {DASHBOARD}")
PYEOF

# ---- 收尾通知:按自检结果分流 ----
if [ "$VERIFY_FAILED" -eq 1 ]; then
    echo "[$TS] FAILED with exit code $VERIFY_CODE" >> "$LOG_FILE"   # 让 dashboard 标红
    echo "[$TS] QUARANTINED: digest 未通过自检,已隔离到 quarantine/" >> "$LOG_FILE"
    notify "Follow Builders 🚫" "今天的 digest 没通过自检(虚构/语言/格式),已隔离。详见 Inbox/AI Digest 里的 🚫 笔记" "Basso"
    exit 2
elif [ "$DIGEST_PRODUCED" -eq 1 ] && [ "$VERIFY_CODE" -eq 0 ]; then
    echo "[$TS] SUCCESS" >> "$LOG_FILE"
    # ---- 自检 PASS → 推送飞书(只有通过审核才推;隔离/未判定一律不推) ----
    FEISHU_NOTE=""
    if [ -f "$LOG_DIR/push-feishu.py" ]; then
        echo "[$TS] ===== 推送飞书 push-feishu.py =====" >> "$LOG_FILE"
        if python3 "$LOG_DIR/push-feishu.py" --digest "$DIGEST_FILE" >> "$LOG_FILE" 2>&1; then
            echo "[$TS] 飞书推送成功 ✅" >> "$LOG_FILE"
            FEISHU_NOTE=" · 已推飞书"
        else
            echo "[$TS] WARN: 飞书推送失败(digest 已在 vault,可手动重推:python3 ~/.follow-builders/push-feishu.py --digest \"$DIGEST_FILE\")" >> "$LOG_FILE"
            FEISHU_NOTE=" · 飞书推送失败"
        fi
    fi
    notify "Follow Builders ✅" "今天的 AI Builders Digest 已就绪并通过自检($TODAY_BUILDERS items, $TODAY_SIZE)$FEISHU_NOTE"
    exit 0
elif [ "$DIGEST_PRODUCED" -eq 1 ]; then
    # 产出了文件但自检无法判定(feed 抓取失败等),保留待人工核对
    echo "[$TS] SUCCESS (unverified)" >> "$LOG_FILE"
    notify "Follow Builders ⚠️" "今天的 digest 已生成但自检未能判定,请人工瞄一眼($TODAY_BUILDERS items)"
    exit 0
else
    exit $EXIT_CODE
fi
