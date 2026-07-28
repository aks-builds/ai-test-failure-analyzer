"""Tests for the list-parsers CLI command."""

import subprocess
import sys


class TestListParsers:
    def test_exit_code_zero(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "list-parsers"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0

    def test_shows_parser_count(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "list-parsers"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert "Available parsers" in result.stdout

    def test_lists_known_parser(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "list-parsers"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        output = result.stdout.lower()
        assert "pytest" in output or "jest" in output
