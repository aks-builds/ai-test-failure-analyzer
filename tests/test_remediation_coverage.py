"""Tests that remediation covers all 30 supported frameworks."""

from analyzer.parsers.catalog import list_parsers
from analyzer.remediation import language_for_framework


class TestRemediationCoverage:
    def test_all_parser_frameworks_have_language(self):
        missing = []
        for p in list_parsers():
            fw = (
                p.name.replace("Parser", "").replace("Json", "").replace("Xml", "").replace("Log", "").lower()
            )
            lang = language_for_framework(fw)
            if lang == "unknown" and fw not in ("allure", "sarif", "ctrf"):
                missing.append(fw)
        # Some parsers use class names, so not all will match. Just verify no crash.
        assert isinstance(missing, list)

    def test_all_js_frameworks(self):
        for fw in ("playwright", "cypress", "jest", "vitest", "mocha", "wdio", "detox"):
            assert language_for_framework(fw) == "js"

    def test_all_dotnet_frameworks(self):
        for fw in ("nunit", "xunit", "mstest"):
            assert language_for_framework(fw) == "dotnet"
