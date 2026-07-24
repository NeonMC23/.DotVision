"""Diagnostics for Linux virtual camera support."""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass

from dotvision.virtualcam.discovery import discover_virtual_cameras


@dataclass(slots=True, frozen=True)
class VirtualCameraDiagnostics:
    """Virtual camera diagnostic status."""

    has_v4l2_ctl: bool
    has_modinfo: bool
    v4l2loopback_available: bool
    v4l2loopback_loaded: bool
    virtual_devices: tuple[str, ...]


def run_virtualcam_diagnostics() -> VirtualCameraDiagnostics:
    """Collect Linux virtual camera diagnostics."""

    has_v4l2_ctl = shutil.which("v4l2-ctl") is not None
    has_modinfo = shutil.which("modinfo") is not None
    available = _command_success(["modinfo", "v4l2loopback"]) if has_modinfo else False
    loaded = _is_module_loaded("v4l2loopback")
    virtual_devices = tuple(device.path for device in discover_virtual_cameras())
    return VirtualCameraDiagnostics(
        has_v4l2_ctl=has_v4l2_ctl,
        has_modinfo=has_modinfo,
        v4l2loopback_available=available,
        v4l2loopback_loaded=loaded,
        virtual_devices=virtual_devices,
    )


def _command_success(command: list[str]) -> bool:
    try:
        completed = subprocess.run(command, check=False, capture_output=True, timeout=3)
    except (FileNotFoundError, subprocess.SubprocessError):
        return False
    return completed.returncode == 0


def _is_module_loaded(module: str) -> bool:
    try:
        with open("/proc/modules", encoding="utf-8") as handle:
            return any(line.startswith(module + " ") for line in handle)
    except OSError:
        return False


def suggested_modprobe_command(video_nr: int = 10) -> str:
    """Return a safe, explicit v4l2loopback creation command."""

    return (
        "sudo modprobe v4l2loopback devices=1 "
        f"video_nr={video_nr} card_label=\"DotVision\" exclusive_caps=1"
    )
