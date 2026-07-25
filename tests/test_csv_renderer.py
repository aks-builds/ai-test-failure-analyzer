"""Tests for the CSV report renderer."""

import csv
import io
from unittest.mock import MagicMock

from analyzer.render.csv import render_csv_report


def _make_result(failures=None, hypotheses=None):
    result = MagicMock()
    result.failures = failures or []
    result.hypotheses = hypotheses or []
    result.framework = "pytest"
    return result


def _make_failure(**kwargs):
    defaults = {
        "title": "test_example",
        "suite": "tests",
        "file": "test_foo.py",
        "line": 10,
        "status": "failed",
        "duration_ms": 150,
        "framework": "pytest",
        "error_message": "AssertionError: 1 != 2",
        "error_stack": None,
        "flakiness_score": None,
        "flakiness_category": None,
        "ctrf_extra": None,
    }
    defaults.update(kwargs)
    f = MagicMock()
    for k, v in defaults.items():
        setattr(f, k, v)
    return f


def _make_hypothesis(title="Config mismatch", confidence=85, category="config", affected=None):
    h = MagicMock()
    h.title = title
    h.confidence = confidence
    h.category = category
    h.affected_tests = affected or ["test_example"]
    return h


class TestCsvRenderer:
    def test_produces_valid_csv(self):
        result = _make_result(failures=[_make_failure()])
        output = render_csv_report(result)
        reader = csv.DictReader(io.StringIO(output))
        rows = list(reader)
        assert len(rows) == 1
        assert rows[0]["test_name"] == "test_example"
        assert rows[0]["status"] == "failed"

    def test_includes_hypothesis(self):
        hyp = _make_hypothesis()
        result = _make_result(
            failures=[_make_failure()],
            hypotheses=[hyp],
        )
        output = render_csv_report(result)
        reader = csv.DictReader(io.StringIO(output))
        rows = list(reader)
        assert rows[0]["hypothesis"] == "Config mismatch"
        assert rows[0]["confidence"] == "85"

    def test_multiple_rows(self):
        failures = [
            _make_failure(title="test_a", status="passed"),
            _make_failure(title="test_b", status="failed"),
            _make_failure(title="test_c", status="skipped"),
        ]
        result = _make_result(failures=failures)
        output = render_csv_report(result)
        reader = csv.DictReader(io.StringIO(output))
        rows = list(reader)
        assert len(rows) == 3

    def test_empty_results(self):
        result = _make_result()
        output = render_csv_report(result)
        reader = csv.DictReader(io.StringIO(output))
        rows = list(reader)
        assert len(rows) == 0

    def test_header_columns(self):
        result = _make_result(failures=[_make_failure()])
        output = render_csv_report(result)
        reader = csv.DictReader(io.StringIO(output))
        list(reader)
        assert "test_name" in reader.fieldnames
        assert "hypothesis" in reader.fieldnames
        assert "flakiness_score" in reader.fieldnames
