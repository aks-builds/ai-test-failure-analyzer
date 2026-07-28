"""Tests for the info CLI command."""

import subprocess
import sys


class TestInfoCommand:
    def test_exit_code_zero(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "info"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0

    def test_shows_version(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "info"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert "ai-test-failure-analyzer" in result.stdout

    def test_shows_frameworks(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "info"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert "Supported frameworks" in result.stdout

    def test_shows_transports(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "info"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert "stdio" in result.stdout
