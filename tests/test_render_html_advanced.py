"""Advanced tests for HTML report renderer."""

from analyzer.orchestrator import AnalysisResult
from analyzer.render.html import render_html_report


def _result(**kw):
    defaults = dict(
        framework="pytest",
        failures=[],
        git={},
        logs={},
        config={},
        matrix=[],
        clusters=[],
        hypotheses=[],
        report_markdown="",
        elapsed_seconds=0.0,
    )
    defaults.update(kw)
    return AnalysisResult(**defaults)


class TestHtmlRendererAdvanced:
    def test_empty_report_valid_html(self):
        html = render_html_report(_result())
        assert "<!doctype" in html.lower() or "<html" in html.lower()

    def test_contains_framework_name(self):
        html = render_html_report(_result(framework="playwright"))
        assert "playwright" in html.lower()

    def test_xss_escape_in_framework(self):
        html = render_html_report(_result(framework="<script>alert(1)</script>"))
        assert "<script>alert(1)</script>" not in html
