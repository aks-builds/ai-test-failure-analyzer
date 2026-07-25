"""Integration tests for the trend tracking module."""

import time

from analyzer.trend import (
    TrendSnapshot,
    compute_trend,
    load_history,
    save_snapshot,
    snapshot_from_result,
)


def _snap(failed=3, passed=7, skipped=0):
    return TrendSnapshot(
        timestamp=time.time(),
        framework="pytest",
        total_tests=failed + passed + skipped,
        failed=failed,
        passed=passed,
        skipped=skipped,
        hypothesis_count=1,
        top_hypothesis="timeout",
        top_confidence=80,
    )


class TestTrendPersistence:
    def test_save_and_load(self, tmp_path):
        snap = _snap(failed=3)
        save_snapshot(snap, workspace=tmp_path)
        history = load_history(workspace=tmp_path)
        assert len(history) == 1
        assert history[0].failed == 3

    def test_multiple_snapshots(self, tmp_path):
        for i in range(5):
            save_snapshot(_snap(failed=5 - i, passed=5 + i), workspace=tmp_path)
        history = load_history(workspace=tmp_path)
        assert len(history) == 5

    def test_empty_history(self, tmp_path):
        sub = tmp_path / "empty_subdir"
        sub.mkdir()
        history = load_history(workspace=sub)
        assert history == []

    def test_load_limit(self, tmp_path):
        for _ in range(10):
            save_snapshot(_snap(), workspace=tmp_path)
        history = load_history(workspace=tmp_path, limit=3)
        assert len(history) == 3


class TestComputeTrend:
    def test_improving_trend(self):
        history = [_snap(failed=8), _snap(failed=6), _snap(failed=4)]
        trend = compute_trend(history, current_failed=1)
        assert trend == "v"

    def test_worsening_trend(self):
        history = [_snap(failed=1), _snap(failed=2)]
        trend = compute_trend(history, current_failed=10)
        assert trend == "^"

    def test_stable_trend(self):
        history = [_snap(failed=5), _snap(failed=5), _snap(failed=5)]
        trend = compute_trend(history, current_failed=5)
        assert trend == "~"

    def test_no_history(self):
        trend = compute_trend([], current_failed=5)
        assert trend == "~"

    def test_single_entry(self):
        trend = compute_trend([_snap(failed=3)], current_failed=3)
        assert trend == "~"


class TestSnapshotFromResult:
    def test_from_mock_result(self):
        from unittest.mock import MagicMock

        result = MagicMock()
        f1 = MagicMock()
        f1.status = "failed"
        f2 = MagicMock()
        f2.status = "passed"
        result.failures = [f1, f2]
        h = MagicMock()
        h.title = "timeout"
        h.confidence = 85
        result.hypotheses = [h]
        result.framework = "jest"
        result.elapsed_seconds = 1.5

        snap = snapshot_from_result(result)
        assert snap.failed == 1
        assert snap.passed == 1
        assert snap.top_hypothesis == "timeout"
        assert snap.top_confidence == 85
