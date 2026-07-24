"""Pipeline metrics models."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class BenchmarkResult:
    """Basic benchmark result."""

    frames: int
    elapsed_seconds: float

    @property
    def fps(self) -> float:
        """Return measured frames per second."""

        if self.elapsed_seconds <= 0:
            return 0.0
        return self.frames / self.elapsed_seconds
