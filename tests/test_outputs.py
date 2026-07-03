import json, re
from pathlib import Path
from collections import Counter

def _expected():
    paths, ips, total = Counter(), set(), 0
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]

def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"

def test_report_correct():
    """report.json matches ground truth computed from access.log."""
    total, ips, top = _expected()
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("total_requests") == total, f"expected {total}"
    assert data.get("unique_ips") == ips, f"expected {ips}"
    assert data.get("top_path") == top, f"expected {top}"