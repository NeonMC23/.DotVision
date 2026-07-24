# DotVision Documentation

This directory contains the project documentation for DotVision.

DotVision is not designed as a single-purpose ASCII webcam script. It is designed as a modular real-time video processing engine where ASCII is only the first renderer.

## Reading order

For users:

1. [Installation](INSTALLATION.md)
2. [CLI Reference](CLI.md)
3. [Configuration](CONFIGURATION.md)
4. [Linux Virtual Camera](VIRTUAL_CAMERA_LINUX.md)
5. [Troubleshooting](TROUBLESHOOTING.md)

For contributors:

1. [Architecture](ARCHITECTURE.md)
2. [Video Pipeline](PIPELINE.md)
3. [Renderer System](RENDERERS.md)
4. [Development Guide](DEVELOPMENT.md)
5. [Development Roadmap](ROADMAP.md)

## Core idea

DotVision is built around four stable contracts:

```text
CameraSource → Renderer → RenderedFrame → OutputSink
```

The pipeline engine orchestrates those contracts without knowing whether the capture source is OpenCV, PipeWire, GStreamer, a video file, or a future Windows backend.

The renderer does not know whether its output will be displayed in the terminal, rasterized into an RGB image, sent to a virtual camera, streamed over the network, or written to a file.

## Current implementation phase

DotVision is currently in the foundation phase:

- project packaging exists;
- CLI exists;
- configuration exists;
- core interfaces exist;
- Linux diagnostics exist;
- the first renderer module exists;
- the first real ASCII renderer is implemented. The next major steps are terminal color quality, text rasterization, and virtual camera output.
