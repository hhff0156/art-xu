#!/usr/bin/env bash
# ============================================================
# OpenClaw 部署脚本 · marx · v2 NATIVE 模式
# 路径:brew install openclaw-cli + native host 运行(免 Docker 编排)
# Provider:apiyi 中转 API (OpenAI-compatible) + 备用 Claude CLI reuse
# Channel:飞书(Feishu/Lark · WebSocket 模式,免公网回调)
#
# 安全:API key / 飞书 secret 只放 ~/.openclaw-secrets.env(host,不进 vault)
#       本脚本在 vault 内,只引用 host 文件,不含 secret
# ============================================================

set -euo pipefail

# === 路径 ===
VAULT="/Users/marx13738460375/Documents/Obsidian Vault"
WS="$VAULT/20_Members/marx/openclaw-workspace"
OC_CONFIG_DIR="$HOME/.openclaw"
OC_CONFIG_JSON="$OC_CONFIG_DIR/openclaw.json"
SECRETS_FILE="$HOME/.openclaw-secrets.env"

# === 工具函数 ===
fail() { echo "❌ $*" >&2; exit 1; }
ok()   { echo "✅ $*"; }
info() { echo "→  $*"; }

# === 前置检查 ===
info "前置依赖检查..."
command -v openclaw >/dev/null 2>&1 || fail "缺 openclaw CLI;先跑: brew install openclaw-cli"
command -v claude   >/dev/null 2>&1 || fail "缺 claude CLI(备选 provider 需要)"
command -v node     >/dev/null 2>&1 || fail "缺 node(openclaw 依赖)"
[[ -f "$WS/SOUL.md" ]] || fail "SOUL.md 不在 $WS/SOUL.md"
ok "前置依赖齐 · openclaw=$(openclaw --version 2>&1 | head -1) · node=$(node --version)"

# === 加载 host 上的 secrets(不在 vault)===
if [[ ! -f "$SECRETS_FILE" ]]; then
  fail "缺 $SECRETS_FILE。
       调用者必须先把以下内容写到该文件(host,不入 vault):
         OPENAI_API_KEY=sk-Zch...
         OPENAI_BASE_URL=https://api.apiyi.com/v1
         FEISHU_APP_ID=cli_xxx
         FEISHU_APP_SECRET=xxx"
fi
# shellcheck disable=SC1090
set -a; source "$SECRETS_FILE"; set +a
[[ -n "${OPENAI_API_KEY:-}" ]]      || fail ".env 缺 OPENAI_API_KEY"
[[ -n "${OPENAI_BASE_URL:-}" ]]     || fail ".env 缺 OPENAI_BASE_URL"
[[ -n "${FEISHU_APP_ID:-}" ]]       || fail ".env 缺 FEISHU_APP_ID"
[[ -n "${FEISHU_APP_SECRET:-}" ]]   || fail ".env 缺 FEISHU_APP_SECRET"
ok "Secrets OK · openai=sk-...${OPENAI_API_KEY: -4} · feishu=${FEISHU_APP_ID}"

# === 预生成 ~/.openclaw/openclaw.json ===
mkdir -p "$OC_CONFIG_DIR"
BACKUP="$OC_CONFIG_JSON.bak.$(date +%s)"
[[ -f "$OC_CONFIG_JSON" ]] && cp "$OC_CONFIG_JSON" "$BACKUP" && info "旧 config 备份到 $BACKUP"

info "生成 openclaw.json..."
cat > "$OC_CONFIG_JSON" <<JSON
{
  "agents": {
    "defaults": {
      "model": { "primary": "openai/gpt-4.1-mini" },
      "workspace": "$WS"
    }
  },
  "models": {
    "providers": {
      "openai": {
        "baseUrl": "$OPENAI_BASE_URL"
      }
    }
  },
  "channels": {
    "feishu": {
      "appId": "$FEISHU_APP_ID",
      "appSecret": "$FEISHU_APP_SECRET",
      "dmPolicy": "open",
      "allowFrom": ["*"],
      "groupPolicy": "open",
      "requireMention": true
    }
  },
  "gateway": {
    "mode": "local",
    "bind": "lan",
    "controlUi": {
      "allowedOrigins": ["http://localhost:18789", "http://127.0.0.1:18789"]
    }
  }
}
JSON
ok "openclaw.json 已写: $OC_CONFIG_JSON"

# === 启动 gateway ===
info "启动 OpenClaw gateway(后台模式,nohup)..."

# 确保 SOUL.md 加载(workspace 路径已在 config 设)
export OPENCLAW_WORKSPACE_DIR="$WS"
export OPENCLAW_CONFIG_DIR="$OC_CONFIG_DIR"

LOG_FILE="$OC_CONFIG_DIR/gateway.log"
PID_FILE="$OC_CONFIG_DIR/gateway.pid"

# 若已在跑,先停
if [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
  info "已有 gateway 在跑 PID=$(cat $PID_FILE),先停止"
  kill "$(cat "$PID_FILE")" 2>/dev/null || true
  sleep 2
fi

nohup openclaw gateway --port 18789 --verbose > "$LOG_FILE" 2>&1 &
GATEWAY_PID=$!
echo "$GATEWAY_PID" > "$PID_FILE"
info "gateway PID=$GATEWAY_PID,日志: $LOG_FILE"

# 等 gateway 就绪
info "等 gateway 端口就绪..."
for i in $(seq 1 60); do
  if curl -sI http://127.0.0.1:18789 >/dev/null 2>&1; then
    ok "gateway 就绪 (${i}s)"
    break
  fi
  sleep 1
  if [[ $i -eq 60 ]]; then
    echo "❌ gateway 60s 内没就绪,看日志:"
    tail -30 "$LOG_FILE"
    exit 1
  fi
done

cat <<POST

============================================================
✅ OpenClaw gateway 在后台跑

  PID:      $GATEWAY_PID  (停止: kill $GATEWAY_PID)
  日志:     $LOG_FILE
  控制台:   http://127.0.0.1:18789
  workspace: $WS

下一步(我自动做):
  openclaw channels login --channel feishu  # 检查飞书配置完整性
  openclaw models list                       # 验证 apiyi 接通

如果飞书 channel 报错(权限/事件未配),我会把缺什么报你。
============================================================
POST
