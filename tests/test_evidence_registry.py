"""Tests for the evidence collector registry."""

from pathlib import Path

from analyzer.evidence.registry import EvidenceRegistry
from analyzer.evidence.collector import EvidenceCollector


class TestEvidenceRegistry:
    def test_register_and_list(self):
        reg = EvidenceRegistry()
        assert len(reg._collectors) == 0

    def test_collect_all_empty(self, tmp_path):
        reg = EvidenceRegistry()
        results = reg.collect_all(workspace=tmp_path, profile=None)
        assert results == {}

    def test_evidence_collector_has_abstract_methods(self):
        assert hasattr(EvidenceCollector, "is_available")
        assert hasattr(EvidenceCollector, "collect")
