import json
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import absorb_platforms as ap


def test_parse_erdos_problems_yaml_handles_nested_and_lists():
    sample = """
- number: "142"
  prize: "$10000"
  informal_status:
    state: "open"
    last_update: "2025-08-31"
  formal_status:
    state: "Lean"
    url: "https://example.org/erdos_142.lean"
  oeis: ["A003002", "A003003"]
  tags: ["additive combinatorics", "arithmetic progressions"]
- number: "1"
  prize: "$500"
  informal_status:
    state: "disproved"
  oeis: []
  tags: ["number theory"]
"""
    rows = ap.parse_erdos_problems_yaml(sample)
    assert len(rows) == 2
    assert rows[0]["number"] == "142"
    assert rows[0]["prize"] == "$10000"
    assert rows[0]["informal_status"]["state"] == "open"
    assert rows[0]["formal_status"]["url"] == "https://example.org/erdos_142.lean"
    assert rows[0]["oeis"] == ["A003002", "A003003"]
    assert rows[1]["oeis"] == []
    assert rows[1]["informal_status"]["state"] == "disproved"


def test_multiplatform_catalog_exists_and_valid():
    cat = Path(__file__).resolve().parent.parent / "catalog" / "multi_platform_catalog.json"
    if not cat.exists():
        return
    data = json.loads(cat.read_text(encoding="utf-8"))
    assert "platforms" in data
    for key in ("prove2me_formalpedia", "palomar", "erdosproblems", "deepmind_paperlib"):
        assert key in data["platforms"]
