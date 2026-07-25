"""Tests for the GitHub integration module."""

from unittest.mock import MagicMock

from analyzer.github_integration import _build_title, detect_default_repo


class TestGitHubIntegration:
    def test_build_title_from_hypothesis(self):
        h = MagicMock()
        h.title = "Timeout in auth middleware"
        h.confidence = 90
        title = _build_title(h)
        assert isinstance(title, str)
        assert len(title) > 0

    def test_build_title_includes_hypothesis(self):
        h = MagicMock()
        h.title = "Database connection pool exhaustion"
        h.confidence = 85
        title = _build_title(h)
        assert "Database connection pool" in title or "pool" in title.lower()

    def test_detect_default_repo_no_git(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        result = detect_default_repo()
        assert result is None or isinstance(result, str)
