"""Virtual camera output placeholder."""

from __future__ import annotations

from dataclasses import dataclass

from dotvision.core.frame import RenderedFrame
from dotvision.core.errors import OutputError


@dataclass(slots=True)
class VirtualCameraOutput:
    """Virtual camera sink.

    The real pyvirtualcam-backed implementation will be introduced after the
    renderer can produce image frames or rasterized text frames.
    """

    device: str = "auto"
    width: int = 1280
    height: int = 720
    fps: int = 30

    def open(self) -> None:
        """Open the virtual camera sink."""

        raise OutputError(
            "Virtual camera output is not implemented yet. Use 'dotvision doctor' "
            "to verify v4l2loopback setup while the video writer is being built."
        )

    def write(self, frame: RenderedFrame) -> None:
        """Write one frame."""

    def close(self) -> None:
        """Close the sink."""
