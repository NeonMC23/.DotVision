from __future__ import annotations

from dotvision.renderers import registry


def test_ascii_renderer_registered() -> None:
    assert "ascii" in registry.names()
    renderer = registry.create("ascii")
    assert renderer.name == "ascii"
