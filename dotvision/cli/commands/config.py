"""`dotvision config` command group."""

from __future__ import annotations

import json

import typer
from rich.console import Console
from rich.syntax import Syntax

from dotvision.config.loader import load_config, write_default_config
from dotvision.config.paths import config_file
from dotvision.core.errors import ConfigurationError

app = typer.Typer(no_args_is_help=True)
console = Console()


@app.command("path")
def path_command() -> None:
    """Print the user configuration file path."""

    console.print(str(config_file()))


@app.command("show")
def show_command() -> None:
    """Show the effective configuration as JSON."""

    config = load_config()
    console.print(Syntax(json.dumps(config, indent=2), "json", theme="ansi_dark"))


@app.command("init")
def init_command(
    force: bool = typer.Option(False, "--force", help="Overwrite an existing configuration file."),
) -> None:
    """Create a default user configuration file."""

    try:
        path = write_default_config(overwrite=force)
    except ConfigurationError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=1) from exc
    console.print(f"[green]Configuration written:[/green] {path}")
