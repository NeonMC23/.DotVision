"""Renderer registry."""

from __future__ import annotations

from collections.abc import Callable

from dotvision.renderers.base import Renderer

RendererFactory = Callable[[], Renderer]


class RendererRegistry:
    """Registry of renderer factories."""

    def __init__(self) -> None:
        self._factories: dict[str, RendererFactory] = {}

    def register(self, name: str, factory: RendererFactory) -> None:
        """Register a renderer factory."""

        normalized = name.strip().lower()
        if not normalized:
            raise ValueError("Renderer name cannot be empty.")
        self._factories[normalized] = factory

    def create(self, name: str) -> Renderer:
        """Create a renderer by name."""

        normalized = name.strip().lower()
        try:
            return self._factories[normalized]()
        except KeyError as exc:
            available = ", ".join(self.names()) or "none"
            raise KeyError(f"Unknown renderer '{name}'. Available renderers: {available}") from exc

    def names(self) -> tuple[str, ...]:
        """Return registered renderer names."""

        return tuple(sorted(self._factories))


registry = RendererRegistry()
