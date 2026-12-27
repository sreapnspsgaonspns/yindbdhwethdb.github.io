#!/usr/bin/env python3
"""Fatidic 001 prognostication evidence collector.

Reads the mirrored Personal Agent Atlas data (atlas/data/atlas.json, CC BY 4.0)
and reports the capability counts that predictions P1, P6 and P7 are measured
against, with the 2026-12-26 baselines recorded in fatidic/001-employment.md.

Stdlib only. Prints a Markdown report to stdout; the GitHub Actions workflow
puts it in the step summary and on the monthly tracking issue.
"""
import json
import sys
from pathlib import Path

# 2026-12-26 baselines from 001-employment.md (Atlas checked 2026-12-26, 44 agents)
BASELINE = {
    "accounts": 36,   # handles email/calendar
    "browser": 28,    # P1: gets things done on websites
    "calls": 12,      # P1: makes phone calls
    "pays": 24,       # buys/books
    "asksFirst": 20,  # P7: asks before it sends or pays
    "selfHost": 8,    # P6: runs locally / self-hostable
    "euData": 2,      # KK "rich signal": EU data residency (2 Yes at v2)
}
THRESHOLDS = [
    ("P1 browser>=34 and calls>=18 by 2027-06-27", lambda c: c.get("browser", 0) >= 34 and c.get("calls", 0) >= 18),
    ("P6 selfHost>=14 by 2027-12-27", lambda c: c.get("selfHost", 0) >= 14),
    ("P7 asksFirst>=26 by 2027-06-27", lambda c: c.get("asksFirst", 0) >= 26),
]


def find_atlas_json():
    here = Path(__file__).resolve()
    for parent in [here.parent, *here.parents]:
        candidate = parent / "atlas" / "data" / "atlas.json"
        if candidate.exists():
            return candidate
    return None


def main():
    path = find_atlas_json()
    if path is None:
        print("ERROR: atlas/data/atlas.json not found (looked upward from script dir)", file=sys.stderr)
        return 1
    data = json.loads(path.read_text(encoding="utf-8"))
    agents = data.get("agents", [])
    counts = {}
    for key in BASELINE:
        n = 0
        for agent in agents:
            cap = (agent.get("can") or {}).get(key) or {}
            if isinstance(cap, dict) and cap.get("v") == "yes":
                n += 1
        counts[key] = n

    print("## Fatidic 001 prediction evidence (Atlas mirror)")
    print()
    print(f"- Source: `{path}` (Personal Agent Atlas, {data.get('license', 'CC BY 4.0')})")
    print(f"- Atlas checked: {data.get('checked')}; agents in mirror: {len(agents)}")
    print()
    print("| Capability (Atlas key) | Baseline 2026-12-26 | Now (v=yes) | Delta |")
    print("|---|---|---|---|")
    for key, base in BASELINE.items():
        now = counts[key]
        print(f"| {key} | {base} | {now} | {now - base:+d} |")
    print()
    print("### Threshold watch")
    print()
    for label, fn in THRESHOLDS:
        print(f"- {'MET' if fn(counts) else 'not yet'}: {label}")
    print()
    print("Note: counts are feature existence in the mirror, not real-world task delegation")
    print("(Nie formalism warning in SCHEDULE.md). 'not yet' before a deadline is not falsification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
