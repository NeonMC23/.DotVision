"""Camera discovery helpers."""

from __future__ import annotations

import glob
import re
import subprocess
from pathlib import Path

from dotvision.camera.models import CameraDevice

_VIDEO_RE = re.compile(r"/dev/video(?P<index>\d+)$")


def video_index_from_path(path: str) -> int | None:
    """Return the numeric video index from a `/dev/videoN` path."""

    match = _VIDEO_RE.match(path)
    if not match:
        return None
    return int(match.group("index"))


def discover_video_nodes() -> list[CameraDevice]:
    """Discover Linux video nodes without opening them."""

    devices: list[CameraDevice] = []
    for path in sorted(glob.glob("/dev/video*")):
        index = video_index_from_path(path)
        name = _read_sysfs_name(path)
        devices.append(CameraDevice(index=index, path=path, name=name, backend="v4l2", available=True))
    return devices


def _read_sysfs_name(device_path: str) -> str | None:
    index = video_index_from_path(device_path)
    if index is None:
        return None
    name_path = Path(f"/sys/class/video4linux/video{index}/name")
    if not name_path.exists():
        return None
    try:
        return name_path.read_text(encoding="utf-8").strip()
    except OSError:
        return None


def discover_with_v4l2_ctl() -> str | None:
    """Return raw `v4l2-ctl --list-devices` output if available."""

    try:
        completed = subprocess.run(
            ["v4l2-ctl", "--list-devices"],
            check=False,
            capture_output=True,
            text=True,
            timeout=3,
        )
    except (FileNotFoundError, subprocess.SubprocessError):
        return None
    if completed.returncode != 0:
        return None
    return completed.stdout.strip()
