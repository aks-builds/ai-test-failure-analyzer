"""Catch2 XML reporter parser."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

from .base import NormalizedFailure, Parser, make_failure_id, parse_assertion


class Catch2XmlParser(Parser):
    """Parses Catch2 XML reports (-r xml).
    Sniff: root element is <Catch2TestRun> or <Catch>."""

    framework = "catch2"

    @classmethod
    def can_parse(cls, sample: bytes) -> bool:
        text = sample.decode("utf-8", errors="replace")
        return "<Catch2TestRun" in text or ("<Catch" in text and "<TestCase" in text)

    @classmethod
    def parse(cls, path: Path) -> list[NormalizedFailure]:
        tree = ET.parse(path)
        root = tree.getroot()
        results: list[NormalizedFailure] = []

        for tc in root.iter("TestCase"):
            name = tc.get("name", "")
            file_path = tc.get("filename", "unknown")
            line = None
            try:
                line = int(tc.get("line", ""))
            except (ValueError, TypeError):
                pass

            tags = tc.get("tags", "")
            overall = tc.find("OverallResult")
            success = True
            duration_s = None
            if overall is not None:
                success = overall.get("success", "true").lower() == "true"
                try:
                    duration_s = float(overall.get("durationInSeconds", "0"))
                except (ValueError, TypeError):
                    pass

            error_msg = None
            error_stack = None
            if not success:
                for expr in tc.iter("Expression"):
                    if expr.get("success", "true").lower() == "false":
                        orig = expr.find("Original")
                        expanded = expr.find("Expanded")
                        expr_file = expr.get("filename", file_path)
                        expr_line = expr.get("line")
                        parts = []
                        if orig is not None and orig.text:
                            parts.append(f"REQUIRE( {orig.text.strip()} )")
                        if expanded is not None and expanded.text:
                            parts.append(f"expanded: {expanded.text.strip()}")
                        if expr_line:
                            parts.append(f"at {expr_file}:{expr_line}")
                            if line is None:
                                try:
                                    line = int(expr_line)
                                except (ValueError, TypeError):
                                    pass
                        error_msg = "; ".join(parts) if parts else "assertion failed"
                        break

                for fail in tc.iter("Failure"):
                    if fail.text:
                        error_msg = fail.text.strip()
                        break

            status = "passed" if success else "failed"
            if "[!shouldfail]" in tags or "[!mayfail]" in tags:
                if not success:
                    status = "skipped"

            expected, actual = parse_assertion(error_msg, error_stack)
            duration_ms = int(duration_s * 1000) if duration_s is not None else None
            results.append(
                NormalizedFailure(
                    id=make_failure_id("catch2", "", name, file_path),
                    framework="catch2",
                    suite="",
                    title=name,
                    file=file_path,
                    line=line,
                    duration_ms=duration_ms,
                    status=status,
                    error_message=error_msg,
                    error_stack=error_stack,
                    expected=expected,
                    actual=actual,
                    raw={"tags": tags},
                )
            )
        return results
