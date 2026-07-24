"""Tests for new framework parsers: Cucumber, TestNG, Catch2, GoogleTest, TAP, Ava."""

from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures"


class TestCucumberParser:
    def test_can_parse_cucumber_json(self):
        from analyzer.parsers.cucumber_json import CucumberJsonParser

        with open(FIXTURES / "cucumber-results.json", "rb") as f:
            sample = f.read(4096)
        assert CucumberJsonParser.can_parse(sample)

    def test_rejects_non_cucumber(self):
        from analyzer.parsers.cucumber_json import CucumberJsonParser

        assert not CucumberJsonParser.can_parse(b'{"passes": [], "failures": []}')

    def test_parse_cucumber_results(self):
        from analyzer.parsers.cucumber_json import CucumberJsonParser

        results = CucumberJsonParser.parse(FIXTURES / "cucumber-results.json")
        assert len(results) == 3
        passed = [r for r in results if r.status == "passed"]
        failed = [r for r in results if r.status == "failed"]
        assert len(passed) == 1
        assert len(failed) >= 1
        assert results[0].framework == "cucumber"
        assert results[0].suite == "User Login"
        assert results[0].file == "features/login.feature"

    def test_cucumber_failure_has_error(self):
        from analyzer.parsers.cucumber_json import CucumberJsonParser

        results = CucumberJsonParser.parse(FIXTURES / "cucumber-results.json")
        failed = [r for r in results if r.status == "failed"]
        assert len(failed) >= 1
        assert failed[0].error_message is not None
        assert "AssertionError" in failed[0].error_message or "Step failed" in failed[0].error_message

    def test_cucumber_duration_converted(self):
        from analyzer.parsers.cucumber_json import CucumberJsonParser

        results = CucumberJsonParser.parse(FIXTURES / "cucumber-results.json")
        assert results[0].duration_ms is not None
        assert results[0].duration_ms > 0

    def test_cucumber_line_numbers(self):
        from analyzer.parsers.cucumber_json import CucumberJsonParser

        results = CucumberJsonParser.parse(FIXTURES / "cucumber-results.json")
        assert results[0].line == 4
        assert results[1].line == 10


class TestTestNGParser:
    def test_can_parse_testng_xml(self):
        from analyzer.parsers.testng_xml import TestNGXmlParser

        with open(FIXTURES / "testng-results.xml", "rb") as f:
            sample = f.read(4096)
        assert TestNGXmlParser.can_parse(sample)

    def test_rejects_non_testng(self):
        from analyzer.parsers.testng_xml import TestNGXmlParser

        assert not TestNGXmlParser.can_parse(b"<testsuites><testsuite/></testsuites>")

    def test_parse_testng_results(self):
        from analyzer.parsers.testng_xml import TestNGXmlParser

        results = TestNGXmlParser.parse(FIXTURES / "testng-results.xml")
        assert len(results) == 3
        statuses = {r.status for r in results}
        assert "passed" in statuses
        assert "failed" in statuses
        assert "skipped" in statuses

    def test_testng_skips_config_methods(self):
        from analyzer.parsers.testng_xml import TestNGXmlParser

        results = TestNGXmlParser.parse(FIXTURES / "testng-results.xml")
        names = [r.title for r in results]
        assert not any("setUp" in n for n in names)

    def test_testng_failure_has_stack(self):
        from analyzer.parsers.testng_xml import TestNGXmlParser

        results = TestNGXmlParser.parse(FIXTURES / "testng-results.xml")
        failed = [r for r in results if r.status == "failed"]
        assert len(failed) == 1
        assert failed[0].error_message is not None
        assert failed[0].error_stack is not None
        assert (
            "AssertionError" in failed[0].error_message
            or "AssertionError" in failed[0].error_stack
            or "expected" in failed[0].error_message
        )

    def test_testng_line_extraction(self):
        from analyzer.parsers.testng_xml import TestNGXmlParser

        results = TestNGXmlParser.parse(FIXTURES / "testng-results.xml")
        failed = [r for r in results if r.status == "failed"]
        assert failed[0].line == 45

    def test_testng_duration(self):
        from analyzer.parsers.testng_xml import TestNGXmlParser

        results = TestNGXmlParser.parse(FIXTURES / "testng-results.xml")
        assert all(r.duration_ms is not None for r in results)


class TestCatch2Parser:
    def test_can_parse_catch2_xml(self):
        from analyzer.parsers.catch2_xml import Catch2XmlParser

        with open(FIXTURES / "catch2-results.xml", "rb") as f:
            sample = f.read(4096)
        assert Catch2XmlParser.can_parse(sample)

    def test_rejects_non_catch2(self):
        from analyzer.parsers.catch2_xml import Catch2XmlParser

        assert not Catch2XmlParser.can_parse(b"<testsuites><testsuite/></testsuites>")

    def test_parse_catch2_results(self):
        from analyzer.parsers.catch2_xml import Catch2XmlParser

        results = Catch2XmlParser.parse(FIXTURES / "catch2-results.xml")
        assert len(results) == 3
        passed = [r for r in results if r.status == "passed"]
        failed = [r for r in results if r.status == "failed"]
        assert len(passed) == 2
        assert len(failed) == 1

    def test_catch2_expression_in_error(self):
        from analyzer.parsers.catch2_xml import Catch2XmlParser

        results = Catch2XmlParser.parse(FIXTURES / "catch2-results.xml")
        failed = [r for r in results if r.status == "failed"]
        assert "REQUIRE" in failed[0].error_message
        assert "expanded" in failed[0].error_message

    def test_catch2_file_and_line(self):
        from analyzer.parsers.catch2_xml import Catch2XmlParser

        results = Catch2XmlParser.parse(FIXTURES / "catch2-results.xml")
        assert results[0].file == "tests/math_test.cpp"
        assert results[0].line == 12

    def test_catch2_duration(self):
        from analyzer.parsers.catch2_xml import Catch2XmlParser

        results = Catch2XmlParser.parse(FIXTURES / "catch2-results.xml")
        assert all(r.duration_ms is not None for r in results)


