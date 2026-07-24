"""System information helpers."""

from __future__ import annotations

import platform
import sys
from dataclasses import dataclass

from dotvision import __version__
from dotvision.system.commands import command_exists, command_output


@dataclass(slots=True, frozen=True)
class SystemInfo:
    """High-level system information."""

    dotvision_version: str
    python_version: str
    platform: str
    kernel: str
    distribution: str | None
    has_pipewire: bool
    has_v4l2_ctl: bool


def collect_system_info() -> SystemInfo:
    """Collect system details relevant to DotVision."""

    return SystemInfo(
        dotvision_version=__version__,
        python_version=sys.version.split()[0],
        platform=platform.platform(),
        kernel=platform.release(),
        distribution=_distribution_name(),
        has_pipewire=command_exists("pipewire") or command_exists("pw-cli"),
        has_v4l2_ctl=command_exists("v4l2-ctl"),
    )


def _distribution_name() -> str | None:
    output = command_output(["bash", "-lc", ". /etc/os-release 2>/dev/null && echo ${PRETTY_NAME:-$NAME}"])
    return output or None
