"""Tests for the version CLI flag."""

import subprocess
import sys


class TestVersionFlag:
    def test_version_flag(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "--version"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0
        assert "ai-test-failure-analyzer" in result.stdout

    def test_short_version_flag(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "-V"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0
