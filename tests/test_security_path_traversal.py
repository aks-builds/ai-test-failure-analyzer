"""Tests for shell metacharacter prevention in security module."""

import pytest

from analyzer.security import validate_git_args, SecurityError


class TestShellInjection:
    def test_reject_semicolon(self):
        with pytest.raises(SecurityError):
            validate_git_args(["log", "; rm -rf /"])

    def test_reject_pipe(self):
        with pytest.raises(SecurityError):
            validate_git_args(["log", "| cat /etc/passwd"])

    def test_reject_null_byte(self):
        with pytest.raises(SecurityError):
            validate_git_args(["show", "HEAD\x00evil"])

    def test_reject_backtick(self):
        with pytest.raises(SecurityError):
            validate_git_args(["log", "`whoami`"])

    def test_reject_dollar(self):
        with pytest.raises(SecurityError):
            validate_git_args(["log", "$HOME"])

    def test_allow_normal_args(self):
        result = validate_git_args(["log", "--oneline", "-5"])
        assert result == ["log", "--oneline", "-5"]

    def test_reject_disallowed_subcommand(self):
        with pytest.raises(SecurityError):
            validate_git_args(["push", "--force"])
