"""Tests for the serve CLI commands."""

import subprocess
import sys


class TestCLIServe:
    def test_serve_stdio_help(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "serve-stdio", "--help"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0

    def test_serve_http_help(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "serve-http", "--help"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0
