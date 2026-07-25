"""Tests for the 15 framework parsers that were missing fixture coverage."""

from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures"


class TestAllureParser:
    def test_can_parse(self):
        from analyzer.parsers.allure_json import AllureJsonParser

        sample = (FIXTURES / "allure-results.json").read_bytes()[:4096]
        assert AllureJsonParser.can_parse(sample)

    def test_rejects_non_allure(self):
        from analyzer.parsers.allure_json import AllureJsonParser

        assert not AllureJsonParser.can_parse(b'{"testResults": []}')

    def test_parse_results(self):
        from analyzer.parsers.allure_json import AllureJsonParser

        results = AllureJsonParser.parse(FIXTURES / "allure-results.json")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses
        assert "skipped" in statuses

    def test_failure_details(self):
        from analyzer.parsers.allure_json import AllureJsonParser

        results = AllureJsonParser.parse(FIXTURES / "allure-results.json")
        failed = [r for r in results if r.status == "failed"][0]
        assert "401" in failed.error_message
        assert failed.framework == "allure"

    def test_duration(self):
        from analyzer.parsers.allure_json import AllureJsonParser

        results = AllureJsonParser.parse(FIXTURES / "allure-results.json")
        passed = [r for r in results if r.status == "passed"][0]
        assert passed.duration_ms == 1200


class TestArtilleryParser:
    def test_can_parse(self):
        from analyzer.parsers.artillery_json import ArtilleryJsonParser

        sample = (FIXTURES / "artillery-results.json").read_bytes()[:4096]
        assert ArtilleryJsonParser.can_parse(sample)

    def test_rejects_non_artillery(self):
        from analyzer.parsers.artillery_json import ArtilleryJsonParser

        assert not ArtilleryJsonParser.can_parse(b'{"results": []}')

    def test_parse_results(self):
        from analyzer.parsers.artillery_json import ArtilleryJsonParser

        results = ArtilleryJsonParser.parse(FIXTURES / "artillery-results.json")
        assert len(results) > 0
        assert all(r.framework == "artillery" for r in results)

    def test_error_codes(self):
        from analyzer.parsers.artillery_json import ArtilleryJsonParser

        results = ArtilleryJsonParser.parse(FIXTURES / "artillery-results.json")
        errors = [r for r in results if r.status == "failed"]
        assert len(errors) > 0


class TestCtrfParser:
    def test_can_parse(self):
        from analyzer.parsers.ctrf_json import CTRFJsonParser as CtrfJsonParser

        sample = (FIXTURES / "ctrf-results.json").read_bytes()[:4096]
        assert CtrfJsonParser.can_parse(sample)

    def test_rejects_non_ctrf(self):
        from analyzer.parsers.ctrf_json import CTRFJsonParser as CtrfJsonParser

        assert not CtrfJsonParser.can_parse(b'{"tests": []}')

    def test_parse_results(self):
        from analyzer.parsers.ctrf_json import CTRFJsonParser as CtrfJsonParser

        results = CtrfJsonParser.parse(FIXTURES / "ctrf-results.json")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses
        assert "skipped" in statuses

    def test_failure_message(self):
        from analyzer.parsers.ctrf_json import CTRFJsonParser as CtrfJsonParser

        results = CtrfJsonParser.parse(FIXTURES / "ctrf-results.json")
        failed = [r for r in results if r.status == "failed"][0]
        assert "409" in failed.error_message or "500" in failed.error_message


class TestDetoxParser:
    def test_can_parse(self):
        from analyzer.parsers.detox_json import DetoxJsonParser

        sample = (FIXTURES / "detox-results.json").read_bytes()[:4096]
        assert DetoxJsonParser.can_parse(sample)

    def test_rejects_non_detox(self):
        from analyzer.parsers.detox_json import DetoxJsonParser

        assert not DetoxJsonParser.can_parse(b'{"testResults": []}')

    def test_parse_results(self):
        from analyzer.parsers.detox_json import DetoxJsonParser

        results = DetoxJsonParser.parse(FIXTURES / "detox-results.json")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses
        assert "skipped" in statuses

    def test_failure_details(self):
        from analyzer.parsers.detox_json import DetoxJsonParser

        results = DetoxJsonParser.parse(FIXTURES / "detox-results.json")
        failed = [r for r in results if r.status == "failed"][0]
        assert "login_button" in failed.error_message
        assert failed.file == "e2e/login.test.js"


class TestGatlingParser:
    def test_can_parse(self):
        from analyzer.parsers.gatling_log import GatlingLogParser

        sample = (FIXTURES / "gatling-simulation.log").read_bytes()[:4096]
        assert GatlingLogParser.can_parse(sample)

    def test_rejects_non_gatling(self):
        from analyzer.parsers.gatling_log import GatlingLogParser

        assert not GatlingLogParser.can_parse(b"some random log file content")

    def test_parse_results(self):
        from analyzer.parsers.gatling_log import GatlingLogParser

        results = GatlingLogParser.parse(FIXTURES / "gatling-simulation.log")
        assert len(results) > 0
        failed = [r for r in results if r.status == "failed"]
        assert len(failed) >= 2

    def test_failure_message(self):
        from analyzer.parsers.gatling_log import GatlingLogParser

        results = GatlingLogParser.parse(FIXTURES / "gatling-simulation.log")
        failed = [r for r in results if r.status == "failed"]
        messages = [r.error_message for r in failed if r.error_message]
        assert any("503" in m or "504" in m for m in messages)


