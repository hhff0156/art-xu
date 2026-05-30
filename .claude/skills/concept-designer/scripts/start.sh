#!/usr/bin/env bash
# Thin wrapper around scripts/server.py (the canonical cross-platform server).
# Kept for muscle-memory `bash start.sh`. See server.py for full logic.
# Per vault CLAUDE.md §5.x, team-shared launchers must be Python/Node;
# this wrapper exists only for back-compat with prior docs.
#
# Env overrides honoured:
#   PORT=7878   (default; see PORT-REGISTRY.md)
#   HOST=127.0.0.1  (loopback only by default)
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
exec python "$SCRIPT_DIR/server.py" "$@"
