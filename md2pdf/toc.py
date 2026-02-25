"""Table-of-contents generation from parsed heading metadata."""

from __future__ import annotations

from typing import List

from md2pdf.parser import Heading


def build_toc_html(headings: List[Heading], max_level: int = 3) -> str:
    """Build an HTML table-of-contents fragment from a list of headings.

    The TOC is rendered as a nested ``<ul>`` list whose items link to the
    corresponding heading anchors in the document body.

    Args:
        headings:  Ordered list of :class:`~md2pdf.parser.Heading` objects as
                   returned by :func:`~md2pdf.parser.parse_markdown_full`.
        max_level: Only include headings up to and including this level
                   (1–6).  Defaults to ``3`` (H1, H2, H3).

    Returns:
        An HTML string for the TOC section, or an empty string if *headings*
        is empty or no headings fall within *max_level*.

    Example output::

        <nav class="toc">
          <h2 class="toc-title">Table of Contents</h2>
          <ul>
            <li class="toc-h1"><a href="#intro">Introduction</a></li>
            <li class="toc-h2"><a href="#setup">Setup</a></li>
          </ul>
        </nav>
    """
    filtered = [h for h in headings if h.level <= max_level]
    if not filtered:
        return ""

    items_html = "\n".join(
        f'    <li class="toc-h{h.level}">'
        f'<a href="#{h.anchor}">{h.text}</a></li>'
        for h in filtered
    )

    return (
        '<nav class="toc">\n'
        '  <h2 class="toc-title">Table of Contents</h2>\n'
        "  <ul>\n"
        f"{items_html}\n"
        "  </ul>\n"
        "</nav>\n"
    )


_TOC_CSS = """\
/* Table of Contents styles */
nav.toc {
    border: 1px solid #ccc;
    background-color: #fafafa;
    padding: 0.8em 1.2em;
    margin: 1.5em 0 2em 0;
    page-break-inside: avoid;
}

h2.toc-title {
    font-size: 1.1em;
    margin: 0 0 0.5em 0;
    border: none;
    padding: 0;
}

nav.toc ul {
    list-style: none;
    margin: 0;
    padding: 0;
}

nav.toc li {
    margin: 0.2em 0;
    line-height: 1.4;
}

nav.toc li.toc-h1 { padding-left: 0; font-weight: bold; }
nav.toc li.toc-h2 { padding-left: 1.2em; }
nav.toc li.toc-h3 { padding-left: 2.4em; font-size: 0.95em; }
nav.toc li.toc-h4 { padding-left: 3.6em; font-size: 0.9em; }
nav.toc li.toc-h5 { padding-left: 4.8em; font-size: 0.85em; }
nav.toc li.toc-h6 { padding-left: 6.0em; font-size: 0.85em; color: #555; }

nav.toc a {
    text-decoration: none;
    color: inherit;
}

nav.toc a:hover {
    text-decoration: underline;
}
"""


def toc_css() -> str:
    """Return CSS rules for styling the table of contents.

    Returns:
        CSS string to be injected into the document stylesheet.
    """
    return _TOC_CSS
