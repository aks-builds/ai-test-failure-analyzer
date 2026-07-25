"""Tests for the config/settings module."""

from analyzer.config import settings, github_token, github_repository, reset_settings_cache


class TestConfigSettings:
    def test_settings_singleton(self):
        s1 = settings()
        s2 = settings()
        assert s1 is s2

    def test_github_token_returns_string_or_none(self):
        result = github_token()
        assert result is None or isinstance(result, str)

    def test_github_repository_returns_string_or_none(self):
        result = github_repository()
        assert result is None or isinstance(result, str)

    def test_reset_cache(self):
        reset_settings_cache()
        s = settings()
        assert s is not None
