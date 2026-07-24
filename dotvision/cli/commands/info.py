"""`dotvision info` command."""

from __future__ import annotations

import typer
from rich.console import Console
from rich.table import Table

from dotvision.system.info import collect_system_info

console = Console()


def info_command() -> None:
    """Show system and DotVision information."""

    info = collect_system_info()
    table = Table(title="DotVision system information")
    table.add_column("Item", style="cyan")
    table.add_column("Value", style="white")
    table.add_row("DotVision", info.dotvision_version)
    table.add_row("Python", info.python_version)
    table.add_row("Platform", info.platform)
    table.add_row("Kernel", info.kernel)
    table.add_row("Distribution", info.distribution or "unknown")
    table.add_row("PipeWire tools", "yes" if info.has_pipewire else "no")
    table.add_row("v4l2-ctl", "yes" if info.has_v4l2_ctl else "no")
    console.print(table)
