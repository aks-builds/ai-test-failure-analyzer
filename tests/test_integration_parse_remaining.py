"""Integration tests for remaining parser fixtures not covered in test_integration_parse."""

from pathlib import Path

from analyzer.parsers import detect, parse

FIXTURES = Path(__file__).parent / "fixtures"


class TestRemainingParsePipeline:
    """Each test runs detect() then parse() on a real fixture file."""

    def _run(self, fixture_name: str, min_results: int = 1):
        path = FIXTURES / fixture_name
        parser_cls = detect(path)
        assert parser_cls is not None, f"No parser detected for {fixture_name}"
        framework, results = parse(path)
        assert isinstance(framework, str)
        assert len(results) >= min_results, (
            f"Expected >= {min_results} from {fixture_name}, got {len(results)}"
        )
        return results

    def test_ava(self):
        self._run("ava-results.json", 1)

    def test_catch2(self):
        self._run("catch2-results.xml", 1)

    def test_ctrf(self):
        self._run("ctrf-results.json", 1)

    def test_cucumber(self):
        self._run("cucumber-results.json", 1)

    def test_cypress(self):
        self._run("cypress-results.json", 1)

    def test_googletest(self):
        self._run("googletest-results.xml", 1)

    def test_jest(self):
        results = self._run("jest-results.json", 2)
        assert any(r.framework == "jest" for r in results)

    def test_junit(self):
        self._run("junit-results.xml", 1)

    def test_k6(self):
        self._run("k6-results.json", 1)

    def test_mocha(self):
        path = FIXTURES / "mocha-results.json"
        framework, results = parse(path, framework="mocha")
        assert framework == "mocha"
        assert len(results) >= 1

    def test_newman(self):
        self._run("newman-results.json", 1)

    def test_phpunit(self):
        self._run("phpunit-results.xml", 1)

    def test_playwright(self):
        results = self._run("playwright-results.json", 2)
        assert any(r.framework == "playwright" for r in results)

    def test_pytest(self):
        self._run("pytest-results.xml", 1)

    def test_sarif(self):
        self._run("sarif-results.json", 1)

    def test_tap(self):
        self._run("tap-results.txt", 1)

    def test_testng(self):
        self._run("testng-results.xml", 1)

    def test_vitest(self):
        self._run("vitest-results.json", 1)
