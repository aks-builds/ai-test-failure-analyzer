"""Tests for the markdown report renderer."""

from unittest.mock import MagicMock

from analyzer.render.markdown import render_markdown_report


def _make_failure(**kwargs):
    defaults = {
        "title": "test_foo",
        "suite": "tests",
        "file": "test_foo.py",
        "line": 10,
        "status": "failed",
        "duration_ms": 150,
        "framework": "pytest",
        "error_message": "assert 1 == 2",
        "error_stack": "line 10",
        "flakiness_score": None,
        "flakiness_category": None,
    }
    defaults.update(kwargs)
    f = MagicMock()
    for k, v in defaults.items():
        setattr(f, k, v)
    return f


def _make_hypothesis(title="Config issue", confidence=80, category="config"):
    h = MagicMock()
    h.title = title
    h.confidence = confidence
    h.category = category
    h.summary = "Config issue summary."
    h.affected_tests = ["test_foo"]
    h.evidence_chain = []
    h.buggy_location = None
    h.remediation = None
    return h


class TestMarkdownRenderer:
    def test_basic_output(self):
        output = render_markdown_report(
            failures=[_make_failure()],
            hypotheses=[_make_hypothesis()],
            framework="pytest",
        )
        assert "test_foo" in output
        assert "Config issue" in output

    def test_empty_failures(self):
        output = render_markdown_report(failures=[], hypotheses=[], framework="pytest")
        assert isinstance(output, str)

    def test_contains_confidence(self):
        output = render_markdown_report(
            failures=[_make_failure()],
            hypotheses=[_make_hypothesis(confidence=92)],
            framework="pytest",
        )
        assert "92" in output

    def test_multiple_hypotheses(self):
        hyps = [
            _make_hypothesis(title="Issue A", confidence=90),
            _make_hypothesis(title="Issue B", confidence=60),
        ]
        output = render_markdown_report(
            failures=[_make_failure()],
            hypotheses=hyps,
            framework="jest",
        )
        assert "Issue A" in output
        assert "Issue B" in output

    def test_elapsed_seconds(self):
        output = render_markdown_report(
            failures=[_make_failure()],
            hypotheses=[],
            framework="pytest",
            elapsed_seconds=5.5,
        )
        assert "5.5" in output or "5.50" in output
