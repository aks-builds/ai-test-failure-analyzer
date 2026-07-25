"""Tests for CSV report renderer."""

from unittest.mock import MagicMock

from analyzer.render.csv import render_csv_report


def _result():
    result = MagicMock()
    f = MagicMock()
    f.id = "f1"
    f.title = "test_login"
    f.status = "failed"
    f.message = "timeout"
    f.file = "test_auth.py"
    f.line = 42
    result.failures = [f]
    h = MagicMock()
    h.title = "test_login"
    h.confidence = 85
    h.root_cause = "auth service down"
    result.hypotheses = [h]
    result.framework = "pytest"
    return result


class TestCSVRenderer:
    def test_produces_csv_string(self):
        output = render_csv_report(_result())
        assert isinstance(output, str)
        assert "test_login" in output

    def test_csv_has_header(self):
        output = render_csv_report(_result())
        lines = output.strip().split("\n")
        assert len(lines) >= 2

    def test_empty_failures(self):
        result = MagicMock()
        result.failures = []
        result.hypotheses = []
        result.framework = "jest"
        output = render_csv_report(result)
        assert isinstance(output, str)
