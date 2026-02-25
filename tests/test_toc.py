"""Tests for md2pdf.toc."""

import pytest
from md2pdf.parser import Heading
from md2pdf.toc import build_toc_html, toc_css


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_headings():
    return [
        Heading(level=1, text="Introduction", anchor="introduction"),
        Heading(level=2, text="Getting Started", anchor="getting-started"),
        Heading(level=3, text="Installation", anchor="installation"),
        Heading(level=3, text="Configuration", anchor="configuration"),
        Heading(level=2, text="Advanced Usage", anchor="advanced-usage"),
        Heading(level=1, text="Appendix", anchor="appendix"),
    ]


# ---------------------------------------------------------------------------
# build_toc_html
# ---------------------------------------------------------------------------

class TestBuildTocHtml:
    def test_returns_string(self, sample_headings):
        result = build_toc_html(sample_headings)
        assert isinstance(result, str)

    def test_empty_headings_returns_empty_string(self):
        assert build_toc_html([]) == ""

    def test_contains_nav_element(self, sample_headings):
        html = build_toc_html(sample_headings)
        assert '<nav class="toc">' in html

    def test_contains_toc_title(self, sample_headings):
        html = build_toc_html(sample_headings)
        assert "Table of Contents" in html

    def test_all_headings_in_toc(self, sample_headings):
        html = build_toc_html(sample_headings, max_level=3)
        for h in sample_headings:
            assert h.text in html

    def test_anchor_links_present(self, sample_headings):
        html = build_toc_html(sample_headings)
        assert 'href="#introduction"' in html
        assert 'href="#getting-started"' in html

    def test_max_level_filters_headings(self, sample_headings):
        html = build_toc_html(sample_headings, max_level=2)
        assert "Installation" not in html   # h3, filtered out
        assert "Configuration" not in html  # h3, filtered out
        assert "Introduction" in html       # h1, kept
        assert "Getting Started" in html    # h2, kept

    def test_max_level_1_only_h1(self, sample_headings):
        html = build_toc_html(sample_headings, max_level=1)
        assert "Introduction" in html
        assert "Appendix" in html
        assert "Getting Started" not in html

    def test_heading_css_classes_present(self, sample_headings):
        html = build_toc_html(sample_headings)
        assert 'class="toc-h1"' in html
        assert 'class="toc-h2"' in html
        assert 'class="toc-h3"' in html

    def test_all_headings_filtered_returns_empty(self):
        headings = [Heading(level=4, text="Deep", anchor="deep")]
        result = build_toc_html(headings, max_level=3)
        assert result == ""

    def test_single_heading(self):
        headings = [Heading(level=1, text="Only", anchor="only")]
        html = build_toc_html(headings)
        assert "Only" in html
        assert 'href="#only"' in html

    def test_default_max_level_is_3(self):
        headings = [
            Heading(level=3, text="H3", anchor="h3"),
            Heading(level=4, text="H4", anchor="h4"),
        ]
        html = build_toc_html(headings)
        assert "H3" in html
        assert "H4" not in html


# ---------------------------------------------------------------------------
# toc_css
# ---------------------------------------------------------------------------

class TestTocCss:
    def test_returns_string(self):
        css = toc_css()
        assert isinstance(css, str)

    def test_non_empty(self):
        assert len(toc_css()) > 0

    def test_contains_toc_selector(self):
        assert "nav.toc" in toc_css()

    def test_contains_list_style(self):
        assert "list-style" in toc_css()
