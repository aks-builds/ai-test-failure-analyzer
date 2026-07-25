"""Policy engine for CI quality gates.

Define pass/fail rules based on analysis results. If a policy check fails,
the CLI can exit non-zero to break the build.

Policies are loaded from .analyzerrc.yaml under the 'policy' key.
"""

from __future__ import annotations

from dataclasses import dataclass

from .orchestrator import AnalysisResult


@dataclass
class PolicyResult:
    """Outcome of one policy check."""

    name: str
    passed: bool
    message: str


def check_max_failures(result: AnalysisResult, threshold: int) -> PolicyResult:
    """Fail if more than `threshold` tests failed."""
    failed = sum(1 for f in result.failures if f.status == "failed")
    passed = failed <= threshold
    return PolicyResult(
        name="max_failures",
        passed=passed,
        message=f"{failed} failures (threshold: {threshold})",
    )


def check_min_confidence(result: AnalysisResult, threshold: int) -> PolicyResult:
    """Fail if the top hypothesis confidence is below `threshold`."""
    if not result.hypotheses:
        return PolicyResult(name="min_confidence", passed=True, message="No hypotheses to check")
    top = max(h.confidence for h in result.hypotheses)
    passed = top >= threshold
    return PolicyResult(
        name="min_confidence",
        passed=passed,
        message=f"Top confidence: {top}% (threshold: {threshold}%)",
    )


def check_no_flaky(result: AnalysisResult) -> PolicyResult:
    """Fail if any test is flagged as flaky."""
    flaky = [f for f in result.failures if (f.flakiness_score or 0) >= 0.5]
    passed = len(flaky) == 0
    return PolicyResult(
        name="no_flaky",
        passed=passed,
        message=f"{len(flaky)} flaky tests detected" if not passed else "No flaky tests",
    )


def evaluate_policies(result: AnalysisResult, policy_config: dict) -> list[PolicyResult]:
    """Run all configured policy checks. Returns a list of PolicyResult."""
    results = []
    if "max_failures" in policy_config:
        results.append(check_max_failures(result, policy_config["max_failures"]))
    if "min_confidence" in policy_config:
        results.append(check_min_confidence(result, policy_config["min_confidence"]))
    if policy_config.get("no_flaky", False):
        results.append(check_no_flaky(result))
    return results


def all_passed(results: list[PolicyResult]) -> bool:
    """True if every policy check passed."""
    return all(r.passed for r in results)
