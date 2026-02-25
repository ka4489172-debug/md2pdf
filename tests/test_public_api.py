"""Integration-level tests for the top-level md2pdf public API.

These tests exercise convert() and convert_string() end-to-end but mock
WeasyPrint's write_pdf so no real PDF is produced (WeasyPrint requires
system fonts/libraries that may not be present in all CI environments).
"""

from __future__ import annotations

import pathlib
from unittest.mock import MagicMock, patch

import pytest

import md2pdf
from md2pdf import BUILTIN_THEMES, convert, convert_string


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _mock_weasyprint():
    """Return a mock weasyprint module whose HTML().write_pdf() is a no-op."""
    wp = MagicMock()
    wp.HTML.return_value.write_pdf = MagicMock()
    return wp


# ---------------------------------------------------------------------------
# convert()
# ---------------------------------------------------------------------------

class TestConvert:
    def test_basic_conversion(self, tmp_path):
        md_file = tmp_path / "input.md"
        md_file.write_text("# Hello\n\nWorld.", encoding="utf-8")
        out_file = tmp_path / "output.pdf"

        with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
            convert(md_file, out_file)

    def test_file_not_found_raises(self, tmp_path):
        with pytest.raises(FileNotFoundError, match="not found"):
            convert(tmp_path / "missing.md", tmp_path / "out.pdf")

    def test_css_file_not_found_raises(self, tmp_path):
        md_file = tmp_path / "input.md"
        md_file.write_text("# Hi", encoding="utf-8")
        with pytest.raises(FileNotFoundError):
            convert(md_file, tmp_path / "out.pdf", css=tmp_path / "no.css")

    def test_invalid_theme_raises(self, tmp_path):
        md_file = tmp_path / "input.md"
        md_file.write_text("# Hi", encoding="utf-8")
        with pytest.raises(ValueError, match="Unknown theme"):
            with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
                convert(md_file, tmp_path / "out.pdf", theme="neon")

    @pytest.mark.parametrize("theme", BUILTIN_THEMES)
    def test_all_themes_accepted(self, tmp_path, theme):
        md_file = tmp_path / "input.md"
        md_file.write_text("# Test", encoding="utf-8")
        out = tmp_path / "out.pdf"
        with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
            convert(md_file, out, theme=theme)

    def test_toc_flag_accepted(self, tmp_path):
        md_file = tmp_path / "input.md"
        md_file.write_text("# A\n\n## B\n", encoding="utf-8")
        out = tmp_path / "out.pdf"
        with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
            convert(md_file, out, toc=True)

    def test_inline_css_accepted(self, tmp_path):
        md_file = tmp_path / "input.md"
        md_file.write_text("# Test", encoding="utf-8")
        out = tmp_path / "out.pdf"
        with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
            convert(md_file, out, css="body { color: red; }")

    def test_css_file_accepted(self, tmp_path):
        md_file = tmp_path / "input.md"
        md_file.write_text("# Test", encoding="utf-8")
        css_file = tmp_path / "custom.css"
        css_file.write_text("body { color: blue; }", encoding="utf-8")
        out = tmp_path / "out.pdf"
        with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
            convert(md_file, out, css=css_file)


# ---------------------------------------------------------------------------
# convert_string()
# ---------------------------------------------------------------------------

class TestConvertString:
    def test_basic_conversion(self, tmp_path):
        out = tmp_path / "out.pdf"
        with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
            convert_string("# Hello\n\nWorld.", out)

    def test_type_error_on_non_string(self, tmp_path):
        with pytest.raises(TypeError, match="md_text must be a str"):
            convert_string(42, tmp_path / "out.pdf")  # type: ignore

    def test_empty_string_accepted(self, tmp_path):
        out = tmp_path / "out.pdf"
        with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
            convert_string("", out)

    def test_invalid_theme_raises(self, tmp_path):
        out = tmp_path / "out.pdf"
        with pytest.raises(ValueError, match="Unknown theme"):
            with patch("md2pdf.renderer._load_weasyprint", return_value=_mock_weasyprint()):
                convert_string("# Hi", out, theme="ghost")

    def test_toc_prepended_to_html(self, tmp_path):
        """Verify the TOC nav block appears in the HTML passed to WeasyPrint."""
        captured_html = []

        def fake_html(string):
            captured_html.append(string)
            m = MagicMock()
            m.write_pdf = MagicMock()
            return m

        wp = MagicMock()
        wp.HTML.side_effect = fake_html

        out = tmp_path / "out.pdf"
        with patch("md2pdf.renderer._load_weasyprint", return_value=wp):
            convert_string("# Title\n\n## Section\n", out, toc=True)

        assert captured_html, "WeasyPrint HTML() was never called"
        assert '<nav class="toc">' in captured_html[0]

    def test_no_toc_by_default(self, tmp_path):
        captured_html = []

        def fake_html(string):
            captured_html.append(string)
            m = MagicMock()
            m.write_pdf = MagicMock()
            return m

        wp = MagicMock()
        wp.HTML.side_effect = fake_html

        out = tmp_path / "out.pdf"
        with patch("md2pdf.renderer._load_weasyprint", return_value=wp):
            convert_string("# Title\n", out)

        assert '<nav class="toc">' not in captured_html[0]


# ---------------------------------------------------------------------------
# Package-level exports
# ---------------------------------------------------------------------------

class TestPublicExports:
    def test_version_string(self):
        assert isinstance(md2pdf.__version__, str)
        assert md2pdf.__version__

    def test_all_exports_present(self):
        for name in md2pdf.__all__:
            assert hasattr(md2pdf, name), f"md2pdf.{name} missing from module"