class TestGoTestParser:
    def test_can_parse(self):
        from analyzer.parsers.go_test_json import GoTestJsonParser

        sample = (FIXTURES / "go-test-results.json").read_bytes()[:4096]
        assert GoTestJsonParser.can_parse(sample)

    def test_rejects_non_go(self):
        from analyzer.parsers.go_test_json import GoTestJsonParser

        assert not GoTestJsonParser.can_parse(b'{"tests": []}')

    def test_parse_results(self):
        from analyzer.parsers.go_test_json import GoTestJsonParser

        results = GoTestJsonParser.parse(FIXTURES / "go-test-results.json")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses
        assert "skipped" in statuses

    def test_failure_output(self):
        from analyzer.parsers.go_test_json import GoTestJsonParser

        results = GoTestJsonParser.parse(FIXTURES / "go-test-results.json")
        failed = [r for r in results if r.status == "failed"][0]
        assert failed.title == "TestDeleteUser"
        assert failed.framework == "go"


class TestMsTestParser:
    def test_can_parse(self):
        from analyzer.parsers.mstest_xml import MSTestXmlParser as MsTestXmlParser

        sample = (FIXTURES / "mstest-results.trx").read_bytes()[:4096]
        assert MsTestXmlParser.can_parse(sample)

    def test_rejects_non_mstest(self):
        from analyzer.parsers.mstest_xml import MSTestXmlParser as MsTestXmlParser

        assert not MsTestXmlParser.can_parse(b"<testsuites></testsuites>")

    def test_parse_results(self):
        from analyzer.parsers.mstest_xml import MSTestXmlParser as MsTestXmlParser

        results = MsTestXmlParser.parse(FIXTURES / "mstest-results.trx")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses
        assert "skipped" in statuses

    def test_failure_details(self):
        from analyzer.parsers.mstest_xml import MSTestXmlParser as MsTestXmlParser

        results = MsTestXmlParser.parse(FIXTURES / "mstest-results.trx")
        failed = [r for r in results if r.status == "failed"][0]
        assert "Assert.AreEqual" in failed.error_message
        assert "OrderTests.cs" in (failed.error_stack or "")


class TestNUnitParser:
    def test_can_parse(self):
        from analyzer.parsers.nunit_xml import NUnitXmlParser

        sample = (FIXTURES / "nunit-results.xml").read_bytes()[:4096]
        assert NUnitXmlParser.can_parse(sample)

    def test_rejects_non_nunit(self):
        from analyzer.parsers.nunit_xml import NUnitXmlParser

        assert not NUnitXmlParser.can_parse(b"<testsuites></testsuites>")

    def test_parse_results(self):
        from analyzer.parsers.nunit_xml import NUnitXmlParser

        results = NUnitXmlParser.parse(FIXTURES / "nunit-results.xml")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses
        assert "skipped" in statuses

    def test_failure_details(self):
        from analyzer.parsers.nunit_xml import NUnitXmlParser

        results = NUnitXmlParser.parse(FIXTURES / "nunit-results.xml")
        failed = [r for r in results if r.status == "failed"][0]
        assert "404" in failed.error_message or "500" in failed.error_message


class TestPactParser:
    def test_can_parse(self):
        from analyzer.parsers.pact_json import PactJsonParser

        sample = (FIXTURES / "pact-results.json").read_bytes()[:4096]
        assert PactJsonParser.can_parse(sample)

    def test_rejects_non_pact(self):
        from analyzer.parsers.pact_json import PactJsonParser

        assert not PactJsonParser.can_parse(b'{"tests": []}')

    def test_parse_results(self):
        from analyzer.parsers.pact_json import PactJsonParser

        results = PactJsonParser.parse(FIXTURES / "pact-results.json")
        assert len(results) >= 2
        assert all(r.framework == "pact" for r in results)


class TestPhpUnitParser:
    def test_can_parse(self):
        from analyzer.parsers.phpunit_xml import PHPUnitXmlParser as PhpUnitXmlParser

        sample = (FIXTURES / "phpunit-results.xml").read_bytes()[:4096]
        assert PhpUnitXmlParser.can_parse(sample)

    def test_parse_results(self):
        from analyzer.parsers.phpunit_xml import PHPUnitXmlParser as PhpUnitXmlParser

        results = PhpUnitXmlParser.parse(FIXTURES / "phpunit-results.xml")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses

    def test_failure_details(self):
        from analyzer.parsers.phpunit_xml import PHPUnitXmlParser as PhpUnitXmlParser

        results = PhpUnitXmlParser.parse(FIXTURES / "phpunit-results.xml")
        failed = [r for r in results if r.status == "failed"][0]
        assert "409" in failed.error_message or "500" in failed.error_message


