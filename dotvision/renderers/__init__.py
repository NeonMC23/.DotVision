"""Renderer package and built-in registrations."""

from __future__ import annotations

from dotvision.renderers.ascii.renderer import AsciiRenderer
from dotvision.renderers.registry import registry

registry.register("ascii", AsciiRenderer)

__all__ = ["AsciiRenderer", "registry"]
