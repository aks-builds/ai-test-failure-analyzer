"""Tests for git history scanner helpers."""

from pathlib import Path

from analyzer.evidence.git_scan import _flag_risks, _is_git_repo


class TestGitScan:
    def test_not_git_repo(self, tmp_path):
        assert _is_git_repo(tmp_path) is False

    def test_project_root_is_git(self):
        root = Path(__file__).parent.parent
        assert _is_git_repo(root) is True

    def test_flag_risks_migration(self):
        flags = _flag_risks("run database migration", ["db/migrate/001.sql"])
        assert isinstance(flags, list)

    def test_flag_risks_clean(self):
        flags = _flag_risks("fix typo in readme", ["README.md"])
        assert isinstance(flags, list)
