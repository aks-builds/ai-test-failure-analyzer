"""Tests for the EvidenceBundle dataclass."""

from analyzer.evidence.bundle import EvidenceBundle


class TestEvidenceBundle:
    def test_empty_bundle(self):
        b = EvidenceBundle.empty("git")
        assert b.collector_name == "git"
        assert b.available is False
        assert b.nodes == []

    def test_empty_tier2(self):
        b = EvidenceBundle.empty("otel", tier="tier2")
        assert b.tier == "tier2"

    def test_construction(self):
        b = EvidenceBundle(
            collector_name="logs",
            tier="tier1",
            available=True,
            summary={"lines": 100},
        )
        assert b.available is True
        assert b.summary["lines"] == 100

    def test_legacy_dict(self):
        b = EvidenceBundle.empty("config")
        assert "available" in b.legacy
        assert b.legacy["available"] is False
