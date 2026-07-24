"""Virtual camera backend protocol."""

from __future__ import annotations

from typing import Protocol

from dotvision.core.frame import ImageFrame


class VirtualCameraBackend(Protocol):
    """Backend able to publish image frames to a virtual camera."""

    def open(self) -> None:
        """Open the backend."""

    def write(self, frame: ImageFrame) -> None:
        """Publish one image frame."""

    def close(self) -> None:
        """Close the backend."""
