"""Tests for snapshot_from_result with various result shapes."""

from unittest.mock import MagicMock

from analyzer.trend import snapshot_from_result


def _failure(status="failed"):
    f = MagicMock()
    f.status = status
    return f


class TestSnapshotFromResult:
    def test_all_failed(self):
        result = MagicMock()
        result.failures = [_failure("failed") for _ in range(5)]
        result.hypotheses = []
        result.framework = "pytest"
        result.elapsed_seconds = 2.0
        snap = snapshot_from_result(result)
        assert snap.failed == 5
        assert snap.passed == 0
        assert snap.top_hypothesis is None

    def test_mixed_statuses(self):
        result = MagicMock()
        result.failures = [_failure("failed"), _failure("passed"), _failure("skipped")]
        result.hypotheses = []
        result.framework = "jest"
        result.elapsed_seconds = 0.5
        snap = snapshot_from_result(result)
        assert snap.failed == 1
        assert snap.passed == 1
        assert snap.skipped == 1
        assert snap.total_tests == 3

    def test_with_hypotheses(self):
        result = MagicMock()
        result.failures = [_failure()]
        h = MagicMock()
        h.title = "config error"
        h.confidence = 92
        result.hypotheses = [h]
        result.framework = "playwright"
        result.elapsed_seconds = 3.0
        snap = snapshot_from_result(result)
        assert snap.top_hypothesis == "config error"
        assert snap.top_confidence == 92

    def test_no_elapsed(self):
        result = MagicMock(spec=[])
        result.failures = []
        result.hypotheses = []
        result.framework = "vitest"
        snap = snapshot_from_result(result)
        assert snap.elapsed_seconds == 0.0
