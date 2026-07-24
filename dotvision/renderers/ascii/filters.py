"""Image filters used by the ASCII renderer."""

from __future__ import annotations

import numpy as np
import numpy.typing as npt

FloatArray = npt.NDArray[np.float32]
UInt8Array = npt.NDArray[np.uint8]


def rgb_to_grayscale(rgb: UInt8Array) -> FloatArray:
    """Convert an RGB uint8 image to grayscale float32 in the 0..255 range."""

    if rgb.ndim != 3 or rgb.shape[2] != 3:
        raise ValueError("Expected RGB image with shape (height, width, 3).")
    red = rgb[..., 0].astype(np.float32)
    green = rgb[..., 1].astype(np.float32)
    blue = rgb[..., 2].astype(np.float32)
    return 0.299 * red + 0.587 * green + 0.114 * blue


def apply_luminance_adjustments(
    gray: FloatArray,
    *,
    brightness: float = 0.0,
    contrast: float = 1.0,
    gamma: float = 1.0,
    invert: bool = False,
    threshold: int | None = None,
) -> FloatArray:
    """Apply common luminance adjustments and return a clipped float32 image."""

    adjusted = gray.astype(np.float32, copy=True)
    adjusted = (adjusted - 127.5) * contrast + 127.5 + brightness
    adjusted = np.clip(adjusted, 0.0, 255.0)

    if gamma <= 0:
        raise ValueError("Gamma must be greater than zero.")
    if gamma != 1.0:
        normalized = adjusted / 255.0
        adjusted = np.power(normalized, 1.0 / gamma, dtype=np.float32) * 255.0

    if threshold is not None:
        threshold_clamped = max(0, min(255, int(threshold)))
        adjusted = np.where(adjusted >= threshold_clamped, 255.0, 0.0).astype(np.float32)

    if invert:
        adjusted = 255.0 - adjusted

    return np.clip(adjusted, 0.0, 255.0).astype(np.float32)


def sharpen_grayscale(gray: FloatArray) -> FloatArray:
    """Apply a small sharpening kernel to a grayscale image."""

    try:
        import cv2
    except ImportError:  # pragma: no cover - OpenCV is a project dependency.
        return gray

    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)
    sharpened = cv2.filter2D(gray, -1, kernel)
    return np.clip(sharpened, 0.0, 255.0).astype(np.float32)
