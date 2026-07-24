"""Timing utilities."""

from __future__ import annotations

import time
from contextlib import contextmanager
from collections.abc import Iterator


@contextmanager
def stopwatch() -> Iterator[callable[[], float]]:
    """Measure elapsed monotonic time.

    Yields a function returning elapsed seconds.
    """

    start = time.perf_counter()
    yield lambda: time.perf_counter() - start
