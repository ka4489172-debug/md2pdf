"""Syntax highlighting for fenced code blocks via Pygments."""

from __future__ import annotations

from typing import Optional

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name, guess_lexer, TextLexer
from pygments.util import ClassNotFound


# ---------------------------------------------------------------------------
# Shared formatter (inline styles — no external CSS class dependency)
# ---------------------------------------------------------------------------

_FORMATTER = HtmlFormatter(
    nowrap=True,       # emit only the <span>-annotated token lines, no wrapper
    style="friendly",  # a readable light-background style
)


def highlight_code(code: str, language: Optional[str] = None) -> str:
    """Apply Pygments syntax highlighting to a code string.

    Args:
        code:     Raw source code to highlight.
        language: Optional language identifier (e.g. ``"python"``, ``"js"``).
                  When ``None`` or unrecognised, Pygments attempts auto-detection;
                  if that also fails the code is returned as plain text.

    Returns:
        HTML string with ``<span>`` tags containing inline ``style`` attributes
        for syntax highlighting.  No wrapping ``<pre>`` or ``<code>`` tags are
        included; callers are responsible for the outer structure.
    """
    lexer = _resolve_lexer(code, language)
    return highlight(code, lexer, _FORMATTER)


def highlight_css() -> str:
    """Return the Pygments CSS rules for the current highlight style.

    These rules target ``.highlight`` class wrappers.  They are injected
    into the PDF stylesheet so that block-level highlighting works correctly
    alongside the theme CSS.

    Returns:
        CSS string.
    """
    return _FORMATTER.get_style_defs(".highlight")


def _resolve_lexer(code: str, language: Optional[str]):
    """Return an appropriate Pygments lexer for *language*, falling back gracefully."""
    if language:
        try:
            return get_lexer_by_name(language, stripall=True)
        except ClassNotFound:
            pass  # fall through to auto-detection

    try:
        return guess_lexer(code)
    except ClassNotFound:
        return TextLexer()
