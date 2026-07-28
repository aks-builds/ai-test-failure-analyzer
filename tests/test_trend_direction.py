"""Tests for trend direction computation."""

import time

from analyzer.trend import TrendSnapshot, compute_trend


def _snap(failed=5, total=10, ts_offset=0):
    return TrendSnapshot(
        timestamp=time.time() - ts_offset,
        framework="pytest",
        total_tests=total,
        failed=failed,
        passed=total - failed,
        skipped=0,
        hypothesis_count=1,
        top_hypothesis="h",
        top_confidence=80,
        elapsed_seconds=1.0,
        tags=[],
    )


class TestTrendDirection:
    def test_improving(self):
        history = [_snap(failed=10, ts_offset=100), _snap(failed=8, ts_offset=50)]
        trend = compute_trend(history, current_failed=3)
        assert trend == "v"

    def test_worsening(self):
        history = [_snap(failed=2, ts_offset=100), _snap(failed=3, ts_offset=50)]
        trend = compute_trend(history, current_failed=8)
        assert trend == "^"

    def test_stable(self):
        history = [_snap(failed=5, ts_offset=100), _snap(failed=5, ts_offset=50)]
        trend = compute_trend(history, current_failed=5)
        assert trend == "~"

    def test_empty_history(self):
        trend = compute_trend([], current_failed=5)
        assert trend == "~"
