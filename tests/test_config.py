"""Tests for the runtime Settings configuration."""

from analyzer.config import Settings, github_repository, github_token, reset_settings_cache


class TestSettings:
    def test_defaults(self):
        s = Settings()
        assert s.http_host == "127.0.0.1"
        assert s.http_port == 8765
        assert s.create_issue_default is False
        assert s.non_interactive is False

    def test_github_token_from_env(self, monkeypatch):
        reset_settings_cache()
        monkeypatch.setenv("GITHUB_TOKEN", "ghp_test123")
        monkeypatch.delenv("ANALYZER_GITHUB_TOKEN", raising=False)
        reset_settings_cache()
        token = github_token()
        assert token == "ghp_test123"
        reset_settings_cache()

    def test_github_repository_from_env(self, monkeypatch):
        reset_settings_cache()
        monkeypatch.setenv("GITHUB_REPOSITORY", "user/repo")
        monkeypatch.delenv("ANALYZER_GITHUB_REPOSITORY", raising=False)
        reset_settings_cache()
        repo = github_repository()
        assert repo == "user/repo"
        reset_settings_cache()

    def test_web_port_default(self):
        s = Settings()
        assert s.web_port == 8765
        assert s.web_host == "127.0.0.1"
