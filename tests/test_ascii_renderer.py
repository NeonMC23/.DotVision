from __future__ import annotations

import time

import numpy as np

from dotvision.core.frame import VideoFrame
from dotvision.core.types import PixelFormat, RenderedFrameKind
from dotvision.renderers.ascii.renderer import AsciiRenderer


def _frame(data: np.ndarray) -> VideoFrame:
    return VideoFrame(
        data=data.astype(np.uint8),
        width=data.shape[1],
        height=data.shape[0],
        timestamp=time.time(),
        pixel_format=PixelFormat.RGB,
    )


def test_ascii_renderer_renders_text_grid() -> None:
    data = np.zeros((4, 4, 3), dtype=np.uint8)
    data[:, 2:] = 255
    renderer = AsciiRenderer()
    renderer.configure({"width": 4, "charset": "classic", "aspect_ratio": 1.0})

    rendered = renderer.render(_frame(data))

    assert rendered.kind == RenderedFrameKind.TEXT_GRID
    assert len(rendered.lines) == 4
    assert all(len(line) == 4 for line in rendered.lines)
    assert rendered.lines[0][0] == " "
    assert rendered.lines[0][-1] == "@"


def test_dense_builtin_maps_bright_pixels_to_dense_characters() -> None:
    data = np.array([[[0, 0, 0], [255, 255, 255]]], dtype=np.uint8)
    renderer = AsciiRenderer()
    renderer.configure({"width": 2, "charset": "dense", "aspect_ratio": 1.0})

    rendered = renderer.render(_frame(data))

    assert rendered.lines[0][0] == " "
    assert rendered.lines[0][1] == "@"


def test_invert_flips_mapping() -> None:
    data = np.array([[[0, 0, 0], [255, 255, 255]]], dtype=np.uint8)
    renderer = AsciiRenderer()
    renderer.configure({"width": 2, "charset": "classic", "aspect_ratio": 1.0, "invert": True})

    rendered = renderer.render(_frame(data))

    assert rendered.lines[0][0] == "@"
    assert rendered.lines[0][1] == " "


def test_threshold_binarizes_output() -> None:
    data = np.array([[[120, 120, 120], [130, 130, 130]]], dtype=np.uint8)
    renderer = AsciiRenderer()
    renderer.configure({"width": 2, "charset": "classic", "aspect_ratio": 1.0, "threshold": 128})

    rendered = renderer.render(_frame(data))

    assert rendered.lines[0] == " @"
