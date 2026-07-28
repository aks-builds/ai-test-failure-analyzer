"""Tests for hypothesis generation module."""

from analyzer.hypothesis import Hypothesis


class TestHypothesisDataclass:
    def test_create_hypothesis(self):
        h = Hypothesis(
            cluster_id="c1",
            title="Connection timeout",
            summary="DNS failure",
            confidence=75,
            confidence_justification="log evidence",
            affected_tests=["test_connect"],
        )
        assert h.title == "Connection timeout"
        assert h.confidence == 75

    def test_to_dict(self):
        h = Hypothesis(
            cluster_id="c2",
            title="Auth failure",
            summary="Token expired",
            confidence=90,
            confidence_justification="config mismatch",
            affected_tests=["test_login"],
        )
        d = h.to_dict()
        assert isinstance(d, dict)
        assert d["title"] == "Auth failure"
        assert d["confidence"] == 90

    def test_evidence_chain_default(self):
        h = Hypothesis(
            cluster_id="c3",
            title="test",
            summary="s",
            confidence=50,
            confidence_justification="j",
            affected_tests=[],
        )
        assert h.evidence_chain == []
        assert h.remediation == []
        assert h.buggy_location is None
