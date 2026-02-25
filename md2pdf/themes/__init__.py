"""Built-in themes for md2pdf.

Available themes
----------------
- ``"default"``  — Clean serif typography on white background.
- ``"academic"`` — Formal justified layout suitable for papers and reports.
- ``"dark"``     — Light-on-dark palette for screen-oriented output.

Use :func:`get_theme_css` to load a theme by name.
"""

from __future__ import annotations

import pathlib
from typing import List

_THEMES_DIR = pathlib.Path(__file__).parent

# Canonical names of all bundled themes (corresponds to <name>.css files).
BUILTIN_THEMES: List[str] = ["default", "academic", "dark"]


def get_theme_css(name: str) -> str:
    """Return the CSS content for a named built-in theme.

    Args:
        name: Theme name, e.g. ``"default"``, ``"academic"``, ``"dark"``.
              Case-insensitive.

    Returns:
        Raw CSS string for the requested theme.

    Raises:
        ValueError: If *name* is not a recognised built-in theme.
        FileNotFoundError: If the theme CSS file is unexpectedly missing.
    """
    normalised = name.strip().lower()
    if normalised not in BUILTIN_THEMES:
        available = ", ".join(f'"{t}"' for t in BUILTIN_THEMES)
        raise ValueError(
            f"Unknown theme {name!r}. Available themes: {available}"
        )
    css_path = _THEMES_DIR / f"{normalised}.css"
    if not css_path.exists():
        raise FileNotFoundError(
            f"Theme CSS file not found: {css_path}. "
            "This is likely a packaging issue."
        )
    return css_path.read_text(encoding="utf-8")
