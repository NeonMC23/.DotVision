# Troubleshooting

## `dotvision` command not found

If using `uv sync`, run:

```bash
uv run dotvision --help
```

If using pip editable install:

```bash
python -m pip install -e .[dev,virtualcam]
```

Then verify:

```bash
dotvision --version
```

## No camera found

Run:

```bash
dotvision cameras
ls -l /dev/video*
```

If no `/dev/video*` devices exist:

- check that the webcam is connected;
- check BIOS/firmware privacy settings;
- check laptop privacy switches;
- check whether another tool can see the camera.

## `v4l2-ctl` missing

Install `v4l-utils`.

Fedora/Nobara:

```bash
sudo dnf install v4l-utils
```

Arch:

```bash
sudo pacman -S v4l-utils
```

Ubuntu:

```bash
sudo apt install v4l-utils
```

## No virtual camera found

Run:

```bash
dotvision doctor
```

Create a virtual camera manually:

```bash
sudo modprobe v4l2loopback devices=1 video_nr=10 card_label="DotVision" exclusive_caps=1
```

Then verify:

```bash
v4l2-ctl --list-devices
```

## `v4l2loopback` module not found

Install the package for your distribution.

Fedora/Nobara:

```bash
sudo dnf install v4l2loopback
```

or:

```bash
sudo dnf install akmod-v4l2loopback
```

Arch:

```bash
sudo pacman -S v4l2loopback-dkms
```

Ubuntu:

```bash
sudo apt install v4l2loopback-dkms v4l2loopback-utils
```

You may need matching kernel headers and a reboot.

## Permission denied on `/dev/videoX`

Check permissions:

```bash
ls -l /dev/video0 /dev/video10
```

Depending on distribution, adding the user to the video group may help:

```bash
sudo usermod -aG video "$USER"
```

Log out and back in afterward.

## Terminal output scrolls or looks broken

The terminal preview system uses ANSI escape sequences.

Use a modern terminal emulator and ensure the terminal supports ANSI escape codes.

Future versions will improve:

- alternate screen support;
- terminal size handling;
- frame diffing;
- better cleanup after crashes.

## Preview is slow

Terminal rendering can be slower than image processing.

Try:

```bash
dotvision preview --width 100 --fps 15
```

Future versions will add better performance controls and benchmark details.
