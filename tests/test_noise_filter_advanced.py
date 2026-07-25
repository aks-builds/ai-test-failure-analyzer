"""Advanced noise filter tests for internal helpers."""

from pathlib import Path

from analyzer.noise_filter import _path_is_noisy, _text_is_noisy, _fingerprint


class TestPathIsNoisy:
    def test_node_modules_blocked(self, tmp_path):
        noise_paths = [tmp_path / "node_modules"]
        assert _path_is_noisy(str(tmp_path / "node_modules" / "pkg" / "test.js"), noise_paths) is True

    def test_clean_path(self, tmp_path):
        noise_paths = [tmp_path / "node_modules"]
        assert _path_is_noisy(str(tmp_path / "src" / "app.py"), noise_paths) is False

    def test_none_ref(self):
        assert _path_is_noisy(None, []) is False


class TestTextIsNoisy:
    def test_keyword_match(self):
        assert _text_is_noisy("Error in node_modules/lib", {"node_modules"}) is True

    def test_no_match(self):
        assert _text_is_noisy("Normal test failure", {"vendor"}) is False

    def test_none_text(self):
        assert _text_is_noisy(None, {"anything"}) is False


class TestFingerprint:
    def test_deterministic(self):
        fp1 = _fingerprint("test_x", "auth.py")
        fp2 = _fingerprint("test_x", "auth.py")
        assert fp1 == fp2

    def test_different_for_different_input(self):
        fp1 = _fingerprint("test_a", "file.py")
        fp2 = _fingerprint("test_b", "file.py")
        assert fp1 != fp2

    def test_length(self):
        fp = _fingerprint("test", None)
        assert len(fp) == 12
