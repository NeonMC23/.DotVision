# Linux Virtual Camera

DotVision is Linux-first. The primary virtual camera strategy on Linux is:

```text
DotVision
    ↓
pyvirtualcam backend
    ↓
v4l2loopback device, for example /dev/video10
    ↓
PipeWire / browser / OBS / video conferencing app
```

## Why v4l2loopback

Linux applications commonly discover cameras through V4L2-compatible video devices.

`v4l2loopback` creates a virtual V4L2 video device. Applications see it like a webcam.

PipeWire may be involved in modern desktop environments, but `v4l2loopback` is still the practical way to expose a virtual webcam device to many applications.

## DotVision policy on privileged operations

DotVision does not silently run privileged commands.

It will not silently execute:

```bash
sudo modprobe v4l2loopback
```

Instead, DotVision detects the environment and prints explicit guidance.

This is intentional because:

- loading a kernel module is a system-level action;
- users should understand what is being changed;
- package installation differs by distribution;
- secure systems may require explicit administrator approval.

## Create a virtual camera

Typical command:

```bash
sudo modprobe v4l2loopback devices=1 video_nr=10 card_label="DotVision" exclusive_caps=1
```

Explanation:

- `devices=1`: creates one virtual device;
- `video_nr=10`: creates `/dev/video10`;
- `card_label="DotVision"`: visible camera name;
- `exclusive_caps=1`: improves compatibility with browsers and video-conference applications.

## Verify virtual camera setup

Run:

```bash
dotvision doctor
```

Also useful:

```bash
v4l2-ctl --list-devices
lsmod | grep v4l2loopback
ls -l /dev/video*
```

## Fedora and Nobara

Install tools:

```bash
sudo dnf install v4l-utils
```

Install v4l2loopback, depending on repository setup:

```bash
sudo dnf install v4l2loopback
```

or:

```bash
sudo dnf install akmod-v4l2loopback
```

If the module is unavailable after installation, reboot or rebuild kernel modules according to your distribution's packaging model.

## Arch Linux

```bash
sudo pacman -S v4l-utils v4l2loopback-dkms
```

Then load the module:

```bash
sudo modprobe v4l2loopback devices=1 video_nr=10 card_label="DotVision" exclusive_caps=1
```

## Ubuntu

```bash
sudo apt update
sudo apt install v4l-utils v4l2loopback-dkms v4l2loopback-utils
```

Then load the module:

```bash
sudo modprobe v4l2loopback devices=1 video_nr=10 card_label="DotVision" exclusive_caps=1
```

## How DotVision will write frames

The intended implementation uses `pyvirtualcam` behind a DotVision-specific backend.

DotVision will pass RGB image frames to the backend:

```text
ImageFrame RGB uint8
shape = (height, width, 3)
```

The virtual camera output should not know whether the image came from ASCII, Braille, edge detection, or a future plugin.

## Auto-detection strategy

DotVision should:

1. list `/dev/video*` devices;
2. read device names from sysfs when possible;
3. call `v4l2-ctl --list-devices` when available;
4. identify devices whose names suggest virtual camera behavior;
5. prefer devices named `DotVision` when available;
6. fall back to user-specified device path;
7. print clear errors when no virtual camera can be used.

## Common problems

### Browser does not see the virtual camera

Try loading v4l2loopback with:

```bash
exclusive_caps=1
```

Full command:

```bash
sudo modprobe -r v4l2loopback
sudo modprobe v4l2loopback devices=1 video_nr=10 card_label="DotVision" exclusive_caps=1
```

### Permission denied on `/dev/videoX`

Check group permissions:

```bash
ls -l /dev/video10
```

Your user may need to be in the `video` group depending on distribution rules:

```bash
sudo usermod -aG video "$USER"
```

Log out and back in after changing groups.

### Module not found

Install the package for your distribution and ensure it matches your running kernel.

On DKMS-based setups, kernel headers may be required.
