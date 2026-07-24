"""TestNG XML reporter parser."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from .base import NormalizedFailure, Parser, make_failure_id, parse_assertion, parse_http


class TestNGXmlParser(Parser):
    """Parses TestNG XML reports (testng-results.xml).
    Sniff: root element is <testng-results>."""

    framework = "testng"

    @classmethod
    def can_parse(cls, sample: bytes) -> bool:
        text = sample.decode("utf-8", errors="replace")
        return "<testng-results" in text

    @classmethod
    def parse(cls, path: Path) -> list[NormalizedFailure]:
        tree = ET.parse(path)
        root = tree.getroot()
        results: list[NormalizedFailure] = []

        for suite in root.iter("suite"):
            suite_name = suite.get("name", "unknown")
            for test in suite.iter("test"):
                test_name = test.get("name", "")
                for cls_elem in test.iter("class"):
                    class_name = cls_elem.get("name", "unknown")
                    for method in cls_elem.iter("test-method"):
                        if method.get("is-config") == "true":
                            continue
                        name = method.get("name", "")
                        status_raw = method.get("status", "").upper()
                        duration_ms = None
                        try:
                            duration_ms = int(method.get("duration-ms", "0"))
                        except (ValueError, TypeError):
                            pass

                        if status_raw == "PASS":
                            status = "passed"
                        elif status_raw == "FAIL":
                            status = "failed"
                        elif status_raw == "SKIP":
                            status = "skipped"
                        else:
                            status = "failed"

                        error_msg = None
                        error_stack = None
                        exception = method.find("exception")
                        if exception is not None:
                            msg_elem = exception.find("message")
                            if msg_elem is not None and msg_elem.text:
                                error_msg = msg_elem.text.strip()
                            trace_elem = exception.find("full-stacktrace")
                            if trace_elem is not None and trace_elem.text:
                                error_stack = trace_elem.text.strip()

                        file_path = class_name.replace(".", "/") + ".java"
                        line = None
                        if error_stack:
                            line_m = re.search(
                                rf"{re.escape(class_name.split('.')[-1])}\.java:(\d+)", error_stack
                            )
                            if line_m:
                                line = int(line_m.group(1))

                        expected, actual = parse_assertion(error_msg, error_stack)
                        http = parse_http(name, error_msg, error_stack)
                        title = f"{class_name.split('.')[-1]}.{name}"
                        results.append(
                            NormalizedFailure(
                                id=make_failure_id("testng", suite_name, title, file_path),
                                framework="testng",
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
                                http=http,
                                raw={"class": class_name, "method": name, "test": test_name},
                            )
                        )
        return results
