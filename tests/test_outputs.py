import json
from pathlib import Path


def load_report():
    with open("/app/report.json") as f:
        return json.load(f)


def test_output_exists():
    """Success Criterion 1: Create the output file at /app/report.json."""
    assert Path("/app/report.json").exists(), "report.json not found"


def test_valid_json():
    """Success Criterion 2: The output must be valid JSON."""
    report = load_report()
    assert isinstance(report, dict)


def test_total_requests():
    """Success Criterion 3: total_requests equals the total number of requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 4: unique_ips equals the number of distinct client IPs."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success Criterion 5: top_path equals the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"