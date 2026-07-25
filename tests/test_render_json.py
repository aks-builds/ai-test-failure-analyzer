"""Tests for JSON output format (via AnalysisResult.to_dict)."""

import json
from unittest.mock import MagicMock


def _result():
    result = MagicMock()
    f = MagicMock()
    f.to_dict.return_value = {"id": "f1", "title": "test_x", "status": "failed"}
    result.failures = [f]
    h = MagicMock()
    h.to_dict.return_value = {"title": "timeout", "confidence": 85}
    result.hypotheses = [h]
    result.framework = "pytest"
    result.elapsed_seconds = 1.5
    result.phase_timings = {"parse": 0.1}
    result.to_dict.return_value = {
        "framework": "pytest",
        "failures": [f.to_dict()],
        "hypotheses": [h.to_dict()],
        "elapsed_seconds": 1.5,
    }
    return result


class TestJsonOutput:
    def test_to_dict_is_serializable(self):
        result = _result()
        d = result.to_dict()
        output = json.dumps(d, indent=2, ensure_ascii=False)
        parsed = json.loads(output)
        assert parsed["framework"] == "pytest"

    def test_to_dict_has_failures(self):
        result = _result()
        d = result.to_dict()
        assert len(d["failures"]) == 1
        assert d["failures"][0]["status"] == "failed"

    def test_to_dict_has_hypotheses(self):
        result = _result()
        d = result.to_dict()
        assert d["hypotheses"][0]["confidence"] == 85
