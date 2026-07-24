# Configuration

DotVision uses a user configuration file and allows CLI options to override it.

Priority order:

```text
built-in defaults < user config file < CLI options
```

## Default path

On Linux, the default path is usually:

```text
~/.config/dotvision/config.toml
```

DotVision uses `platformdirs`, so the exact path follows platform conventions.

Print it with:

```bash
dotvision config path
```

## Create the config file

```bash
dotvision config init
```

Overwrite an existing config:

```bash
dotvision config init --force
```

## Show effective config

```bash
dotvision config show
```

This prints the effective configuration after merging defaults and the user config.

## Default configuration shape

Conceptual default:

```toml
[capture]
camera = 0
fps = 30
width = 1280
height = 720

[renderer]
name = "ascii"

[renderer.ascii]
width = 180
aspect_ratio = 0.5
charset = "dense"
theme = "green"
invert = false
brightness = 0.0
contrast = 1.0
gamma = 1.0
sharpen = false
dithering = "none"

[virtualcam]
enabled = true
device = "auto"
width = 1280
height = 720
fps = 30

[preview]
fps = 30
```

Note: TOML has no native `null` value. Optional values such as `threshold` are omitted when writing the default config file.

## Capture settings

```toml
[capture]
camera = 0
fps = 30
width = 1280
height = 720
```

- `camera`: numeric camera index, usually matching `/dev/videoN` or OpenCV index;
- `fps`: requested capture FPS;
- `width`: requested capture width in pixels;
- `height`: requested capture height in pixels.

Actual camera settings may differ depending on webcam capabilities and backend behavior.

## Renderer settings

```toml
[renderer]
name = "ascii"
```

Selects the renderer.

Renderer-specific settings live under:

```toml
[renderer.ascii]
```

Future renderers will use similar namespaces:

```toml
[renderer.braille]
[renderer.crt]
[renderer.glitch]
```

## ASCII settings

```toml
[renderer.ascii]
width = 180
aspect_ratio = 0.5
charset = "dense"
theme = "green"
invert = false
brightness = 0.0
contrast = 1.0
gamma = 1.0
sharpen = false
dithering = "none"
```

Planned options:

- `width`: output width in characters;
- `aspect_ratio`: character aspect-ratio correction;
- `charset`: built-in charset name or literal charset;
- `theme`: monochrome or color theme;
- `invert`: reverse luminance mapping;
- `brightness`: brightness adjustment;
- `contrast`: contrast multiplier;
- `gamma`: gamma correction;
- `threshold`: optional binary threshold;
- `sharpen`: enable sharpening;
- `dithering`: `none`, `floyd-steinberg`, or future algorithms.

## Virtual camera settings

```toml
[virtualcam]
enabled = true
device = "auto"
width = 1280
height = 720
fps = 30
```

- `enabled`: whether virtual camera output should be used by default;
- `device`: `auto` or a path such as `/dev/video10`;
- `width`: output frame width in pixels;
- `height`: output frame height in pixels;
- `fps`: output FPS.

## CLI override examples

Override camera:

```bash
dotvision preview --camera 1
```

Override ASCII width:

```bash
dotvision preview --width 120
```

Override renderer:

```bash
dotvision preview --renderer ascii
```
