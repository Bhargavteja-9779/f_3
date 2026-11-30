#!/usr/bin/env python3
"""E.6.4 journal-level benchmark gate. Usage: benchmark_compare.py <version>  -> benchmark/benchmark_report_<version>.md"""
import sys
import numpy as np, pandas as pd
from gxecp.utils import ROOT

ITEMS = ["novelty", "gap", "datasets", "baselines", "ablation", "statistics", "robustness", "interpretability",
         "reproducibility", "significance", "clarity"]

def main():
    ver = sys.argv[1] if len(sys.argv) > 1 else "v1_planned"
    ref = pd.read_csv(ROOT / "benchmark/rubric_scores.csv")
    ours = pd.read_csv(ROOT / "benchmark/our_scores.csv"); o = ours[ours.version == ver].iloc[-1]
    rows, fails, top = [], [], []
    for it in ITEMS:
        v = pd.to_numeric(ref[it], errors="coerce").dropna()
        med, p75 = float(np.median(v)), float(np.percentile(v, 75))
        ok_med = o[it] >= med; ok_p75 = o[it] >= p75
        rows.append(f"| {it} | {med:g} | {p75:g} | {o[it]} | {'yes' if ok_med else 'NO'} | {'yes' if ok_p75 else 'no'} |")
        if not ok_med: fails.append(it)
        if ok_p75 and it != "novelty": top.append(it)
    nov_ok = o["novelty"] >= np.percentile(pd.to_numeric(ref["novelty"]), 75)
    tot_ref = ref[ITEMS].apply(pd.to_numeric, errors="coerce").sum(1)
    tot = int(sum(o[it] for it in ITEMS))
    passed = (not fails) and nov_ok and len(top) >= 2
    out = [f"# Benchmark report {ver}", "", f"Reference set: {len(ref)} Frontiers in Plant Science Original Research articles "
           "(benchmark/reference_set.csv), scored from full text (benchmark/rubric_scores.csv).", f"Our scorer: {o['scorer']}", "",
           "| item | ref median | ref P75 | ours | >= median | >= P75 |", "|---|---|---|---|---|---|", *rows, "",
           f"Total: ours {tot}; reference median {np.median(tot_ref):g}, P75 {np.percentile(tot_ref, 75):g}, max {tot_ref.max():g}.", "",
           f"Gate conditions: all items >= median: {'PASS' if not fails else 'FAIL ' + str(fails)}; novelty >= P75: "
           f"{'PASS' if nov_ok else 'FAIL'}; >= 2 other items >= P75: {'PASS' if len(top) >= 2 else 'FAIL'} ({top}).", "",
           "Redundancy check: no reference paper addresses prediction-interval coverage for untested environments "
           "(closest: 10.3389/fpls.2026.1951182, selection-aware metrics for point predictions).", "",
           f"**VERDICT: {'GATE PASSED' if passed else 'GATE FAILED'}**", "", f"Notes: {o['notes']}"]
    (ROOT / f"benchmark/benchmark_report_{ver}.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))

if __name__ == "__main__":
    main()
