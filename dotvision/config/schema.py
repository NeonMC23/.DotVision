"""Lightweight runtime configuration models.

This module intentionally avoids a heavy validation dependency for now. If the
configuration surface grows, these dataclasses can be replaced or complemented by
Pydantic models without changing the rest of the architecture.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class CaptureConfig:
    """Capture runtime settings."""

    camera: int = 0
    fps: int = 30
    width: int = 1280
    height: int = 720


@dataclass(slots=True, frozen=True)
class AsciiRendererConfig:
    """ASCII renderer settings."""

    width: int = 180
    aspect_ratio: float = 0.5
    charset: str = "dense"
    theme: str = "green"
    invert: bool = False
    brightness: float = 0.0
    contrast: float = 1.0
    gamma: float = 1.0
    threshold: int | None = None
    sharpen: bool = False
    dithering: str = "none"


@dataclass(slots=True, frozen=True)
class VirtualCameraConfig:
    """Virtual camera output settings."""

    enabled: bool = True
    device: str = "auto"
    width: int = 1280
    height: int = 720
    fps: int = 30
