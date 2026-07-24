"""Pipeline engine."""

from __future__ import annotations

from dataclasses import dataclass

from dotvision.camera.base import CameraSource
from dotvision.core.clock import FrameClock
from dotvision.outputs.base import OutputSink
from dotvision.renderers.base import Renderer


@dataclass(slots=True)
class PipelineEngine:
    """Orchestrates capture, rendering, and output sinks."""

    source: CameraSource
    renderer: Renderer
    outputs: list[OutputSink]
    fps: int = 30
    max_frames: int | None = None

    def run(self) -> None:
        """Run the pipeline until interrupted or until max_frames is reached."""

        clock = FrameClock(self.fps)
        frames = 0
        self.source.open()
        for output in self.outputs:
            output.open()
        try:
            while self.max_frames is None or frames < self.max_frames:
                frame = self.source.read()
                rendered = self.renderer.render(frame)
                for output in self.outputs:
                    output.write(rendered)
                frames += 1
                clock.wait()
        finally:
            self.renderer.close()
            for output in reversed(self.outputs):
                output.close()
            self.source.close()
