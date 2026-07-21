import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as error:
        raise AssertionError("report.json is not valid JSON") from error


def test_report_is_required_json_object():
    """Success criterion 1: write the required JSON object at /app/report.json."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: count non-empty log entries."""
    assert load_report()["total_requests"] == 6


def test_clients_and_top_path():
    """Success criterion 3: report distinct clients and the most frequent path."""
    report = load_report()
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"
