"""Tests for the TF-IDF similarity engine."""

from analyzer.intelligence._tfidf import build_tfidf, cosine_similarity, tokenize


class TestTokenize:
    def test_basic(self):
        tokens = tokenize("hello world")
        assert "hello" in tokens
        assert "world" in tokens

    def test_empty(self):
        tokens = tokenize("")
        assert tokens == []

    def test_none(self):
        tokens = tokenize(None)
        assert tokens == []


class TestTfidf:
    def test_build(self):
        docs = ["hello world", "hello python"]
        vectors = build_tfidf(docs)
        assert len(vectors) == 2
        assert isinstance(vectors[0], dict)

    def test_cosine_identical(self):
        v = {"a": 1.0, "b": 2.0}
        score = cosine_similarity(v, v)
        assert score > 0.99

    def test_cosine_orthogonal(self):
        v1 = {"a": 1.0}
        v2 = {"b": 1.0}
        score = cosine_similarity(v1, v2)
        assert score < 0.01

    def test_cosine_empty(self):
        score = cosine_similarity({}, {})
        assert isinstance(score, (int, float))
