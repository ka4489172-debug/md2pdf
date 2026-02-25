"""Tests for md2pdf.highlighter."""

import pytest
from md2pdf.highlighter import highlight_code, highlight_css, _resolve_lexer


class TestHighlightCode:
    def test_returns_string(self):
        result = highlight_code("x = 1", "python")
        assert isinstance(result, str)

    def test_python_produces_spans(self):
        result = highlight_code("def foo(): pass", "python")
        assert "<span" in result

    def test_javascript_highlighted(self):
        result = highlight_code("function f() {}", "javascript")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_unknown_language_falls_back(self):
        # Should not raise; falls back to auto-detection or plain text
        result = highlight_code("hello world", "totally_unknown_lang_xyz")
        assert isinstance(result, str)

    def test_none_language_auto_detects(self):
        result = highlight_code("print('hi')", None)
        assert isinstance(result, str)

    def test_empty_code_string(self):
        result = highlight_code("", "python")
        assert isinstance(result, str)

    def test_multiline_code(self):
        code = "for i in range(10):\n    print(i)\n"
        result = highlight_code(code, "python")
        assert isinstance(result, str)
        assert len(result) > len(code)  # should have markup added

    def test_html_language(self):
        result = highlight_code("<div>hello</div>", "html")
        assert isinstance(result, str)

    def test_sql_language(self):
        result = highlight_code("SELECT * FROM users;", "sql")
        assert isinstance(result, str)


class TestHighlightCss:
    def test_returns_string(self):
        css = highlight_css()
        assert isinstance(css, str)

    def test_contains_highlight_class(self):
        css = highlight_css()
        assert ".highlight" in css

    def test_non_empty(self):
        css = highlight_css()
        assert len(css) > 0


class TestResolveLexer:
    def test_known_language_returns_correct_lexer(self):
        from pygments.lexers import PythonLexer
        lexer = _resolve_lexer("def f(): pass", "python")
        assert isinstance(lexer, PythonLexer)

    def test_unknown_language_returns_a_lexer(self):
        from pygments.lexer import Lexer
        lexer = _resolve_lexer("anything", "notareallanguage999")
        assert isinstance(lexer, Lexer)

    def test_none_language_returns_a_lexer(self):
        from pygments.lexer import Lexer
        lexer = _resolve_lexer("x = 1 + 2", None)
        assert isinstance(lexer, Lexer)
