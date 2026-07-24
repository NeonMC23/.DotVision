"""ASCII charset handling."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class CharsetOrder(StrEnum):
    """How characters are ordered by visual density/brightness."""

    DARK_TO_BRIGHT = "dark_to_bright"
    BRIGHT_TO_DARK = "bright_to_dark"


@dataclass(slots=True, frozen=True)
class CharsetSpec:
    """Resolved charset plus ordering metadata."""

    chars: str
    order: CharsetOrder = CharsetOrder.DARK_TO_BRIGHT


_BUILTIN_CHARSETS: dict[str, CharsetSpec] = {
    # Sparse-to-dense: dark pixels map to spaces, bright pixels map to dense glyphs.
    "classic": CharsetSpec(" .:-=+*#%@", CharsetOrder.DARK_TO_BRIGHT),
    # Dense-to-sparse notation is common in ASCII art examples; keep the visible
    # value while preserving correct luminance mapping through metadata.
    "dense": CharsetSpec("@%#*+=-:. ", CharsetOrder.BRIGHT_TO_DARK),
    "blocks": CharsetSpec("█▓▒░ ", CharsetOrder.BRIGHT_TO_DARK),
    "minimal": CharsetSpec(" #", CharsetOrder.DARK_TO_BRIGHT),
}

BUILTIN_CHARSETS: dict[str, str] = {name: spec.chars for name, spec in _BUILTIN_CHARSETS.items()}


def resolve_charset(value: str) -> str:
    """Resolve a built-in charset name or return a literal charset string."""

    return resolve_charset_spec(value).chars


def resolve_charset_spec(value: str) -> CharsetSpec:
    """Resolve a built-in charset name or return a literal charset specification.

    Literal charsets are interpreted as dark-to-bright. Built-ins may define a
    different order while keeping familiar user-facing values.
    """

    if value in _BUILTIN_CHARSETS:
        return _BUILTIN_CHARSETS[value]
    if not value:
        raise ValueError("Charset cannot be empty.")
    return CharsetSpec(value, CharsetOrder.DARK_TO_BRIGHT)
