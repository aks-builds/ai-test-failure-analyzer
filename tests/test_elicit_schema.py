"""Tests for elicitation question JSON Schema generation."""

from analyzer.elicit import QUESTIONS, get


class TestElicitSchema:
    def test_multiselect_schema(self):
        for _qid, q in QUESTIONS.items():
            if q.multiselect:
                schema = q.json_schema()
                assert schema["properties"]["answer"]["type"] == "array"

    def test_all_schemas_valid(self):
        for _qid, q in QUESTIONS.items():
            schema = q.json_schema()
            assert "properties" in schema
            assert "required" in schema
            assert "answer" in schema["required"]

    def test_confirm_question_has_yes_no(self):
        q = get("confirm_create_issue")
        assert "yes" in q.choices
        assert "no" in q.choices
