#!/usr/bin/env bash
# ============================================================
# OpenClaw 部署脚本 · marx · v3 LAUNCHD 模式
# 路径:brew install openclaw-cli + launchd LaunchAgent 持久化
# Provider:apiyi 中转 API (OpenAI-compatible)
# Channel:飞书(Feishu/Lark · WebSocket · bundled plugin @openclaw/feishu)
#
# 安全:secrets 只在 host ~/.openclaw-secrets.env (chmod 600),不进 vault
#       launchd plist 在 ~/Library/LaunchAgents/ai.openclaw.gateway.plist
# ============================================================

set -euo pipefail

VAULT="/Users/marx13738460375/Documents/Obsidian Vault"
WS="$VAULT/20_Members/marx/openclaw-workspace"
OC_CONFIG_DIR="$HOME/.openclaw"
OC_CONFIG_JSON="$OC_CONFIG_DIR/openclaw.json"
SECRETS_FILE="$HOME/.openclaw-secrets.env"
PLIST="$HOME/Library/LaunchAgents/ai.openclaw.gateway.plist"

fail() { echo "❌ $*" >&2; exit 1; }
ok()   { echo "✅ $*"; }
info() { echo "→  $*"; }

# === 前置 ===
info "前置依赖检查..."
command -v openclaw >/dev/null 2>&1 || fail "缺 openclaw CLI;brew install openclaw-cli"
command -v claude   >/dev/null 2>&1 || fail "缺 claude CLI(SOUL.md 写桥接代码任务给 Claude Code)"
command -v node     >/dev/null 2>&1 || fail "缺 node(openclaw 依赖)"
[[ -f "$WS/SOUL.md" ]] || fail "SOUL.md 不在 $WS/SOUL.md"
[[ -f "$SECRETS_FILE" ]] || fail "缺 $SECRETS_FILE
       写入以下内容(host,不入 vault):
         OPENAI_API_KEY=sk-xxx
         OPENAI_BASE_URL=https://api.apiyi.com/v1
         FEISHU_APP_ID=cli_xxx
         FEISHU_APP_SECRET=xxx"
chmod 600 "$SECRETS_FILE"  # 确保权限
ok "前置依赖齐"

# === Load secrets ===
set -a; source "$SECRETS_FILE"; set +a
for v in OPENAI_API_KEY OPENAI_BASE_URL FEISHU_APP_ID FEISHU_APP_SECRET; do
  [[ -n "${!v:-}" ]] || fail "secrets 缺 $v"
done
ok "secrets 加载完 · openai=sk-...${OPENAI_API_KEY: -4} · feishu=$FEISHU_APP_ID"

# === 预生成 openclaw.json ===
mkdir -p "$OC_CONFIG_DIR"
if [[ ! -f "$OC_CONFIG_JSON" ]] || ! grep -q "$FEISHU_APP_ID" "$OC_CONFIG_JSON"; then
  info "生成 openclaw.json..."
  TOKEN=${OPENCLAW_GATEWAY_TOKEN:-$(openssl rand -hex 32)}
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
      "openai": { "baseUrl": "$OPENAI_BASE_URL" }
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
  "plugins": { "installs": { "feishu": { "name": "@openclaw/feishu" } } },
  "gateway": {
    "mode": "local",
    "bind": "loopback",
    "auth": { "token": "$TOKEN" },
    "controlUi": { "allowedOrigins": ["http://localhost:18789", "http://127.0.0.1:18789"] }
  }
}
JSON
  ok "openclaw.json 已写"
else
  ok "openclaw.json 已存在,保留"
fi

# === 装飞书 plugin(如果没装) ===
if ! openclaw plugins list 2>/dev/null | grep -qi feishu; then
  info "装飞书 plugin..."
  openclaw plugins install @openclaw/feishu
fi
ok "飞书 plugin OK"

# === 写 launchd plist ===
if [[ ! -f "$PLIST" ]]; then
  info "生成 launchd plist..."
  mkdir -p "$(dirname "$PLIST")"
  cat > "$PLIST" <<PLIST_EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>ai.openclaw.gateway</string>
  <key>ProgramArguments</key>
  <array>
    <string>/bin/zsh</string>
    <string>-lc</string>
    <string>set -a; source $SECRETS_FILE; set +a; exec /opt/homebrew/bin/openclaw gateway --port 18789 --verbose</string>
  </array>
  <key>WorkingDirectory</key><string>$HOME</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key>
  <dict>
    <key>SuccessfulExit</key><false/>
    <key>Crashed</key><true/>
  </dict>
  <key>StandardOutPath</key><string>$OC_CONFIG_DIR/gateway.log</string>
  <key>StandardErrorPath</key><string>$OC_CONFIG_DIR/gateway.log</string>
  <key>EnvironmentVariables</key>
  <dict>
    <key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
  </dict>
</dict>
</plist>
PLIST_EOF
  ok "plist 写好: $PLIST"
fi

# === (重新)加载 launchd plist ===
info "(重新)加载 launchd..."
# 先 kill 任何手动跑的 gateway,避免端口冲突
pkill -f "openclaw.*gateway" 2>/dev/null || true
sleep 1
launchctl unload "$PLIST" 2>/dev/null || true
launchctl load -w "$PLIST"

# === 等 gateway 就绪 ===
info "等 gateway 就绪..."
for i in $(seq 1 30); do
  if curl -sI http://127.0.0.1:18789 2>/dev/null | head -1 | grep -q "200"; then
    ok "gateway 就绪 (${i}s)"
    break
  fi
  sleep 1
  if [[ $i -eq 30 ]]; then
    fail "gateway 30s 内没起来,看 $OC_CONFIG_DIR/gateway.log"
  fi
done

# === 验证 ===
LCT_PID=$(launchctl list | awk '/openclaw/{print $1}')
info "由 launchd 管理,PID=$LCT_PID"

cat <<POST

============================================================
✅ OpenClaw 部署完成 + 已持久化(开机自启)

  PID:        $LCT_PID  (launchd 管理 · 崩了自动重启)
  日志:       $OC_CONFIG_DIR/gateway.log (tail -f 实时看)
  控制台:     http://127.0.0.1:18789/
  workspace:  $WS
  config:     $OC_CONFIG_JSON
  plist:      $PLIST

常用命令:
  openclaw status                                # 状态总览
  openclaw logs --follow                         # 实时日志
  launchctl stop ai.openclaw.gateway             # 暂停
  launchctl start ai.openclaw.gateway            # 启动
  launchctl unload $PLIST                        # 卸载(关闭自启)

下一步(marx 操作):
  飞书 App 搜索 "marx openclaw" → 加 bot → 发"在吗"测试
============================================================

POST
