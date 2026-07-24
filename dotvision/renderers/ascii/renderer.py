"""ASCII renderer implementation."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np

from dotvision.core.frame import TextGridFrame, VideoFrame
from dotvision.core.types import PixelFormat
from dotvision.renderers.ascii.charset import CharsetOrder, resolve_charset_spec
from dotvision.renderers.ascii.dithering import floyd_steinberg
from dotvision.renderers.ascii.filters import (
    apply_luminance_adjustments,
    rgb_to_grayscale,
    sharpen_grayscale,
)


@dataclass(slots=True)
class AsciiRenderer:
    """Render RGB video frames as ASCII text grids.

    The renderer produces a `TextGridFrame`. It does not write ANSI sequences and
    does not know whether the frame will be shown in a terminal, rasterized, or
    sent to another output sink.
    """

    name: str = "ascii"
    config: dict[str, Any] = field(default_factory=dict)

    def configure(self, config: dict[str, Any]) -> None:
        """Store and validate renderer configuration."""

        self.config = dict(config)
        resolve_charset_spec(str(self.config.get("charset", "dense")))
        if int(self.config.get("width", 180)) <= 0:
            raise ValueError("ASCII width must be greater than zero.")
        if float(self.config.get("gamma", 1.0)) <= 0:
            raise ValueError("Gamma must be greater than zero.")

    def render(self, frame: VideoFrame) -> TextGridFrame:
        """Render one video frame to a text grid."""

        if frame.pixel_format != PixelFormat.RGB:
            raise ValueError(f"AsciiRenderer expects RGB frames, got {frame.pixel_format}.")
        if frame.data.ndim != 3 or frame.data.shape[2] != 3:
            raise ValueError("AsciiRenderer expects frame data with shape (height, width, 3).")

        target_width = int(self.config.get("width", 180))
        aspect_ratio = float(self.config.get("aspect_ratio", 0.5))
        target_height = self._target_height(frame.width, frame.height, target_width, aspect_ratio)
        resized = self._resize_rgb(frame.data, target_width, target_height)

        gray = rgb_to_grayscale(resized)
        if bool(self.config.get("sharpen", False)):
            gray = sharpen_grayscale(gray)

        threshold = self.config.get("threshold", None)
        if threshold == "":
            threshold = None

        gray = apply_luminance_adjustments(
            gray,
            brightness=float(self.config.get("brightness", 0.0)),
            contrast=float(self.config.get("contrast", 1.0)),
            gamma=float(self.config.get("gamma", 1.0)),
            invert=bool(self.config.get("invert", False)),
            threshold=None if threshold is None else int(threshold),
        )

        charset_spec = resolve_charset_spec(str(self.config.get("charset", "dense")))
        dithering = str(self.config.get("dithering", "none")).lower()
        if dithering in {"floyd-steinberg", "floyd_steinberg", "fs", "true"}:
            gray = floyd_steinberg(gray, levels=len(charset_spec.chars))

        lines = self._map_luminance_to_lines(gray, charset_spec.chars, charset_spec.order)
        return TextGridFrame.from_lines(
            lines,
            timestamp=frame.timestamp,
            metadata={
                "renderer": self.name,
                "theme": self.config.get("theme", "green"),
                "width": target_width,
                "height": target_height,
                "charset": self.config.get("charset", "dense"),
            },
        )

    def close(self) -> None:
        """Release renderer resources."""

    @staticmethod
    def _target_height(input_width: int, input_height: int, target_width: int, aspect_ratio: float) -> int:
        if input_width <= 0 or input_height <= 0:
            return 1
        height = int(round((input_height / input_width) * target_width * aspect_ratio))
        return max(1, height)

    @staticmethod
    def _resize_rgb(rgb: np.ndarray, width: int, height: int) -> np.ndarray:
        try:
            import cv2
        except ImportError:  # pragma: no cover - OpenCV is a project dependency.
            y_idx = np.linspace(0, rgb.shape[0] - 1, height).astype(np.int64)
            x_idx = np.linspace(0, rgb.shape[1] - 1, width).astype(np.int64)
            return rgb[y_idx][:, x_idx]

        resized = cv2.resize(rgb, (width, height), interpolation=cv2.INTER_AREA)
        return np.ascontiguousarray(resized, dtype=np.uint8)

    @staticmethod
    def _map_luminance_to_lines(gray: np.ndarray, chars: str, order: CharsetOrder) -> tuple[str, ...]:
        char_array = np.array(list(chars))
        max_index = len(chars) - 1
        if max_index <= 0:
            indices = np.zeros_like(gray, dtype=np.int64)
        elif order == CharsetOrder.DARK_TO_BRIGHT:
            indices = np.rint((gray / 255.0) * max_index).astype(np.int64)
        else:
            indices = np.rint(((255.0 - gray) / 255.0) * max_index).astype(np.int64)
        indices = np.clip(indices, 0, max_index)
        mapped = char_array[indices]
        return tuple("".join(row.tolist()) for row in mapped)
