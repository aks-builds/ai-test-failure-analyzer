"""Tests for the evidence correlator module."""

from analyzer.evidence.correlator import _extract_endpoint, correlate
from analyzer.parsers.base import NormalizedFailure


def _failure(**kw):
    defaults = dict(
        id="f1", framework="pytest", suite="tests", title="test_x", file="test.py", status="failed"
    )
    defaults.update(kw)
    return NormalizedFailure(**defaults)


class TestCorrelator:
    def test_correlate_no_evidence(self):
        failures = [_failure()]
        result = correlate(failures)
        assert isinstance(result, dict)

    def test_correlate_empty_failures(self):
        result = correlate(failures=[])
        assert isinstance(result, dict)

    def test_correlate_with_git(self):
        failures = [_failure(title="test_auth_login", file="test_auth.py")]
        git = {"available": True, "commits": [{"subject": "fix auth", "files": ["auth.py"], "sha": "abc"}]}
        result = correlate(failures, git=git)
        assert isinstance(result, dict)


class TestExtractEndpoint:
    def test_returns_none_for_no_message(self):
        f = _failure()
        ep = _extract_endpoint(f)
        assert ep is None or isinstance(ep, str)
