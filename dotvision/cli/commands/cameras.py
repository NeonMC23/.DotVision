"""`dotvision cameras` command."""

from __future__ import annotations

from rich.console import Console
from rich.table import Table

from dotvision.camera.discovery import discover_video_nodes, discover_with_v4l2_ctl

console = Console()


def cameras_command(raw: bool = False) -> None:
    """List discovered webcam/video devices."""

    if raw:
        output = discover_with_v4l2_ctl()
        console.print(output or "v4l2-ctl is not available or returned no devices.")
        return

    devices = discover_video_nodes()
    if not devices:
        console.print("[yellow]No /dev/video* devices were found.[/yellow]")
        return

    table = Table(title="Video devices")
    table.add_column("Index", style="cyan")
    table.add_column("Path")
    table.add_column("Name")
    table.add_column("Backend")
    for device in devices:
        table.add_row(
            "-" if device.index is None else str(device.index),
            device.path,
            device.name or "unknown",
            device.backend,
        )
    console.print(table)
