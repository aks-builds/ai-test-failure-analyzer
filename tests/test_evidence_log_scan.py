"""Tests for evidence log scanner."""

from pathlib import Path

from analyzer.evidence.log_scan import scan_logs


class TestLogScan:
    def test_empty_workspace(self, tmp_path):
        result = scan_logs(tmp_path)
        assert isinstance(result, dict)
        assert "matches" in result or "available" in result

    def test_with_log_file(self, tmp_path):
        log = tmp_path / "app.log"
        log.write_text("2026-07-25 ERROR: Connection refused\nINFO: retrying\n")
        result = scan_logs(tmp_path)
        assert isinstance(result, dict)

    def test_nested_logs(self, tmp_path):
        logs_dir = tmp_path / "logs"
        logs_dir.mkdir()
        (logs_dir / "server.log").write_text("WARN: timeout exceeded\n")
        result = scan_logs(tmp_path)
        assert isinstance(result, dict)
