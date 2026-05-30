#!/usr/bin/env bash
# Thin wrapper around setup.py (canonical cross-platform installer).
# Kept for backward-compat with users who type `bash setup.sh` from muscle memory.
# See setup.py for full logic, --force backup behaviour, and the FIRST-RUN TIPS
# banner that gets printed after a successful install (首次使用须知).
exec python "$(dirname "$0")/setup.py" "$@"