class TestRobotParser:
    def test_can_parse(self):
        from analyzer.parsers.robot_xml import RobotXmlParser

        sample = (FIXTURES / "robot-output.xml").read_bytes()[:4096]
        assert RobotXmlParser.can_parse(sample)

    def test_rejects_non_robot(self):
        from analyzer.parsers.robot_xml import RobotXmlParser

        assert not RobotXmlParser.can_parse(b"<testsuites></testsuites>")

    def test_parse_results(self):
        from analyzer.parsers.robot_xml import RobotXmlParser

        results = RobotXmlParser.parse(FIXTURES / "robot-output.xml")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses

    def test_failure_message(self):
        from analyzer.parsers.robot_xml import RobotXmlParser

        results = RobotXmlParser.parse(FIXTURES / "robot-output.xml")
        failed = [r for r in results if r.status == "failed"][0]
        assert "404" in (failed.error_message or "") or "500" in (failed.error_message or "")


class TestRspecParser:
    def test_can_parse(self):
        from analyzer.parsers.rspec_json import RSpecJsonParser

        sample = (FIXTURES / "rspec-results.json").read_bytes()[:4096]
        assert RSpecJsonParser.can_parse(sample)

    def test_rejects_non_rspec(self):
        from analyzer.parsers.rspec_json import RSpecJsonParser

        assert not RSpecJsonParser.can_parse(b'{"tests": []}')

    def test_parse_results(self):
        from analyzer.parsers.rspec_json import RSpecJsonParser

        results = RSpecJsonParser.parse(FIXTURES / "rspec-results.json")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses

    def test_failure_details(self):
        from analyzer.parsers.rspec_json import RSpecJsonParser

        results = RSpecJsonParser.parse(FIXTURES / "rspec-results.json")
        failed = [r for r in results if r.status == "failed"][0]
        assert failed.file == "./spec/models/user_spec.rb"
        assert failed.line == 12


class TestSarifParser:
    def test_can_parse(self):
        from analyzer.parsers.sarif_json import SARIFJsonParser as SarifJsonParser

        sample = (FIXTURES / "sarif-results.json").read_bytes()[:4096]
        assert SarifJsonParser.can_parse(sample)

    def test_rejects_non_sarif(self):
        from analyzer.parsers.sarif_json import SARIFJsonParser as SarifJsonParser

        assert not SarifJsonParser.can_parse(b'{"tests": []}')

    def test_parse_results(self):
        from analyzer.parsers.sarif_json import SARIFJsonParser as SarifJsonParser

        results = SarifJsonParser.parse(FIXTURES / "sarif-results.json")
        assert len(results) == 2
        assert all(r.framework == "sarif" for r in results)

    def test_location_details(self):
        from analyzer.parsers.sarif_json import SARIFJsonParser as SarifJsonParser

        results = SarifJsonParser.parse(FIXTURES / "sarif-results.json")
        sql_finding = [r for r in results if "SQL" in (r.error_message or "")][0]
        assert sql_finding.file == "src/handlers/user.py"
        assert sql_finding.line == 42


class TestWdioParser:
    def test_can_parse(self):
        from analyzer.parsers.wdio_json import WdioJsonParser

        sample = (FIXTURES / "wdio-results.json").read_bytes()[:4096]
        assert WdioJsonParser.can_parse(sample)

    def test_rejects_non_wdio(self):
        from analyzer.parsers.wdio_json import WdioJsonParser

        assert not WdioJsonParser.can_parse(b'{"tests": []}')

    def test_parse_results(self):
        from analyzer.parsers.wdio_json import WdioJsonParser

        results = WdioJsonParser.parse(FIXTURES / "wdio-results.json")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses

    def test_failure_details(self):
        from analyzer.parsers.wdio_json import WdioJsonParser

        results = WdioJsonParser.parse(FIXTURES / "wdio-results.json")
        failed = [r for r in results if r.status == "failed"][0]
        assert "submit-btn" in failed.error_message


class TestXunitParser:
    def test_can_parse(self):
        from analyzer.parsers.xunit_xml import XUnitXmlParser

        sample = (FIXTURES / "xunit-results.xml").read_bytes()[:4096]
        assert XUnitXmlParser.can_parse(sample)

    def test_rejects_non_xunit(self):
        from analyzer.parsers.xunit_xml import XUnitXmlParser

        assert not XUnitXmlParser.can_parse(b"<test-run></test-run>")

    def test_parse_results(self):
        from analyzer.parsers.xunit_xml import XUnitXmlParser

        results = XUnitXmlParser.parse(FIXTURES / "xunit-results.xml")
        assert len(results) == 3
        statuses = [r.status for r in results]
        assert "passed" in statuses
        assert "failed" in statuses

    def test_failure_details(self):
        from analyzer.parsers.xunit_xml import XUnitXmlParser

        results = XUnitXmlParser.parse(FIXTURES / "xunit-results.xml")
        failed = [r for r in results if r.status == "failed"][0]
        assert "Assert.Equal" in (failed.error_message or "")
        assert "400" in (failed.error_message or "") or "500" in (failed.error_message or "")
