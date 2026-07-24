# Installation

DotVision is a Python project packaged as a normal command-line application. Users should run `dotvision`, not `python main.py`.

## Requirements

Minimum requirements:

- Python 3.11 or newer;
- Linux for the first supported platform;
- a webcam exposed as a video device;
- a terminal with ANSI escape support;
- optional: `v4l2loopback` for virtual camera output.

Recommended development tools:

- `uv`;
- `git`;
- `v4l-utils`;
- `pytest`;
- `ruff`.

## Install with uv for development

```bash
git clone https://github.com/dotvision/dotvision.git
cd dotvision
uv sync --all-extras --dev
uv run dotvision --help
```

During development, run commands with:

```bash
uv run dotvision info
uv run dotvision cameras
uv run dotvision doctor
```

## Install with pip for development

```bash
git clone https://github.com/dotvision/dotvision.git
cd dotvision
python -m pip install -e .[dev,virtualcam]
dotvision --help
```

## User installation target

The intended user-facing installation methods are:

```bash
pip install dotvision
```

or:

```bash
uv tool install dotvision
```

DotVision is not published yet during early development, so local editable installation is currently expected.

## Fedora and Nobara dependencies

For camera discovery helpers and virtual camera setup:

```bash
sudo dnf install v4l-utils
```

For `v4l2loopback`, package names vary depending on repositories and kernel setup:

```bash
sudo dnf install v4l2loopback
```

or:

```bash
sudo dnf install akmod-v4l2loopback
```

After installation, reboot if the kernel module is not immediately available.

## Arch dependencies

```bash
sudo pacman -S v4l-utils v4l2loopback-dkms
```

Depending on the kernel and repository setup, `v4l2loopback` may also be available as a non-DKMS package.

## Ubuntu dependencies

```bash
sudo apt update
sudo apt install v4l-utils v4l2loopback-dkms v4l2loopback-utils
```

## Verify installation

```bash
dotvision --version
dotvision info
dotvision cameras
dotvision doctor
```

If installed through `uv sync`, use:

```bash
uv run dotvision --version
```

## Development scripts

DotVision includes helper scripts under `scripts/`:

```text
scripts/install.sh
scripts/uninstall.sh
scripts/run.sh
scripts/dev.sh
scripts/build.sh
```

These scripts are convenience wrappers. They do not replace the Python package installation flow.

Examples:

```bash
./scripts/dev.sh
./scripts/run.sh info
./scripts/build.sh
```
