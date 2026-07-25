"""Advanced evidence bundle tests."""

from analyzer.evidence.bundle import EvidenceBundle


class TestEvidenceBundleAdvanced:
    def test_create_tier1(self):
        b = EvidenceBundle(collector_name="git", tier="tier1", available=True)
        assert b.collector_name == "git"
        assert b.tier == "tier1"
        assert b.available is True

    def test_create_tier2(self):
        b = EvidenceBundle(collector_name="config", tier="tier2", available=False)
        assert b.tier == "tier2"
        assert b.available is False

    def test_default_nodes_empty(self):
        b = EvidenceBundle(collector_name="logs", tier="tier1", available=True)
        assert b.nodes == []
