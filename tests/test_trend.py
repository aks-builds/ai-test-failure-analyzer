"""Tests for the trend tracking module."""

import time
from unittest.mock import MagicMock

from analyzer.trend import (
    TrendSnapshot,
    compute_trend,
    load_history,
    save_snapshot,
    snapshot_from_result,
)


def _snap(failed=5, ts=None):
    return TrendSnapshot(
        timestamp=ts or time.time(),
        framework="pytest",
        total_tests=20,
        failed=failed,
        passed=20 - failed,
        skipped=0,
        hypothesis_count=1,
    )


class TestSaveAndLoad:
    def test_roundtrip(self, tmp_path):
        snap = _snap(failed=3)
        save_snapshot(snap, workspace=tmp_path)
        history = load_history(workspace=tmp_path)
        assert len(history) == 1
        assert history[0].failed == 3
        assert history[0].framework == "pytest"

    def test_appends(self, tmp_path):
        save_snapshot(_snap(failed=1), workspace=tmp_path)
        save_snapshot(_snap(failed=2), workspace=tmp_path)
        save_snapshot(_snap(failed=3), workspace=tmp_path)
        history = load_history(workspace=tmp_path)
        assert len(history) == 3
        assert [s.failed for s in history] == [1, 2, 3]

    def test_limit(self, tmp_path):
        for i in range(10):
            save_snapshot(_snap(failed=i), workspace=tmp_path)
        history = load_history(workspace=tmp_path, limit=3)
        assert len(history) == 3
        assert history[0].failed == 7

    def test_empty_workspace(self, tmp_path):
        history = load_history(workspace=tmp_path)
        assert history == []

    def test_corrupt_lines_skipped(self, tmp_path):
        path = tmp_path / ".analyzer-history.jsonl"
        path.write_text(
            'not json\n{"timestamp":1,"framework":"x","total_tests":1,"failed":0,"passed":1,"skipped":0,"hypothesis_count":0}\n'
        )
        history = load_history(workspace=tmp_path)
        assert len(history) == 1


class TestComputeTrend:
    def test_upward(self):
        history = [_snap(failed=2) for _ in range(5)]
        assert compute_trend(history, current_failed=10) == "^"

    def test_downward(self):
        history = [_snap(failed=10) for _ in range(5)]
        assert compute_trend(history, current_failed=2) == "v"

    def test_stable(self):
        history = [_snap(failed=5) for _ in range(5)]
        assert compute_trend(history, current_failed=5) == "~"

    def test_too_few_entries(self):
        assert compute_trend([_snap()], current_failed=5) == "~"

    def test_empty(self):
        assert compute_trend([], current_failed=5) == "~"


class TestSnapshotFromResult:
    def test_builds_from_result(self):
        result = MagicMock()
        f1 = MagicMock()
        f1.status = "failed"
        f2 = MagicMock()
        f2.status = "passed"
        result.failures = [f1, f2]

        h = MagicMock()
        h.title = "Config issue"
        h.confidence = 85
        result.hypotheses = [h]
        result.framework = "jest"
        result.elapsed_seconds = 2.5

        snap = snapshot_from_result(result)
        assert snap.framework == "jest"
        assert snap.total_tests == 2
        assert snap.failed == 1
        assert snap.passed == 1
        assert snap.top_hypothesis == "Config issue"
        assert snap.top_confidence == 85
