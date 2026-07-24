"""Ava TAP/JSON reporter parser."""

from __future__ import annotations

import json
from pathlib import Path

from .base import NormalizedFailure, Parser, make_failure_id, parse_assertion


class AvaJsonParser(Parser):
    """Parses Ava --tap output piped through tap-json, or ava's native JSON reporter.
    Sniff: has 'type' field with 'test' value and 'title' field."""

    framework = "ava"

    @classmethod
    def can_parse(cls, sample: bytes) -> bool:
        text = sample.decode("utf-8", errors="replace").strip()
        if not text.startswith("{") and not text.startswith("["):
            return False
        return '"ava"' in text.lower() or ('"type"' in text and '"title"' in text and '"ok"' in text)

    @classmethod
    def parse(cls, path: Path) -> list[NormalizedFailure]:
        content = path.read_text(encoding="utf-8").strip()
        results: list[NormalizedFailure] = []

        if content.startswith("["):
            data = json.loads(content)
        elif content.startswith("{"):
            data = [json.loads(line) for line in content.splitlines() if line.strip().startswith("{")]
        else:
            return results

        for entry in data:
            if entry.get("type") != "test":
                continue
            title = entry.get("title", "unknown")
            ok = entry.get("ok", True)
            skip = entry.get("skip", False)
            todo = entry.get("todo", False)
            file_path = entry.get("file", "unknown")
            duration = entry.get("duration")

            if skip or todo:
                status = "skipped"
            elif ok:
                status = "passed"
            else:
                status = "failed"

            error_msg = None
            error_stack = None
            err = entry.get("error") or entry.get("diag", {})
            if isinstance(err, dict):
                error_msg = err.get("message")
                error_stack = err.get("stack") or err.get("at")
            elif isinstance(err, str):
                error_msg = err

            expected, actual = parse_assertion(error_msg, error_stack)
            results.append(
                NormalizedFailure(
                    id=make_failure_id("ava", "", title, file_path),
                    framework="ava",
                    suite="",
                    title=title,
                    file=file_path,
                    duration_ms=duration,
                    status=status,
                    error_message=error_msg,
                    error_stack=error_stack,
                    expected=expected,
                    actual=actual,
                    raw=entry,
                )
            )
        return results
