"""Tests for evidence config scanner."""

from pathlib import Path

from analyzer.evidence.config_scan import scan_config


class TestConfigScan:
    def test_empty_workspace(self, tmp_path):
        result = scan_config(tmp_path)
        assert isinstance(result, dict)

    def test_with_package_json(self, tmp_path):
        (tmp_path / "package.json").write_text('{"name": "test-app", "scripts": {"test": "jest"}}')
        result = scan_config(tmp_path)
        assert isinstance(result, dict)

    def test_with_pyproject(self, tmp_path):
        (tmp_path / "pyproject.toml").write_text('[tool.pytest.ini_options]\nminversion = "7.0"')
        result = scan_config(tmp_path)
        assert isinstance(result, dict)
