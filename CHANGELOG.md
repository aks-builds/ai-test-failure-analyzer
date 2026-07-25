# Changelog

All notable changes to `ai-test-failure-analyzer` are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) / [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Policy engine for CI quality gates (`max_failures`, `min_confidence`, `no_flaky`)
- `list-parsers` CLI command to show all available parsers
- Makefile for common dev tasks (test, lint, format, clean)
- CSV and HTML output format support (`--format csv`, `--format html`)
- `.analyzerrc.yaml` project config file with JSON Schema for IDE validation
- Trend tracking module (`.analyzer-history.jsonl`, failure direction indicators)
- Parser catalog module (`list_parsers()`, `parser_count()`)

### Changed
- OpenSSF Scorecard action upgraded from v2.4.0 to v2.6.0 (fixes gcr.io billing error)
- CodeQL action upgraded to latest v3

### Fixed
- OpenSSF Scorecard badge showing "invalid repo path" (gcr.io image unavailable)

## [2.0.1] - 2026-07-25

### Added
- Dependabot configuration for GitHub Actions, pip, npm, and Docker
- OpenSSF Scorecard badge in README
- Terminal screenshots (CLI demo, test suite) for README
- Architecture documentation (`docs/architecture/pipeline.md`)
- Supply chain security section in README

### Changed
- README overhauled with compliance badges, real terminal screenshots, and framework table
- Scorecard workflow fixed (added missing permissions)
- Dependency-review action updated to v4.6.0 with SHA pinning
- Internal planning docs moved out of `docs/` root
- All 170 ruff lint errors fixed, 86 files reformatted

### Fixed
- Scorecard CI failure (missing `contents: read` and `actions: read` permissions)
- Ruff lint errors across entire codebase (import ordering, unused imports, ambiguous variables)

## [2.0.0] - 2026-07-24

### Added
- 6 new framework parsers: Cucumber JSON, TestNG XML, Catch2 XML, GoogleTest XML, TAP protocol, Ava JSON (30 total)
- Reusable GitHub Action (`action.yml`) with failure gating and PR comment support
- Test fixtures for 15 frameworks (Playwright, Jest, Newman, JUnit, pytest, k6, Cypress, Mocha, Vitest, Cucumber, TestNG, Catch2, GoogleTest, TAP, Ava)
- 36 new parser tests covering detection, parsing, error extraction, line numbers, durations
- Governance files: LICENSE (MIT), CODE_OF_CONDUCT.md, expanded CONTRIBUTING.md
- Issue templates for new parser contributions and general bug reports
- OpenSSF Scorecard workflow
- Dependency review workflow for PRs
- Ruff lint and format check CI job
- Python 3.13 added to test matrix
- pytest-cov coverage reporting in CI
- FUNDING.yml for GitHub Sponsors

### Changed
- All GitHub Actions pinned to full commit SHAs (OpenSSF best practice)
- README reorganized with ecosystem-grouped framework table
- Test paths widened from `tests/analyzer` to `tests/` to cover all test files
- pyproject.toml description updated for 30 frameworks

## [1.0.2] - 2026-06-18

## [1.0.1] - 2026-06-10

## [1.0.0] - 2026-06-14

### Added
- Evidence tier system (FULL_SOURCE vs API_ONLY mode, auto-detected from workspace)
- Noise filter: path block, keyword block, hypothesis deduplication, Tier-1 gate
- API-only mode for source-free workspaces (Newman, k6, public API testing)
- Newman (Postman CLI) JSON parser
- k6 load test summary JSON parser
- REST Assured error pattern recognition in JUnit fallback parser
- npm global CLI (`ai-analyze`) — zero npm deps, auto-installs Python package
- PyPI package renamed from `qa-test-failure-analyzer` to `ai-test-failure-analyzer`
- Claude Code skill installable via `/plugin install ai-test-failure-analyzer`
- Agent-agnostic skill install (`ai-analyze install`) for Claude, Cursor, Codex, Gemini, Windsurf
- Report mode banner (FULL_SOURCE / API_ONLY)
- "No application-layer fault" honest message when all hypotheses suppressed
- CI matrix expanded to Python 3.10, 3.11, 3.12 with aggregate `test` gate
- Release automation: dispatch → bump → PR → npm publish + PyPI publish + GitHub release
- CodeQL security scanning
- `--mode api-only` CLI flag to force API_ONLY analysis
