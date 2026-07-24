from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

import numpy as np

from dotvision.core.frame import TextGridFrame, VideoFrame
from dotvision.core.types import PixelFormat
from dotvision.outputs.null import NullOutput
from dotvision.pipeline.engine import PipelineEngine


@dataclass(slots=True)
class FakeCamera:
    opened: bool = False
    closed: bool = False

    def open(self) -> None:
        self.opened = True

    def read(self) -> VideoFrame:
        return VideoFrame(
            data=np.zeros((2, 2, 3), dtype=np.uint8),
            width=2,
            height=2,
            timestamp=time.time(),
            pixel_format=PixelFormat.RGB,
        )

    def close(self) -> None:
        self.closed = True


class FakeRenderer:
    name = "fake"

    def configure(self, config: dict[str, Any]) -> None:
        pass

    def render(self, frame: VideoFrame) -> TextGridFrame:
        return TextGridFrame.from_lines(["ok"], timestamp=frame.timestamp)

    def close(self) -> None:
        pass


def test_pipeline_runs_fixed_number_of_frames() -> None:
    camera = FakeCamera()
    output = NullOutput()
    engine = PipelineEngine(
        source=camera,
        renderer=FakeRenderer(),
        outputs=[output],
        fps=0,
        max_frames=3,
    )
    engine.run()
    assert output.frames_written == 3
    assert camera.opened is True
    assert camera.closed is True
