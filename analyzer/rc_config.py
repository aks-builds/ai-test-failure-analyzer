"""Project-level config from .analyzerrc.yaml / .analyzerrc.yml.

Loaded automatically when present in the workspace root.
Environment variables and CLI flags still override these values.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

_RC_NAMES = (".analyzerrc.yaml", ".analyzerrc.yml")


@dataclass
class RcConfig:
    """Parsed project config from .analyzerrc.yaml."""

    output_format: str = "markdown"
    output_file: str | None = None
    results_path: str = "test-results/results.json"
    confidence_threshold: int = 0
    max_hypotheses: int | None = None
    exclude_patterns: list[str] = field(default_factory=list)
    custom_parsers: list[str] = field(default_factory=list)
    evidence_collectors: dict[str, bool] = field(default_factory=dict)
    raw: dict[str, Any] = field(default_factory=dict)


def find_rc_file(workspace: Path | None = None) -> Path | None:
    """Walk up from workspace to find the nearest .analyzerrc.yaml."""
    start = workspace or Path.cwd()
    current = start.resolve()
    for _ in range(20):
        for name in _RC_NAMES:
            candidate = current / name
            if candidate.is_file():
                return candidate
        parent = current.parent
        if parent == current:
            break
        current = parent
    return None


def load_rc_config(path: Path | None = None, workspace: Path | None = None) -> RcConfig:
    """Load and parse .analyzerrc.yaml. Returns defaults if no file found."""
    if path is None:
        path = find_rc_file(workspace)
    if path is None:
        return RcConfig()

    try:
        import yaml
    except ImportError:
        return RcConfig()

    text = path.read_text(encoding="utf-8")
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError:
        return RcConfig()
    if not isinstance(data, dict):
        return RcConfig()

    return RcConfig(
        output_format=data.get("output", {}).get("format", "markdown"),
        output_file=data.get("output", {}).get("file"),
        results_path=data.get("results_path", "test-results/results.json"),
        confidence_threshold=data.get("confidence_threshold", 0),
        max_hypotheses=data.get("max_hypotheses"),
        exclude_patterns=data.get("exclude_patterns", []),
        custom_parsers=data.get("custom_parsers", []),
        evidence_collectors=data.get("evidence", {}),
        raw=data,
    )
