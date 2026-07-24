"""GoogleTest (gtest) XML reporter parser."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from .base import NormalizedFailure, Parser, make_failure_id, parse_assertion


class GoogleTestXmlParser(Parser):
    """Parses GoogleTest XML output (--gtest_output=xml).
    Sniff: <testsuites> with 'name' attr and <testsuite> children containing 'classname'."""

    framework = "googletest"

    @classmethod
    def can_parse(cls, sample: bytes) -> bool:
        text = sample.decode("utf-8", errors="replace")
        return (
            "<testsuites" in text
            and "classname=" in text
            and ("gtest" in text.lower() or "EXPECT_" in text or "ASSERT_" in text)
        )

    @classmethod
    def parse(cls, path: Path) -> list[NormalizedFailure]:
        tree = ET.parse(path)
        root = tree.getroot()
        results: list[NormalizedFailure] = []

        for suite in root.iter("testsuite"):
            suite_name = suite.get("name", "unknown")
            for tc in suite.iter("testcase"):
                name = tc.get("name", "")
                classname = tc.get("classname", suite_name)
                time_s = None
                try:
                    time_s = float(tc.get("time", "0"))
                except (ValueError, TypeError):
                    pass

                file_path = tc.get("file", f"{classname.replace('.', '/')}.cpp")
                line = None
                try:
                    line = int(tc.get("line", ""))
                except (ValueError, TypeError):
                    pass

                error_msg = None
                error_stack = None
                status = "passed"

                failure = tc.find("failure")
                if failure is not None:
                    status = "failed"
                    error_msg = failure.get("message", "")
                    error_stack = failure.text
                    if line is None and error_stack:
                        line_m = re.search(r":(\d+)", error_stack)
                        if line_m:
                            line = int(line_m.group(1))

                error = tc.find("error")
                if error is not None:
                    status = "failed"
                    error_msg = error.get("message", "")
                    error_stack = error.text

                skipped = tc.find("skipped")
                if skipped is not None:
                    status = "skipped"

                expected, actual = parse_assertion(error_msg, error_stack)
                title = f"{classname}.{name}"
                duration_ms = int(time_s * 1000) if time_s is not None else None
                results.append(
                    NormalizedFailure(
                        id=make_failure_id("googletest", suite_name, title, file_path),
                        framework="googletest",
                        suite=suite_name,
                        title=title,
                        file=file_path,
                        line=line,
                        duration_ms=duration_ms,
                        status=status,
                        error_message=error_msg,
                        error_stack=error_stack,
                        expected=expected,
                        actual=actual,
                        raw={"classname": classname},
                    )
                )
        return results
