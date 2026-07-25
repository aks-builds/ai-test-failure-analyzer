"""Tests for security validation functions."""

import pytest

from analyzer.security import SecurityError, validate_commit_hash, validate_git_args


class TestValidateGitArgs:
    def test_clean_args(self):
        result = validate_git_args(["log", "--oneline", "-n", "10"])
        assert result == ["log", "--oneline", "-n", "10"]

    def test_rejects_semicolon(self):
        with pytest.raises(SecurityError):
            validate_git_args(["log; rm -rf /"])

    def test_rejects_pipe(self):
        with pytest.raises(SecurityError):
            validate_git_args(["log | cat"])

    def test_rejects_backtick(self):
        with pytest.raises(SecurityError):
            validate_git_args(["`whoami`"])

    def test_empty_args_raises(self):
        with pytest.raises(SecurityError):
            validate_git_args([])


class TestValidateCommitHash:
    def test_valid_short_hash(self):
        result = validate_commit_hash("abc1234")
        assert result == "abc1234"

    def test_valid_full_hash(self):
        h = "a" * 40
        result = validate_commit_hash(h)
        assert result == h

    def test_rejects_non_hex(self):
        with pytest.raises(SecurityError):
            validate_commit_hash("not-a-hash!")

    def test_rejects_empty(self):
        with pytest.raises(SecurityError):
            validate_commit_hash("")
