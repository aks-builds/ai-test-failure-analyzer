"""Tests for the .analyzerrc.yaml config loader."""

from textwrap import dedent

from analyzer.rc_config import RcConfig, find_rc_file, load_rc_config


class TestFindRcFile:
    def test_finds_in_current_dir(self, tmp_path):
        rc = tmp_path / ".analyzerrc.yaml"
        rc.write_text("output:\n  format: json\n")
        found = find_rc_file(tmp_path)
        assert found == rc

    def test_finds_yml_variant(self, tmp_path):
        rc = tmp_path / ".analyzerrc.yml"
        rc.write_text("output:\n  format: csv\n")
        found = find_rc_file(tmp_path)
        assert found == rc

    def test_prefers_yaml_over_yml(self, tmp_path):
        (tmp_path / ".analyzerrc.yaml").write_text("output:\n  format: json\n")
        (tmp_path / ".analyzerrc.yml").write_text("output:\n  format: csv\n")
        found = find_rc_file(tmp_path)
        assert found.name == ".analyzerrc.yaml"

    def test_walks_up(self, tmp_path):
        rc = tmp_path / ".analyzerrc.yaml"
        rc.write_text("results_path: results.xml\n")
        child = tmp_path / "sub" / "dir"
        child.mkdir(parents=True)
        found = find_rc_file(child)
        assert found == rc

    def test_returns_none_when_missing(self, tmp_path):
        found = find_rc_file(tmp_path)
        assert found is None


class TestLoadRcConfig:
    def test_loads_full_config(self, tmp_path):
        rc = tmp_path / ".analyzerrc.yaml"
        rc.write_text(
            dedent("""\
            results_path: build/results.xml
            output:
              format: html
              file: report.html
            confidence_threshold: 50
            max_hypotheses: 10
            exclude_patterns:
              - "**/vendor/**"
            evidence:
              git: true
              logs: false
        """)
        )
        cfg = load_rc_config(rc)
        assert cfg.results_path == "build/results.xml"
        assert cfg.output_format == "html"
        assert cfg.output_file == "report.html"
        assert cfg.confidence_threshold == 50
        assert cfg.max_hypotheses == 10
        assert cfg.exclude_patterns == ["**/vendor/**"]
        assert cfg.evidence_collectors["git"] is True
        assert cfg.evidence_collectors["logs"] is False

    def test_returns_defaults_when_missing(self, tmp_path):
        cfg = load_rc_config(workspace=tmp_path)
        assert cfg.output_format == "markdown"
        assert cfg.confidence_threshold == 0

    def test_handles_empty_file(self, tmp_path):
        rc = tmp_path / ".analyzerrc.yaml"
        rc.write_text("")
        cfg = load_rc_config(rc)
        assert cfg.output_format == "markdown"

    def test_handles_invalid_yaml(self, tmp_path):
        rc = tmp_path / ".analyzerrc.yaml"
        rc.write_text("- - [invalid")
        cfg = load_rc_config(rc)
        assert isinstance(cfg, RcConfig)

    def test_preserves_raw(self, tmp_path):
        rc = tmp_path / ".analyzerrc.yaml"
        rc.write_text("custom_key: custom_value\noutput:\n  format: csv\n")
        cfg = load_rc_config(rc)
        assert cfg.raw["custom_key"] == "custom_value"
