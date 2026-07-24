"""Terminal output sink."""

from __future__ import annotations

import sys
from dataclasses import dataclass

from dotvision.core.frame import RenderedFrame, TextGridFrame
from dotvision.core.types import RenderedFrameKind
from dotvision.renderers.ascii.themes import THEMES
from dotvision.utils import ansi


@dataclass(slots=True)
class TerminalOutput:
    """Write text-grid rendered frames to the terminal without scrolling."""

    use_alternate_screen: bool = False
    _opened: bool = False

    def open(self) -> None:
        """Prepare the terminal."""

        if self._opened:
            return
        sys.stdout.write(ansi.HIDE_CURSOR + ansi.CLEAR_SCREEN + ansi.CURSOR_HOME)
        sys.stdout.flush()
        self._opened = True

    def write(self, frame: RenderedFrame) -> None:
        """Render one frame to the terminal."""

        if frame.kind != RenderedFrameKind.TEXT_GRID or not isinstance(frame, TextGridFrame):
            return

        theme = str(frame.metadata.get("theme", "green"))
        color = THEMES.get(theme)
        prefix = ansi.fg_rgb(*color) if color is not None else ""

        sys.stdout.write(ansi.CURSOR_HOME)
        sys.stdout.write(prefix)
        sys.stdout.write("\n".join(frame.lines))
        sys.stdout.write(ansi.RESET)
        sys.stdout.flush()

    def close(self) -> None:
        """Restore terminal state."""

        if self._opened:
            sys.stdout.write(ansi.RESET + ansi.SHOW_CURSOR + "\n")
            sys.stdout.flush()
            self._opened = False
