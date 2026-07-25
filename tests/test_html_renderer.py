"""Tests for the HTML report renderer."""

from unittest.mock import MagicMock

from analyzer.render.html import render_html_report


def _make_result(failures=None, hypotheses=None):
    result = MagicMock()
    result.failures = failures or []
    result.hypotheses = hypotheses or []
    result.framework = "pytest"
    result.elapsed_seconds = 1.5
    result.phase_timings = {}
    return result


def _make_failure(**kwargs):
    defaults = {
        "title": "test_login",
        "suite": "auth",
        "file": "test_auth.py",
        "line": 42,
        "status": "failed",
        "duration_ms": 200,
        "framework": "pytest",
        "error_message": "AssertionError: 401 != 200",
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


def _make_hypothesis(title="Auth token expired", confidence=90, category="auth", affected=None):
    h = MagicMock()
    h.title = title
    h.confidence = confidence
    h.category = category
    h.summary = "The auth token expired causing 401 responses."
    h.affected_tests = affected or ["test_login"]
    h.evidence_chain = []
    h.buggy_location = None
    return h


class TestHtmlRenderer:
    def test_produces_valid_html(self):
        result = _make_result(failures=[_make_failure()])
        output = render_html_report(result)
        assert "<!DOCTYPE html>" in output
        assert "<html" in output
        assert "</html>" in output

    def test_contains_test_name(self):
        result = _make_result(failures=[_make_failure()])
        output = render_html_report(result)
        assert "test_login" in output

    def test_contains_hypothesis(self):
        hyp = _make_hypothesis()
        result = _make_result(
            failures=[_make_failure()],
            hypotheses=[hyp],
        )
        output = render_html_report(result)
        assert "Auth token expired" in output
        assert "90%" in output

    def test_escapes_html(self):
        f = _make_failure(error_message='<script>alert("xss")</script>')
        result = _make_result(failures=[f])
        output = render_html_report(result)
        assert "<script>" not in output
        assert "&lt;script&gt;" in output

    def test_stats_section(self):
        failures = [
            _make_failure(status="passed"),
            _make_failure(status="failed"),
            _make_failure(status="skipped"),
        ]
        result = _make_result(failures=failures)
        output = render_html_report(result)
        assert "Total Tests" in output
        assert "Failed" in output
        assert "Passed" in output

    def test_empty_results(self):
        result = _make_result()
        output = render_html_report(result)
        assert "<!DOCTYPE html>" in output
        assert "No hypotheses generated" in output

    def test_phase_timings(self):
        result = _make_result(failures=[_make_failure()])
        result.phase_timings = {"parse": 0.1, "evidence": 0.5}
        output = render_html_report(result)
        assert "Phase Timings" in output
        assert "parse" in output
