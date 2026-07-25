# Contributing

Pull requests are welcome. This guide covers everything you need to get started.

## Dev setup

```bash
git clone https://github.com/aks-builds/ai-test-failure-analyzer
cd ai-test-failure-analyzer
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
npm install  # only needed to run npm test
```

## Running tests

```bash
make test                      # all Python tests (or: pytest tests/ -q)
npm test                       # Node CLI smoke tests
make lint                      # ruff check + format verification
```

Both must pass before submitting a PR.

## Project structure

```
analyzer/
  parsers/          # one file per framework (playwright_json.py, jest_json.py, ...)
    base.py         # base class all parsers inherit from
    registry.py     # auto-discovery and framework detection
  evidence/         # git, log, config, and dependency-diff collectors
    collectors/     # individual evidence collector modules
    correlator.py   # cross-correlate evidence with failures
    graph.py        # evidence graph builder
  intelligence/     # clustering, flaky detection, scoring
  render/           # output formatters (ANSI terminal, markdown, CTRF)
  ui/               # CLI, TUI, and web interfaces
  orchestrator.py   # main analysis pipeline (phases 0-8)
  config.py         # runtime configuration
  server.py         # MCP server
bin/
  cli.js            # Node.js CLI wrapper
test/
  cli.test.js       # Node CLI smoke tests
tests/
  analyzer/         # Python unit tests
  fixtures/         # sample test result files for each framework
skills/             # Claude Code skill definition
docs/               # additional documentation
```

## How to add a new framework parser

This is the most common contribution and a great first issue. Each parser follows the same pattern:

1. Create `analyzer/parsers/<framework>_<format>.py`
2. Inherit from `BaseParser` in `base.py`
3. Implement `can_parse(data)` - return True if the data matches this framework's format
4. Implement `parse(data)` - extract test name, status, duration, error message, file, line
5. Register in `analyzer/parsers/registry.py`
6. Add a sample fixture in `tests/fixtures/`
7. Add test cases in `tests/analyzer/test_parsers.py`
8. Update the framework count in README.md

Look at `analyzer/parsers/jest_json.py` or `analyzer/parsers/newman_json.py` for small, clean examples.

## Making a change

1. Branch from `master`: `git checkout -b feat/short-description`
2. Write a failing test first (TDD)
3. Implement the minimal code to pass it
4. Run `make test` (or `pytest tests/ -q`) and `npm test`
5. Commit with [Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `chore:`
6. Open a PR against `master`

Every PR must reference an existing issue. If no issue exists for your change, open one first.

## Good first contributions

- New framework parsers (see the "new-parser" label on issues)
- Test fixtures for existing parsers
- Error message improvements
- Documentation updates
- Cross-platform fixes (Windows, macOS, Linux)

## Areas seeking contributions

- Shell completions (bash, zsh, fish)
- Better error messages for malformed input files
- More integration tests for edge-case framework outputs
- IDE extensions (VS Code, JetBrains)
- Dashboard UI improvements

## Code style

- Python: follow existing style in the codebase, use type hints
- JavaScript: no external dependencies, Node 18+ built-ins only
- Tests: descriptive names, one assertion per test when possible

## Releasing (maintainers only)

1. Go to **Actions > release > Run workflow**, pick bump (`patch` / `minor` / `major`)
2. Workflow opens a `release/vX.Y.Z` PR with auto-merge enabled
3. Once CI passes, the PR merges and `publish.yml` ships to npm + PyPI + GitHub release

Required secrets: `NPM_TOKEN`, `PYPI_TOKEN`, `RELEASE_PR_PAT`
