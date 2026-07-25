"""Tests for cache key computation with git HEAD."""

from analyzer.cache import CacheKey


class TestCacheKeyWithGit:
    def test_key_changes_with_git_head(self, tmp_path):
        git_dir = tmp_path / ".git"
        git_dir.mkdir()
        (git_dir / "HEAD").write_text("ref: refs/heads/main\n")
        refs_dir = git_dir / "refs" / "heads"
        refs_dir.mkdir(parents=True)
        (refs_dir / "main").write_text("abc123\n")
        f = tmp_path / "results.json"
        f.write_text("{}")
        key1 = CacheKey.compute(tmp_path, f)
        (refs_dir / "main").write_text("def456\n")
        key2 = CacheKey.compute(tmp_path, f)
        assert key1 != key2

    def test_key_stable_without_git(self, tmp_path):
        f = tmp_path / "results.json"
        f.write_text("{}")
        key1 = CacheKey.compute(tmp_path, f)
        key2 = CacheKey.compute(tmp_path, f)
        assert key1 == key2
