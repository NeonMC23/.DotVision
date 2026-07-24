#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if ! command -v uv >/dev/null 2>&1; then
  echo "[ERROR] uv is required for the development script. Install it from https://docs.astral.sh/uv/"
  exit 1
fi
uv sync --all-extras --dev
uv run ruff check .
uv run pytest
