# Renderer System

Renderers are independent modules that transform normalized video frames into rendered frames.

The renderer system must make it easy to add new visual engines without modifying the core pipeline.

## Renderer contract

A renderer implements:

```python
class Renderer(Protocol):
    name: str

    def configure(self, config: dict[str, Any]) -> None: ...
    def render(self, frame: VideoFrame) -> RenderedFrame: ...
    def close(self) -> None: ...
```

## Renderer registry

DotVision uses a registry:

```text
renderers.registry.RendererRegistry
```

A renderer is registered under a name:

```python
registry.register("ascii", AsciiRenderer)
```

The CLI can then instantiate it without importing concrete renderer internals directly:

```python
renderer = registry.create("ascii")
```

## ASCII renderer goals

The ASCII renderer provides an initial implementation of:

- configurable character width;
- character aspect-ratio correction;
- built-in charsets;
- custom literal charsets;
- brightness adjustment;
- contrast adjustment;
- gamma correction;
- inversion;
- thresholding;
- sharpening;
- Floyd-Steinberg dithering;
- monochrome themes.

Still planned:

- truecolor mode using average block color;
- charset file loading;
- renderer presets;
- more optimized dithering variants.

## Built-in charsets

Current built-ins:

```text
classic = " .:-=+*#%@"
dense   = "@%#*+=-:. "
blocks  = "█▓▒░ "
minimal = " #"
```

Important detail:

- some charsets are ordered from dark to bright;
- some charsets are ordered from dense to sparse;
- the renderer must normalize mapping behavior clearly.

DotVision stores ordering metadata for built-in charsets so both sparse-to-dense and dense-to-sparse notations can map luminance correctly.

## ASCII algorithm

Input:

```text
VideoFrame RGB uint8
```

Processing:

```text
RGB frame
    ↓
resize to target character grid dimensions
    ↓
convert to grayscale
    ↓
brightness / contrast correction
    ↓
gamma correction
    ↓
optional sharpening
    ↓
optional thresholding
    ↓
optional dithering
    ↓
luminance-to-character mapping
    ↓
TextGridFrame
```

## Character aspect ratio

Terminal characters are not square. A character cell is usually taller than it is wide.

If a camera frame is resized directly to `ascii_width × proportional_height`, the output looks vertically stretched.

DotVision will apply a ratio correction:

```text
ascii_height = input_height / input_width * ascii_width * correction_factor
```

The correction factor should be configurable.

A typical initial value is around:

```text
0.45 to 0.55
```

The final default will be chosen after testing in common terminals.

## Themes

Initial monochrome themes:

```text
black
white
green
amber
gray
```

Future color modes:

```text
color        foreground color from average source block
color-bg     foreground and background colors
ansi-256     approximate to 256-color terminal palette
truecolor    24-bit ANSI escape sequences
```

## Output compatibility

A renderer should not render directly to a terminal.

Instead:

```text
AsciiRenderer → TextGridFrame
TerminalOutput → ANSI text
Rasterizer → ImageFrame
VirtualCameraOutput → virtual camera
```

## Adding a new renderer

A new renderer should live under:

```text
dotvision/renderers/<name>/
```

Minimum files:

```text
renderer.py
config.py       optional
README.md       optional later
```

Steps:

1. implement `Renderer` protocol;
2. return an appropriate `RenderedFrame` subtype;
3. register it in the renderer registry;
4. add tests;
5. document CLI options if exposed.

The pipeline engine should not need to change.
