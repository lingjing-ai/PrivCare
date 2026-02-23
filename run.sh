#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT_DIR"

PYTHON_REQUIRED="$(cat .python-version)"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 not found"
  exit 1
fi

PYTHON_VERSION="$(python3 - <<'PY'
import sys
print(f"{sys.version_info.major}.{sys.version_info.minor}")
PY
)"

if [ "$PYTHON_VERSION" != "$PYTHON_REQUIRED" ]; then
  echo "python3 version $PYTHON_VERSION does not match required $PYTHON_REQUIRED"
  exit 1
fi

if ! command -v uv >/dev/null 2>&1; then
  python3 -m ensurepip --upgrade
  python3 -m pip install --upgrade pip
  python3 -m pip install uv
fi

if [ ! -d ".venv" ]; then
  uv venv .venv --python python3
fi

source ".venv/bin/activate"
uv sync --active
uv run main.py
