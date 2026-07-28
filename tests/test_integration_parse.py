"""Integration tests: parse real fixtures through the full detection+parse pipeline."""

from pathlib import Path

from analyzer.parsers import detect, parse

FIXTURES = Path(__file__).parent / "fixtures"


class TestFullParsePipeline:
    """Each test runs detect() then parse() on a real fixture file."""

    def _run(self, fixture_name: str, min_results: int = 1):
        path = FIXTURES / fixture_name
        parser_cls = detect(path)
        assert parser_cls is not None, f"No parser detected for {fixture_name}"
        framework, results = parse(path)
        assert isinstance(framework, str)
        assert len(results) >= min_results, (
            f"Expected >= {min_results} results from {fixture_name}, got {len(results)}"
        )
        return results

    def test_allure(self):
        results = self._run("allure-results.json", 3)
        statuses = {r.status for r in results}
        assert "failed" in statuses

    def test_artillery(self):
        results = self._run("artillery-results.json")
        assert all(r.framework == "artillery" for r in results)

    def test_detox(self):
        results = self._run("detox-results.json", 3)
        assert any(r.status == "failed" for r in results)

    def test_gatling(self):
        results = self._run("gatling-simulation.log")
        failed = [r for r in results if r.status == "failed"]
        assert len(failed) >= 2

    def test_go_test(self):
        results = self._run("go-test-results.json", 3)
        assert any(r.status == "skipped" for r in results)

    def test_mstest(self):
        results = self._run("mstest-results.trx", 3)
        assert any(r.status == "passed" for r in results)

    def test_nunit(self):
        results = self._run("nunit-results.xml", 3)
        assert any(r.status == "skipped" for r in results)

    def test_pact(self):
        results = self._run("pact-results.json", 2)
        assert all(r.framework == "pact" for r in results)

    def test_robot(self):
        results = self._run("robot-output.xml", 3)
        assert any(r.status == "passed" for r in results)

    def test_rspec(self):
        results = self._run("rspec-results.json", 3)
        failed = [r for r in results if r.status == "failed"]
        assert failed[0].file is not None

    def test_wdio(self):
        results = self._run("wdio-results.json", 3)
        assert any(r.status == "failed" for r in results)

    def test_xunit(self):
        results = self._run("xunit-results.xml", 3)
        assert any(r.status == "failed" for r in results)
