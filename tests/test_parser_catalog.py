"""Tests for the parser catalog module."""

from analyzer.parsers.catalog import list_parsers, parser_count


class TestParserCatalog:
    def test_lists_parsers(self):
        parsers = list_parsers()
        assert len(parsers) > 0
        assert all(p.name for p in parsers)
        assert all(p.module for p in parsers)

    def test_sorted_by_name(self):
        parsers = list_parsers()
        names = [p.name for p in parsers]
        assert names == sorted(names)

    def test_count_matches(self):
        parsers = list_parsers()
        assert parser_count() == len(parsers)

    def test_count_at_least_30(self):
        assert parser_count() >= 30
