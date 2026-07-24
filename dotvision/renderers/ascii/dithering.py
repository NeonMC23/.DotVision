"""Dithering algorithms for character renderers."""

from __future__ import annotations

import numpy as np
import numpy.typing as npt

FloatArray = npt.NDArray[np.float32]


def floyd_steinberg(gray: FloatArray, levels: int) -> FloatArray:
    """Apply Floyd-Steinberg error diffusion to a grayscale image.

    The image is quantized to `levels` luminance levels in the 0..255 range.
    This implementation intentionally operates on the already downscaled ASCII
    grid, so the Python loops remain acceptable for terminal-sized output.
    """

    if levels <= 1:
        return np.zeros_like(gray, dtype=np.float32)

    work = gray.astype(np.float32, copy=True)
    height, width = work.shape
    step = 255.0 / float(levels - 1)

    for y in range(height):
        for x in range(width):
            old = work[y, x]
            new = round(old / step) * step
            work[y, x] = new
            error = old - new
            if x + 1 < width:
                work[y, x + 1] += error * 7.0 / 16.0
            if y + 1 < height:
                if x > 0:
                    work[y + 1, x - 1] += error * 3.0 / 16.0
                work[y + 1, x] += error * 5.0 / 16.0
                if x + 1 < width:
                    work[y + 1, x + 1] += error * 1.0 / 16.0

    return np.clip(work, 0.0, 255.0).astype(np.float32)
