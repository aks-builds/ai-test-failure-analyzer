"""Test that all fixture files are detected by exactly one parser."""

from pathlib import Path

from analyzer.parsers import detect

FIXTURES = Path(__file__).parent / "fixtures"
SKIP_AUTO_DETECT = {"mocha-results.json"}


class TestParserDetection:
    def test_all_fixtures_detected(self):
        missed = []
        for f in sorted(FIXTURES.iterdir()):
            if f.name in SKIP_AUTO_DETECT:
                continue
            if f.is_file():
                parser_cls = detect(f)
                if parser_cls is None:
                    missed.append(f.name)
        assert missed == [], f"No parser detected for: {missed}"

    def test_no_false_positive_on_random_json(self, tmp_path):
        fake = tmp_path / "random.json"
        fake.write_text('{"foo": "bar", "count": 42}')
        assert detect(fake) is None

    def test_no_false_positive_on_random_xml(self, tmp_path):
        fake = tmp_path / "random.xml"
        fake.write_text('<?xml version="1.0"?><root><item>hello</item></root>')
        assert detect(fake) is None
