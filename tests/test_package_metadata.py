"""Tests for package metadata and structure."""

import subprocess
import sys


class TestPackageMetadata:
    def test_has_version(self):
        result = subprocess.run(
            [sys.executable, "-c", "from analyzer import __version__; print(__version__)"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0
        version = result.stdout.strip()
        assert len(version) > 0

    def test_version_format(self):
        result = subprocess.run(
            [sys.executable, "-c", "from analyzer import __version__; print(__version__)"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        version = result.stdout.strip()
        parts = version.split(".")
        assert len(parts) >= 2
        assert all(p.isdigit() for p in parts[:2])

    def test_parser_count(self):
        result = subprocess.run(
            [
                sys.executable,
                "-c",
                "from analyzer.parsers.catalog import parser_count; print(parser_count())",
            ],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0
        count = int(result.stdout.strip())
        assert count >= 20
