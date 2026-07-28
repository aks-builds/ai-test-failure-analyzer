"""Tests for the remediation template module."""

from analyzer.remediation import (
    install_prefix_for_language,
    language_for_framework,
    run_command_for_framework,
)


class TestRemediation:
    def test_known_framework_language(self):
        assert language_for_framework("pytest") == "python"
        assert language_for_framework("jest") == "js"
        assert language_for_framework("junit") == "jvm"

    def test_unknown_framework_language(self):
        assert language_for_framework("imaginary_framework") == "unknown"

    def test_run_command_exists(self):
        cmd = run_command_for_framework("playwright")
        assert cmd is not None
        assert "playwright" in cmd

    def test_run_command_none_for_unknown(self):
        assert run_command_for_framework("imaginary") is None

    def test_install_prefix(self):
        assert "pip" in install_prefix_for_language("python")
        assert "npm" in install_prefix_for_language("js")

    def test_install_prefix_fallback(self):
        prefix = install_prefix_for_language("unknown_lang")
        assert "check" in prefix.lower()
