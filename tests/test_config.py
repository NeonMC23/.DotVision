from __future__ import annotations

from dotvision.config.loader import deep_merge, load_config, write_default_config


def test_deep_merge_keeps_base_values() -> None:
    result = deep_merge({"a": {"x": 1, "y": 2}, "b": 3}, {"a": {"y": 9}})
    assert result == {"a": {"x": 1, "y": 9}, "b": 3}


def test_write_and_load_default_config(tmp_path) -> None:
    path = tmp_path / "config.toml"
    written = write_default_config(path)
    assert written == path
    loaded = load_config(path)
    assert loaded["renderer"]["name"] == "ascii"