class TestGoogleTestParser:
    def test_can_parse_gtest_xml(self):
        from analyzer.parsers.googletest_xml import GoogleTestXmlParser

        with open(FIXTURES / "googletest-results.xml", "rb") as f:
            sample = f.read(4096)
        assert GoogleTestXmlParser.can_parse(sample)

    def test_rejects_non_gtest(self):
        from analyzer.parsers.googletest_xml import GoogleTestXmlParser

        assert not GoogleTestXmlParser.can_parse(b"<testng-results/>")

    def test_parse_gtest_results(self):
        from analyzer.parsers.googletest_xml import GoogleTestXmlParser

        results = GoogleTestXmlParser.parse(FIXTURES / "googletest-results.xml")
        assert len(results) == 3
        passed = [r for r in results if r.status == "passed"]
        failed = [r for r in results if r.status == "failed"]
        assert len(passed) == 2
        assert len(failed) == 1

    def test_gtest_failure_message(self):
        from analyzer.parsers.googletest_xml import GoogleTestXmlParser

        results = GoogleTestXmlParser.parse(FIXTURES / "googletest-results.xml")
        failed = [r for r in results if r.status == "failed"]
        assert "divide" in failed[0].error_message.lower() or "Expected" in failed[0].error_message

    def test_gtest_classname_in_title(self):
        from analyzer.parsers.googletest_xml import GoogleTestXmlParser

        results = GoogleTestXmlParser.parse(FIXTURES / "googletest-results.xml")
        assert results[0].title == "CalculatorTest.AddPositive"

    def test_gtest_line_from_stack(self):
        from analyzer.parsers.googletest_xml import GoogleTestXmlParser

        results = GoogleTestXmlParser.parse(FIXTURES / "googletest-results.xml")
        failed = [r for r in results if r.status == "failed"]
        assert failed[0].line is not None


class TestTapParser:
    def test_can_parse_tap(self):
        from analyzer.parsers.tap_parser import TapParser

        with open(FIXTURES / "tap-results.txt", "rb") as f:
            sample = f.read(4096)
        assert TapParser.can_parse(sample)

    def test_rejects_non_tap(self):
        from analyzer.parsers.tap_parser import TapParser

        assert not TapParser.can_parse(b'{"passes": [], "failures": []}')

    def test_parse_tap_results(self):
        from analyzer.parsers.tap_parser import TapParser

        results = TapParser.parse(FIXTURES / "tap-results.txt")
        assert len(results) == 5
        passed = [r for r in results if r.status == "passed"]
        failed = [r for r in results if r.status == "failed"]
        skipped = [r for r in results if r.status == "skipped"]
        assert len(passed) == 2
        assert len(failed) == 2
        assert len(skipped) == 1

    def test_tap_failure_diagnostics(self):
        from analyzer.parsers.tap_parser import TapParser

        results = TapParser.parse(FIXTURES / "tap-results.txt")
        failed = [r for r in results if r.status == "failed"]
        assert failed[0].error_message is not None
        assert len(failed[0].error_message) > 0

    def test_tap_skip_directive(self):
        from analyzer.parsers.tap_parser import TapParser

        results = TapParser.parse(FIXTURES / "tap-results.txt")
        skipped = [r for r in results if r.status == "skipped"]
        assert len(skipped) == 1
        assert "strings" in skipped[0].title.lower() or "string" in skipped[0].title.lower()


class TestAvaParser:
    def test_can_parse_ava_json(self):
        from analyzer.parsers.ava_json import AvaJsonParser

        with open(FIXTURES / "ava-results.json", "rb") as f:
            sample = f.read(4096)
        assert AvaJsonParser.can_parse(sample)

    def test_rejects_non_ava(self):
        from analyzer.parsers.ava_json import AvaJsonParser

        assert not AvaJsonParser.can_parse(b"<testsuites/>")

    def test_parse_ava_results(self):
        from analyzer.parsers.ava_json import AvaJsonParser

        results = AvaJsonParser.parse(FIXTURES / "ava-results.json")
        assert len(results) == 3
        passed = [r for r in results if r.status == "passed"]
        failed = [r for r in results if r.status == "failed"]
        skipped = [r for r in results if r.status == "skipped"]
        assert len(passed) == 1
        assert len(failed) == 1
        assert len(skipped) == 1

    def test_ava_failure_error(self):
        from analyzer.parsers.ava_json import AvaJsonParser

        results = AvaJsonParser.parse(FIXTURES / "ava-results.json")
        failed = [r for r in results if r.status == "failed"]
        assert "timeout" in failed[0].error_message.lower()

    def test_ava_duration(self):
        from analyzer.parsers.ava_json import AvaJsonParser

        results = AvaJsonParser.parse(FIXTURES / "ava-results.json")
        assert results[0].duration_ms == 15
        assert results[1].duration_ms == 2500

    def test_ava_file_path(self):
        from analyzer.parsers.ava_json import AvaJsonParser

        results = AvaJsonParser.parse(FIXTURES / "ava-results.json")
        assert results[0].file == "test/math.js"
        assert results[1].file == "test/async.js"
