"""Tests for md2pdf.themes."""

import pytest
from md2pdf.themes import BUILTIN_THEMES, get_theme_css


class TestBuiltinThemes:
    def test_is_list(self):
        assert isinstance(BUILTIN_THEMES, list)

    def test_contains_default(self):
        assert "default" in BUILTIN_THEMES

    def test_contains_academic(self):
        assert "academic" in BUILTIN_THEMES

    def test_contains_dark(self):
        assert "dark" in BUILTIN_THEMES

    def test_at_least_two_themes(self):
        assert len(BUILTIN_THEMES) >= 2


class TestGetThemeCss:
    @pytest.mark.parametrize("theme", ["default", "academic", "dark"])
    def test_loads_each_theme(self, theme):
        css = get_theme_css(theme)
        assert isinstance(css, str)
        assert len(css) > 0

    @pytest.mark.parametrize("theme", ["default", "academic", "dark"])
    def test_each_theme_has_page_rule(self, theme):
        css = get_theme_css(theme)
        assert "@page" in css

    @pytest.mark.parametrize("theme", ["default", "academic", "dark"])
    def test_each_theme_has_body_rule(self, theme):
        css = get_theme_css(theme)
        assert "body" in css

    def test_unknown_theme_raises_value_error(self):
        with pytest.raises(ValueError, match="Unknown theme"):
            get_theme_css("neon")

    def test_unknown_theme_error_lists_available(self):
        with pytest.raises(ValueError) as exc_info:
            get_theme_css("mystery")
        assert "default" in str(exc_info.value)

    def test_case_insensitive(self):
        css_lower = get_theme_css("default")
        css_upper = get_theme_css("DEFAULT")
        assert css_lower == css_upper

    def test_whitespace_stripped(self):
        css = get_theme_css("  default  ")
        assert isinstance(css, str)
        assert len(css) > 0

    def test_dark_theme_has_dark_background(self):
        css = get_theme_css("dark")
        # Dark theme should reference a dark background color
        assert "#1e1e1e" in css or "1e1e1e" in css
