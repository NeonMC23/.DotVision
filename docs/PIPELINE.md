# Video Pipeline

DotVision's pipeline is a real-time loop that connects independent components.

## Minimal pipeline

```text
CameraSource
    ↓
VideoFrame
    ↓
Renderer
    ↓
RenderedFrame
    ↓
OutputSink
```

## Current `PipelineEngine`

The current engine performs this lifecycle:

1. open the camera source;
2. open all output sinks;
3. read a frame;
4. render the frame;
5. write the rendered frame to every output sink;
6. wait according to the target FPS;
7. repeat until interrupted or `max_frames` is reached;
8. close renderer, outputs, and source in a `finally` block.

Conceptually:

```python
source.open()
for output in outputs:
    output.open()
try:
    while running:
        frame = source.read()
        rendered = renderer.render(frame)
        for output in outputs:
            output.write(rendered)
        clock.wait()
finally:
    renderer.close()
    for output in reversed(outputs):
        output.close()
    source.close()
```

## Frame normalization

The preferred internal video frame format is:

```text
RGB uint8 NumPy array
shape = (height, width, 3)
```

OpenCV captures frames as BGR by default. The OpenCV backend converts to RGB before emitting `VideoFrame`.

This prevents renderers from depending on OpenCV-specific color conventions.

## Timing model

The initial timing model uses a simple FPS limiter:

```text
target_frame_interval = 1 / fps
```

The current clock is simple and adequate for early development.

Future improvements:

- dropped-frame accounting;
- backpressure strategies;
- decoupled capture/render/output threads;
- adaptive FPS when terminal output is slow;
- latency metrics;
- monotonic timestamps throughout the pipeline.

## Terminal preview pipeline

```text
OpenCVCameraSource
    ↓
VideoFrame RGB
    ↓
AsciiRenderer
    ↓
TextGridFrame
    ↓
TerminalOutput
```

The terminal output uses ANSI cursor movement to update the screen without scrolling.

Current terminal output behavior:

- hides cursor when opened;
- clears screen;
- writes frames at cursor home;
- restores cursor on close.

Future terminal improvements:

- truecolor ANSI foreground colors;
- optional background colors;
- terminal size auto-detection;
- automatic ASCII width selection;
- alternate screen buffer;
- differential rendering.

## Virtual camera pipeline

The intended virtual camera pipeline is:

```text
OpenCVCameraSource
    ↓
VideoFrame RGB
    ↓
AsciiRenderer
    ↓
TextGridFrame
    ↓
TextRasterizer
    ↓
ImageFrame RGB
    ↓
VirtualCameraOutput
    ↓
pyvirtualcam
    ↓
v4l2loopback device
    ↓
PipeWire / applications
```

The key point is that the virtual camera receives image frames, not text.

## Benchmark pipeline

```text
OpenCVCameraSource
    ↓
Renderer
    ↓
RenderedFrame
    ↓
NullOutput
```

The null output discards frames and measures the overhead of capture and rendering without terminal drawing or virtual camera output.

## Future parallel pipeline

The architecture should allow this later:

```text
Capture Thread
    ↓ frame queue
Renderer Worker(s)
    ↓ rendered queue
Output Thread(s)
```

Potential benefits:

- stable capture cadence;
- renderer parallelism;
- independent output timing;
- smoother virtual camera output.

Potential risks:

- more synchronization complexity;
- extra memory copies;
- queue latency;
- frame drops if outputs cannot keep up.

The current single-loop pipeline is deliberately simple until the core rendering behavior is stable.
