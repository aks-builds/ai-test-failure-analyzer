"""Tests for the hypothesis scorer."""

from unittest.mock import MagicMock

from analyzer.evidence.graph import EvidenceEdge, EvidenceGraph, EvidenceNode
from analyzer.intelligence.scorer import score_cluster


def _failure(fid="f1", flakiness_score=None):
    f = MagicMock()
    f.id = fid
    f.flakiness_score = flakiness_score
    return f


def _graph_with_evidence():
    g = EvidenceGraph()
    g.add_node(EvidenceNode(id="f1", type="failure", ref="test.py:10", weight=1.0, excerpt="AssertionError"))
    g.add_node(EvidenceNode(id="c1", type="commit", ref="abc123", weight=2.0, excerpt="changed config"))
    g.add_edge(EvidenceEdge(src="f1", dst="c1", relation="caused_by", weight=2.0))
    return g


class TestScorer:
    def test_no_evidence(self):
        g = EvidenceGraph()
        score, justification = score_cluster("cluster_0", ["f1"], g, [_failure()])
        assert 10 <= score <= 40
        assert justification == "test output only"

    def test_with_tier1_evidence(self):
        g = _graph_with_evidence()
        score, justification = score_cluster("cluster_0", ["f1"], g, [_failure()])
        assert score > 10
        assert "Tier-1" in justification

    def test_flaky_penalty(self):
        g = _graph_with_evidence()
        no_flaky_score, _ = score_cluster("cluster_0", ["f1"], g, [_failure()])
        flaky_score, just = score_cluster("cluster_0", ["f1"], g, [_failure(flakiness_score=0.9)])
        assert flaky_score <= no_flaky_score
        assert "flake" in just

    def test_score_clamped(self):
        g = EvidenceGraph()
        score, _ = score_cluster("cluster_0", ["f1"], g, [_failure()])
        assert 10 <= score <= 98
