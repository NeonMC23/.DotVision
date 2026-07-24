"""System command helpers."""

from __future__ import annotations

import shutil
import subprocess


def command_exists(name: str) -> bool:
    """Return whether a command exists in PATH."""

    return shutil.which(name) is not None


def command_output(command: list[str], timeout: float = 3) -> str | None:
    """Return command stdout if it succeeds."""

    try:
        completed = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except (FileNotFoundError, subprocess.SubprocessError):
        return None
    if completed.returncode != 0:
        return None
    return completed.stdout.strip()
