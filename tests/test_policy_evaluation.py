"""Tests for policy evaluation with AnalysisResult."""

from analyzer.orchestrator import AnalysisResult
from analyzer.policy import PolicyResult, evaluate_policies


def _result(**kw):
    defaults = dict(
        framework="pytest",
        failures=[],
        git={},
        logs={},
        config={},
        matrix=[],
        clusters=[],
        hypotheses=[],
        report_markdown="",
        elapsed_seconds=0.0,
    )
    defaults.update(kw)
    return AnalysisResult(**defaults)


class TestPolicyEvaluation:
    def test_empty_config_no_violations(self):
        results = evaluate_policies(_result(), {})
        assert isinstance(results, list)
        assert len(results) == 0

    def test_policy_result_fields(self):
        r = PolicyResult(name="max_failures", passed=True, message="ok")
        assert r.name == "max_failures"
        assert r.passed is True
        assert r.message == "ok"

    def test_max_failures_passes_on_zero(self):
        results = evaluate_policies(
            _result(failures=[]),
            {"max_failures": 10},
        )
        assert all(r.passed for r in results)
