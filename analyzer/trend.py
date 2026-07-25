"""Trend tracking for test failure analysis across runs.

Stores analysis snapshots as NDJSON in .analyzer-history.jsonl.
Used by the CLI to show whether failure counts are trending up/down.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

_HISTORY_FILE = ".analyzer-history.jsonl"
_MAX_ENTRIES = 500


@dataclass
class TrendSnapshot:
    """One analysis run's summary, stored for trend comparison."""

    timestamp: float
    framework: str
    total_tests: int
    failed: int
    passed: int
    skipped: int
    hypothesis_count: int
    top_hypothesis: str | None = None
    top_confidence: int = 0
    elapsed_seconds: float = 0.0
    tags: dict[str, str] = field(default_factory=dict)


def _history_path(workspace: Path | None = None) -> Path:
    return (workspace or Path.cwd()) / _HISTORY_FILE


def save_snapshot(snapshot: TrendSnapshot, workspace: Path | None = None) -> Path:
    """Append a snapshot to the history file. Returns the file path."""
    path = _history_path(workspace)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(snapshot), ensure_ascii=False) + "\n")
    _trim_history(path)
    return path


def load_history(workspace: Path | None = None, limit: int = 50) -> list[TrendSnapshot]:
    """Load the most recent N snapshots from history."""
    path = _history_path(workspace)
    if not path.exists():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            data = json.loads(line)
            entries.append(TrendSnapshot(**data))
        except (json.JSONDecodeError, TypeError):
            continue
    return entries[-limit:]


def compute_trend(history: list[TrendSnapshot], current_failed: int) -> str:
    """Compare current failure count against recent history. Returns an arrow indicator."""
    if len(history) < 2:
        return "~"
    recent = [s.failed for s in history[-5:]]
    avg = sum(recent) / len(recent)
    if current_failed > avg * 1.2:
        return "^"
    if current_failed < avg * 0.8:
        return "v"
    return "~"


def snapshot_from_result(result: object) -> TrendSnapshot:
    """Build a TrendSnapshot from an AnalysisResult."""
    failures = getattr(result, "failures", [])
    hypotheses = getattr(result, "hypotheses", [])
    top = hypotheses[0] if hypotheses else None
    return TrendSnapshot(
        timestamp=time.time(),
        framework=getattr(result, "framework", ""),
        total_tests=len(failures),
        failed=sum(1 for f in failures if f.status == "failed"),
        passed=sum(1 for f in failures if f.status == "passed"),
        skipped=sum(1 for f in failures if f.status == "skipped"),
        hypothesis_count=len(hypotheses),
        top_hypothesis=top.title if top else None,
        top_confidence=top.confidence if top else 0,
        elapsed_seconds=getattr(result, "elapsed_seconds", 0.0),
    )


def _trim_history(path: Path) -> None:
    """Keep only the last _MAX_ENTRIES lines."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) > _MAX_ENTRIES:
        path.write_text("\n".join(lines[-_MAX_ENTRIES:]) + "\n", encoding="utf-8")
