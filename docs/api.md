# API Reference

## Top-level functions

### `convert(source, output, css=None, theme="default", toc=False, toc_max_level=3)`

Convert a Markdown **file** to PDF.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `source` | `str \| Path` | — | Path to the input `.md` file. |
| `output` | `str \| Path` | — | Path for the output `.pdf` file. |
| `css` | `str \| Path \| None` | `None` | Extra CSS to apply on top of the theme. Can be raw CSS text or a path to a `.css` file. |
| `theme` | `str` | `"default"` | Built-in theme name. One of `"default"`, `"academic"`, `"dark"`. |
| `toc` | `bool` | `False` | If `True`, prepend an auto-generated table of contents. |
| `toc_max_level` | `int` | `3` | Deepest heading level (1–6) included in the TOC. |

**Raises**

- `FileNotFoundError` — if `source` or a CSS file path does not exist.
- `ValueError` — if `theme` is not a recognised built-in theme.
- `ImportError` — if WeasyPrint is not installed.

---

### `convert_string(md_text, output, css=None, theme="default", toc=False, toc_max_level=3)`

Convert a Markdown **string** to PDF.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `md_text` | `str` | — | Markdown-formatted string to convert. |
| `output` | `str \| Path` | — | Path for the output `.pdf` file. |
| `css` | `str \| None` | `None` | Raw CSS string injected after the theme stylesheet. |
| `theme` | `str` | `"default"` | Built-in theme name. |
| `toc` | `bool` | `False` | If `True`, prepend an auto-generated table of contents. |
| `toc_max_level` | `int` | `3` | Deepest heading level included in the TOC. |

**Raises**

- `TypeError` — if `md_text` is not a `str`.
- `ValueError` — if `theme` is not a recognised built-in theme.
- `ImportError` — if WeasyPrint is not installed.

---

## Parser

### `parse_markdown(md_text) → str`

Convert Markdown to an HTML fragment (no `<html>`/`<body>` wrapper).
Code blocks are syntax-highlighted via Pygments. Headings receive `id` attributes.

### `parse_markdown_full(md_text) → ParseResult`

Like `parse_markdown` but also returns extracted heading metadata.

### `ParseResult`

```python
@dataclass
class ParseResult:
    html: str              # HTML body fragment
    headings: list[Heading]  # ordered list of headings
```

### `Heading`

```python
@dataclass
class Heading:
    level: int    # 1–6
    text: str     # plain-text heading content
    anchor: str   # slugified id attribute value
```

---

## Themes

### `get_theme_css(name) → str`

Return the CSS string for a named built-in theme. Raises `ValueError` for unknown names.

### `BUILTIN_THEMES`

List of available theme names: `["default", "academic", "dark"]`.

---

## Table of Contents

### `build_toc_html(headings, max_level=3) → str`

Build an HTML `<nav class="toc">` fragment from a list of `Heading` objects.
Returns an empty string if `headings` is empty or all headings are deeper than `max_level`.

---

## Highlighter

### `highlight_code(code, language=None) → str`

Apply Pygments syntax highlighting to a code string. Returns HTML with inline
`<span>` tags. Falls back to auto-detection or plain text if the language is
unknown.

### `highlight_css() → str`

Return the Pygments CSS rules (targeting `.highlight` wrappers) for the current
highlight style.
