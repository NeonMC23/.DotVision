"""Frame data models used by the pipeline."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np
import numpy.typing as npt

from dotvision.core.types import PixelFormat, RenderedFrameKind

UInt8Array = npt.NDArray[np.uint8]


@dataclass(slots=True, frozen=True)
class VideoFrame:
    """A normalized video frame flowing through DotVision.

    The preferred internal format is RGB uint8. Capture backends may receive other
    formats from the operating system, but should normalize before emitting frames.
    """

    data: UInt8Array
    width: int
    height: int
    timestamp: float
    pixel_format: PixelFormat = PixelFormat.RGB
    source: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True, frozen=True)
class RenderedFrame:
    """Base rendered frame model."""

    kind: RenderedFrameKind
    timestamp: float
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True, frozen=True)
class TextGridFrame(RenderedFrame):
    """Character grid produced by text renderers such as ASCII or Braille."""

    lines: tuple[str, ...] = ()
    foreground_rgb: UInt8Array | None = None
    background_rgb: UInt8Array | None = None

    @classmethod
    def from_lines(
        cls,
        lines: list[str] | tuple[str, ...],
        timestamp: float,
        metadata: dict[str, Any] | None = None,
    ) -> "TextGridFrame":
        """Create a text grid frame from a line sequence."""

        return cls(
            kind=RenderedFrameKind.TEXT_GRID,
            timestamp=timestamp,
            metadata=metadata or {},
            lines=tuple(lines),
        )


@dataclass(slots=True, frozen=True)
class ImageFrame(RenderedFrame):
    """Image frame ready for image outputs such as a virtual camera."""

    data: UInt8Array = field(default_factory=lambda: np.empty((0, 0, 3), dtype=np.uint8))
    width: int = 0
    height: int = 0
    pixel_format: PixelFormat = PixelFormat.RGB
