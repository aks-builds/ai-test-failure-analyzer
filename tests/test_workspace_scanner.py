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
