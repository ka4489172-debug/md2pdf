# Installation & Quickstart

## Requirements

- Python 3.9 or later
- [WeasyPrint](https://weasyprint.org/) and its system dependencies (Cairo, Pango, GDK-PixBuf)

## Installation

```bash
pip install md2pdf
```

> **Note:** WeasyPrint requires native libraries. See the
> [WeasyPrint installation guide](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html)
> for platform-specific instructions (Linux, macOS, Windows).

## Quickstart

### Convert a file

```python
from md2pdf import convert

convert("README.md", "README.pdf")
```

### Convert a string

```python
from md2pdf import convert_string

md = """
# Hello World

This is **md2pdf** — Markdown to PDF in Python.

```python
def greet(name):
    return f"Hello, {name}!"
```
"""

convert_string(md, "hello.pdf")
```

### Use a different theme

```python
convert("report.md", "report.pdf", theme="academic")
```

### Add a table of contents

```python
convert("long_doc.md", "long_doc.pdf", toc=True)
```

### Apply custom CSS

```python
# Pass a CSS file path
convert("input.md", "output.pdf", css="custom.css")

# Or pass raw CSS
convert("input.md", "output.pdf", css="body { font-size: 12pt; }")
```

## CLI Usage

```bash
# Basic conversion
md2pdf input.md output.pdf

# With a theme
md2pdf input.md output.pdf --theme academic

# With a table of contents
md2pdf input.md output.pdf --toc

# With custom CSS
md2pdf input.md output.pdf --css style.css

# Combine options
md2pdf input.md output.pdf --theme dark --toc --toc-max-level 2

# Show version
md2pdf --version

# Show help
md2pdf --help
```
