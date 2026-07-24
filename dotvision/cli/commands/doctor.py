"""`dotvision doctor` command."""

from __future__ import annotations

from rich.console import Console
from rich.table import Table

from dotvision.camera.discovery import discover_video_nodes
from dotvision.virtualcam.diagnostics import run_virtualcam_diagnostics, suggested_modprobe_command

console = Console()


def _status(value: bool) -> str:
    return "[green]OK[/green]" if value else "[yellow]MISSING[/yellow]"


def doctor_command() -> None:
    """Run environment checks and print actionable Linux guidance."""

    cameras = discover_video_nodes()
    virtualcam = run_virtualcam_diagnostics()

    table = Table(title="DotVision doctor")
    table.add_column("Check", style="cyan")
    table.add_column("Status")
    table.add_column("Details")
    table.add_row("Video devices", _status(bool(cameras)), f"{len(cameras)} /dev/video* node(s)")
    table.add_row("v4l2-ctl", _status(virtualcam.has_v4l2_ctl), "from v4l-utils")
    table.add_row("modinfo", _status(virtualcam.has_modinfo), "needed to inspect kernel modules")
    table.add_row(
        "v4l2loopback available",
        _status(virtualcam.v4l2loopback_available),
        "kernel module installed",
    )
    table.add_row(
        "v4l2loopback loaded",
        _status(virtualcam.v4l2loopback_loaded),
        "module currently active",
    )
    table.add_row(
        "Virtual camera devices",
        _status(bool(virtualcam.virtual_devices)),
        ", ".join(virtualcam.virtual_devices) or "none detected",
    )
    console.print(table)

    if not virtualcam.virtual_devices:
        console.print("\n[yellow]No virtual camera was detected.[/yellow]")
        console.print("Create one explicitly with:")
        console.print(f"  [bold]{suggested_modprobe_command()}[/bold]")
        console.print("\nDotVision will not run sudo commands silently.")
