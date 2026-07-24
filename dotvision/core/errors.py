"""Project-specific exceptions."""

from __future__ import annotations


class DotVisionError(Exception):
    """Base exception for all expected DotVision errors."""


class ConfigurationError(DotVisionError):
    """Raised when configuration cannot be loaded or validated."""


class CameraError(DotVisionError):
    """Raised when a camera cannot be discovered, opened, or read."""


class RendererError(DotVisionError):
    """Raised when a renderer fails."""


class OutputError(DotVisionError):
    """Raised when an output sink fails."""
