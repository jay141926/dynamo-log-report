import hashlib
import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

# SHA-256 of the pristine access.log shipped in the image.
LOG_SHA256 = "e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e"


def expected_summary():
    """Recompute the ground-truth summary directly from the input log."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_is_json_object():
    """Criterion 1: /app/report.json exists and parses as a single JSON object."""
    assert REPORT_PATH.exists(), "no report.json found"
    assert isinstance(load_report(), dict), "report.json is not a JSON object"


def test_report_keys():
    """Criterion 2: the report contains exactly total_requests, unique_ips, top_path."""
    assert set(load_report().keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 3: total_requests is an integer equal to the number of log entries."""
    value = load_report()["total_requests"]
    assert isinstance(value, int), "total_requests is not an integer"
    assert value == expected_summary()["total_requests"]


def test_unique_ips():
    """Criterion 4: unique_ips is an integer equal to the number of distinct client IPs."""
    value = load_report()["unique_ips"]
    assert isinstance(value, int), "unique_ips is not an integer"
    assert value == expected_summary()["unique_ips"]


def test_top_path():
    """Criterion 5: top_path is the most requested path, as written in the request line."""
    value = load_report()["top_path"]
    assert isinstance(value, str), "top_path is not a string"
    assert value == expected_summary()["top_path"]


def test_input_log_untouched():
    """Criterion 6: /app/access.log was not modified by the agent."""
    digest = hashlib.sha256(LOG_PATH.read_bytes()).hexdigest()
    assert digest == LOG_SHA256, "access.log was modified"
