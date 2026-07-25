"""CSV export renderer. One row per failure, hypothesis columns appended."""

from __future__ import annotations

import csv
import io

from analyzer.hypothesis import Hypothesis
from analyzer.orchestrator import AnalysisResult

_COLUMNS = [
    "test_name",
    "suite",
    "file",
    "line",
    "status",
    "duration_ms",
    "framework",
    "error_message",
    "hypothesis",
    "confidence",
    "root_cause_category",
    "flakiness_score",
    "flakiness_category",
]


def _find_hypothesis(title: str, hypotheses: list[Hypothesis]) -> Hypothesis | None:
    for h in hypotheses:
        if title in h.affected_tests:
            return h
    return None


def render_csv_report(result: AnalysisResult) -> str:
    """Render analysis result as CSV string."""
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=_COLUMNS, extrasaction="ignore")
    writer.writeheader()

    for f in result.failures:
        hyp = _find_hypothesis(f.title, result.hypotheses)
        writer.writerow(
            {
                "test_name": f.title,
                "suite": f.suite or "",
                "file": f.file or "",
                "line": f.line or "",
                "status": f.status,
                "duration_ms": f.duration_ms or "",
                "framework": f.framework or result.framework,
                "error_message": (f.error_message or "")[:500],
                "hypothesis": hyp.title if hyp else "",
                "confidence": hyp.confidence if hyp else "",
                "root_cause_category": hyp.category if hyp else "",
                "flakiness_score": round(f.flakiness_score, 3) if f.flakiness_score is not None else "",
                "flakiness_category": f.flakiness_category or "",
            }
        )

    return buf.getvalue()
