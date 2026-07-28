"""Advanced policy engine tests: edge cases."""

from unittest.mock import MagicMock

from analyzer.policy import PolicyResult, all_passed, evaluate_policies


class TestPolicyEdgeCases:
    def test_empty_config(self):
        result = MagicMock()
        result.failures = []
        result.hypotheses = []
        outcomes = evaluate_policies(result, {})
        assert all_passed(outcomes)

    def test_all_policies_combined(self):
        result = MagicMock()
        f = MagicMock()
        f.flakiness_score = 0.0
        result.failures = [f]
        h = MagicMock()
        h.confidence = 80
        result.hypotheses = [h]
        config = {
            "max_failures": 5,
            "min_confidence": 50,
            "no_flaky": True,
        }
        outcomes = evaluate_policies(result, config)
        assert all_passed(outcomes)

    def test_policy_result_has_name_and_passed(self):
        pr = PolicyResult(name="test_policy", passed=True, message="ok")
        assert pr.name == "test_policy"
        assert pr.passed is True
        assert pr.message == "ok"
