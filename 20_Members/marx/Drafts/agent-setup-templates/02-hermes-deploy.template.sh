#!/usr/bin/env bash
# ============================================================
# Hermes 部署脚本 · 团队级模板 · v1(基于 marx 版 v1 LAUNCHD 模式)
# 路径:已 pip 装的 hermes(~/.local/bin/hermes)+ launchd 持久化
# Provider:任意 OpenAI-compatible 中转(apiyi / openrouter / 等) — 在 ~/.hermes/.env
# Channel:不接(SOUL §1.2 / §2.4)—— IM 入口给 OpenClaw
#
# 使用前替换以下占位符:
#   {{VAULT_PATH}}    vault 绝对路径
#   {{MEMBER_NAME}}   你在 20_Members/ 下的目录名
#
# 安全:secrets 只在 host ~/.hermes/.env (chmod 600),不进 vault
#       launchd plist 由 `hermes gateway install` 自动生成
#       SOUL.md 用软链(vault → host),保证 vault 是权威源
# ============================================================

set -euo pipefail

# ====== 必填(替换占位符) ======
VAULT="{{VAULT_PATH}}"
MEMBER="{{MEMBER_NAME}}"
# ===============================

WS="$VAULT/20_Members/$MEMBER/hermes-workspace"
HERMES_HOME="$HOME/.hermes"
HERMES_BIN="$HOME/.local/bin/hermes"
SOUL_VAULT="$WS/SOUL.md"
SOUL_HOST="$HERMES_HOME/SOUL.md"

fail() { echo "❌ $*" >&2; exit 1; }
ok()   { echo "✅ $*"; }
info() { echo "→  $*"; }
warn() { echo "⚠️  $*"; }

# === 占位符校验 ===
for v in VAULT MEMBER; do
  if [[ "${!v}" == *"{{"* ]]; then
    fail "占位符未替换:$v(还是 ${!v})。先 sed 替换再跑。"
  fi
done

# === 前置检查 ===
info "前置依赖检查..."
[[ -x "$HERMES_BIN" ]] || fail "缺 hermes 二进制($HERMES_BIN)。装机:pip install hermes-agent(或参考各自的装机报告)"
[[ -f "$HERMES_HOME/.env" ]] || fail "缺 $HERMES_HOME/.env(应含 OPENAI_API_KEY + OPENAI_BASE_URL)"
[[ -f "$HERMES_HOME/config.yaml" ]] || fail "缺 $HERMES_HOME/config.yaml(hermes init 后自动生成)"
[[ -f "$SOUL_VAULT" ]] || fail "vault 内 SOUL.md 不在 $SOUL_VAULT(每个新成员必须自写,不要照搬 marx 的)"

chmod 600 "$HERMES_HOME/.env" 2>/dev/null || true
chmod 600 "$HERMES_HOME/config.yaml" 2>/dev/null || true
ok "前置依赖齐"

# === Step 1: 把 vault 内 SOUL.md 软链到 ~/.hermes/SOUL.md ===
info "Step 1: 装 SOUL.md(软链 vault → host)"

if [[ -e "$SOUL_HOST" && ! -L "$SOUL_HOST" ]]; then
  BACKUP="$SOUL_HOST.before-vault-link-$(date +%Y%m%d-%H%M%S)"
  info "备份现有 SOUL.md → $BACKUP"
  mv "$SOUL_HOST" "$BACKUP"
fi

if [[ -L "$SOUL_HOST" ]]; then
  CURRENT_TARGET=$(readlink "$SOUL_HOST")
  if [[ "$CURRENT_TARGET" == "$SOUL_VAULT" ]]; then
    ok "SOUL.md 已经是正确软链($SOUL_HOST → vault)"
  else
    info "更新软链指向(原指向:$CURRENT_TARGET)"
    rm "$SOUL_HOST"
    ln -s "$SOUL_VAULT" "$SOUL_HOST"
    ok "软链已更新"
  fi
else
  ln -s "$SOUL_VAULT" "$SOUL_HOST"
  ok "软链已建立:$SOUL_HOST → $SOUL_VAULT"
