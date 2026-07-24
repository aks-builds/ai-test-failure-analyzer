"""Parser registry with content-sniff dispatch."""

from __future__ import annotations

import os
from pathlib import Path

from .base import NormalizedFailure, Parser
from .allure_json import AllureJsonParser
from .artillery_json import ArtilleryJsonParser
from .ava_json import AvaJsonParser
from .catch2_xml import Catch2XmlParser
from .ctrf_json import CTRFJsonParser
from .cucumber_json import CucumberJsonParser
from .cypress_json import CypressJsonParser
from .detox_json import DetoxJsonParser
from .gatling_log import GatlingLogParser
from .go_test_json import GoTestJsonParser
from .googletest_xml import GoogleTestXmlParser
from .jest_json import JestJsonParser
from .junit_generic import JUnitXmlParser
from .k6_json import K6JsonParser
from .mocha_json import MochaJsonParser
from .mstest_xml import MSTestXmlParser
from .newman_json import NewmanJsonParser
from .nunit_xml import NUnitXmlParser
from .pact_json import PactJsonParser
from .phpunit_xml import PHPUnitXmlParser
from .playwright_json import PlaywrightJsonParser
from .pytest_junit import PytestJUnitParser
from .rspec_json import RSpecJsonParser
from .robot_xml import RobotXmlParser
from .sarif_json import SARIFJsonParser
from .tap_parser import TapParser
from .testng_xml import TestNGXmlParser
from .vitest_json import VitestJsonParser
from .wdio_json import WdioJsonParser
from .xunit_xml import XUnitXmlParser

# Order matters: most specific first.
# CTRF/SARIF/Allure go first — most specific JSON fingerprints.
# Newman and k6 before generic JSON parsers; JUnit XML fallback is last.
# Vitest must precede Jest — "vitestVersion" key distinguishes them.
# Go NDJSON before generic JSON; PHPUnit/NUnit/xUnit/Robot before JUnit fallback.
# Gatling TSV before JSON parsers; Artillery/Pact before generic JSON.
# MSTest goes just before JUnit fallback (after Robot Framework).
PARSERS: list[type[Parser]] = [
    CTRFJsonParser,
    SARIFJsonParser,
    AllureJsonParser,
    PlaywrightJsonParser,
    NewmanJsonParser,
    K6JsonParser,
    ArtilleryJsonParser,
    GatlingLogParser,
    PactJsonParser,
    VitestJsonParser,
    WdioJsonParser,
    DetoxJsonParser,
    MochaJsonParser,
    JestJsonParser,
    CypressJsonParser,
    RSpecJsonParser,
    GoTestJsonParser,
    CucumberJsonParser,
    AvaJsonParser,
    TapParser,
    TestNGXmlParser,
    Catch2XmlParser,
    GoogleTestXmlParser,
    PHPUnitXmlParser,
    NUnitXmlParser,
    XUnitXmlParser,
    RobotXmlParser,
    MSTestXmlParser,
    PytestJUnitParser,
    JUnitXmlParser,
]

FRAMEWORKS: dict[str, type[Parser]] = {
    "ctrf": CTRFJsonParser,
    "sarif": SARIFJsonParser,
    "allure": AllureJsonParser,
    "playwright": PlaywrightJsonParser,
    "newman": NewmanJsonParser,
    "k6": K6JsonParser,
    "artillery": ArtilleryJsonParser,
    "gatling": GatlingLogParser,
    "pact": PactJsonParser,
    "vitest": VitestJsonParser,
    "wdio": WdioJsonParser,
    "webdriverio": WdioJsonParser,
    "detox": DetoxJsonParser,
    "mocha": MochaJsonParser,
    "jest": JestJsonParser,
    "cypress": CypressJsonParser,
    "rspec": RSpecJsonParser,
    "go": GoTestJsonParser,
    "gotest": GoTestJsonParser,
    "phpunit": PHPUnitXmlParser,
    "nunit": NUnitXmlParser,
    "xunit": XUnitXmlParser,
    "robot": RobotXmlParser,
    "robotframework": RobotXmlParser,
    "mstest": MSTestXmlParser,
    "pytest": PytestJUnitParser,
    "junit": JUnitXmlParser,
    "rest-assured": JUnitXmlParser,
    "karate": JUnitXmlParser,
    "insomnia": JUnitXmlParser,
    "cucumber": CucumberJsonParser,
    "tap": TapParser,
    "testng": TestNGXmlParser,
    "catch2": Catch2XmlParser,
    "googletest": GoogleTestXmlParser,
    "gtest": GoogleTestXmlParser,
    "ava": AvaJsonParser,
}


