from __future__ import annotations

import pytest

from dotvision.renderers.ascii.charset import resolve_charset


def test_resolve_builtin_charset() -> None:
    assert resolve_charset("dense") == "@%#*+=-:. "


def test_resolve_literal_charset() -> None:
    assert resolve_charset("abc") == "abc"


def test_empty_charset_rejected() -> None:
    with pytest.raises(ValueError):
        resolve_charset("")
