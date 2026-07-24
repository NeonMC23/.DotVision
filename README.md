# DotVision

DotVision is a Linux-first, CLI-only, real-time video processing engine that transforms webcam frames into character-based renderings and publishes the result to terminal previews, virtual cameras, and future output targets.

The first renderer is ASCII. The architecture is intentionally renderer-agnostic and output-agnostic so future engines such as Braille, Unicode blocks, ANSI color, edge detection, CRT, VHS, glitch, and pixel-art effects can be added without rewriting the core pipeline.

```text
Capture Source
    ↓
Frame Pipeline
    ↓
Renderer
    ↓
Rendered Frame
    ↓
Output Sink(s)
    ├── Terminal preview
    ├── Virtual camera
    ├── Null benchmark sink
    └── Future sinks: network, file export, OBS integration
```

## Current status

DotVision is in early foundation development.

Implemented now:

- modern Python package layout using `pyproject.toml`;
- installable `dotvision` command through Python package entry points;
- Typer-based CLI skeleton;
- Rich-based terminal output and logging foundation;
- XDG-compatible configuration paths;
- TOML configuration loading and default config generation;
- core frame models and protocols;
- camera discovery helpers for Linux `/dev/video*` devices;
- OpenCV capture backend abstraction;
- renderer registry;
- initial ASCII renderer module structure;
- first real ASCII frame conversion;
- grayscale luminance mapping;
- resize and character aspect-ratio correction;
- brightness, contrast, gamma, invert, threshold, sharpening, and Floyd-Steinberg options;
- output sink abstraction;
- terminal output sink;
- null output sink for benchmarks;
- Linux virtual camera diagnostics for `v4l2loopback`;
- development scripts;
- unit tests for configuration, renderer registry, discovery helpers, and pipeline execution.

Not fully implemented yet:

- full ANSI per-character color rendering;
- text rasterization to RGB image frames;
- live virtual camera writer;
- GPU acceleration;
- plugin loading.

The project is being built progressively to avoid locking the architecture into a prototype design.

## Documentation

The complete project documentation lives in [`docs/`](docs/README.md):

- [Installation](docs/INSTALLATION.md)
- [CLI Reference](docs/CLI.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Video Pipeline](docs/PIPELINE.md)
- [Renderer System](docs/RENDERERS.md)
- [Linux Virtual Camera](docs/VIRTUAL_CAMERA_LINUX.md)
- [Configuration](docs/CONFIGURATION.md)
- [Development Guide](docs/DEVELOPMENT.md)
- [Development Roadmap](docs/ROADMAP.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)

## Quick start for development

With `uv`:

```bash
uv sync --all-extras --dev
uv run dotvision --help
```

With pip:

```bash
python -m pip install -e .[dev,virtualcam]
dotvision --help
```

## Basic commands

```bash
dotvision --help
dotvision --version
dotvision info
dotvision cameras
dotvision doctor
dotvision config path
dotvision config init
dotvision config show
```

During the foundation phase, terminal preview and virtual camera commands exist as stable command targets, but the full ASCII renderer and virtual camera output are still under active development.

## Design goals

- Linux first.
- Fedora, Nobara, Arch, and Ubuntu as priority distributions.
- Windows support later, isolated behind platform-specific backends.
- No graphical interface.
- Clean CLI UX.
- Capture independent from rendering.
- Rendering independent from output sinks.
- Virtual camera independent from renderers.
- Strong modularity.
- Low coupling and high cohesion.
- Typed Python code.
- Testable architecture.
- Open source maintainability over prototype speed.

## License

DotVision is licensed under GPL-3.0-or-later. See [LICENSE](LICENSE).
