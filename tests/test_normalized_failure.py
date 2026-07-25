"""Tests for the NormalizedFailure dataclass."""

from analyzer.parsers.base import NormalizedFailure, make_failure_id


class TestNormalizedFailure:
    def test_minimal_construction(self):
        fid = make_failure_id("pytest", "suite", "test_foo", "test.py")
        f = NormalizedFailure(id=fid, framework="pytest", suite="suite", title="test_foo", file="test.py")
        assert f.title == "test_foo"
        assert f.status == "failed"
        assert f.error_message is None

    def test_full_construction(self):
        fid = make_failure_id("pytest", "auth", "test_login", "test_auth.py")
        f = NormalizedFailure(
            id=fid,
            framework="pytest",
            suite="auth",
            title="test_login",
            file="test_auth.py",
            line=42,
            error_message="AssertionError",
            error_stack="line 42 in test_auth.py",
            duration_ms=150,
        )
        assert f.line == 42
        assert f.duration_ms == 150

    def test_default_optional_fields(self):
        fid = make_failure_id("pytest", "s", "t", "f.py")
        f = NormalizedFailure(id=fid, framework="pytest", suite="s", title="t", file="f.py")
        assert f.line is None
        assert f.duration_ms is None
        assert f.flakiness_score is None
        assert f.flakiness_category is None

    def test_status_values(self):
        for status in ("passed", "failed", "skipped"):
            fid = make_failure_id("pytest", "s", "t", "f.py")
            f = NormalizedFailure(
                id=fid, framework="pytest", suite="s", title="t", file="f.py", status=status
            )
            assert f.status == status

    def test_make_failure_id_deterministic(self):
        a = make_failure_id("pytest", "suite", "test_foo", "test.py")
        b = make_failure_id("pytest", "suite", "test_foo", "test.py")
        assert a == b
        assert len(a) == 16

    def test_to_dict(self):
        fid = make_failure_id("pytest", "s", "t", "f.py")
        f = NormalizedFailure(id=fid, framework="pytest", suite="s", title="t", file="f.py")
        d = f.to_dict()
        assert isinstance(d, dict)
        assert d["title"] == "t"
