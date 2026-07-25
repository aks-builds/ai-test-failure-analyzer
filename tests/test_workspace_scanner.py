"""Tests for the workspace scanner module."""

from pathlib import Path

from analyzer.workspace_scanner import WorkspaceProfile, scan_workspace


class TestWorkspaceScanner:
    def test_scans_project_root(self):
        root = Path(__file__).parent.parent
        profile = scan_workspace(root)
        assert profile is not None
        assert isinstance(profile, WorkspaceProfile)
        assert profile.has_git is True

    def test_scans_empty_dir(self, tmp_path):
        profile = scan_workspace(tmp_path)
        assert profile is not None
        assert isinstance(profile, WorkspaceProfile)

    def test_scans_with_package_json(self, tmp_path):
        (tmp_path / "package.json").write_text('{"name": "test", "devDependencies": {"jest": "^29.0.0"}}')
        profile = scan_workspace(tmp_path)
        assert profile is not None

    def test_scans_with_pyproject(self, tmp_path):
        (tmp_path / "pyproject.toml").write_text('[tool.pytest.ini_options]\nminversion = "7.0"')
        profile = scan_workspace(tmp_path)
        assert profile is not None

    def test_has_noise_keywords(self):
        root = Path(__file__).parent.parent
        profile = scan_workspace(root)
        assert isinstance(profile.noise_keywords, set)

    def test_api_only_mode_no_sources(self, tmp_path):
        profile = scan_workspace(tmp_path)
        assert profile.mode == "API_ONLY"

    def test_full_source_with_src_dir(self, tmp_path):
        src = tmp_path / "src"
        src.mkdir()
        (src / "app.py").write_text("pass")
        profile = scan_workspace(tmp_path)
        assert profile.mode == "FULL_SOURCE"

    def test_openapi_detection(self, tmp_path):
        (tmp_path / "openapi.yaml").write_text("openapi: '3.0.0'\ninfo:\n  title: Test\n  version: '1.0'")
        profile = scan_workspace(tmp_path)
        assert profile.openapi_spec is not None
