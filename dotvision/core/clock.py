"""Timing helpers for real-time loops."""

from __future__ import annotations

import time
from dataclasses import dataclass


@dataclass(slots=True)
class FrameClock:
    """Simple FPS limiter based on monotonic time."""

    fps: float
    _next_deadline: float | None = None

    @property
    def frame_interval(self) -> float:
        """Return the target duration of one frame in seconds."""

        if self.fps <= 0:
            return 0.0
        return 1.0 / self.fps

    def reset(self) -> None:
        """Reset scheduling."""

        self._next_deadline = None

    def wait(self) -> None:
        """Sleep until the next frame deadline."""

        interval = self.frame_interval
        if interval <= 0:
            return
        now = time.monotonic()
        if self._next_deadline is None:
            self._next_deadline = now + interval
            return
        sleep_for = self._next_deadline - now
        if sleep_for > 0:
            time.sleep(sleep_for)
        self._next_deadline += interval
