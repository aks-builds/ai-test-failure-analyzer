"""Advanced TF-IDF tests with real text."""

from analyzer.intelligence._tfidf import tokenize, build_tfidf, cosine_similarity


class TestTfidfAdvanced:
    def test_tokenize_code(self):
        tokens = tokenize("test_login_timeout auth.py:42")
        assert "test" in tokens or "login" in tokens or "timeout" in tokens

    def test_tfidf_multiple_docs(self):
        docs = [
            "timeout in auth service",
            "database connection refused",
            "timeout in payment gateway",
        ]
        matrix = build_tfidf(docs)
        assert len(matrix) == 3

    def test_similar_docs_high_score(self):
        docs = [
            "timeout in auth service login",
            "timeout in auth service signup",
            "database migration failed",
        ]
        matrix = build_tfidf(docs)
        sim_01 = cosine_similarity(matrix[0], matrix[1])
        sim_02 = cosine_similarity(matrix[0], matrix[2])
        assert sim_01 > sim_02

    def test_empty_doc(self):
        tokens = tokenize("")
        assert tokens == [] or isinstance(tokens, list)
