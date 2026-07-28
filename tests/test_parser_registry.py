"""Tests for the parser registry module."""

from analyzer.parsers.registry import ParserRegistry


class TestParserRegistry:
    def test_has_at_least_25_parsers(self):
        reg = ParserRegistry()
        assert len(reg._parsers) >= 25

    def test_all_have_can_parse(self):
        reg = ParserRegistry()
        for cls in reg._parsers:
            assert hasattr(cls, "can_parse"), f"{cls.__name__} missing can_parse"

    def test_all_have_parse_method(self):
        reg = ParserRegistry()
        for cls in reg._parsers:
            assert hasattr(cls, "parse"), f"{cls.__name__} missing parse"

    def test_no_duplicate_classes(self):
        reg = ParserRegistry()
        names = [cls.__name__ for cls in reg._parsers]
        assert len(names) == len(set(names))
