#!/usr/bin/env bash
# Thin wrapper around setup.py (canonical cross-platform installer).
# Kept for muscle-memory `bash setup.sh`. See setup.py for full logic.
# Per vault CLAUDE.md §5.x, team-shared installers must be Python/Node;
# this wrapper exists only for back-compat with prior docs.
exec python "$(dirname "$0")/setup.py" "$@"
