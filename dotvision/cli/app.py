"""DotVision command line application."""

from __future__ import annotations

import typer
from rich.console import Console

from dotvision import __version__
from dotvision.cli.commands import benchmark, cameras, config, doctor, info, preview, start

console = Console()
app = typer.Typer(
    name="dotvision",
    help="Realtime video-to-character rendering engine with virtual camera output.",
    no_args_is_help=True,
    rich_markup_mode="rich",
)

app.add_typer(config.app, name="config", help="Manage user configuration.")
app.command(name="info")(info.info_command)
app.command(name="cameras")(cameras.cameras_command)
app.command(name="doctor")(doctor.doctor_command)
app.command(name="preview")(preview.preview_command)
app.command(name="start")(start.start_command)
app.command(name="benchmark")(benchmark.benchmark_command)


def version_callback(value: bool) -> None:
    """Print version and exit."""

    if value:
        console.print(f"DotVision {__version__}")
        raise typer.Exit


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        callback=version_callback,
        is_eager=True,
        help="Show DotVision version and exit.",
    ),
) -> None:
    """DotVision CLI entry point."""
