"""Advanced rc_config tests: edge cases and nesting."""

from pathlib import Path

from analyzer.rc_config import load_rc_config


class TestRcConfigEdgeCases:
    def test_nested_directory_walk(self, tmp_path):
        config = tmp_path / ".analyzerrc.yaml"
        config.write_text("output:\n  format: json\n")
        sub = tmp_path / "src" / "tests"
        sub.mkdir(parents=True)
        rc = load_rc_config(workspace=sub)
        assert rc.output_format == "json"

    def test_yml_extension(self, tmp_path):
        config = tmp_path / ".analyzerrc.yml"
        config.write_text("output:\n  format: csv\n")
        rc = load_rc_config(workspace=tmp_path)
        assert rc.output_format == "csv"

    def test_custom_parsers_field(self, tmp_path):
        config = tmp_path / ".analyzerrc.yaml"
        config.write_text("custom_parsers:\n  - my_parser\n")
        rc = load_rc_config(workspace=tmp_path)
        assert "my_parser" in rc.custom_parsers

    def test_exclude_patterns(self, tmp_path):
        config = tmp_path / ".analyzerrc.yaml"
        config.write_text("exclude_patterns:\n  - 'node_modules/**'\n  - '.git/**'\n")
        rc = load_rc_config(workspace=tmp_path)
        assert len(rc.exclude_patterns) == 2
