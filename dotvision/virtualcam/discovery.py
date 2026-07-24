"""Linux virtual camera discovery helpers."""

from __future__ import annotations

from dotvision.camera.discovery import discover_video_nodes
from dotvision.camera.models import CameraDevice


VIRTUAL_NAME_MARKERS = ("v4l2loopback", "dummy", "virtual", "dotvision")


def discover_virtual_cameras() -> list[CameraDevice]:
    """Return video nodes that look like virtual camera devices."""

    virtual_devices: list[CameraDevice] = []
    for device in discover_video_nodes():
        name = (device.name or "").lower()
        if any(marker in name for marker in VIRTUAL_NAME_MARKERS):
            virtual_devices.append(device)
    return virtual_devices
