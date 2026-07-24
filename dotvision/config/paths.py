"""Configuration path helpers."""

from __future__ import annotations

from pathlib import Path

from platformdirs import user_config_dir

APP_NAME = "dotvision"


def config_dir() -> Path:
    """Return the user configuration directory."""

    return Path(user_config_dir(APP_NAME, appauthor=False))


def config_file() -> Path:
    """Return the default user configuration file path."""

    return config_dir() / "config.toml"
