#!/usr/bin/env bash
set -euo pipefail

echo "[INFO] Uninstalling DotVision Python package"
if command -v uv >/dev/null 2>&1; then
  uv pip uninstall dotvision || true
fi
python3 -m pip uninstall -y dotvision || true

echo "[INFO] User configuration is left untouched."
echo "[INFO] Default config path: ${XDG_CONFIG_HOME:-$HOME/.config}/dotvision/config.toml"
