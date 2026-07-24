"""Shared CLI option helpers."""

from __future__ import annotations

from dotvision.utils.logging import LogMode


def log_mode_from_flags(verbose: bool, debug: bool, quiet: bool) -> LogMode:
    """Resolve logging mode from common flags."""

    if quiet:
        return LogMode.QUIET
    if debug:
        return LogMode.DEBUG
    if verbose:
        return LogMode.VERBOSE
    return LogMode.NORMAL
