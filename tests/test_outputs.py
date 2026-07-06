from pathlib import Path
import json

def test_total_requests():
    """1. How many requests there were (total number)."""
    assert Path("/app/report.json").exists(), "no report.json found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "total_requests" in data, "'total_requests' key missing"
    assert data["total_requests"] == 6, "Expected number of requests not equal to number found"

def test_unique_ips():
    """2. Which clients were involved (give an integer count, not a list)."""
    assert Path("/app/report.json").exists(), "no report.json found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "unique_ips" in data, "'unique_ips' key missing"
    assert data["unique_ips"] == 100, f"Expected 3 unique ips, but got {data.get('unique_ips')}"
def test_top_path():
    "3. Which page was the most popular (Return the path that had the most visits, top 1)."
    assert Path("/app/report.json").exists(), "no report.json found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "top_path" in data, "'top_path' key missing"
    assert data["top_path"] == "/index.html", f"Expected path of '/index.html', instead got {data.get('top_path')}"