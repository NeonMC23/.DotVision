"""Camera source protocol."""

from __future__ import annotations

from typing import Protocol

from dotvision.core.frame import VideoFrame


class CameraSource(Protocol):
    """A video capture source."""

    def open(self) -> None:
        """Open the camera source."""

    def read(self) -> VideoFrame:
        """Read one frame from the source."""

    def close(self) -> None:
        """Close the camera source."""
