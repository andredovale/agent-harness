#!/usr/bin/env bash
set -euo pipefail
RULES_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$RULES_DIR/scripts/install.py" --tool opencode "$@"
