"""Output sink protocol."""

from __future__ import annotations

from typing import Protocol

from dotvision.core.frame import RenderedFrame


class OutputSink(Protocol):
    """An output sink consumes rendered frames."""

    def open(self) -> None:
        """Open the sink."""

    def write(self, frame: RenderedFrame) -> None:
        """Write one rendered frame."""

    def close(self) -> None:
        """Close the sink."""
