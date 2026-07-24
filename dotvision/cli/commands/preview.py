"""`dotvision preview` command."""

from __future__ import annotations

import logging

import typer
from rich.console import Console

from dotvision.camera.opencv_capture import OpenCVCameraSource
from dotvision.cli.options import log_mode_from_flags
from dotvision.config.loader import load_config
from dotvision.core.errors import DotVisionError
from dotvision.outputs.terminal import TerminalOutput
from dotvision.pipeline.engine import PipelineEngine
from dotvision.renderers import registry
from dotvision.utils.logging import configure_logging

console = Console()
logger = logging.getLogger(__name__)


def preview_command(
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
    max_frames: int | None = typer.Option(None, "--max-frames", help="Stop after N frames."),
    verbose: bool = typer.Option(False, "--verbose", help="Enable verbose logs."),
    debug: bool = typer.Option(False, "--debug", help="Enable debug logs."),
    quiet: bool = typer.Option(False, "--quiet", help="Only show errors."),
) -> None:
    """Preview a rendered camera stream in the terminal."""

    configure_logging(log_mode_from_flags(verbose, debug, quiet))
    config = load_config()
    renderer_config = dict(config.get("renderer", {}).get("ascii", {}))
    renderer_config.update(
        {
            "width": width,
            "charset": charset,
            "theme": theme,
            "aspect_ratio": aspect_ratio,
            "invert": invert,
            "brightness": brightness,
            "contrast": contrast,
            "gamma": gamma,
            "threshold": threshold,
            "sharpen": sharpen,
            "dithering": dithering,
        }
    )

    try:
        renderer_instance = registry.create(renderer)
        renderer_instance.configure(renderer_config)
        engine = PipelineEngine(
            source=OpenCVCameraSource(camera=camera, fps=fps),
            renderer=renderer_instance,
            outputs=[TerminalOutput()],
            fps=fps,
            max_frames=max_frames,
        )
        engine.run()
    except KeyboardInterrupt:
        console.print("\n[yellow]Preview stopped.[/yellow]")
    except DotVisionError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=1) from exc
