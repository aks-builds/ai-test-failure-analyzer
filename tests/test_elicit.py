"""Tests for the elicitation question catalog."""

import pytest

from analyzer.elicit import Question, get, QUESTIONS


class TestElicitQuestions:
    def test_get_known_question(self):
        q = get("framework_ambiguous")
        assert isinstance(q, Question)
        assert q.id == "framework_ambiguous"

    def test_get_unknown_raises(self):
        with pytest.raises(KeyError):
            get("nonexistent_question_id")

    def test_all_questions_have_text(self):
        for qid, q in QUESTIONS.items():
            assert q.text, f"Question {qid} has no text"
            assert q.id == qid

    def test_json_schema_enum(self):
        q = get("framework_ambiguous")
        schema = q.json_schema()
        assert "properties" in schema
        assert "answer" in schema["properties"]
        assert "enum" in schema["properties"]["answer"]

    def test_free_form_schema(self):
        q = get("results_path_missing")
        schema = q.json_schema()
        assert schema["properties"]["answer"]["type"] == "string"
        assert "enum" not in schema["properties"]["answer"]
