"""Advanced tests for ANSI terminal renderer."""

from io import StringIO

from rich.console import Console

from analyzer.render.ansi import render_ansi_report


class TestAnsiRendererAdvanced:
    def test_empty_report(self):
        buf = StringIO()
        console = Console(file=buf, force_terminal=True)
        render_ansi_report(console, failures=[], hypotheses=[])
        output = buf.getvalue()
        assert isinstance(output, str)

    def test_with_framework(self):
        buf = StringIO()
        console = Console(file=buf, force_terminal=True)
        render_ansi_report(console, failures=[], hypotheses=[], framework="playwright")
        output = buf.getvalue()
        assert isinstance(output, str)
