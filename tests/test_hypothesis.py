"""Tests for the Hypothesis dataclass and formation logic."""

from analyzer.hypothesis import Hypothesis


class TestHypothesis:
    def test_construction(self):
        h = Hypothesis(
            cluster_id="c1",
            title="Config mismatch",
            summary="DB config differs between test and prod.",
            confidence=85,
            confidence_justification="High: git+config evidence",
            affected_tests=["test_connect"],
        )
        assert h.title == "Config mismatch"
        assert h.confidence == 85
        assert len(h.affected_tests) == 1

    def test_to_dict(self):
        h = Hypothesis(
            cluster_id="c2",
            title="Timeout",
            summary="Network timeout in CI.",
            confidence=70,
            confidence_justification="Medium",
            affected_tests=["test_api"],
        )
        d = h.to_dict()
        assert d["title"] == "Timeout"
        assert d["confidence"] == 70
        assert isinstance(d, dict)
        assert "cluster_id" in d

    def test_confidence_range(self):
        h = Hypothesis(
            cluster_id="c3",
            title="t",
            summary="s",
            confidence=0,
            confidence_justification="Low",
            affected_tests=[],
        )
        assert h.confidence == 0
        h2 = Hypothesis(
            cluster_id="c4",
            title="t",
            summary="s",
            confidence=100,
            confidence_justification="Certain",
            affected_tests=[],
        )
        assert h2.confidence == 100

    def test_multiple_affected_tests(self):
        h = Hypothesis(
            cluster_id="c5",
            title="Shared fixture",
            summary="Broken setup fixture.",
            confidence=90,
            confidence_justification="High",
            affected_tests=["test_a", "test_b", "test_c"],
        )
        assert len(h.affected_tests) == 3

    def test_default_evidence_chain(self):
        h = Hypothesis(
            cluster_id="c6",
            title="t",
            summary="s",
            confidence=50,
            confidence_justification="Medium",
            affected_tests=[],
        )
        assert h.evidence_chain == []
        assert h.remediation == []
        assert h.buggy_location is None
