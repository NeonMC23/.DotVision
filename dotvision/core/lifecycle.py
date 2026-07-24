"""Lifecycle protocol definitions."""

from __future__ import annotations

from typing import Protocol


class Lifecycle(Protocol):
    """Protocol for components with explicit resource ownership."""

    def open(self) -> None:
        """Acquire resources."""

    def close(self) -> None:
        """Release resources."""
