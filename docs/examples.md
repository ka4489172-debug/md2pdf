# Examples

## Basic file conversion

```python
from md2pdf import convert

convert("README.md", "README.pdf")
```

---

## String input

```python
from md2pdf import convert_string

md = "# Hello\n\nThis is a **test**.\n"
convert_string(md, "output.pdf")
```

---

## Academic report with table of contents

```python
from md2pdf import convert

convert(
    "report.md",
    "report.pdf",
    theme="academic",
    toc=True,
    toc_max_level=2,   # include H1 and H2 only
)
```

---

## Developer notes with syntax highlighting

Fenced code blocks are highlighted automatically — no extra configuration needed.

````markdown
# My Notes

## Python snippet

```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
```

## Bash example

```bash
pip install md2pdf
md2pdf notes.md notes.pdf --theme dark
```
````

```python
from md2pdf import convert

convert("notes.md", "notes.pdf", theme="dark", toc=True)
```

---

## Custom CSS override

```python
from md2pdf import convert

# Increase font size and change the accent colour
custom_css = """
body   { font-size: 12pt; }
h1, h2 { color: #1a237e; }
a      { color: #1565c0; }
"""

convert("document.md", "document.pdf", theme="default", css=custom_css)
```

---

## Low-level: parse then render separately

```python
from md2pdf.parser import parse_markdown_full
from md2pdf.toc import build_toc_html
from md2pdf.renderer import html_to_pdf

result = parse_markdown_full(open("input.md").read())
toc = build_toc_html(result.headings, max_level=3)
body = toc + result.html

html_to_pdf(body, "output.pdf", theme="default")
```

---

## CLI examples

```bash
# Simple conversion
md2pdf README.md README.pdf

# Academic theme + TOC
md2pdf report.md report.pdf --theme academic --toc

# Dark theme, TOC with H1/H2 only, custom CSS
md2pdf notes.md notes.pdf --theme dark --toc --toc-max-level 2 --css overrides.css

# Check version
md2pdf --version
```
