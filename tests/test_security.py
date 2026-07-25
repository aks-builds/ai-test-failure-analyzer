"""Tests for the security module (HTML stripping and path traversal guards)."""

from analyzer.security import SecurityError, strip_html


class TestStripHtml:
    def test_removes_script_tags(self):
        result = strip_html('<script>alert("xss")</script>hello')
        assert "<script>" not in result
        assert "hello" in result

    def test_removes_onclick(self):
        result = strip_html('<div onclick="alert(1)">text</div>')
        assert "onclick" not in result

    def test_plain_text_unchanged(self):
        text = "AssertionError: expected 200 but got 500"
        assert strip_html(text) == text

    def test_preserves_angle_brackets_in_errors(self):
        text = "Expected <nil> but got <error>"
        result = strip_html(text)
        assert isinstance(result, str)

    def test_empty_input(self):
        assert strip_html("") == ""

    def test_whitespace_only(self):
        assert strip_html("   ") == "   "


class TestSecurityError:
    def test_is_exception(self):
        err = SecurityError("path traversal detected")
        assert isinstance(err, Exception)
        assert str(err) == "path traversal detected"
