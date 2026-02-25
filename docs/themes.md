# Themes

md2pdf ships with three built-in themes. All themes are CSS files bundled inside
the package under `md2pdf/themes/`.

## Built-in themes

### `default`

Clean serif typography (Georgia) on a white background with subtle heading
borders. Suitable for general-purpose documents.

```python
from md2pdf import convert
convert("doc.md", "doc.pdf", theme="default")
```

### `academic`

Formal justified layout using Palatino, wider margins, and centered H1 titles.
Designed for papers, reports, and academic writing.

```python
convert("paper.md", "paper.pdf", theme="academic")
```

### `dark`

Light-on-dark palette inspired by VS Code's dark theme. Best for screen-oriented
PDFs or developer documentation.

```python
convert("notes.md", "notes.pdf", theme="dark")
```

---

## Using a custom theme

Pass raw CSS or a CSS file via the `css` parameter. It is injected **after** the
built-in theme, so it can override any property:

```python
# Override the body font and link colour
custom = """
body { font-family: "Roboto", sans-serif; }
a    { color: #e91e63; }
"""
convert("input.md", "output.pdf", theme="default", css=custom)
```

Or load from a file:

```python
convert("input.md", "output.pdf", theme="default", css="my_overrides.css")
```

---

## Adding a new built-in theme

1. Create `md2pdf/themes/<name>.css` with valid CSS including an `@page` rule.
2. Add `"<name>"` to the `BUILTIN_THEMES` list in `md2pdf/themes/__init__.py`.
3. Run the tests to confirm all theme tests pass.

```python
# Verify your new theme loads correctly
from md2pdf.themes import get_theme_css
css = get_theme_css("mytheme")
print(css[:200])
```
