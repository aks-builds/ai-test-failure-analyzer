"""Integration tests for policy engine with rc_config."""

from pathlib import Path
from unittest.mock import MagicMock

from analyzer.policy import evaluate_policies, all_passed
from analyzer.rc_config import load_rc_config


def _result(n_failed=2, n_passed=8, top_confidence=80, flakiness=0.0):
    r = MagicMock()
    failures = []
    for i in range(n_failed):
        f = MagicMock()
        f.status = "failed"
        f.flakiness_score = flakiness
        failures.append(f)
    for i in range(n_passed):
        f = MagicMock()
        f.status = "passed"
        f.flakiness_score = 0.0
        failures.append(f)
    r.failures = failures
    h = MagicMock()
    h.confidence = top_confidence
    r.hypotheses = [h]
    return r


class TestPolicyWithConfig:
    def test_rc_config_policy_section(self, tmp_path):
        config_file = tmp_path / ".analyzerrc.yaml"
        config_file.write_text(
            "policy:\n"
            "  max_failures: 5\n"
            "  min_confidence: 50\n"
            "  no_flaky: true\n"
        )
        rc = load_rc_config(workspace=tmp_path)
        policy = rc.raw.get("policy", {})
        result = _result(n_failed=2, top_confidence=80)
        checks = evaluate_policies(result, policy)
        assert len(checks) == 3
        assert all_passed(checks)

    def test_policy_fails_on_too_many_failures(self, tmp_path):
        config_file = tmp_path / ".analyzerrc.yaml"
        config_file.write_text("policy:\n  max_failures: 1\n")
        rc = load_rc_config(workspace=tmp_path)
        policy = rc.raw.get("policy", {})
        result = _result(n_failed=5)
        checks = evaluate_policies(result, policy)
        assert not all_passed(checks)

    def test_no_policy_section(self, tmp_path):
        config_file = tmp_path / ".analyzerrc.yaml"
        config_file.write_text("output_format: json\n")
        rc = load_rc_config(workspace=tmp_path)
        policy = rc.raw.get("policy", {})
        checks = evaluate_policies(_result(), policy)
        assert checks == []
