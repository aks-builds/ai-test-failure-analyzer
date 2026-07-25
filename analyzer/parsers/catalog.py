"""Parser catalog - lists all registered parsers and their detection info."""

from __future__ import annotations

from dataclasses import dataclass

from . import PARSERS


@dataclass
class ParserInfo:
    """Metadata about a registered parser."""

    name: str
    module: str
    class_name: str
    file_types: list[str]


def list_parsers() -> list[ParserInfo]:
    """Return info about every registered parser, sorted by name."""
    result = []
    for parser_cls in PARSERS:
        name = getattr(parser_cls, "framework_name", parser_cls.__name__)
        module = parser_cls.__module__
        cls_name = parser_cls.__name__
        extensions = getattr(parser_cls, "file_extensions", [])
        result.append(
            ParserInfo(
                name=name,
                module=module,
                class_name=cls_name,
                file_types=list(extensions),
            )
        )
    return sorted(result, key=lambda p: p.name)


def parser_count() -> int:
    """Return the number of registered parsers."""
    return len(PARSERS)
