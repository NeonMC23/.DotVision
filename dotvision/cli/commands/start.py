"""`dotvision start` command."""

from __future__ import annotations

import typer
from rich.console import Console

from dotvision.cli.commands.preview import preview_command
from dotvision.virtualcam.diagnostics import suggested_modprobe_command

console = Console()


def start_command(
    camera: int = typer.Option(0, "--camera", "-c", help="Camera index to open."),
    fps: int = typer.Option(30, "--fps", help="Target frames per second."),
    renderer: str = typer.Option("ascii", "--renderer", help="Renderer name."),
    width: int = typer.Option(180, "--width", help="Renderer width in characters."),
    charset: str = typer.Option("dense", "--charset", help="Built-in name or literal charset."),
    theme: str = typer.Option("green", "--theme", help="Renderer theme."),
    aspect_ratio: float = typer.Option(0.5, "--aspect-ratio", help="Character aspect-ratio correction."),
    invert: bool = typer.Option(False, "--invert", help="Invert luminance before mapping to characters."),
    brightness: float = typer.Option(0.0, "--brightness", help="Brightness offset in the -255..255 range."),
    contrast: float = typer.Option(1.0, "--contrast", help="Contrast multiplier."),
    gamma: float = typer.Option(1.0, "--gamma", help="Gamma correction value, must be greater than zero."),
    threshold: int | None = typer.Option(None, "--threshold", help="Optional binary threshold from 0 to 255."),
    sharpen: bool = typer.Option(False, "--sharpen", help="Enable a small sharpening filter."),
    dithering: str = typer.Option("none", "--dithering", help="Dithering algorithm: none or floyd-steinberg."),
    preview: bool = typer.Option(False, "--preview", help="Use terminal preview while virtualcam is pending."),
) -> None:
    """Start the DotVision pipeline.

    Virtual camera output is the target behavior for this command. During the
    foundation phase, use --preview to run the terminal pipeline; otherwise the
    command prints the current Linux virtual camera guidance.
    """

    if preview:
        preview_command(
            camera=camera,
            fps=fps,
            renderer=renderer,
            width=width,
            charset=charset,
            theme=theme,
            aspect_ratio=aspect_ratio,
            invert=invert,
            brightness=brightness,
            contrast=contrast,
            gamma=gamma,
            threshold=threshold,
            sharpen=sharpen,
            dithering=dithering,
            max_frames=None,
            verbose=False,
            debug=False,
            quiet=False,
        )
        return

    console.print("[yellow]Virtual camera output is not implemented yet.[/yellow]")
    console.print("The CLI command is reserved and the Linux diagnostics are already available.")
    console.print("Prepare a v4l2loopback camera with:")
    console.print(f"  [bold]{suggested_modprobe_command()}[/bold]")
    console.print("For now, run: [bold]dotvision start --preview[/bold]")
