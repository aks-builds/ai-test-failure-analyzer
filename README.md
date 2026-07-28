<div align="center">

# ai-test-failure-analyzer

**Root cause in seconds. Evidence, not intuition.**

Feed it a test result file from any of **30 supported frameworks** and it traces back through
your git history, application logs, and config to surface the actual root cause, with a cited
evidence chain and `file:line` precision. No guesses. No fixture noise.

[![CI](https://github.com/aks-builds/ai-test-failure-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/aks-builds/ai-test-failure-analyzer/actions/workflows/ci.yml)
[![CodeQL](https://github.com/aks-builds/ai-test-failure-analyzer/actions/workflows/codeql.yml/badge.svg)](https://github.com/aks-builds/ai-test-failure-analyzer/actions/workflows/codeql.yml)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/aks-builds/ai-test-failure-analyzer/badge)](https://securityscorecards.dev/viewer/?uri=github.com/aks-builds/ai-test-failure-analyzer)
[![npm](https://img.shields.io/npm/v/ai-test-failure-analyzer)](https://www.npmjs.com/package/ai-test-failure-analyzer)
[![PyPI](https://img.shields.io/pypi/v/ai-test-failure-analyzer)](https://pypi.org/project/ai-test-failure-analyzer)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://python.org)
[![Frameworks: 30](https://img.shields.io/badge/frameworks-30-brightgreen)](#supported-frameworks)
[![MCP server](https://img.shields.io/badge/MCP-server-7c3aed)](https://modelcontextprotocol.io)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-7c3aed)](skills/ai-test-failure-analyzer/SKILL.md)

</div>

---

<p align="center">
  <img src=".github/media/cli-demo.png" width="700" alt="ai-analyze CLI running a 10-phase analysis on playwright-report.json, showing root cause at 95% confidence and a secondary hypothesis at 72%" />
</p>

## Why ai-test-failure-analyzer

Manual test failure investigation takes 30-60 minutes: open the test output, grep through
logs, dig through git history, check recent deploys, ask Slack. And you can still point at
the wrong thing.

This tool does it automatically in under a second:

1. Parses the test result file to extract failing tests with HTTP details
2. Scans git history for high-risk commits (endpoint renames, migrations, auth changes)
3. Scans application logs for ERROR/FATAL lines
4. Reads config files (.env, docker-compose)
5. Cross-correlates all evidence into clusters
6. Forms ranked, evidence-cited hypotheses with `file:line` precision
7. Blocks fixture noise and "intentional failure" comments via a Tier-1 evidence gate

## How it's different

| | ai-test-failure-analyzer | Manual triage | Generic LLM |
|---|---|---|---|
| Evidence source | Real git/logs/config | Human memory | Training data |
| Fixture noise | Blocked by Tier-1 gate | No protection | No protection |
| `file:line` precision | Yes | Sometimes | No |
| Works without source code | Yes (API-only mode) | Yes | Yes |
| Repeatable | Yes | No | No |
| CI-integrated | Yes | No | No |

## Supported frameworks

30 frameworks across all major ecosystems:

| Ecosystem | Framework | Format | Command |
|---|---|---|---|
| **JS/TS** | Playwright | JSON | `playwright test --reporter=json` |
| | Jest | JSON | `jest --json --outputFile=results.json` |
| | Vitest | JSON | `vitest run --reporter=json` |
| | Cypress | Mochawesome JSON | `cypress run --reporter mochawesome` |
| | WebdriverIO | JSON | `wdio run wdio.conf.js` |
| | Mocha | JSON | `mocha --reporter json` |
| | Detox | JSON | `detox test --reporter json` |
| | Ava | JSON / TAP | `ava --tap \| tap-json` |
| **Python** | pytest | JUnit XML | `pytest --junit-xml=results.xml` |
| **API/Perf** | Newman (Postman) | JSON | `newman run col.json -r json` |
| | k6 | Summary JSON | `k6 run --summary-export=results.json` |
| | Artillery | JSON | `artillery run --output results.json` |
| | Gatling | TSV log | standard simulation log |
| | Pact | JSON | standard verification output |
| **JVM** | TestNG | XML | `testng-results.xml` |
| | JUnit-compatible | XML | Karate, REST Assured, Insomnia CLI |
| **Ruby** | RSpec | JSON | `rspec --format json --out results.json` |
| | Cucumber | JSON | `cucumber --format json --out results.json` |
| **Go** | Go test | JSON | `go test ./... -json > results.json` |
| **C/C++** | Catch2 | XML | `test_runner -r xml -o results.xml` |
| | GoogleTest | XML | `test_runner --gtest_output=xml:results.xml` |
| **PHP** | PHPUnit | XML | `phpunit --log-junit results.xml` |
| **.NET** | NUnit | XML | standard NUnit output |
| | xUnit | XML | standard xUnit output |
| | MSTest | TRX XML | standard MSTest output |
| **Other** | Robot Framework | XML | `robot --output output.xml` |
| | TAP | text | node:test, tape, prove |
| | Allure | JSON | `allure generate` results directory |
| | CTRF | JSON | any CTRF reporter |
| | SARIF | JSON | any SARIF scanner |

## Install

**npm (global):**
```bash
npm install -g ai-test-failure-analyzer
ai-analyze analyze playwright-report.json
```

**npx (zero install):**
```bash
npx ai-test-failure-analyzer analyze playwright-report.json
```

**pipx (Python):**
```bash
pipx install ai-test-failure-analyzer
analyzer analyze playwright-report.json
```

**Claude Code skill:**
```
/plugin install ai-test-failure-analyzer
```

**Docker:**
```bash
docker run --rm -v $(pwd):/workspace \
  ghcr.io/aks-builds/ai-test-failure-analyzer \
  analyze /workspace/results.json
```

## Usage

### CLI

```bash
ai-analyze analyze results.json
ai-analyze analyze results.json --mode api-only    # skip source scan
ai-analyze analyze results.json --out report.md    # write Markdown report
ai-analyze analyze results.json --format json      # JSON output
ai-analyze analyze results.json --format ctrf      # CTRF output
ai-analyze analyze results.json --create-issue     # file GitHub issue
ai-analyze analyze results.json --enrich           # add AI annotations
ai-analyze watch results.json                      # re-analyze on change
```

### MCP server (Claude Code / Cursor)

```json
{
  "mcpServers": {
    "ai-test-failure-analyzer": {
      "command": "ai-analyze",
      "args": ["serve-stdio"]
    }
  }
}
```

### MCP HTTP (OpenAI / Gemini)

```bash
ai-analyze serve-http --port 8765
```

### TUI

Interactive terminal dashboard with keyboard navigation.

### Web UI

```bash
ai-analyze web
```

FastAPI web dashboard at `http://localhost:8000`.

## API-only mode

No source code? No problem. When your workspace has no `src/`, `app/`, `lib/`, or `api/`
directory, the tool switches to API-only mode automatically. It analyzes HTTP contract
evidence directly from the test results:

```bash
ai-analyze analyze newman-results.json
# > API_ONLY mode - no workspace source detected, analyzing HTTP contract only
# Root Cause [95%] - POST /api/clips -> 404 Not Found
#   Endpoint moved or removed. Check API changelog or versioning.
```

## CTRF output

The [Common Test Results Format](https://ctrf.io) output embeds `ai` root-cause annotations
per test:

```json
{
  "results": {
    "tool": { "name": "ai-test-failure-analyzer", "version": "2.0.0" },
    "summary": { "tests": 42, "passed": 38, "failed": 3, "skipped": 1 },
    "tests": [{
      "name": "POST /api/clips -> 404",
      "status": "failed",
      "ai": "Root cause [95%]: endpoint moved. Evidence: git+config.",
      "extra": { "hypothesis_confidence": 95, "flakiness_score": 0.1 }
    }]
  }
}
```

## CI integration

### GitHub Actions

```yaml
- name: Analyze test failures
  if: failure()
  run: |
    npx ai-test-failure-analyzer analyze test-results/results.json \
      --non-interactive --out failure-analysis.md
- uses: actions/upload-artifact@v4
  if: failure()
  with:
    name: failure-analysis
    path: failure-analysis.md
```

### GitHub Action (reusable)

```yaml
- uses: aks-builds/ai-test-failure-analyzer@v2
  if: failure()
  with:
    results-file: test-results/results.json
```

See [action.yml](action.yml) for all inputs and outputs.

## Security

- **No shell injection**: all subprocess calls use explicit argument lists
- **Path traversal protection**: all paths resolved relative to workspace root
- **Size caps**: 5 MB/file, 50 MB/scan, 200 commits max
- **Secrets redacted**: .env token/secret/key/password values masked in reports
- **No outbound network** from core analysis (GitHub issue creation is opt-in)
- **SHA-pinned CI**: all GitHub Actions pinned to full commit SHAs
- **Dependency scanning**: Dependabot, CodeQL, and dependency-review enabled
- **OpenSSF Scorecard**: automated security posture checks on every push

See [SECURITY.md](SECURITY.md) for the full security policy and threat model.

## Architecture

```
analyzer/                   Python package (MCP server + CLI + 10-phase pipeline)
  parsers/                  30 framework parsers with content-sniff detection
  evidence/                 Evidence collectors (git, logs, config, flaky history)
  intelligence/             Flaky detector (FlaKat + Jaccard), clusterer, enricher
  render/                   Report rendering (Markdown, ANSI, CTRF, CSV, HTML)
  ui/                       User interfaces (CLI, TUI, Web)
  orchestrator.py           10-phase analysis pipeline
bin/cli.js                  Zero-dep Node wrapper (ai-analyze command)
skills/                     Claude Code agent skill
tests/                      700+ pytest tests + 15 framework fixtures
test/                       Node CLI smoke tests
docs/                       Architecture docs, usage guide, research
```

See [docs/architecture/pipeline.md](docs/architecture/pipeline.md) for a detailed
walkthrough of each pipeline phase.

## Testing

```bash
make test                   # Python: 700+ tests covering parsers, correlator,
                            #   renderers, evidence graph, policy, flaky detection
npm test                    # Node: CLI smoke tests (--version, --help, install)
```

<p align="center">
  <img src=".github/media/tests-passing.png" width="700" alt="700+ tests passing across 30 framework parsers" />
</p>

## Supply chain security

This project follows OpenSSF best practices for supply chain security:

- **Signed releases**: all npm and PyPI releases built in CI, not locally
- **SHA-pinned actions**: every GitHub Actions reference uses a full commit SHA
- **Dependency review**: PRs that add or change dependencies are automatically checked
- **Dependabot**: automated updates for GitHub Actions, pip, npm, and Docker
- **CodeQL**: static analysis on every push and PR
- **OpenSSF Scorecard**: continuous security posture monitoring
- **SECURITY.md**: documented vulnerability disclosure policy
- **Branch protection**: master requires passing CI before merge

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide.

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/my-parser`)
3. Add your parser in `analyzer/parsers/` following the ABC pattern
4. Add tests in `tests/` with a fixture file
5. Run `pytest tests/ -q` and `ruff check analyzer/ tests/`
6. Open a PR

Look for issues labelled **good first issue** to get started.

## License

MIT
