"""Tests for the policy engine."""

from unittest.mock import MagicMock

from analyzer.policy import (
    PolicyResult,
    all_passed,
    check_max_failures,
    check_min_confidence,
    check_no_flaky,
    evaluate_policies,
)


def _result(failures=None, hypotheses=None):
    r = MagicMock()
    r.failures = failures or []
    r.hypotheses = hypotheses or []
    return r


def _failure(status="failed", flakiness_score=None):
    f = MagicMock()
    f.status = status
    f.flakiness_score = flakiness_score
    return f


def _hypothesis(confidence=80):
    h = MagicMock()
    h.confidence = confidence
    return h


class TestMaxFailures:
    def test_passes_under_threshold(self):
        r = _result(failures=[_failure(status="failed")])
        result = check_max_failures(r, threshold=5)
        assert result.passed is True

    def test_fails_over_threshold(self):
        failures = [_failure(status="failed") for _ in range(10)]
        r = _result(failures=failures)
        result = check_max_failures(r, threshold=5)
        assert result.passed is False

    def test_exact_threshold(self):
        failures = [_failure(status="failed") for _ in range(5)]
        r = _result(failures=failures)
        result = check_max_failures(r, threshold=5)
        assert result.passed is True

    def test_ignores_passed_tests(self):
        failures = [_failure(status="passed") for _ in range(20)]
        r = _result(failures=failures)
        result = check_max_failures(r, threshold=0)
        assert result.passed is True


class TestMinConfidence:
    def test_passes_above_threshold(self):
        r = _result(hypotheses=[_hypothesis(90)])
        result = check_min_confidence(r, threshold=70)
        assert result.passed is True

    def test_fails_below_threshold(self):
        r = _result(hypotheses=[_hypothesis(30)])
        result = check_min_confidence(r, threshold=70)
        assert result.passed is False

    def test_no_hypotheses(self):
        r = _result()
        result = check_min_confidence(r, threshold=70)
        assert result.passed is True


class TestNoFlaky:
    def test_no_flaky_tests(self):
        r = _result(failures=[_failure(flakiness_score=0.1)])
        result = check_no_flaky(r)
        assert result.passed is True

    def test_flaky_detected(self):
        r = _result(failures=[_failure(flakiness_score=0.8)])
        result = check_no_flaky(r)
        assert result.passed is False


class TestEvaluatePolicies:
    def test_multiple_policies(self):
        r = _result(
            failures=[_failure(status="failed")],
            hypotheses=[_hypothesis(85)],
        )
        results = evaluate_policies(r, {"max_failures": 5, "min_confidence": 50})
        assert len(results) == 2
        assert all(pr.passed for pr in results)

    def test_empty_config(self):
        r = _result()
        results = evaluate_policies(r, {})
        assert results == []


class TestAllPassed:
    def test_all_true(self):
        results = [PolicyResult("a", True, "ok"), PolicyResult("b", True, "ok")]
        assert all_passed(results) is True

    def test_one_false(self):
        results = [PolicyResult("a", True, "ok"), PolicyResult("b", False, "fail")]
        assert all_passed(results) is False

    def test_empty(self):
        assert all_passed([]) is True
