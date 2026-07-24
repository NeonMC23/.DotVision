"""Default configuration values."""

from __future__ import annotations

DEFAULT_CONFIG: dict[str, object] = {
    "capture": {
        "camera": 0,
        "fps": 30,
        "width": 1280,
        "height": 720,
    },
    "renderer": {
        "name": "ascii",
        "ascii": {
            "width": 180,
            "aspect_ratio": 0.5,
            "charset": "dense",
            "theme": "green",
            "invert": False,
            "brightness": 0.0,
            "contrast": 1.0,
            "gamma": 1.0,
            "threshold": None,
            "sharpen": False,
            "dithering": "none",
        },
    },
    "virtualcam": {
        "enabled": True,
        "device": "auto",
        "width": 1280,
        "height": 720,
        "fps": 30,
    },
    "preview": {
        "fps": 30,
    },
}
