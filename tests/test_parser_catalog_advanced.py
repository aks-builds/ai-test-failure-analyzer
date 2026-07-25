"""Advanced parser catalog tests."""

from analyzer.parsers.catalog import list_parsers, parser_count


class TestParserCatalogAdvanced:
    def test_parser_count_minimum(self):
        assert parser_count() >= 25

    def test_all_parsers_have_name(self):
        for p in list_parsers():
            assert p.name, f"Parser missing name: {p}"

    def test_known_parser_classes_present(self):
        names = {p.name for p in list_parsers()}
        for expected in ("JestJsonParser", "PytestJUnitParser", "PlaywrightJsonParser"):
            assert expected in names, f"{expected} not found in {names}"

    def test_no_duplicate_names(self):
        names = [p.name for p in list_parsers()]
        assert len(names) == len(set(names)), "Duplicate parser names found"
