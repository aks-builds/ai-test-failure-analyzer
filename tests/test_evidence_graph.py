"""Tests for the EvidenceGraph data structure."""

from analyzer.evidence.graph import EvidenceEdge, EvidenceGraph, EvidenceNode


class TestEvidenceGraph:
    def test_empty_graph(self):
        g = EvidenceGraph()
        assert g.nodes == {}
        assert g.edges == []

    def test_add_node(self):
        g = EvidenceGraph()
        node = EvidenceNode(id="n1", type="failure", ref="test.py:10", weight=1.0, excerpt="err")
        g.add_node(node)
        assert "n1" in g.nodes
        assert g.nodes["n1"] is node

    def test_add_edge(self):
        g = EvidenceGraph()
        edge = EvidenceEdge(src="n1", dst="n2", relation="caused_by", weight=2.0)
        g.add_edge(edge)
        assert len(g.edges) == 1
        assert g.edges[0].src == "n1"

    def test_total_weight(self):
        g = EvidenceGraph()
        g.add_edge(EvidenceEdge(src="f1", dst="c1", relation="caused_by", weight=2.0))
        g.add_edge(EvidenceEdge(src="f1", dst="c2", relation="related_to", weight=1.0))
        g.add_edge(EvidenceEdge(src="f2", dst="c1", relation="caused_by", weight=1.5))
        assert g.total_weight("f1") == 3.0
        assert g.total_weight("f2") == 1.5
        assert g.total_weight("f3") == 0.0


class TestEvidenceNode:
    def test_dataclass_fields(self):
        n = EvidenceNode(id="x", type="commit", ref="abc", weight=2.0, excerpt="changed config")
        assert n.id == "x"
        assert n.type == "commit"
        assert n.weight == 2.0

    def test_tier1_weight(self):
        n = EvidenceNode(id="n", type="log_line", ref="app.log:42", weight=2.0, excerpt="ERROR")
        assert n.weight >= 2.0

    def test_tier2_weight(self):
        n = EvidenceNode(id="n", type="dep_change", ref="package.json", weight=1.0, excerpt="bumped v")
        assert n.weight == 1.0


class TestEvidenceEdge:
    def test_relations(self):
        for rel in ("caused_by", "co_occurs_with", "related_to", "contradicts"):
            e = EvidenceEdge(src="a", dst="b", relation=rel, weight=1.0)
            assert e.relation == rel
