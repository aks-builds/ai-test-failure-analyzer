"""Tests for the failure ID generation."""

from analyzer.parsers.base import make_failure_id


class TestMakeFailureId:
    def test_deterministic(self):
        id1 = make_failure_id("pytest", "tests.test_api", "test_login", "tests/test_api.py")
        id2 = make_failure_id("pytest", "tests.test_api", "test_login", "tests/test_api.py")
        assert id1 == id2

    def test_different_inputs(self):
        id1 = make_failure_id("pytest", "suite_a", "test_x", "a.py")
        id2 = make_failure_id("pytest", "suite_b", "test_y", "b.py")
        assert id1 != id2

    def test_returns_string(self):
        fid = make_failure_id("jest", "api", "should work", "api.test.js")
        assert isinstance(fid, str)
        assert len(fid) > 0

    def test_framework_matters(self):
        id1 = make_failure_id("pytest", "s", "t", "f.py")
        id2 = make_failure_id("jest", "s", "t", "f.py")
        assert id1 != id2
