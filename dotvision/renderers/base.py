"""Renderer protocol."""

from __future__ import annotations

from typing import Any, Protocol

from dotvision.core.frame import RenderedFrame, VideoFrame


class Renderer(Protocol):
    """A renderer transforms a video frame into a rendered frame."""

    name: str

    def configure(self, config: dict[str, Any]) -> None:
        """Configure the renderer."""

    def render(self, frame: VideoFrame) -> RenderedFrame:
        """Render one video frame."""

    def close(self) -> None:
        """Release resources held by the renderer."""
