"""ANSI terminal helpers."""

from __future__ import annotations

CLEAR_SCREEN = "\x1b[2J"
CURSOR_HOME = "\x1b[H"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
RESET = "\x1b[0m"


def fg_rgb(red: int, green: int, blue: int) -> str:
    """Return an ANSI true-color foreground sequence."""

    return f"\x1b[38;2;{red};{green};{blue}m"
