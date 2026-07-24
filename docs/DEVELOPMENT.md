# Development Guide

DotVision is developed as a normal Python package.

## Setup

Recommended:

```bash
uv sync --all-extras --dev
```

Run the CLI:

```bash
uv run dotvision --help
```

Run tests:

```bash
uv run pytest
```

Run linting:

```bash
uv run ruff check .
```

## Scripts

```bash
./scripts/dev.sh
```

Runs dependency sync, linting, and tests.

```bash
./scripts/run.sh info
```

Runs the local CLI.

```bash
./scripts/build.sh
```

Builds distribution artifacts.

## Code organization rules

### CLI stays thin

CLI command modules should:

- parse arguments;
- load configuration;
- instantiate components;
- print user-facing messages;
- call pipeline/application services.

CLI command modules should not:

- perform image processing directly;
- contain OpenCV frame loops;
- know renderer internals;
- manage virtual camera implementation details.

### Renderers stay independent

Renderers should not import camera backends or output sinks.

A renderer receives a `VideoFrame` and returns a `RenderedFrame`.

### Outputs stay independent

Outputs should not import camera backends.

Outputs should consume `RenderedFrame` or a supported subtype.

If an output needs an image but receives text, conversion should be handled by an adapter or rasterizer, not hidden inside unrelated components.

### Platform-specific code is isolated

Linux-specific behavior belongs under:

```text
dotvision/system/
dotvision/virtualcam/
dotvision/camera/
```

Future Windows support should be implemented with isolated backends, not with Windows checks scattered across the core pipeline.

## Testing strategy

Recommended test categories:

- pure unit tests for config, charsets, mapping, registry;
- mocked camera tests for pipeline behavior;
- optional integration tests requiring a real webcam;
- optional integration tests requiring `v4l2loopback`;
- benchmark tests not run by default.

The default test suite should not require a physical webcam.

## Type strategy

Public models and protocols should remain typed.

NumPy arrays are represented with `numpy.typing.NDArray[np.uint8]` where practical.

## Performance rules

For rendering code:

- prefer NumPy vectorization;
- avoid Python loops over pixels;
- resize early to reduce work;
- keep memory copies explicit;
- avoid terminal writes per character;
- build full frame strings and write once;
- make costly features optional.

## Contribution checklist

Before merging a feature:

- command still works through `dotvision`, not `python main.py`;
- tests pass;
- architecture boundaries are respected;
- user-facing docs are updated;
- CLI help is clear;
- errors are explicit and actionable.
