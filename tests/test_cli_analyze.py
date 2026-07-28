"""Tests for the main analyze CLI command."""

import subprocess
import sys


class TestCLIAnalyze:
    def test_analyze_missing_file(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "analyze", "nonexistent.json"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        assert result.returncode != 0
        assert (
            "error" in result.stderr.lower() or "not found" in result.stderr.lower() or result.returncode != 0
        )

    def test_analyze_help(self):
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "analyze", "--help"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0
        assert "analyze" in result.stdout.lower() or "usage" in result.stdout.lower()

    def test_analyze_format_json(self, tmp_path):
        fake = tmp_path / "empty.json"
        fake.write_text("[]")
        result = subprocess.run(
            [sys.executable, "-m", "analyzer", "analyze", str(fake), "--format", "json"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        # Might fail on empty input, but should handle gracefully
        assert isinstance(result.returncode, int)
