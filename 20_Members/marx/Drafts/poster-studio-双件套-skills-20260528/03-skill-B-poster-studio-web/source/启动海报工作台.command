#!/bin/bash
#
# 海报工作台 · 双击启动器(macOS)
# 双击这个文件 → 自动启动 server + 打开浏览器。
# 关掉弹出的终端窗口 = 关掉 server。
#
# 端口固定 3010(避免和 transmodal:3000 / video-studio 撞)。
# setup.sh 部署后会把它 chmod +x 并去掉 quarantine。
#

# 启动器和 app 在同一目录(source 被 setup.sh 拷成 ~/work/poster-studio)
APP_DIR="$(cd "$(dirname "$0")" && pwd)"
PORT=3010
URL="http://localhost:$PORT"

cd "$APP_DIR" 2>/dev/null || {
  echo "✗ 找不到 app 目录 $APP_DIR"
  read -n1 -p "按任意键关闭…"
  exit 1
}

if [ ! -d "$APP_DIR/node_modules" ]; then
  echo "✗ 还没装依赖。先跑:"
  echo "  cd $APP_DIR && npm install"
  echo ""
  read -n1 -p "按任意键关闭…"
  exit 1
fi

# 已经在跑就直接开浏览器,不重复启动
if curl -sS -m 2 "$URL/api/health" >/dev/null 2>&1; then
  echo "✓ 海报工作台已在运行 → 打开浏览器"
  open "$URL"
  echo "(server 已在别的窗口跑着;这个窗口可以关)"
  sleep 2
  exit 0
fi

echo "════════════════════════════════════════"
echo "  🎬 海报工作台启动中… (端口 $PORT)"
echo "════════════════════════════════════════"
echo ""

PORT=$PORT npm run dev > /tmp/poster-studio-dev.log 2>&1 &
SERVER_PID=$!

echo -n "→ 等待服务器就绪 "
READY=0
for i in $(seq 1 60); do
  if curl -sS -m 2 "$URL/api/health" >/dev/null 2>&1; then
    READY=1
    break
  fi
  echo -n "."
  sleep 1
done

if [ "$READY" = "1" ]; then
  echo " ✓"
  open "$URL"
  echo ""
  echo "════════════════════════════════════════"
  echo "  ✅ 海报工作台已打开:$URL"
  echo ""
  echo "  ⚠️  这个终端窗口别关 —— 关了 server 就停了"
  echo "  用完:按 Ctrl+C,或直接关这个窗口"
  echo "════════════════════════════════════════"
  wait $SERVER_PID
else
  echo ""
  echo "✗ 服务器 60s 没起来,最后 20 行日志:"
  echo "────────────────────────────"
  tail -20 /tmp/poster-studio-dev.log
  echo "────────────────────────────"
  kill $SERVER_PID 2>/dev/null
  read -n1 -p "按任意键关闭…"
  exit 1
fi
