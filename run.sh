#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_BIN="$SCRIPT_DIR/.venv/bin/python"

if [[ ! -x "$PYTHON_BIN" ]]; then
  echo "Virtual environment not found. Run 'python3 -m venv .venv' and 'pip install -r requirements.txt' first." >&2
  exit 1
fi

exec "$PYTHON_BIN" "$SCRIPT_DIR/extract_tracking_numbers.py" "$@"
