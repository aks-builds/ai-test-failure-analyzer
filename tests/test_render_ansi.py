"""Tests for the ANSI report renderer."""

import io
from unittest.mock import MagicMock

from rich.console import Console

from analyzer.render.ansi import render_ansi_report


def _make_failure(**kwargs):
    defaults = {
        "title": "test_api",
        "suite": "api",
        "file": "test_api.py",
        "line": 15,
        "status": "failed",
        "duration_ms": 100,
        "framework": "pytest",
        "error_message": "ConnectionError",
        "error_stack": None,
        "flakiness_score": None,
        "flakiness_category": None,
    }
    defaults.update(kwargs)
    f = MagicMock()
    for k, v in defaults.items():
        setattr(f, k, v)
    return f


def _make_hypothesis(title="Timeout", confidence=75):
    h = MagicMock()
    h.title = title
    h.confidence = confidence
    h.category = "network"
    h.summary = "Network timeout."
    h.affected_tests = ["test_api"]
    h.evidence_chain = []
    h.buggy_location = None
    h.remediation = []
    h.confidence_justification = "Medium"
    return h


def _capture_ansi(**kwargs):
    buf = io.StringIO()
    console = Console(file=buf, force_terminal=True, width=120)
    render_ansi_report(console=console, **kwargs)
    return buf.getvalue()


class TestAnsiRenderer:
    def test_basic_output(self):
        output = _capture_ansi(
            failures=[_make_failure()],
            hypotheses=[_make_hypothesis()],
            framework="pytest",
        )
        assert "test_api" in output

    def test_empty_failures(self):
        output = _capture_ansi(failures=[], hypotheses=[], framework="pytest")
        assert isinstance(output, str)

    def test_contains_hypothesis_title(self):
        output = _capture_ansi(
            failures=[_make_failure()],
            hypotheses=[_make_hypothesis(title="DNS failure")],
            framework="pytest",
        )
        assert "DNS failure" in output