fi

[[ -r "$SOUL_HOST" ]] || fail "软链无法读($SOUL_HOST)。检查 vault 文件是否存在 + 权限"
SOUL_SIZE=$(wc -c < "$SOUL_HOST" | tr -d ' ')
ok "SOUL.md 可读,$SOUL_SIZE bytes"

# === Step 2: 装 Hermes gateway 为 launchd service ===
info "Step 2: 装 Hermes gateway 为 launchd service"

GATEWAY_STATUS=$("$HERMES_BIN" gateway status 2>&1 || true)
if echo "$GATEWAY_STATUS" | grep -q "✓\|is running"; then
  ok "Hermes gateway 已经在跑,跳过安装"
elif launchctl list 2>/dev/null | grep -qi hermes; then
  info "launchd 已注册但 gateway 没跑,启动..."
  "$HERMES_BIN" gateway start || fail "gateway start 失败"
  ok "gateway 已启动"
else
  info "首次装 gateway(走 hermes gateway install,自动生成 launchd plist)..."
  "$HERMES_BIN" gateway install || fail "gateway install 失败"
  ok "gateway 已装为 launchd service"
fi

# === Step 3: 等 gateway 就绪 ===
info "Step 3: 等 gateway 就绪..."
sleep 2

for i in $(seq 1 15); do
  STATUS=$("$HERMES_BIN" gateway status 2>&1 || true)
  if echo "$STATUS" | grep -q "✓\|is running"; then
    ok "gateway 就绪 (${i}s)"
    break
  fi
  sleep 1
  if [[ $i -eq 15 ]]; then
    warn "gateway 15s 内未确认运行,检查:hermes gateway status / launchctl list | grep hermes"
  fi
done

# === Step 4: 验证 launchd 注册 ===
info "Step 4: 验证 launchd 注册"
LCT_OUT=$(launchctl list 2>/dev/null | grep -i hermes || true)
if [[ -n "$LCT_OUT" ]]; then
  ok "launchd 已注册:"
  echo "$LCT_OUT" | sed 's/^/    /'
else
  warn "launchctl list 没找到 hermes 条目"
fi

# === Step 5: SOUL 生效验证 ===
info "Step 5: SOUL.md 内容验证"
FIRST_LINE=$(head -1 "$SOUL_HOST")
ok "SOUL.md 头一行:'$FIRST_LINE'(确认是你自己写的版本,不是 marx 的)"

# === Step 6: 跑一次 cron 健康检查 ===
info "Step 6: cron 调度器健康检查"
CRON_OUT=$("$HERMES_BIN" cron status 2>&1 || true)
echo "$CRON_OUT" | head -5 | sed 's/^/    /'

# === 收尾 ===
cat <<POST

============================================================
✅ Hermes 部署完成 · launchd 持久化(开机自启)

  二进制:     $HERMES_BIN
  home dir:   $HERMES_HOME
  SOUL.md:    $SOUL_HOST → $SOUL_VAULT(软链)
  workspace:  $WS
  cron:       由 gateway 守护(空闲时不发 API 调用)
  channel:    无(SOUL 显式不接 IM,IM 入口给 OpenClaw)

常用命令:
  hermes gateway status                    # 看 gateway 是否在跑
  hermes gateway restart                   # 重启 gateway(重读 SOUL)
  hermes gateway stop                      # 临时停
  hermes status                            # 总览
  hermes cron list                         # 看已有 cron job
  hermes doctor                            # 体检
  tail -f ~/.hermes/logs/agent.log         # 实时日志

  hermes                                   # 进 TUI 对话(手动)
  hermes -z "一行问题"                       # oneshot(脚本里用)

修改 SOUL:
  在 Obsidian 改 $SOUL_VAULT
  → 因为是软链,host 自动跟
  → 跑 hermes gateway restart 让新人格生效

下一步(可选):
  设第一个 cron job:
  示例:hermes cron add --schedule "0 9 * * *" --prompt "..." --name daily-memory-distill
============================================================

POST
