"""Tests for HTML report renderer."""

from unittest.mock import MagicMock

from analyzer.render.html import _esc, _confidence_color, _status_badge


class TestHTMLHelpers:
    def test_escape_html(self):
        assert "&lt;" in _esc("<script>")
        assert "&amp;" in _esc("a & b")

    def test_confidence_color_high(self):
        color = _confidence_color(90)
        assert isinstance(color, str)
        assert len(color) > 0

    def test_confidence_color_low(self):
        color = _confidence_color(20)
        assert isinstance(color, str)

    def test_status_badge_failed(self):
        badge = _status_badge("failed")
        assert isinstance(badge, str)
        assert "failed" in badge.lower()

    def test_status_badge_passed(self):
        badge = _status_badge("passed")
        assert "passed" in badge.lower()

    def test_escape_quotes(self):
        assert "&quot;" in _esc('"hello"') or '"' not in _esc('"hello"').replace("&quot;", "")
