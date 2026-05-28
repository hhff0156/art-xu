#!/usr/bin/env bash
# concept-designer 启动脚本(macOS / Linux)
# Windows 用 PowerShell:  python scripts\server.py

set -euo pipefail
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
SKILL_ROOT="$( cd "$SCRIPT_DIR/.." && pwd )"

# 默认 PORT,允许 PORT=8080 ./start.sh 覆盖
PORT="${PORT:-7878}"
HOST="${HOST:-127.0.0.1}"

# 找 python3
if command -v python3 >/dev/null 2>&1; then
  PYTHON=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON=python
else
  echo "[concept-designer] ❌ 找不到 python3 / python。请先装 Python 3.8+。"
  exit 1
fi

echo "[concept-designer] 启动 → http://${HOST}:${PORT}"
echo "[concept-designer] Skill 根: $SKILL_ROOT"
echo

cd "$SKILL_ROOT"
PORT="$PORT" HOST="$HOST" exec "$PYTHON" "$SCRIPT_DIR/server.py"
