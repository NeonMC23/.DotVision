# CLI Reference

DotVision is a CLI-only application. It does not provide and will not require a graphical interface.

The root command is:

```bash
dotvision
```

## Global commands

### Help

```bash
dotvision --help
```

Shows the main command help and available subcommands.

### Version

```bash
dotvision --version
```

Prints the installed DotVision version.

## `dotvision info`

```bash
dotvision info
```

Displays high-level system information relevant to DotVision:

- DotVision version;
- Python version;
- platform string;
- kernel version;
- distribution name when available;
- PipeWire tool availability;
- `v4l2-ctl` availability.

This command does not open the webcam.

## `dotvision cameras`

```bash
dotvision cameras
```

Lists Linux video nodes discovered under `/dev/video*`.

Optional raw output through `v4l2-ctl`:

```bash
dotvision cameras --raw
```

This command is intentionally conservative. It can list video devices even before the capture backend is fully exercised.

## `dotvision doctor`

```bash
dotvision doctor
```

Runs environment diagnostics and prints actionable guidance.

It checks:

- video device presence;
- `v4l2-ctl` availability;
- `modinfo` availability;
- whether `v4l2loopback` appears installed;
- whether `v4l2loopback` is currently loaded;
- whether a virtual camera-like video node is detected.

If no virtual camera is found, it suggests a manual command such as:

```bash
sudo modprobe v4l2loopback devices=1 video_nr=10 card_label="DotVision" exclusive_caps=1
```

DotVision does not silently execute privileged commands.

## `dotvision config`

Configuration is a command group.

### Show config path

```bash
dotvision config path
```

Prints the default user configuration path.

On Linux this is usually:

```text
~/.config/dotvision/config.toml
```

### Initialize config

```bash
dotvision config init
```

Writes the default configuration file.

If the file already exists:

```bash
dotvision config init --force
```

### Show effective config

```bash
dotvision config show
```

Shows the effective configuration as JSON after loading defaults and the user configuration file.

## `dotvision preview`

```bash
dotvision preview \
  --camera 0 \
  --fps 30 \
  --renderer ascii \
  --width 180 \
  --charset dense \
  --theme green
```

Useful ASCII options:

```bash
dotvision preview \
  --width 160 \
  --aspect-ratio 0.5 \
  --charset dense \
  --theme green \
  --brightness 10 \
  --contrast 1.2 \
  --gamma 1.0 \
  --threshold 128 \
  --invert \
  --sharpen \
  --dithering floyd-steinberg
```

Intended behavior:

- open a webcam;
- render frames with the selected renderer;
- display the result in the terminal without scrolling.

Current status:

- command exists;
- pipeline is wired;
- OpenCV capture backend exists;
- terminal output sink exists;
- ASCII renderer performs real frame-to-character conversion;
- monochrome terminal themes are supported.

Useful option during development:

```bash
dotvision preview --max-frames 10
```

## `dotvision start`

```bash
dotvision start \
  --camera 0 \
  --fps 30 \
  --renderer ascii \
  --width 180 \
  --charset dense \
  --theme green
```

Intended behavior:

- start the full pipeline;
- render video frames;
- publish the result to a virtual camera;
- optionally also display a terminal preview.

Current status:

- command exists;
- terminal preview can be used with `--preview`;
- virtual camera diagnostics exist;
- live virtual camera output is not yet complete.

During the foundation phase, use:

```bash
dotvision start --preview
```

This routes to the terminal preview pipeline.

## `dotvision benchmark`

```bash
dotvision benchmark --frames 300 --renderer ascii --width 180
```

Runs capture and rendering with a null output sink. It is intended to measure pipeline throughput without terminal output overhead.

Current metrics:

- processed frames;
- elapsed time;
- average FPS.

Future metrics:

- capture time;
- renderer time;
- output time;
- latency percentiles;
- dropped frames;
- CPU usage;
- memory use.
