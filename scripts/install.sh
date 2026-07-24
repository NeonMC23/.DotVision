#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

echo "[INFO] Installing DotVision"

if ! command -v python3 >/dev/null 2>&1; then
  echo "[ERROR] python3 is required."
  exit 1
fi

if command -v uv >/dev/null 2>&1; then
  echo "[INFO] uv detected. Installing project in editable mode with development extras."
  uv sync --all-extras --dev
  uv run dotvision --help >/dev/null
  echo "[INFO] DotVision is available with: uv run dotvision"
else
  echo "[WARN] uv is not installed. Falling back to pip editable install."
  python3 -m pip install -e ".[dev,virtualcam]"
  dotvision --help >/dev/null
fi

echo "[INFO] Checking Linux virtual camera environment"
if command -v dotvision >/dev/null 2>&1; then
  dotvision doctor || true
elif command -v uv >/dev/null 2>&1; then
  uv run dotvision doctor || true
fi

echo "[INFO] If no virtual camera exists, create one manually with:"
echo "sudo modprobe v4l2loopback devices=1 video_nr=10 card_label=\"DotVision\" exclusive_caps=1"
