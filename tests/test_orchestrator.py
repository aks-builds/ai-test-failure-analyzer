"""Tests for the analysis orchestrator result class."""

from analyzer.orchestrator import AnalysisResult


class TestAnalysisResult:
    def test_create_minimal(self):
        result = AnalysisResult(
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
        assert result.framework == "pytest"
        assert result.failures == []

    def test_to_dict(self):
        result = AnalysisResult(
            framework="jest",
            failures=[],
            git={},
            logs={},
            config={},
            matrix=[],
            clusters=[],
            hypotheses=[],
            report_markdown="# Report",
            elapsed_seconds=1.5,
            phase_timings={"parse": 0.1},
        )
        d = result.to_dict()
        assert isinstance(d, dict)
        assert d["framework"] == "jest"
