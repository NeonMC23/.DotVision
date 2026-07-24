from __future__ import annotations

from dotvision.camera.discovery import video_index_from_path


def test_video_index_from_path() -> None:
    assert video_index_from_path("/dev/video0") == 0
    assert video_index_from_path("/dev/video10") == 10
    assert video_index_from_path("/tmp/video0") is None
