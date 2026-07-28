"""Advanced NormalizedFailure tests."""

from analyzer.parsers.base import NormalizedFailure


class TestNormalizedFailureAdvanced:
    def test_http_field(self):
        f = NormalizedFailure(
            id="f1",
            framework="newman",
            suite="api",
            title="GET /users",
            file="collection.json",
            status="failed",
            http={"status_got": 500, "status_expected": 200},
        )
        assert f.http["status_got"] == 500

    def test_expected_actual(self):
        f = NormalizedFailure(
            id="f2",
            framework="jest",
            suite="unit",
            title="test_add",
            file="math.test.js",
            status="failed",
            expected="4",
            actual="5",
        )
        assert f.expected == "4"
        assert f.actual == "5"

    def test_error_stack(self):
        f = NormalizedFailure(
            id="f3",
            framework="pytest",
            suite="tests",
            title="test_x",
            file="test.py",
            status="failed",
            error_stack="Traceback...\nAssertionError",
        )
        assert "Traceback" in f.error_stack
