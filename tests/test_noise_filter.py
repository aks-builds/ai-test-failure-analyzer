"""Tests for the noise filter module."""

from unittest.mock import MagicMock

from analyzer.noise_filter import filter_hypotheses
from analyzer.workspace_scanner import WorkspaceProfile


def _hyp(title="h", confidence=50):
    h = MagicMock()
    h.title = title
    h.confidence = confidence
    h.category = "test"
    h.affected_tests = ["t1"]
    h.evidence_chain = []
    h.cluster_id = "c1"
    h.summary = title
    h.confidence_justification = "Medium"
    h.remediation = []
    h.buggy_location = None
    return h


def _profile():
    return WorkspaceProfile(
        mode="API_ONLY",
        source_roots=[],
        test_roots=[],
        noise_paths=[],
        noise_keywords=set(),
    )


class TestNoiseFilter:
    def test_returns_tuple(self):
        result = filter_hypotheses([_hyp()], _profile())
        assert isinstance(result, tuple)
        assert len(result) == 3

    def test_empty_input(self):
        filtered, suppressed, no_app = filter_hypotheses([], _profile())
        assert len(filtered) == 0

    def test_preserves_high_confidence(self):
        hyps = [_hyp(confidence=95)]
        filtered, _, _ = filter_hypotheses(hyps, _profile())
        assert len(filtered) >= 1

    def test_multiple_hypotheses(self):
        hyps = [_hyp(title=f"h{i}", confidence=90 - i * 10) for i in range(5)]
        filtered, _, _ = filter_hypotheses(hyps, _profile())
        assert isinstance(filtered, list)
