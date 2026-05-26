#!/bin/zsh
#
# setup-launchd-proxy.sh — idempotently inject proxy + a clean PATH into the
# lark-channel-bridge launchd service, then reload it so the change takes effect.
#
# WHY THIS EXISTS: `lark-channel-bridge start` generates a launchd plist whose
# EnvironmentVariables only contains PATH (captured from whatever shell ran it,
# which can include stale/transient dirs). launchd does NOT inherit your shell
# env and Node/claude do NOT read the macOS *system* proxy — they only read the
# HTTP_PROXY / HTTPS_PROXY env vars. So without this step the background daemon's
# `claude` child process cannot reach api.anthropic.com from mainland China.
#
# launchd only reads EnvironmentVariables at load time, so editing the plist is
# not enough — we must bootout + bootstrap to reload it. (`restart`/kickstart
# does NOT re-read env vars.)
#
# Usage:  ./setup-launchd-proxy.sh <proxy_url>
#   e.g.  ./setup-launchd-proxy.sh http://127.0.0.1:7897
# If no arg is given, falls back to $HTTPS_PROXY / $HTTP_PROXY.
#
set -uo pipefail

PROXY="${1:-${HTTPS_PROXY:-${HTTP_PROXY:-}}}"
if [[ -z "$PROXY" ]]; then
  echo "ERROR: no proxy URL. Pass it as arg1, e.g. $0 http://127.0.0.1:7897" >&2
  exit 1
fi

LABEL="ai.lark-channel-bridge.bot"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
PB="/usr/libexec/PlistBuddy"

if [[ ! -f "$PLIST" ]]; then
  echo "ERROR: $PLIST not found." >&2
  echo "       Run 'lark-channel-bridge start' first to create the service." >&2
  exit 1
fi

# --- Build a clean PATH that can resolve node, claude and lark-cli by name ---
dir_of() { command -v "$1" >/dev/null 2>&1 && dirname "$(command -v "$1")"; }
BRIDGE_DIR="$(dir_of lark-channel-bridge)"
CLAUDE_DIR="$(dir_of claude)"
NODE_DIR="$(dir_of node)"
CLEAN_PATH="${BRIDGE_DIR}:${CLAUDE_DIR}:${NODE_DIR}:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
# squeeze any empty segments caused by a missing tool
CLEAN_PATH="$(echo "$CLEAN_PATH" | sed -E 's/:+/:/g; s/^://; s/:$//')"

echo "==> Service plist : $PLIST"
echo "==> Proxy         : $PROXY"
echo "==> Daemon PATH   : $CLEAN_PATH"

# --- Ensure the EnvironmentVariables dict exists ---
$PB -c "Print :EnvironmentVariables" "$PLIST" >/dev/null 2>&1 \
  || $PB -c "Add :EnvironmentVariables dict" "$PLIST"

# set-or-add a string key under EnvironmentVariables
set_kv() {
  local key="$1" val="$2"
  $PB -c "Set :EnvironmentVariables:${key} ${val}" "$PLIST" 2>/dev/null \
    || $PB -c "Add :EnvironmentVariables:${key} string ${val}" "$PLIST"
}

set_kv PATH        "$CLEAN_PATH"
set_kv HTTP_PROXY  "$PROXY"
set_kv HTTPS_PROXY "$PROXY"
set_kv NO_PROXY    "localhost,127.0.0.1,::1,.local"

echo
echo "==> Patched EnvironmentVariables:"
$PB -c "Print :EnvironmentVariables" "$PLIST"

# --- Reload so launchd re-reads the new env ---
U="$(id -u)"
echo
echo "==> Reloading service (bootout + bootstrap)..."
launchctl bootout "gui/${U}/${LABEL}" 2>/dev/null || true
sleep 1
launchctl bootstrap "gui/${U}" "$PLIST"
sleep 3

echo
echo "==> launchctl status:"
launchctl list | grep -i lark || { echo "ERROR: service not listed after reload" >&2; exit 1; }

NEWPID="$(launchctl list | grep -i "$LABEL" | awk '{print $1}')"
echo
echo "==> Confirming proxy is present in daemon process env (pid $NEWPID):"
ps eww -p "$NEWPID" 2>/dev/null | tr ' ' '\n' | grep -iE "HTTP_PROXY=|HTTPS_PROXY=|NO_PROXY=" \
  || echo "    (could not read process env; check logs instead)"

echo
echo "DONE. Verify connection with:"
echo "    lark-channel-bridge status"
echo "    grep -E 'proxy-detected|\"event\":\"connected\"' ~/.lark-channel/logs/\$(date +%F).log | tail -3"
