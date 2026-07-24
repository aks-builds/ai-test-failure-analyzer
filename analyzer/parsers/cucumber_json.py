"""Cucumber JSON reporter parser."""

from __future__ import annotations

import json
import re
from pathlib import Path

from .base import NormalizedFailure, Parser, make_failure_id, parse_assertion, parse_http

_CUCUMBER_RE = re.compile(r'"keyword"\s*:\s*"(Given|When|Then|And|But|Scenario|Feature)"')


class CucumberJsonParser(Parser):
    """Parses Cucumber JSON output (cucumber-js, cucumber-jvm, behave).
    Sniff: array of features with 'keyword' containing Gherkin keywords."""

    framework = "cucumber"

    @classmethod
    def can_parse(cls, sample: bytes) -> bool:
        text = sample.decode("utf-8", errors="replace").strip()
        return text.startswith("[") and bool(_CUCUMBER_RE.search(text))

    @classmethod
    def parse(cls, path: Path) -> list[NormalizedFailure]:
        data = json.loads(path.read_text(encoding="utf-8"))
        results: list[NormalizedFailure] = []
        for feature in data:
            feature_name = feature.get("name", "unknown")
            feature_uri = feature.get("uri", "unknown")
            for element in feature.get("elements", []):
                if element.get("type") not in ("scenario", "scenario_outline", None):
                    continue
                scenario = element.get("name", "")
                line = element.get("line")
                steps = element.get("steps", [])
                status = "passed"
                error_msg = None
                error_stack = None
                duration_ns = 0
                for step in steps:
                    result = step.get("result", {})
                    step_status = result.get("status", "")
                    duration_ns += result.get("duration", 0)
                    if step_status in ("failed", "undefined"):
                        status = "failed"
                        error_msg = result.get(
                            "error_message", f"Step failed: {step.get('keyword', '')}{step.get('name', '')}"
                        )
                        error_stack = result.get("error_message")
                    elif step_status == "skipped" and status == "passed":
                        status = "skipped"

                expected, actual = parse_assertion(error_msg, error_stack)
                http = parse_http(scenario, error_msg, error_stack)
                results.append(
                    NormalizedFailure(
                        id=make_failure_id("cucumber", feature_name, scenario, feature_uri),
                        framework="cucumber",
                        suite=feature_name,
                        title=scenario,
                        file=feature_uri,
                        line=line,
                        duration_ms=duration_ns // 1_000_000 if duration_ns else None,
                        status=status,
                        error_message=error_msg,
                        error_stack=error_stack,
                        expected=expected,
                        actual=actual,
                        http=http,
                        raw=element,
                    )
                )
        return results
