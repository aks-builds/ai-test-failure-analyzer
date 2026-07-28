"""Advanced clusterer tests with multi-failure input."""

from analyzer.evidence.graph import EvidenceGraph
from analyzer.intelligence.clusterer import cluster_failures_v2
from analyzer.parsers.base import NormalizedFailure


def _failure(id, title, msg=""):
    return NormalizedFailure(
        id=id,
        framework="pytest",
        suite="tests",
        title=title,
        file="test.py",
        status="failed",
        error_message=msg,
    )


class TestClustererAdvanced:
    def test_similar_failures_cluster(self):
        failures = [
            _failure("f1", "test_login_timeout", "timeout after 5000ms"),
            _failure("f2", "test_signup_timeout", "timeout after 5000ms"),
            _failure("f3", "test_database_error", "connection refused"),
        ]
        g = EvidenceGraph()
        clusters = cluster_failures_v2(failures, g)
        assert isinstance(clusters, list)
        assert len(clusters) >= 1

    def test_single_failure(self):
        failures = [_failure("f1", "test_x", "error")]
        g = EvidenceGraph()
        clusters = cluster_failures_v2(failures, g)
        assert len(clusters) == 1

    def test_empty_failures(self):
        g = EvidenceGraph()
        clusters = cluster_failures_v2([], g)
        assert clusters == []
