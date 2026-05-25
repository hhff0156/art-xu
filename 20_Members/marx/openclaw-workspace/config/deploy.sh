#!/usr/bin/env bash
# ============================================================
# OpenClaw 部署脚本 · marx
# 模式:OpenAI-compatible (apiyi 中转 API,sk-xxx key)
# 备选:Claude CLI reuse(复用本机 Claude.ai 订阅)
#
# 安全:API key 只写到 host 上的 ~/Workspace/openclaw/.env
#       (该路径在 OpenClaw repo .gitignore 内,不会被 git tracked)
#       本脚本本身在 vault 内,不含 key,只引用 host 路径
# ============================================================

set -euo pipefail

# === 路径 ===
VAULT="/Users/marx13738460375/Documents/Obsidian Vault"
WS="$VAULT/20_Members/marx/openclaw-workspace"
REPO="$HOME/Workspace/openclaw"
OC_CONFIG_DIR="$HOME/.openclaw"
OC_CONFIG_JSON="$OC_CONFIG_DIR/openclaw.json"
ENV_FILE="$REPO/.env"

# === 工具函数 ===
fail() { echo "❌ $*" >&2; exit 1; }
ok()   { echo "✅ $*"; }
info() { echo "→  $*"; }

# === 前置检查 ===
info "前置依赖检查..."
command -v docker >/dev/null 2>&1 || fail "缺 docker;先装 Docker Desktop"
command -v claude >/dev/null 2>&1 || fail "缺 claude CLI(备选方案需要)"
[[ -d "$REPO" ]]                  || fail "OpenClaw repo 不在 $REPO"
[[ -f "$WS/SOUL.md" ]]            || fail "SOUL.md 不在 $WS/SOUL.md"
[[ -f "$REPO/scripts/docker/setup.sh" ]] || fail "setup.sh 不在 $REPO/scripts/docker/setup.sh"
ok "前置依赖齐"

# === 检查 .env(key 必须由调用者预先放好,deploy.sh 不写 key)===
if [[ ! -f "$ENV_FILE" ]]; then
  fail "缺 $ENV_FILE。
       调用者必须先把以下内容写到该文件(host 路径,不入 vault):
         OPENAI_API_KEY=sk-xxx
         OPENAI_BASE_URL=https://api.apiyi.com/v1"
fi
# shellcheck disable=SC1090
set -a; source "$ENV_FILE"; set +a
[[ -n "${OPENAI_API_KEY:-}" ]]  || fail ".env 缺 OPENAI_API_KEY"
[[ -n "${OPENAI_BASE_URL:-}" ]] || fail ".env 缺 OPENAI_BASE_URL"
ok ".env OK · base=$OPENAI_BASE_URL · key=sk-...${OPENAI_API_KEY: -4}"

# === 确保 Docker daemon 在跑 ===
info "检查 Docker daemon..."
if ! docker info >/dev/null 2>&1; then
  info "启动 Docker.app..."
  open -a Docker
  info "等 Docker 就绪(最多 120s)..."
  for i in $(seq 1 120); do
    if docker info >/dev/null 2>&1; then ok "Docker 就绪(${i}s)"; break; fi
    sleep 1
    [[ $i -eq 120 ]] && fail "Docker daemon 120s 内没起。打开 Docker.app 看是否卡在授权弹窗"
  done
else
  ok "Docker daemon 已在跑"
fi

# === 预先生成 ~/.openclaw/openclaw.json(跳过 wizard)===
mkdir -p "$OC_CONFIG_DIR"
if [[ ! -f "$OC_CONFIG_JSON" ]]; then
  info "生成预设 openclaw.json(apiyi 中转,model = gpt-4.1-mini)..."
  cat > "$OC_CONFIG_JSON" <<'JSON'
{
  "agents": {
    "defaults": {
      "model": { "primary": "openai/gpt-4.1-mini" }
    }
  },
  "models": {
    "providers": {
      "openai": {
        "baseUrl": "https://api.apiyi.com/v1"
      }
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
  ok "openclaw.json 已生成: $OC_CONFIG_JSON"
else
  ok "openclaw.json 已存在,跳过生成"
fi

# === OpenClaw 环境变量 ===
export OPENCLAW_IMAGE="ghcr.io/openclaw/openclaw:latest"
export OPENCLAW_WORKSPACE_DIR="$WS"
export OPENCLAW_CONFIG_DIR="$OC_CONFIG_DIR"
export OPENCLAW_GATEWAY_BIND="lan"
export OPENCLAW_TZ="Asia/Shanghai"
# 关键:跳过交互式 wizard,直接用预设 config
export OPENCLAW_SKIP_ONBOARDING=1

info "OpenClaw 环境变量:"
echo "  OPENCLAW_IMAGE           = $OPENCLAW_IMAGE"
echo "  OPENCLAW_WORKSPACE_DIR   = $OPENCLAW_WORKSPACE_DIR"
echo "  OPENCLAW_CONFIG_DIR      = $OPENCLAW_CONFIG_DIR"
echo "  OPENCLAW_SKIP_ONBOARDING = $OPENCLAW_SKIP_ONBOARDING"

# === 跑 setup(非交互模式)===
cd "$REPO"
info "跑 setup.sh(SKIP_ONBOARDING=1,会直接 build + 起 gateway)..."
./scripts/docker/setup.sh

# === Post-deploy 验证 ===
cat <<'POST'

============================================================
setup 完成!验证步骤:

  curl -sI http://127.0.0.1:18789                  # gateway 健康
  docker ps | grep openclaw-gateway                  # 容器状态
  docker logs --tail 50 openclaw-gateway             # 日志(看 SOUL.md 是否加载)
  docker compose -f ~/Workspace/openclaw/docker-compose.yml exec openclaw-gateway \
      node dist/index.js models list                 # 模型列表(测试 apiyi 接通)

如果 SOUL.md 没加载:
  docker compose -f ~/Workspace/openclaw/docker-compose.yml restart openclaw-gateway

如果 apiyi 接不通(可能需要切换 model id):
  常见的 apiyi 模型 id:
    - openai/gpt-4.1-mini    (省钱)
    - openai/gpt-5.1         (强但贵)
    - openai/claude-sonnet-4-20250514  (走 apiyi 中转的 Claude)
  在 ~/.openclaw/openclaw.json 改 model.primary 后 restart。

下一步:
  - 在 Telegram BotFather 创建 bot,把 token 写到 .env 的 TELEGRAM_BOT_TOKEN
  - 在 ~/.openclaw/openclaw.json 加 channels.telegram 段
  - 复制 5 个第一批 skill(见 skills/README.md)到 workspace/skills/
============================================================

POST
