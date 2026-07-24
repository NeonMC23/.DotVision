"""Camera discovery models."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class CameraDevice:
    """A discovered video capture device."""

    index: int | None
    path: str
    name: str | None = None
    backend: str = "unknown"
    available: bool = False
