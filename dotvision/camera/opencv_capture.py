"""OpenCV camera source implementation."""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

import numpy as np

from dotvision.core.errors import CameraError
from dotvision.core.frame import VideoFrame
from dotvision.core.types import PixelFormat


@dataclass(slots=True)
class OpenCVCameraSource:
    """Camera source backed by OpenCV VideoCapture."""

    camera: int = 0
    fps: int = 30
    width: int | None = None
    height: int | None = None
    _capture: Any = None

    def open(self) -> None:
        """Open the configured camera."""

        try:
            import cv2
        except ImportError as exc:  # pragma: no cover - dependency should be installed.
            raise CameraError("OpenCV is not installed. Install opencv-python-headless.") from exc

        self._capture = cv2.VideoCapture(self.camera)
        if not self._capture or not self._capture.isOpened():
            raise CameraError(f"Could not open camera index {self.camera}.")

        if self.width is not None:
            self._capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        if self.height is not None:
            self._capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        if self.fps > 0:
            self._capture.set(cv2.CAP_PROP_FPS, self.fps)

    def read(self) -> VideoFrame:
        """Read one frame and normalize it to RGB uint8."""

        if self._capture is None:
            raise CameraError("Camera is not open.")
        ok, frame = self._capture.read()
        if not ok or frame is None:
            raise CameraError("Could not read frame from camera.")

        try:
            import cv2
        except ImportError as exc:  # pragma: no cover
            raise CameraError("OpenCV is not installed.") from exc

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb = np.ascontiguousarray(rgb, dtype=np.uint8)
        height, width = rgb.shape[:2]
        return VideoFrame(
            data=rgb,
            width=width,
            height=height,
            timestamp=time.time(),
            pixel_format=PixelFormat.RGB,
            source=str(self.camera),
        )

    def close(self) -> None:
        """Release the OpenCV capture object."""

        if self._capture is not None:
            self._capture.release()
            self._capture = None
