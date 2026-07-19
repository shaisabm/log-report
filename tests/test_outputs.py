"""Verifier for dynamo/log-report.

Each test maps 1:1 to a numbered success criterion in instruction.md and
asserts the actual produced value, not merely that the report exists. The
expected values are derived from the fixed input log baked into the environment
image (/app/access.log): 6 request lines, 3 distinct client IPs
(192.168.0.1, 192.168.0.2, 10.0.0.5), and "/index.html" is requested 3 times
(more than any other path).
"""

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and parses as a single JSON object."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines in the log."""
    report = load_report()
    assert report.get("total_requests") == 6, (
        f"total_requests should be 6, got {report.get('total_requests')!r}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs."""
    report = load_report()
    assert report.get("unique_ips") == 3, (
        f"unique_ips should be 3, got {report.get('unique_ips')!r}"
    )


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path."""
    report = load_report()
    assert report.get("top_path") == "/index.html", (
        f"top_path should be '/index.html', got {report.get('top_path')!r}"
    )
