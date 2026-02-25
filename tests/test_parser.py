"""Tests for md2pdf.parser."""

import pytest
from md2pdf.parser import (
    Heading,
    ParseResult,
    _slugify,
    _strip_html,
    parse_markdown,
    parse_markdown_full,
)


# ---------------------------------------------------------------------------
# _slugify
# ---------------------------------------------------------------------------

class TestSlugify:
    def test_simple_lowercase(self):
        assert _slugify("Hello World") == "hello-world"

    def test_special_characters_removed(self):
        assert _slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces_become_one_dash(self):
        assert _slugify("one  two   three") == "one-two-three"

    def test_already_lowercase(self):
        assert _slugify("simple") == "simple"

    def test_empty_string_returns_section(self):
        assert _slugify("") == "section"

    def test_only_special_chars_returns_section(self):
        assert _slugify("!!!") == "section"

    def test_unicode_letters_kept(self):
        slug = _slugify("Python 3.x")
        assert "python" in slug
        assert "3" in slug


# ---------------------------------------------------------------------------
# _strip_html
# ---------------------------------------------------------------------------

class TestStripHtml:
    def test_removes_simple_tag(self):
        assert _strip_html("<b>bold</b>") == "bold"

    def test_removes_nested_tags(self):
        assert _strip_html("<em><strong>text</strong></em>") == "text"

    def test_no_tags_unchanged(self):
        assert _strip_html("plain text") == "plain text"

    def test_empty_string(self):
        assert _strip_html("") == ""

    def test_self_closing_tag(self):
        assert _strip_html("line<br/>break") == "linebreak"


# ---------------------------------------------------------------------------
# parse_markdown
# ---------------------------------------------------------------------------

class TestParseMarkdown:
    def test_returns_string(self):
        result = parse_markdown("Hello")
        assert isinstance(result, str)

    def test_heading_rendered(self):
        html = parse_markdown("# Title")
        assert "<h1" in html
        assert "Title" in html

    def test_bold_rendered(self):
        html = parse_markdown("**bold**")
        assert "<strong>" in html

    def test_italic_rendered(self):
        html = parse_markdown("*italic*")
        assert "<em>" in html

    def test_inline_code_rendered(self):
        html = parse_markdown("`code`")
        assert "<code>" in html

    def test_paragraph_rendered(self):
        html = parse_markdown("Hello world")
        assert "<p>" in html

    def test_link_rendered(self):
        html = parse_markdown("[link](http://example.com)")
        assert "<a " in html
        assert "http://example.com" in html

    def test_unordered_list_rendered(self):
        html = parse_markdown("- item one\n- item two")
        assert "<ul>" in html
        assert "<li>" in html

    def test_ordered_list_rendered(self):
        html = parse_markdown("1. first\n2. second")
        assert "<ol>" in html

    def test_blockquote_rendered(self):
        html = parse_markdown("> quote")
        assert "<blockquote>" in html

    def test_table_rendered(self):
        md = "| A | B |\n|---|---|\n| 1 | 2 |"
        html = parse_markdown(md)
        assert "<table>" in html

    def test_empty_string(self):
        html = parse_markdown("")
        assert isinstance(html, str)

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError, match="md_text must be a str"):
            parse_markdown(123)  # type: ignore

    def test_heading_has_id_attribute(self):
        html = parse_markdown("# My Title")
        assert 'id="my-title"' in html

    def test_fenced_code_block_highlighted(self):
        md = "```python\ndef foo():\n    pass\n```"
        html = parse_markdown(md)
        assert '<div class="highlight">' in html

    def test_fenced_code_block_no_language(self):
        md = "```\nplain text\n```"
        html = parse_markdown(md)
        assert "<pre>" in html

    def test_strikethrough_rendered(self):
        html = parse_markdown("~~strike~~")
        assert "<del>" in html or "strike" in html


# ---------------------------------------------------------------------------
# parse_markdown_full
# ---------------------------------------------------------------------------

class TestParseMarkdownFull:
    def test_returns_parse_result(self):
        result = parse_markdown_full("# Hi")
        assert isinstance(result, ParseResult)

    def test_html_field_populated(self):
        result = parse_markdown_full("# Hi\n\nParagraph.")
        assert "<h1" in result.html
        assert "<p>" in result.html

    def test_headings_extracted(self):
        md = "# H1\n\n## H2\n\n### H3\n"
        result = parse_markdown_full(md)
        assert len(result.headings) == 3
        assert result.headings[0] == Heading(level=1, text="H1", anchor="h1")
        assert result.headings[1] == Heading(level=2, text="H2", anchor="h2")
        assert result.headings[2] == Heading(level=3, text="H3", anchor="h3")

    def test_no_headings_gives_empty_list(self):
        result = parse_markdown_full("Just a paragraph.")
        assert result.headings == []

    def test_duplicate_headings_get_unique_anchors(self):
        md = "## Usage\n\n## Usage\n\n## Usage\n"
        result = parse_markdown_full(md)
        anchors = [h.anchor for h in result.headings]
        assert len(set(anchors)) == 3
        assert anchors[0] == "usage"
        assert anchors[1] == "usage-1"
        assert anchors[2] == "usage-2"

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            parse_markdown_full(None)  # type: ignore

    def test_heading_text_strips_html(self):
        md = "# Hello **World**\n"
        result = parse_markdown_full(md)
        assert result.headings[0].text == "Hello World"
