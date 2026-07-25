# Analysis pipeline

ai-test-failure-analyzer runs a 10-phase pipeline on every test results file. Each phase
feeds into the next, and phases 5a-5c run in parallel.

```
Phase 0   Workspace scan          Detect mode (full / API-only), discover noise paths
Phase 1   Parse test results      Content-sniff detection across 30 framework parsers
Phase 2   Read test intent        Extract expected behavior from test names and assertions
Phase 2.5 Flaky detection         FlaKat 7-category classifier + Jaccard history distance
Phase 5a  Git evidence            Scan last 200 commits for high-risk changes
Phase 5b  Log evidence            Grep ERROR/FATAL/WARN from application logs
Phase 5c  Config evidence         Read .env, docker-compose, CI config for mismatches
Phase 6   Cross-correlation       Cluster evidence by time window and affected path
Phase 7   Hypothesis formation    Score and rank root-cause candidates with confidence %
Phase 8   Report rendering        Output as Markdown, JSON, CTRF, or ANSI terminal
```

## Content-sniff parser detection

The analyzer doesn't rely on file extensions. It reads the first 4 KB of the file and runs
each parser's `can_parse(sample)` method in priority order (most specific first). The first
parser that returns `True` wins.

This means you can pass any filename - `results.json`, `output.xml`, `report.txt` - and the
correct parser activates based on content structure, not naming convention.

## Evidence collection

Three evidence collectors run in parallel:

**Git collector** scans the last 200 commits for changes to files matching failure paths.
It flags endpoint renames, deleted routes, migration files, auth changes, and dependency
bumps. Each commit gets a risk score based on the type of change.

**Log collector** reads application logs (stdout, stderr, log files) for ERROR and FATAL
entries within the analysis time window. It extracts stack traces and correlates them with
the failing test's target endpoint or module.

**Config collector** reads .env files, docker-compose.yml, and CI config to detect
mismatches between expected and actual configuration. Secret values are redacted in all
output.

## Hypothesis scoring

Each hypothesis gets a confidence score from 0-100% based on:

- Number of independent evidence sources (git, log, config)
- Temporal proximity (evidence within 24h of the test run scores higher)
- Path overlap (evidence touching the same file/endpoint as the failure)
- Evidence tier (Tier-1 = direct cause, Tier-2 = correlated, Tier-3 = circumstantial)

A Tier-1 evidence gate blocks fixture noise, test-infrastructure artifacts, and
"intentional failure" comments from becoming root-cause candidates.

## NormalizedFailure schema

Every parser produces the same `NormalizedFailure` dataclass:

```python
@dataclass
class NormalizedFailure:
    id: str              # deterministic SHA-256 hash
    framework: str       # e.g. "playwright", "pytest", "jest"
    suite: str           # test suite or describe block
    title: str           # test name
    file: str | None     # source file path
    line: int | None     # line number
    duration_ms: float   # execution time
    status: str          # "failed", "error", "timeout"
    error_message: str   # assertion or exception message
    error_stack: str     # full stack trace
    expected: str | None # expected value (from assertion)
    actual: str | None   # actual value
    http: dict | None    # HTTP details (method, url, status)
    attachments: list    # screenshots, traces, logs
    raw: dict            # original framework-specific data
```

This normalization is what makes cross-framework analysis possible. A pytest failure and a
Playwright failure produce the same shape, so the evidence correlator doesn't need
framework-specific logic.
