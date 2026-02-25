"""md2pdf — Convert Markdown files (or strings) to PDF.

Public API
----------
- :func:`convert`        — convert a Markdown *file* to PDF
- :func:`convert_string` — convert a Markdown *string* to PDF

Example
-------
>>> from md2pdf import convert
>>> convert("README.md", "README.pdf")

>>> convert("README.md", "README.pdf", theme="academic", toc=True)

>>> from md2pdf import convert_string
>>> convert_string("# Hello\\n\\nWorld", "hello.pdf", theme="dark", toc=True)
"""

from __future__ import annotations

import pathlib
from typing import Union

from md2pdf.parser import Heading, ParseResult, parse_markdown, parse_markdown_full
from md2pdf.renderer import html_to_pdf
from md2pdf.themes import BUILTIN_THEMES, get_theme_css
from md2pdf.toc import build_toc_html

__version__ = "0.1.0"
__all__ = [
    "convert",
    "convert_string",
    "parse_markdown",
    "parse_markdown_full",
    "get_theme_css",
    "build_toc_html",
    "Heading",
    "ParseResult",
    "BUILTIN_THEMES",
    "__version__",
]

_PathLike = Union[str, pathlib.Path]


def convert(
    source: _PathLike,
    output: _PathLike,
    css: Union[str, _PathLike, None] = None,
    theme: str = "default",
    toc: bool = False,
    toc_max_level: int = 3,
) -> None:
    """Convert a Markdown file to PDF.

    Args:
        source: Path to the input Markdown file.
        output: Path where the resulting PDF will be written.
        css: Optional CSS to apply on top of the theme stylesheet. May be a
             raw CSS string or a path to a ``.css`` file.  Pass ``None``
             (default) to use only the theme stylesheet.
        theme: Name of a built-in theme: ``"default"``, ``"academic"``,
               or ``"dark"``.  Defaults to ``"default"``.
        toc: If ``True``, prepend an auto-generated table of contents to the
             PDF.  Defaults to ``False``.
        toc_max_level: Deepest heading level included in the TOC (1–6).
                       Defaults to ``3``.

    Raises:
        FileNotFoundError: If *source* or a CSS file path does not exist.
        TypeError: If *source* is not a string or path-like object.
        ValueError: If *theme* is not a recognised theme name.
    """
    source = pathlib.Path(source)
    if not source.exists():
        raise FileNotFoundError(f"Markdown source file not found: {source}")

    md_text = source.read_text(encoding="utf-8")
    css_text = _resolve_css(css)
    html_body = _build_html_body(md_text, toc=toc, toc_max_level=toc_max_level)
    html_to_pdf(html_body, str(output), css=css_text, theme=theme)


def convert_string(
    md_text: str,
    output: _PathLike,
    css: Union[str, None] = None,
    theme: str = "default",
    toc: bool = False,
    toc_max_level: int = 3,
) -> None:
    """Convert a Markdown string to PDF.

    Args:
        md_text: Markdown-formatted string to convert.
        output: Path where the resulting PDF will be written.
        css: Optional raw CSS string injected after the theme stylesheet.
        theme: Name of a built-in theme.  Defaults to ``"default"``.
        toc: If ``True``, prepend an auto-generated table of contents.
        toc_max_level: Deepest heading level included in the TOC.

    Raises:
        TypeError: If *md_text* is not a :class:`str`.
        ValueError: If *theme* is not a recognised theme name.
    """
    if not isinstance(md_text, str):
        raise TypeError(f"md_text must be a str, got {type(md_text).__name__!r}")

    html_body = _build_html_body(md_text, toc=toc, toc_max_level=toc_max_level)
    html_to_pdf(html_body, str(output), css=css, theme=theme)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _build_html_body(md_text: str, toc: bool, toc_max_level: int) -> str:
    """Parse Markdown and optionally prepend a TOC to the HTML body."""
    result = parse_markdown_full(md_text)
    if toc:
        toc_html = build_toc_html(result.headings, max_level=toc_max_level)
        return toc_html + result.html
    return result.html


def _resolve_css(css: Union[str, _PathLike, None]) -> Union[str, None]:
    """Normalise the *css* argument to a raw CSS string or ``None``."""
    if css is None:
        return None
    candidate = pathlib.Path(css)
    if candidate.suffix.lower() == ".css" or candidate.exists():
        if not candidate.exists():
            raise FileNotFoundError(f"CSS file not found: {candidate}")
        return candidate.read_text(encoding="utf-8")
    return str(css)
