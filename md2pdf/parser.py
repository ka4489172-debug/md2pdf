"""Markdown-to-HTML conversion using mistune, with Pygments code highlighting."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List, Optional

import mistune

from md2pdf.highlighter import highlight_code


# ---------------------------------------------------------------------------
# Heading helpers
# ---------------------------------------------------------------------------

@dataclass
class Heading:
    """Represents a heading extracted from a Markdown document."""
    level: int        # 1–6
    text: str         # plain-text content (HTML tags stripped)
    anchor: str       # slugified id attribute value


def _slugify(text: str) -> str:
    """Convert heading text to a URL-friendly anchor id."""
    slug = text.lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = slug.strip("-")
    return slug or "section"


def _strip_html(text: str) -> str:
    """Remove HTML tags from a string."""
    return re.sub(r"<[^>]+>", "", text)


# ---------------------------------------------------------------------------
# Custom renderer: heading anchors + code highlighting
# ---------------------------------------------------------------------------

class _MdRenderer(mistune.HTMLRenderer):
    """HTMLRenderer that adds heading ids and applies Pygments highlighting."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.headings: List[Heading] = []
        self._anchor_counts: dict[str, int] = {}

    # -- Headings ------------------------------------------------------------

    def heading(self, text: str, level: int, **attrs) -> str:  # type: ignore[override]
        plain = _strip_html(text)
        base_slug = _slugify(plain)

        count = self._anchor_counts.get(base_slug, 0)
        self._anchor_counts[base_slug] = count + 1
        anchor = base_slug if count == 0 else f"{base_slug}-{count}"

        self.headings.append(Heading(level=level, text=plain, anchor=anchor))
        return f'<h{level} id="{anchor}">{text}</h{level}>\n'

    # -- Code blocks ---------------------------------------------------------

    def block_code(self, code: str, **attrs) -> str:  # type: ignore[override]
        """Render a fenced code block with Pygments syntax highlighting."""
        # mistune 3.x passes info as attrs['info'] (the fence info string)
        info: Optional[str] = attrs.get("info") or None
        language = info.split()[0] if info else None

        highlighted = highlight_code(code, language)
        lang_class = f' class="language-{language}"' if language else ""
        return (
            f'<div class="highlight">'
            f"<pre><code{lang_class}>{highlighted}</code></pre>"
            f"</div>\n"
        )


# ---------------------------------------------------------------------------
# Public data structure
# ---------------------------------------------------------------------------

@dataclass
class ParseResult:
    """Result of parsing a Markdown document.

    Attributes:
        html:     HTML body fragment (no ``<html>``/``<body>`` wrapper).
        headings: Ordered list of headings found in the source document.
    """
    html: str
    headings: List[Heading] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def parse_markdown(md_text: str) -> str:
    """Convert a Markdown string to an HTML body fragment.

    Fenced code blocks are syntax-highlighted via Pygments.
    Headings receive ``id`` attributes for anchor linking.

    Args:
        md_text: Markdown-formatted text.

    Returns:
        HTML string (no ``<html>``/``<body>`` wrapper).

    Raises:
        TypeError: If *md_text* is not a :class:`str`.
    """
    return parse_markdown_full(md_text).html


def parse_markdown_full(md_text: str) -> ParseResult:
    """Convert a Markdown string to HTML, also returning heading metadata.

    Args:
        md_text: Markdown-formatted text.

    Returns:
        A :class:`ParseResult` containing the HTML fragment and an ordered
        list of :class:`Heading` objects discovered during parsing.

    Raises:
        TypeError: If *md_text* is not a :class:`str`.
    """
    if not isinstance(md_text, str):
        raise TypeError(f"md_text must be a str, got {type(md_text).__name__!r}")

    renderer = _MdRenderer(escape=False)
    md = mistune.create_markdown(
        renderer=renderer,
        plugins=["strikethrough", "footnotes", "table", "task_lists"],
    )
    html = md(md_text)
    return ParseResult(html=html, headings=list(renderer.headings))
