"""TAP (Test Anything Protocol) parser."""

from __future__ import annotations

import re
from pathlib import Path

from .base import NormalizedFailure, Parser, make_failure_id, parse_assertion

_TAP_PLAN_RE = re.compile(r"^(\d+)\.\.(\d+)\s*$", re.MULTILINE)
_TAP_OK_RE = re.compile(
    r"^(ok|not ok)\s+(\d+)\s*[-#]?\s*(.*?)(?:\s*#\s*(TODO|SKIP)\s*(.*))?$", re.MULTILINE | re.IGNORECASE
)
_TAP_DIAG_RE = re.compile(r"^#\s+(.*)$", re.MULTILINE)
_TAP_YAML_RE = re.compile(r"^\s{2}---\s*$(.+?)^\s{2}\.\.\.\s*$", re.MULTILINE | re.DOTALL)


class TapParser(Parser):
    """Parses TAP (Test Anything Protocol) output from node:test, tape, ava --tap, etc.
    Sniff: starts with 'TAP version' or has a '1..N' plan line."""

    framework = "tap"

    @classmethod
    def can_parse(cls, sample: bytes) -> bool:
        text = sample.decode("utf-8", errors="replace")
        if text.strip().startswith("TAP version"):
            return True
        return bool(_TAP_PLAN_RE.search(text)) and bool(_TAP_OK_RE.search(text))

    @classmethod
    def parse(cls, path: Path) -> list[NormalizedFailure]:
        content = path.read_text(encoding="utf-8")
        results: list[NormalizedFailure] = []
        lines = content.split("\n")
        i = 0
        while i < len(lines):
            line = lines[i]
            m = _TAP_OK_RE.match(line)
            if m:
                ok = m.group(1).lower() == "ok"
                num = m.group(2)
                title = m.group(3).strip() or f"test {num}"
                directive = (m.group(4) or "").upper()

                if directive == "SKIP":
                    status = "skipped"
                elif directive == "TODO":
                    status = "passed" if ok else "skipped"
                elif ok:
                    status = "passed"
                else:
                    status = "failed"

                error_msg = None
                diag_lines = []
                j = i + 1
                while j < len(lines):
                    dm = _TAP_DIAG_RE.match(lines[j])
                    if dm:
                        diag_lines.append(dm.group(1))
                        j += 1
                    elif lines[j].strip().startswith("---"):
                        j += 1
                        while j < len(lines) and not lines[j].strip().startswith("..."):
                            diag_lines.append(lines[j].strip())
                            j += 1
                        j += 1
                    else:
                        break
                i = j

                if not ok and diag_lines:
                    error_msg = "\n".join(diag_lines)

                expected, actual = parse_assertion(error_msg, None)
                results.append(
                    NormalizedFailure(
                        id=make_failure_id("tap", "", title, str(path)),
                        framework="tap",
                        suite="",
                        title=title,
                        file=str(path),
                        status=status,
                        error_message=error_msg,
                        expected=expected,
                        actual=actual,
                        raw={"line": line, "diagnostics": diag_lines},
                    )
                )
            else:
                i += 1
        return results
