"""Shared type aliases and enums."""

from __future__ import annotations

from enum import StrEnum


class PixelFormat(StrEnum):
    """Supported internal pixel formats."""

    RGB = "rgb"
    BGR = "bgr"
    GRAY = "gray"


class RenderedFrameKind(StrEnum):
    """Kinds of frames a renderer may produce."""

    TEXT_GRID = "text_grid"
    IMAGE = "image"
    HYBRID = "hybrid"