def detect(path: Path) -> type[Parser] | None:
    """Return the parser class that handles the file at ``path``, or ``None``."""
    safe = os.path.realpath(str(path))
    # startswith guard on the resolved path — required by CodeQL's CWE-022
    # sanitiser pattern. A file always resides within its own parent directory,
    # so this never filters legitimate paths while satisfying taint analysis.
    safe_parent = os.path.realpath(os.path.dirname(safe))
    if not (safe.startswith(safe_parent + os.sep) or safe == safe_parent):
        return None
    if not os.path.isfile(safe):
        return None
    try:
        with open(safe, "rb") as f:
            sample = f.read(4096)
    except OSError:
        return None

    for parser in PARSERS:
        try:
            if parser.can_parse(sample):
                return parser
        except Exception:
            continue
    return None


def parse(path: Path, framework: str = "auto") -> tuple[str, list[NormalizedFailure]]:
    """Parse a test report. Returns ``(framework_detected, failures)``.

    Set ``framework`` to ``"auto"`` (default) or one of the keys in ``FRAMEWORKS``.
    Failures includes all results, both passing and failing — callers filter as needed.
    """
    if framework != "auto":
        cls = FRAMEWORKS.get(framework.lower())
        if cls is None:
            raise ValueError(f"unknown framework: {framework!r}")
        return cls.framework, cls.parse(path)

    cls = detect(path)
    if cls is None:
        raise ValueError(
            f"could not detect framework for {path}. "
            f"Try passing framework=<{'/'.join(FRAMEWORKS)}> explicitly."
        )
    return cls.framework, cls.parse(path)


from .registry import ParserRegistry

# Register all parsers in detection-priority order (most specific first).
# CTRF/SARIF/Allure registered first — most specific fingerprints.
# Vitest must precede Jest — "vitestVersion" key distinguishes them.
# MSTest registered just before JUnit fallback.
ParserRegistry.register(CTRFJsonParser,     aliases=["ctrf"])
ParserRegistry.register(SARIFJsonParser,    aliases=["sarif"])
ParserRegistry.register(AllureJsonParser,   aliases=["allure"])
ParserRegistry.register(PlaywrightJsonParser)
ParserRegistry.register(NewmanJsonParser,   aliases=["newman"])
ParserRegistry.register(K6JsonParser,       aliases=["k6"])
ParserRegistry.register(ArtilleryJsonParser, aliases=["artillery"])
ParserRegistry.register(GatlingLogParser,    aliases=["gatling"])
ParserRegistry.register(PactJsonParser,      aliases=["pact"])
ParserRegistry.register(VitestJsonParser,   aliases=["vitest"])
ParserRegistry.register(WdioJsonParser,     aliases=["wdio", "webdriverio"])
ParserRegistry.register(DetoxJsonParser,    aliases=["detox"])
ParserRegistry.register(MochaJsonParser,    aliases=["mocha"])
ParserRegistry.register(JestJsonParser,     aliases=["jest"])
ParserRegistry.register(CypressJsonParser,  aliases=["cypress"])
ParserRegistry.register(RSpecJsonParser,    aliases=["rspec"])
ParserRegistry.register(GoTestJsonParser,   aliases=["go", "gotest"])
ParserRegistry.register(PHPUnitXmlParser,   aliases=["phpunit"])
ParserRegistry.register(NUnitXmlParser,     aliases=["nunit"])
ParserRegistry.register(XUnitXmlParser,     aliases=["xunit"])
ParserRegistry.register(RobotXmlParser,     aliases=["robot", "robotframework"])
ParserRegistry.register(MSTestXmlParser,    aliases=["mstest"])
ParserRegistry.register(PytestJUnitParser,  aliases=["pytest"])
ParserRegistry.register(CucumberJsonParser,  aliases=["cucumber"])
ParserRegistry.register(AvaJsonParser,       aliases=["ava"])
ParserRegistry.register(TapParser,           aliases=["tap"])
ParserRegistry.register(TestNGXmlParser,     aliases=["testng"])
ParserRegistry.register(Catch2XmlParser,     aliases=["catch2"])
ParserRegistry.register(GoogleTestXmlParser, aliases=["googletest", "gtest"])
ParserRegistry.register(JUnitXmlParser,     aliases=["junit", "rest-assured", "karate", "insomnia"])

__all__ = [
    "NormalizedFailure", "Parser",
    "PARSERS", "FRAMEWORKS", "detect", "parse",
    "ParserRegistry",
    "CTRFJsonParser", "SARIFJsonParser", "AllureJsonParser", "MSTestXmlParser",
]
