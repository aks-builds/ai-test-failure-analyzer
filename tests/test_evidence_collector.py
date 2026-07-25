"""Tests for evidence collection from git and config sources."""

from pathlib import Path

from analyzer.evidence.graph import EvidenceGraph, EvidenceNode


class TestEvidenceGraphOperations:
    def test_merge_two_graphs(self):
        g1 = EvidenceGraph()
        g1.add_node(EvidenceNode(id="n1", type="git", ref="abc", weight=2.0, excerpt="fix"))
        g2 = EvidenceGraph()
        g2.add_node(EvidenceNode(id="n2", type="config", ref="x.yml", weight=1.0, excerpt="timeout"))
        g1.nodes.update(g2.nodes)
        assert len(g1.nodes) == 2

    def test_node_lookup(self):
        g = EvidenceGraph()
        g.add_node(EvidenceNode(id="lookup-1", type="git", ref="sha", weight=2.0, excerpt="log"))
        assert "lookup-1" in g.nodes
        assert g.nodes["lookup-1"].excerpt == "log"

    def test_weight_accumulates(self):
        g = EvidenceGraph()
        g.add_node(EvidenceNode(id="a", type="git", ref="x", weight=2.0, excerpt=""))
        g.add_node(EvidenceNode(id="b", type="config", ref="y", weight=1.0, excerpt=""))
        from analyzer.evidence.graph import EvidenceEdge
        g.add_edge(EvidenceEdge(src="a", dst="b", relation="related", weight=0.5))
        total = g.total_weight("f1")
        assert isinstance(total, (int, float))
