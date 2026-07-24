"""Logging configuration for DotVision."""

from __future__ import annotations

import logging
from enum import StrEnum

from rich.logging import RichHandler


class LogMode(StrEnum):
    """CLI logging modes."""

    QUIET = "quiet"
    NORMAL = "normal"
    VERBOSE = "verbose"
    DEBUG = "debug"


def configure_logging(mode: LogMode = LogMode.NORMAL) -> None:
    """Configure root logging with a Rich handler."""

    level = logging.INFO
    if mode == LogMode.QUIET:
        level = logging.ERROR
    elif mode == LogMode.VERBOSE:
        level = logging.INFO
    elif mode == LogMode.DEBUG:
        level = logging.DEBUG

    logging.basicConfig(
        level=level,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(rich_tracebacks=True, markup=True)],
        force=True,
    )


def get_logger(name: str) -> logging.Logger:
    """Return a project logger."""

    return logging.getLogger(name)
