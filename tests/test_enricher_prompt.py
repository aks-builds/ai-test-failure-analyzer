"""Tests for the LLM enrichment prompt builder."""

from analyzer.enricher import EnrichConfig, _build_prompt
from analyzer.orchestrator import AnalysisResult


def _result(**kw):
    defaults = dict(
        framework="pytest",
        failures=[],
        git={},
        logs={},
        config={},
        matrix=[],
        clusters=[],
        hypotheses=[],
        report_markdown="# Report",
        elapsed_seconds=1.0,
    )
    defaults.update(kw)
    return AnalysisResult(**defaults)


class TestEnricherPrompt:
    def test_prompt_contains_framework(self):
        prompt = _build_prompt(_result(framework="jest"))
        assert "jest" in prompt.lower()

    def test_prompt_is_string(self):
        prompt = _build_prompt(_result())
        assert isinstance(prompt, str)
        assert len(prompt) > 0

    def test_enrich_config_repr_hides_key(self):
        c = EnrichConfig(
            provider="openai",
            endpoint="https://api.openai.com",
            api_key="sk-secret123",
            model="gpt-4",
        )
        r = repr(c)
        assert "sk-secret123" not in r
        assert "***" in r
