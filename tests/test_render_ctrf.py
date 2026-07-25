"""Tests for the CTRF report renderer."""

import json
from unittest.mock import MagicMock

from analyzer.render.ctrf import render_ctrf_report


def _make_result(failures=None, hypotheses=None):
    result = MagicMock()
    result.failures = failures or []
    result.hypotheses = hypotheses or []
    result.framework = "pytest"
    result.elapsed_seconds = 2.0
    return result


def _make_failure(**kwargs):
    defaults = {
        "title": "test_create",
        "suite": "users",
        "file": "test_users.py",
        "line": 20,
        "status": "failed",
        "duration_ms": 300,
        "framework": "pytest",
        "error_message": "IntegrityError",
        "error_stack": "line 20 in test_users.py",
        "flakiness_score": None,
        "flakiness_category": None,
        "ctrf_extra": None,
    }
    defaults.update(kwargs)
    f = MagicMock()
    for k, v in defaults.items():
        setattr(f, k, v)
    return f


def _make_hypothesis(title="Duplicate key", confidence=88, affected=None):
    h = MagicMock()
    h.title = title
    h.confidence = confidence
    h.category = "data"
    h.summary = "Duplicate key constraint violation."
    h.affected_tests = affected or ["test_create"]
    h.evidence_chain = []
    h.buggy_location = None
    return h


class TestCtrfRenderer:
    def test_valid_json(self):
        result = _make_result(failures=[_make_failure()])
        output = render_ctrf_report(result)
        parsed = json.loads(output)
        assert "results" in parsed

    def test_summary_counts(self):
        failures = [
            _make_failure(status="passed"),
            _make_failure(status="failed"),
            _make_failure(status="skipped"),
        ]
        result = _make_result(failures=failures)
        output = render_ctrf_report(result)
        parsed = json.loads(output)
        summary = parsed["results"]["summary"]
        assert summary["passed"] == 1
        assert summary["failed"] == 1
        assert summary["skipped"] == 1
        assert summary["tests"] == 3

    def test_includes_tool_info(self):
        result = _make_result(failures=[_make_failure()])
        output = render_ctrf_report(result)
        parsed = json.loads(output)
        assert parsed["results"]["tool"]["name"] == "ai-test-failure-analyzer"

    def test_hypothesis_in_ai_field(self):
        hyp = _make_hypothesis()
        result = _make_result(
            failures=[_make_failure()],
            hypotheses=[hyp],
        )
        output = render_ctrf_report(result)
        parsed = json.loads(output)
        test = parsed["results"]["tests"][0]
        assert "ai" in test
        assert "Duplicate key" in test["ai"]

    def test_empty_results(self):
        result = _make_result()
        output = render_ctrf_report(result)
        parsed = json.loads(output)
        assert parsed["results"]["summary"]["tests"] == 0
