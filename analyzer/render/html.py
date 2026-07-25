"""Standalone HTML report renderer. Produces a single-file report with inline CSS."""

from __future__ import annotations

import html
from datetime import datetime, timezone

from analyzer.hypothesis import Hypothesis
from analyzer.orchestrator import AnalysisResult


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _confidence_color(score: int) -> str:
    if score >= 80:
        return "#22c55e"
    if score >= 60:
        return "#eab308"
    return "#ef4444"


def _status_badge(status: str) -> str:
    colors = {
        "failed": "#ef4444",
        "passed": "#22c55e",
        "skipped": "#94a3b8",
        "flaky": "#f59e0b",
        "error": "#dc2626",
    }
    bg = colors.get(status, "#6b7280")
    return f'<span style="background:{bg};color:#fff;padding:2px 8px;border-radius:4px;font-size:12px">{_esc(status)}</span>'


def _find_hypothesis(title: str, hypotheses: list[Hypothesis]) -> Hypothesis | None:
    for h in hypotheses:
        if title in h.affected_tests:
            return h
    return None


def render_html_report(result: AnalysisResult) -> str:
    """Render analysis result as a standalone HTML file."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    total = len(result.failures)
    failed = sum(1 for f in result.failures if f.status == "failed")
    passed = sum(1 for f in result.failures if f.status == "passed")
    skipped = sum(1 for f in result.failures if f.status == "skipped")

    hyp_rows = []
    for h in result.hypotheses:
        color = _confidence_color(h.confidence)
        evidence_tags = ", ".join(sorted({e.source for e in h.evidence_chain})) or "none"
        affected = ", ".join(h.affected_tests[:5])
        if len(h.affected_tests) > 5:
            affected += f" (+{len(h.affected_tests) - 5} more)"
        hyp_rows.append(f"""
        <tr>
          <td><span style="color:{color};font-weight:bold">{h.confidence}%</span></td>
          <td><strong>{_esc(h.title)}</strong><br><small>{_esc(h.summary[:200])}</small></td>
          <td>{_esc(h.category)}</td>
          <td><small>{_esc(evidence_tags)}</small></td>
          <td><small>{_esc(affected)}</small></td>
        </tr>""")

    failure_rows = []
    for f in result.failures:
        hyp = _find_hypothesis(f.title, result.hypotheses)
        hyp_cell = f"{_esc(hyp.title)} ({hyp.confidence}%)" if hyp else "-"
        loc = f.file or ""
        if f.line:
            loc += f":{f.line}"
        failure_rows.append(f"""
        <tr>
          <td>{_esc(f.title)}</td>
          <td>{_status_badge(f.status)}</td>
          <td><small>{_esc(loc)}</small></td>
          <td><small>{_esc((f.error_message or "")[:150])}</small></td>
          <td><small>{hyp_cell}</small></td>
        </tr>""")

    timings = ""
    if result.phase_timings:
        timing_items = "".join(
            f"<li>{_esc(name)}: {secs:.2f}s</li>" for name, secs in result.phase_timings.items()
        )
        timings = f"<h3>Phase Timings</h3><ul>{timing_items}</ul>"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Test Failure Analysis Report</title>
<style>
  :root {{ --bg: #0f172a; --fg: #e2e8f0; --card: #1e293b; --border: #334155; --accent: #3b82f6; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
         background: var(--bg); color: var(--fg); line-height: 1.6; padding: 24px; }}
  .container {{ max-width: 1100px; margin: 0 auto; }}
  h1 {{ font-size: 24px; margin-bottom: 8px; }}
  h2 {{ font-size: 18px; margin: 24px 0 12px; color: var(--accent); }}
  h3 {{ font-size: 15px; margin: 16px 0 8px; }}
  .meta {{ color: #94a3b8; font-size: 13px; margin-bottom: 24px; }}
  .stats {{ display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 24px; }}
  .stat {{ background: var(--card); border: 1px solid var(--border); border-radius: 8px;
           padding: 16px 24px; min-width: 120px; }}
  .stat .num {{ font-size: 28px; font-weight: bold; }}
  .stat .label {{ font-size: 12px; color: #94a3b8; text-transform: uppercase; }}
  table {{ width: 100%; border-collapse: collapse; margin-bottom: 24px; }}
  th, td {{ text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--border); }}
  th {{ background: var(--card); font-size: 13px; text-transform: uppercase; color: #94a3b8; }}
  tr:hover {{ background: rgba(59,130,246,0.05); }}
  ul {{ padding-left: 20px; }}
  li {{ margin: 4px 0; }}
  .footer {{ margin-top: 32px; padding-top: 16px; border-top: 1px solid var(--border);
             font-size: 12px; color: #64748b; }}
</style>
</head>
<body>
<div class="container">
  <h1>Test Failure Analysis Report</h1>
  <div class="meta">Framework: {_esc(result.framework)} | Generated: {now} | Elapsed: {result.elapsed_seconds:.1f}s</div>

  <div class="stats">
    <div class="stat"><div class="num">{total}</div><div class="label">Total Tests</div></div>
    <div class="stat"><div class="num" style="color:#ef4444">{failed}</div><div class="label">Failed</div></div>
    <div class="stat"><div class="num" style="color:#22c55e">{passed}</div><div class="label">Passed</div></div>
    <div class="stat"><div class="num" style="color:#94a3b8">{skipped}</div><div class="label">Skipped</div></div>
    <div class="stat"><div class="num" style="color:#3b82f6">{len(result.hypotheses)}</div><div class="label">Hypotheses</div></div>
  </div>

  <h2>Root Cause Hypotheses</h2>
  <table>
    <thead><tr><th>Confidence</th><th>Hypothesis</th><th>Category</th><th>Evidence</th><th>Affected Tests</th></tr></thead>
    <tbody>{"".join(hyp_rows) if hyp_rows else '<tr><td colspan="5">No hypotheses generated.</td></tr>'}</tbody>
  </table>

  <h2>Test Results</h2>
  <table>
    <thead><tr><th>Test</th><th>Status</th><th>Location</th><th>Error</th><th>Hypothesis</th></tr></thead>
    <tbody>{"".join(failure_rows)}</tbody>
  </table>

  {timings}

  <div class="footer">Generated by ai-test-failure-analyzer</div>
</div>
</body>
</html>"""
