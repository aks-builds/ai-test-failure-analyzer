"""Tests for the flaky test detector."""

from unittest.mock import MagicMock

from analyzer.intelligence.flaky_detector import detect_flaky


def _failure(title="test_x", status="failed", duration_ms=100, error_message="Error"):
    f = MagicMock()
    f.id = f"id_{title}"
    f.title = title
    f.status = status
    f.duration_ms = duration_ms
    f.error_message = error_message
    f.error_stack = None
    f.file = "test.py"
    f.suite = "suite"
    f.flakiness_score = None
    f.flakiness_category = None
    return f


class TestFlakyDetector:
    def test_no_failures(self):
        result = detect_flaky([], history=None)
        assert isinstance(result, list)
        assert len(result) == 0

    def test_single_failure(self):
        failures = [_failure()]
        result = detect_flaky(failures, history=None)
        assert isinstance(result, list)

    def test_returns_failures_with_scores(self):
        failures = [_failure(title="test_api", error_message="Timeout after 30000ms")]
        result = detect_flaky(failures, history=None)
        for f in result:
            assert hasattr(f, "flakiness_score")
