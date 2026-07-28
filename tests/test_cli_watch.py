"""Tests for the watch CLI command."""

import subprocess
import sys


class TestCLIWatch:
    def test_watch_help(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "watch", "--help"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0
        assert "watch" in result.stdout.lower() or "usage" in result.stdout.lower()

    def test_watch_nonexistent_path(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "watch", "/nonexistent/path"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode != 0 or "error" in result.stderr.lower()
