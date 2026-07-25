"""Advanced tests for CTRF format renderer."""

import json
from unittest.mock import MagicMock

from analyzer.render.ctrf import render_ctrf_report


class TestCtrfRendererAdvanced:
    def test_produces_json_string(self):
        result = MagicMock()
        result.failures = []
        result.hypotheses = []
        result.framework = "jest"
        result.elapsed_seconds = 0.3
        output = render_ctrf_report(result)
        assert isinstance(output, str)
        parsed = json.loads(output)
        assert isinstance(parsed, dict)

    def test_ctrf_has_results_key(self):
        result = MagicMock()
        result.failures = []
        result.hypotheses = []
        result.framework = "pytest"
        result.elapsed_seconds = 1.0
        output = render_ctrf_report(result)
        parsed = json.loads(output)
        assert "results" in parsed
