"""Tests that the JSON Schema for .analyzerrc.yaml is valid and useful."""

import json
from pathlib import Path

SCHEMA_PATH = Path(__file__).parent.parent / "schemas" / "analyzerrc.schema.json"


class TestAnalyzerrcSchema:
    def test_schema_exists(self):
        assert SCHEMA_PATH.exists()

    def test_valid_json(self):
        text = SCHEMA_PATH.read_text(encoding="utf-8")
        schema = json.loads(text)
        assert isinstance(schema, dict)

    def test_has_required_fields(self):
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        assert "$schema" in schema
        assert "properties" in schema
        assert "type" in schema

    def test_defines_output_format(self):
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        props = schema.get("properties", {})
        assert "output" in props or "output_format" in props
