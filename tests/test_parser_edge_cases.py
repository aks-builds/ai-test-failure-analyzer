"""Edge case tests for parser detection and content sniffing."""

from pathlib import Path

from analyzer.parsers import detect

FIXTURES = Path(__file__).parent / "fixtures"


class TestContentSniffing:
    def test_empty_file_returns_none(self, tmp_path):
        f = tmp_path / "empty.json"
        f.write_bytes(b"")
        result = detect(f)
        assert result is None

    def test_binary_garbage_returns_none(self, tmp_path):
        f = tmp_path / "garbage.bin"
        f.write_bytes(bytes(range(256)))
        result = detect(f)
        assert result is None

    def test_plain_text_returns_none(self, tmp_path):
        f = tmp_path / "readme.txt"
        f.write_text("This is just a readme file, not test results.")
        result = detect(f)
        assert result is None

    def test_valid_json_but_wrong_shape(self, tmp_path):
        f = tmp_path / "data.json"
        f.write_text('{"users": [{"name": "Alice"}]}')
        result = detect(f)
        assert result is None

    def test_valid_xml_but_wrong_shape(self, tmp_path):
        f = tmp_path / "config.xml"
        f.write_text('<?xml version="1.0"?>\n<config><key>value</key></config>')
        result = detect(f)
        assert result is None

    def test_truncated_json(self, tmp_path):
        f = tmp_path / "broken.json"
        f.write_text('{"testResults": [{"name": "test1"')
        result = detect(f)
        assert result is None

    def test_bom_prefixed_json(self, tmp_path):
        content = (FIXTURES / "allure-results.json").read_bytes()
        f = tmp_path / "bom.json"
        f.write_bytes(b"\xef\xbb\xbf" + content)
        result = detect(f)
        assert result is not None

    def test_bom_prefixed_xml(self, tmp_path):
        content = (FIXTURES / "nunit-results.xml").read_bytes()
        f = tmp_path / "bom.xml"
        f.write_bytes(b"\xef\xbb\xbf" + content)
        result = detect(f)
        assert result is not None


class TestDetectKnownFixtures:
    def test_allure(self):
        assert detect(FIXTURES / "allure-results.json") is not None

    def test_artillery(self):
        assert detect(FIXTURES / "artillery-results.json") is not None

    def test_detox(self):
        assert detect(FIXTURES / "detox-results.json") is not None

    def test_gatling(self):
        assert detect(FIXTURES / "gatling-simulation.log") is not None

    def test_go_test(self):
        assert detect(FIXTURES / "go-test-results.json") is not None

    def test_mstest(self):
        assert detect(FIXTURES / "mstest-results.trx") is not None

    def test_nunit(self):
        assert detect(FIXTURES / "nunit-results.xml") is not None

    def test_robot(self):
        assert detect(FIXTURES / "robot-output.xml") is not None

    def test_rspec(self):
        assert detect(FIXTURES / "rspec-results.json") is not None

    def test_wdio(self):
        assert detect(FIXTURES / "wdio-results.json") is not None

    def test_xunit(self):
        assert detect(FIXTURES / "xunit-results.xml") is not None
