"""Advanced failure ID generation tests."""

from analyzer.parsers.base import make_failure_id


class TestFailureIdAdvanced:
    def test_long_title_handled(self):
        fid = make_failure_id("pytest", "tests", "A" * 500, "test.py")
        assert isinstance(fid, str)
        assert len(fid) > 0

    def test_special_chars(self):
        fid = make_failure_id("jest", "suite<>", 'test "quotes" & amps', "test.js")
        assert isinstance(fid, str)

    def test_unicode_title(self):
        fid = make_failure_id("pytest", "tests", "test_datos_espanol_acentos", "test.py")
        assert isinstance(fid, str)

    def test_empty_suite(self):
        fid = make_failure_id("pytest", "", "test_x", "test.py")
        assert isinstance(fid, str)
        assert len(fid) > 0
