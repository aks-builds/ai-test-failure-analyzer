"""Tests for the failure clusterer (v2)."""

from unittest.mock import MagicMock

from analyzer.evidence.graph import EvidenceGraph
from analyzer.intelligence.clusterer import cluster_failures_v2


def _failure(title="test_x", error_message="Error", file="test.py"):
    f = MagicMock()
    f.id = f"id_{title}"
    f.title = title
    f.error_message = error_message
    f.error_stack = None
    f.file = file
    f.suite = "suite"
    f.status = "failed"
    f.framework = "pytest"
    f.http = None
    f.line = None
    f.duration_ms = 100
    return f


class TestClusterer:
    def test_empty_input(self):
        clusters = cluster_failures_v2([], graph=EvidenceGraph())
        assert clusters == []

    def test_single_failure(self):
        clusters = cluster_failures_v2([_failure()], graph=EvidenceGraph())
        assert len(clusters) >= 1

    def test_returns_dicts(self):
        clusters = cluster_failures_v2([_failure()], graph=EvidenceGraph())
        assert all(isinstance(c, dict) for c in clusters)
