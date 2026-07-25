"""Tests for the analysis cache module."""

from pathlib import Path

from analyzer.cache import CacheKey, load_cached


class TestCacheKey:
    def test_deterministic(self, tmp_path):
        results_file = tmp_path / "results.json"
        results_file.write_text('{"tests": []}')
        key1 = CacheKey.compute(tmp_path, results_file)
        key2 = CacheKey.compute(tmp_path, results_file)
        assert key1 == key2

    def test_different_content(self, tmp_path):
        r1 = tmp_path / "r1.json"
        r1.write_text('{"a": 1}')
        r2 = tmp_path / "r2.json"
        r2.write_text('{"b": 2}')
        key1 = CacheKey.compute(tmp_path, r1)
        key2 = CacheKey.compute(tmp_path, r2)
        assert key1 != key2

    def test_returns_hex_string(self, tmp_path):
        f = tmp_path / "data.json"
        f.write_text("{}")
        key = CacheKey.compute(tmp_path, f)
        assert isinstance(key, str)
        assert len(key) == 40
        int(key, 16)


class TestLoadCached:
    def test_cache_miss(self, tmp_path):
        result = load_cached(tmp_path, "nonexistent_key")
        assert result is None
