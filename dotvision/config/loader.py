"""TOML configuration loading and writing."""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any

try:
    import tomli_w
except ModuleNotFoundError:  # pragma: no cover - keeps tests runnable before dependency install.
    tomli_w = None  # type: ignore[assignment]

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python < 3.11 fallback if ever needed.
    import tomli as tomllib  # type: ignore[no-redef]

from dotvision.config.defaults import DEFAULT_CONFIG
from dotvision.config.paths import config_file
from dotvision.core.errors import ConfigurationError

ConfigDict = dict[str, Any]


def deep_merge(base: ConfigDict, override: ConfigDict) -> ConfigDict:
    """Recursively merge two dictionaries without mutating inputs."""

    result = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result


def load_config(path: Path | None = None) -> ConfigDict:
    """Load configuration from disk and merge it over defaults."""

    cfg_path = path or config_file()
    defaults = copy.deepcopy(DEFAULT_CONFIG)
    if not cfg_path.exists():
        return defaults
    try:
        with cfg_path.open("rb") as handle:
            loaded = tomllib.load(handle)
    except tomllib.TOMLDecodeError as exc:
        raise ConfigurationError(f"Invalid TOML configuration: {cfg_path}") from exc
    return deep_merge(defaults, loaded)


def write_default_config(path: Path | None = None, overwrite: bool = False) -> Path:
    """Write the default configuration file and return its path."""

    cfg_path = path or config_file()
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    if cfg_path.exists() and not overwrite:
        raise ConfigurationError(f"Configuration file already exists: {cfg_path}")
    serializable_defaults = _drop_none_values(DEFAULT_CONFIG)
    content = (
        tomli_w.dumps(serializable_defaults) if tomli_w is not None else _dump_toml(serializable_defaults)
    )
    cfg_path.write_text(content, encoding="utf-8")
    return cfg_path


def _drop_none_values(config: ConfigDict) -> ConfigDict:
    """Return a copy of config without None values, because TOML has no null."""

    result: ConfigDict = {}
    for key, value in config.items():
        if value is None:
            continue
        if isinstance(value, dict):
            result[key] = _drop_none_values(value)
        else:
            result[key] = copy.deepcopy(value)
    return result


def _dump_toml(config: ConfigDict) -> str:
    """Small TOML writer used only when tomli-w is not installed yet."""

    lines: list[str] = []

    def write_table(prefix: list[str], table: ConfigDict) -> None:
        if prefix:
            lines.append(f"[{'.'.join(prefix)}]")
        scalar_items = {key: value for key, value in table.items() if not isinstance(value, dict)}
        nested_items = {key: value for key, value in table.items() if isinstance(value, dict)}
        for key, value in scalar_items.items():
            lines.append(f"{key} = {_format_toml_value(value)}")
        if scalar_items:
            lines.append("")
        for key, value in nested_items.items():
            write_table([*prefix, key], value)

    write_table([], config)
    return "\n".join(lines).strip() + "\n"


def _format_toml_value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        raise ValueError("TOML serialization does not support None values.")
    if isinstance(value, str):
        return repr(value).replace("'", '"')
    return str(value)
