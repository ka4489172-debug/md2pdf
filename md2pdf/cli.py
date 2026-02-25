"""Command-line interface for md2pdf."""

from __future__ import annotations

import argparse
import sys
import pathlib

from md2pdf import __version__, convert
from md2pdf.themes import BUILTIN_THEMES


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="md2pdf",
        description="Convert a Markdown file to PDF.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  md2pdf README.md README.pdf\n"
            "  md2pdf input.md output.pdf --css style.css\n"
        ),
    )
    parser.add_argument(
        "input",
        metavar="INPUT",
        help="Path to the input Markdown file (.md).",
    )
    parser.add_argument(
        "output",
        metavar="OUTPUT",
        help="Path for the output PDF file (.pdf).",
    )
    parser.add_argument(
        "--css",
        metavar="CSS_FILE",
        default=None,
        help="Optional path to a custom CSS file to apply on top of the default styles.",
    )
    parser.add_argument(
        "--toc",
        action="store_true",
        default=False,
        help="Prepend an auto-generated table of contents to the PDF.",
    )
    parser.add_argument(
        "--toc-max-level",
        metavar="N",
        type=int,
        default=3,
        dest="toc_max_level",
        help="Deepest heading level to include in the TOC (default: 3).",
    )
    parser.add_argument(
        "--theme",
        metavar="THEME",
        default="default",
        choices=BUILTIN_THEMES,
        help=f"Visual theme for the PDF. Choices: {', '.join(BUILTIN_THEMES)}. "
             "Default: default.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Entry point for the md2pdf CLI.

    Args:
        argv: Argument list (defaults to sys.argv[1:] when ``None``).

    Returns:
        Exit code (0 on success, non-zero on failure).
    """
    parser = _build_parser()
    args = parser.parse_args(argv)

    input_path = pathlib.Path(args.input)
    output_path = pathlib.Path(args.output)
    css_path = args.css
    theme = args.theme
    toc = args.toc
    toc_max_level = args.toc_max_level

    # Validate input file
    if not input_path.exists():
        print(f"md2pdf: error: input file not found: {input_path}", file=sys.stderr)
        return 2

    if input_path.suffix.lower() not in (".md", ".markdown", ".txt"):
        print(
            f"md2pdf: warning: input file extension '{input_path.suffix}' is not a "
            "recognised Markdown extension; proceeding anyway.",
            file=sys.stderr,
        )

    # Validate CSS file if provided
    if css_path is not None and not pathlib.Path(css_path).exists():
        print(f"md2pdf: error: CSS file not found: {css_path}", file=sys.stderr)
        return 2

    # Validate output extension
    if output_path.suffix.lower() != ".pdf":
        print(
            f"md2pdf: error: output file must have a .pdf extension, "
            f"got '{output_path.suffix}'",
            file=sys.stderr,
        )
        return 2

    try:
        convert(input_path, output_path, css=css_path, theme=theme,
                toc=toc, toc_max_level=toc_max_level)
    except FileNotFoundError as exc:
        print(f"md2pdf: error: {exc}", file=sys.stderr)
        return 2
    except ImportError as exc:
        print(f"md2pdf: error: missing dependency — {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001
        print(f"md2pdf: error: conversion failed — {exc}", file=sys.stderr)
        return 1

    print(f"PDF written to: {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
