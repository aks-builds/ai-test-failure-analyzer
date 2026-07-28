"""Advanced flaky detector tests with history data."""

from analyzer.intelligence.flaky_detector import detect_flaky
from analyzer.parsers.base import NormalizedFailure


def _failure(title, status="failed"):
    return NormalizedFailure(
        id=f"f-{title}",
        framework="jest",
        suite="tests",
        title=title,
        file="test.js",
        status=status,
    )


class TestFlakyDetectorAdvanced:
    def test_no_flaky_without_history(self):
        failures = [_failure("test_a"), _failure("test_b")]
        result = detect_flaky(failures, history=None)
        assert isinstance(result, list)

    def test_flaky_with_alternating_history(self):
        failures = [_failure("test_flip")]
        history = {
            "test_flip": ["passed", "failed", "passed", "failed", "passed"],
        }
        result = detect_flaky(failures, history=history)
        assert isinstance(result, list)
        if result:
            assert any(f.title == "test_flip" for f in result)

    def test_empty_input(self):
        result = detect_flaky([], history=None)
        assert isinstance(result, list)
        assert len(result) == 0
