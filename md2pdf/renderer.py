"""HTML-to-PDF conversion using WeasyPrint."""

from __future__ import annotations

import importlib
from typing import Optional

from md2pdf.highlighter import highlight_css
from md2pdf.themes import get_theme_css
from md2pdf.toc import toc_css


def _load_weasyprint():
    """Import WeasyPrint lazily and raise a helpful error if missing."""
    try:
        return importlib.import_module("weasyprint")
    except ImportError as exc:
        raise ImportError(
            "WeasyPrint is required for PDF generation. "
            "Install it with: pip install weasyprint"
        ) from exc


def _build_full_html(html_body: str, theme_css: str, extra_css: Optional[str]) -> str:
    """Wrap an HTML body fragment in a complete HTML document with embedded CSS."""
    style_blocks = f"<style>{theme_css}</style>"
    style_blocks += f"\n<style>{highlight_css()}</style>"
    style_blocks += f"\n<style>{toc_css()}</style>"
    if extra_css:
        style_blocks += f"\n<style>{extra_css}</style>"

    return (
        "<!DOCTYPE html>\n"
        "<html>\n"
        "<head>\n"
        '<meta charset="utf-8">\n'
        f"{style_blocks}\n"
        "</head>\n"
        "<body>\n"
        f"{html_body}\n"
        "</body>\n"
        "</html>"
    )


def html_to_pdf(
    html: str,
    output_path: str,
    css: Optional[str] = None,
    theme: str = "default",
) -> None:
    """Render an HTML string to a PDF file.

    Args:
        html: HTML body fragment (as produced by :func:`md2pdf.parser.parse_markdown`).
        output_path: Filesystem path where the resulting PDF will be written.
        css: Optional extra CSS string injected after the theme stylesheet.
             Pass ``None`` to use only the theme styles.
        theme: Name of a built-in theme (``"default"``, ``"academic"``,
               ``"dark"``).  Defaults to ``"default"``.

    Raises:
        ImportError: If WeasyPrint is not installed.
        ValueError: If *theme* is not a recognised built-in theme name.
        OSError: If the output path is not writable.
    """
    weasyprint = _load_weasyprint()
    theme_css = get_theme_css(theme)
    full_html = _build_full_html(html, theme_css, css)
    document = weasyprint.HTML(string=full_html)
    document.write_pdf(output_path)
