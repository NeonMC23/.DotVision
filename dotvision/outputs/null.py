"""Null output sink for benchmarks and tests."""

from __future__ import annotations

from dataclasses import dataclass

from dotvision.core.frame import RenderedFrame


@dataclass(slots=True)
class NullOutput:
    """Output sink that discards all frames."""

    frames_written: int = 0

    def open(self) -> None:
        """Open the sink."""

    def write(self, frame: RenderedFrame) -> None:
        """Discard one frame."""

        self.frames_written += 1

    def close(self) -> None:
        """Close the sink."""
