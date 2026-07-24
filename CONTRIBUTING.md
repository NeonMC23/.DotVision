# Contributing to DotVision

DotVision is designed as a long-lived open source project. Contributions should favor maintainability over quick hacks.

## Development setup

```bash
uv sync --all-extras --dev
uv run pytest
uv run ruff check .
```

## Code style

- Keep modules focused.
- Avoid coupling renderers to capture or output backends.
- Prefer typed public APIs.
- Add tests for reusable logic.
- Keep CLI code thin; business logic belongs in package modules.

## Architecture rule

Adding a renderer should not require modifying the pipeline engine.
Adding an output should not require modifying any renderer.
