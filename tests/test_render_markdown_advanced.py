"""Advanced tests for Markdown report renderer."""

from analyzer.render.markdown import render_markdown_report


class TestMarkdownRenderer:
    def test_empty_report(self):
        md = render_markdown_report(failures=[], hypotheses=[])
        assert isinstance(md, str)

    def test_report_with_framework(self):
        md = render_markdown_report(failures=[], hypotheses=[], framework="pytest")
        assert isinstance(md, str)

    def test_report_with_elapsed(self):
        md = render_markdown_report(failures=[], hypotheses=[], elapsed_seconds=2.5)
        assert isinstance(md, str)
