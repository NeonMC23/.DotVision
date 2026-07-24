"""pyvirtualcam backend placeholder."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from dotvision.core.frame import ImageFrame
from dotvision.core.errors import OutputError


@dataclass(slots=True)
class PyVirtualCamBackend:
    """Virtual camera backend based on pyvirtualcam."""

    width: int
    height: int
    fps: int
    device: str | None = None
    _camera: Any = None

    def open(self) -> None:
        """Open pyvirtualcam."""

        try:
            import pyvirtualcam
        except ImportError as exc:
            raise OutputError("pyvirtualcam is not installed. Install dotvision[virtualcam].") from exc
        self._camera = pyvirtualcam.Camera(
            width=self.width,
            height=self.height,
            fps=self.fps,
            device=None if self.device in (None, "auto") else self.device,
        )

    def write(self, frame: ImageFrame) -> None:
        """Send one frame to pyvirtualcam."""

        if self._camera is None:
            raise OutputError("Virtual camera backend is not open.")
        self._camera.send(frame.data)
        self._camera.sleep_until_next_frame()

    def close(self) -> None:
        """Close pyvirtualcam."""

        if self._camera is not None:
            self._camera.close()
            self._camera = None
