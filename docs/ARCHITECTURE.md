# Architecture

DotVision is designed as a modular real-time video processing engine.

The main architectural rule is:

```text
The pipeline coordinates components, but does not know their implementation details.
```

## High-level components

```text
CLI
  ↓
Configuration
  ↓
PipelineEngine
  ├── CameraSource
  ├── Renderer
  └── OutputSink(s)
```

The CLI parses user options and builds runtime objects. It should not contain video processing logic.

The configuration system provides defaults, loads user configuration, and allows CLI options to override configuration values.

The pipeline engine manages the lifecycle and real-time loop.

## Core contracts

DotVision is built around four main contracts.

### CameraSource

A camera source produces normalized `VideoFrame` objects.

```text
CameraSource.open()
CameraSource.read() -> VideoFrame
CameraSource.close()
```

Current backend:

- `OpenCVCameraSource`

Future backends:

- GStreamer;
- PipeWire-native;
- V4L2-native;
- video file source;
- network stream source;
- Windows Media Foundation.

### Renderer

A renderer transforms a `VideoFrame` into a `RenderedFrame`.

```text
Renderer.configure(config)
Renderer.render(frame) -> RenderedFrame
Renderer.close()
```

Current renderer module:

- ASCII.

Future renderers:

- Unicode;
- Braille;
- ANSI;
- Pixel Art;
- Sobel;
- Canny;
- CRT;
- VHS;
- Glitch.

### RenderedFrame

A rendered frame is the output of a renderer.

Current frame models:

- `TextGridFrame` for character grids;
- `ImageFrame` for RGB image frames;
- base `RenderedFrame` for shared metadata.

This separation is important because not all renderers produce text.

For example:

- ASCII produces a text grid;
- edge detection may produce an image;
- CRT may produce an image;
- a hybrid renderer may produce text plus colors.

### OutputSink

An output sink consumes rendered frames.

```text
OutputSink.open()
OutputSink.write(frame)
OutputSink.close()
```

Current outputs:

- terminal output;
- null output;
- virtual camera placeholder.

Future outputs:

- virtual camera writer;
- video file writer;
- network stream;
- OBS integration;
- image sequence exporter.

## Directory responsibilities

```text
dotvision/
├── cli/          CLI commands only
├── core/         core models, types, errors, clock
├── camera/       capture sources and discovery
├── pipeline/     real-time orchestration
├── renderers/    renderer protocols, registry, implementations
├── outputs/      output sink protocols and implementations
├── virtualcam/   virtual camera diagnostics and backends
├── config/       user configuration loading and defaults
├── system/       OS/system helper functions
└── utils/        small generic helpers
```

## Dependency direction

Allowed dependency flow:

```text
cli → config
cli → pipeline
cli → camera
cli → renderers
cli → outputs
pipeline → core protocols
camera → core frame models
renderers → core frame models
outputs → core rendered frame models
virtualcam → core image frame models
```

Avoid:

```text
renderer → camera
renderer → CLI
camera → renderer
virtualcam → ASCII renderer internals
pipeline → concrete ASCII implementation details
```

## Why the virtual camera is an output, not a renderer feature

The virtual camera consumes image frames. It should not know whether an image came from:

- ASCII rasterization;
- a CRT shader;
- edge detection;
- a pixel-art renderer;
- a future plugin.

Therefore virtual camera code lives under `virtualcam/` and `outputs/`, not under `renderers/ascii/`.

## Why ASCII output needs an intermediate representation

Terminal ASCII and virtual-camera ASCII are not the same output.

Terminal output can write text and ANSI escape sequences.

Virtual camera output must receive RGB image frames.

Therefore the ASCII renderer should produce a `TextGridFrame`, then output adapters can decide how to consume it:

```text
TextGridFrame
  ├── TerminalOutput writes ANSI text
  └── Rasterizer converts to ImageFrame for VirtualCameraOutput
```

This prevents terminal rendering logic and virtual camera rendering logic from being mixed into the ASCII renderer.

## Extension rule

A feature is architecturally clean if:

- adding a renderer does not require editing `PipelineEngine`;
- adding an output does not require editing renderers;
- adding a capture backend does not require editing outputs;
- CLI code remains a thin orchestration layer.
