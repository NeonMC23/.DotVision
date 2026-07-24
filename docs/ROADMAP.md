# Development Roadmap

DotVision is intentionally developed in coherent phases.

## Phase 0: Foundation

Status: mostly implemented.

Goals:

- package layout;
- Typer CLI;
- Rich terminal output;
- config paths and defaults;
- core frame models;
- camera source protocol;
- renderer protocol;
- output sink protocol;
- renderer registry;
- initial pipeline engine;
- Linux diagnostics;
- scripts;
- tests.

## Phase 1: Real ASCII renderer

Status: initial implementation complete. Further optimization and color work remains.

Goals:

- RGB to grayscale conversion;
- resize to character grid;
- aspect-ratio correction;
- luminance normalization;
- charset mapping;
- invert option;
- brightness option;
- contrast option;
- gamma option;
- threshold option;
- test coverage for mapping behavior.

Expected command:

```bash
dotvision preview --renderer ascii --width 180 --charset dense --theme green
```

## Phase 2: Terminal preview quality

Status: partially implemented. Basic no-scroll ANSI output and monochrome themes exist.

Goals:

- stable no-scroll ANSI rendering;
- terminal size awareness;
- cursor restoration on errors;
- monochrome themes;
- optional truecolor foreground mode;
- lower-output-overhead frame writing.

## Phase 3: ASCII enhancements

Goals:

- Floyd-Steinberg dithering;
- sharpening;
- custom charset file loading;
- color average per character cell;
- renderer quality/performance presets.

## Phase 4: Rasterization

Goals:

- convert `TextGridFrame` to `ImageFrame`;
- choose font backend;
- support output resolution independent from ASCII grid size;
- support monochrome and color modes;
- benchmark rasterization cost.

Potential backends:

- Pillow for initial rasterization;
- OpenCV text drawing for simple rasterization;
- future GPU/text atlas renderer.

## Phase 5: Virtual camera output

Goals:

- complete `VirtualCameraOutput`;
- integrate `PyVirtualCamBackend`;
- auto-detect v4l2loopback devices;
- allow explicit `/dev/videoX` selection;
- publish RGB frames at target FPS;
- print actionable errors.

Expected command:

```bash
dotvision start --camera 0 --renderer ascii --width 180 --virtualcam auto
```

## Phase 6: Benchmarking and metrics

Goals:

- per-stage timing;
- average, p95, and p99 latency;
- dropped frame count;
- output FPS;
- capture FPS;
- renderer FPS;
- optional CPU and memory reporting.

## Phase 7: Additional renderers

Initial candidates:

- Braille;
- Unicode blocks;
- Sobel;
- Canny;
- Pixel Art;
- CRT;
- VHS;
- Glitch.

Architecture success criterion:

```text
Adding a renderer should not require modifying PipelineEngine.
```

## Phase 8: Plugin system

Goals:

- external renderer discovery;
- Python entry point based plugins;
- plugin metadata;
- plugin config namespace;
- safe error isolation.

## Phase 9: Windows support

Goals:

- isolated Windows capture backend;
- isolated Windows virtual camera strategy;
- no Windows-specific API in the core pipeline;
- keep Linux behavior first-class.
