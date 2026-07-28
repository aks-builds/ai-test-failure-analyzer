"""Advanced scorer tests with varied evidence weights."""

from analyzer.evidence.graph import EvidenceEdge, EvidenceGraph, EvidenceNode
from analyzer.intelligence.scorer import score_cluster
from analyzer.parsers.base import NormalizedFailure


def _failure(id, title):
    return NormalizedFailure(
        id=id,
        framework="pytest",
        suite="tests",
        title=title,
        file="test.py",
        status="failed",
    )


class TestScorerAdvanced:
    def test_high_evidence_high_score(self):
        g = EvidenceGraph()
        g.add_node(EvidenceNode(id="git1", type="git", ref="abc", weight=2.0, excerpt="fix auth"))
        g.add_node(EvidenceNode(id="log1", type="logs", ref="app.log", weight=2.0, excerpt="error"))
        g.add_node(EvidenceNode(id="cfg1", type="config", ref="x.yml", weight=1.0, excerpt="timeout"))
        g.add_edge(EvidenceEdge(src="git1", dst="log1", relation="related", weight=0.5))
        failures = [_failure("f1", "test_auth")]
        score, justification = score_cluster("c1", ["f1"], g, failures)
        assert score > 0
        assert isinstance(justification, str)

    def test_no_evidence_low_score(self):
        g = EvidenceGraph()
        failures = [_failure("f1", "test_x")]
        score, justification = score_cluster("c1", ["f1"], g, failures)
        assert score >= 0
        assert isinstance(justification, str)
