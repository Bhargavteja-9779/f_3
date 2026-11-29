#!/usr/bin/env python3
"""Check that every step marked complete in STATE/state.json has its expected outputs."""
import json, sys, glob
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# step id -> list of glob patterns that must each match >= 1 file
EXPECTED = {
    "C.1": ["MASTER_PROMPT.md", "CLAUDE.md", "STATE/project.json", "STATE/state.json"],
    "0.1": ["journal_selection/journal_comparison.md"],
    "0.2": ["journal_selection/timeline_samples/*.csv"],
    "0.3": ["journal_selection/selected_journal.md", "journal_selection/journal_verification.md"],
    "1.1": ["journal_selection/author_guidelines.md"],
    "2.1": ["literature/search_log.csv"],
    "3.1": ["literature/candidates.md", "STATE/siblings.md"],
    "3.2": ["literature/kill_test.md"],
    "4.1": ["literature/matrix.csv"],
    "4.2": ["literature/novelty_map.md"],
    "4.3": ["benchmark/reference_set.csv", "benchmark/rubric_scores.csv"],
    "5.1": ["experiments/PREREGISTRATION.md"],
    "6.1": ["data/DATASETS.md", "scripts/get_data.py"],
    "7.1": ["data/LEAKAGE_AUDIT.md"],
}

def main():
    st = json.loads((ROOT / "STATE/state.json").read_text())
    bad = []
    for step in st.get("completed_steps", []):
        for pat in EXPECTED.get(step, []):
            if not glob.glob(str(ROOT / pat)):
                bad.append(f"{step}: missing {pat}")
    if bad:
        print("MISMATCHES:"); [print("  " + b) for b in bad]; sys.exit(1)
    print(f"verify_state OK: {len(st.get('completed_steps', []))} completed steps verified")

if __name__ == "__main__":
    main()
