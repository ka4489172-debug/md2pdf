# md2pdf

A Python library and CLI tool for converting Markdown files to beautifully styled PDFs.

## Features

- Convert Markdown files or strings to PDF via HTML + WeasyPrint
- **Multiple themes**: `default`, `academic`, `dark`
- **Syntax highlighting** for fenced code blocks via Pygments
- **Auto-generated table of contents** from document headings
- Optional custom CSS injection
- Full command-line interface

## Installation

```bash
pip install md2pdf
```

> WeasyPrint requires native libraries. See the
> [WeasyPrint docs](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html)
> for platform-specific setup.

## Quick Start

```python
from md2pdf import convert

# Simple conversion
convert("input.md", "output.pdf")

# Academic theme + table of contents
convert("report.md", "report.pdf", theme="academic", toc=True)

# Dark theme for developer notes
convert("notes.md", "notes.pdf", theme="dark")
```

## CLI Usage

```bash
md2pdf input.md output.pdf
md2pdf input.md output.pdf --theme academic --toc
md2pdf input.md output.pdf --theme dark --toc --toc-max-level 2
md2pdf input.md output.pdf --css style.css
md2pdf --version
md2pdf --help
```

## Documentation

- [Installation & Quickstart](docs/quickstart.md)
- [API Reference](docs/api.md)
- [Themes](docs/themes.md)
- [Examples](docs/examples.md)

## License

MIT
