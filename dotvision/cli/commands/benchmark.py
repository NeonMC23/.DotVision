"""`dotvision benchmark` command."""

from __future__ import annotations

import time

import typer
from rich.console import Console
from rich.table import Table

from dotvision.camera.opencv_capture import OpenCVCameraSource
from dotvision.core.errors import DotVisionError
from dotvision.outputs.null import NullOutput
from dotvision.pipeline.engine import PipelineEngine
from dotvision.pipeline.metrics import BenchmarkResult
from dotvision.renderers import registry

console = Console()


def benchmark_command(
    frames: int = typer.Option(120, "--frames", help="Number of frames to process."),
    camera: int = typer.Option(0, "--camera", help="Camera index to open."),
    fps: int = typer.Option(0, "--fps", help="FPS limiter, 0 disables limiting."),
    renderer: str = typer.Option("ascii", "--renderer", help="Renderer name."),
    width: int = typer.Option(180, "--width", help="Renderer width in characters."),
) -> None:
    """Run a basic capture-render benchmark with a null output."""

    try:
        renderer_instance = registry.create(renderer)
        renderer_instance.configure({"width": width, "charset": "dense", "theme": "green"})
        output = NullOutput()
        engine = PipelineEngine(
            source=OpenCVCameraSource(camera=camera, fps=max(fps, 30)),
            renderer=renderer_instance,
            outputs=[output],
            fps=fps,
            max_frames=frames,
        )
        start = time.perf_counter()
        engine.run()
        result = BenchmarkResult(frames=output.frames_written, elapsed_seconds=time.perf_counter() - start)
    except DotVisionError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=1) from exc

    table = Table(title="Benchmark result")
    table.add_column("Metric", style="cyan")
    table.add_column("Value")
    table.add_row("Frames", str(result.frames))
    table.add_row("Elapsed", f"{result.elapsed_seconds:.3f}s")
    table.add_row("FPS", f"{result.fps:.2f}")
    console.print(table)
