#!/usr/bin/env python3
"""Two analytical design quantities quoted in the manuscript (namespace 'pow' in render_manuscript.py):
(1) H2 failure criterion (Clopper-Pearson 95% upper limit of the per-environment rate below 0.90) on the G2F test year:
the largest number of covered environments, and rate, for which the criterion could fail, given n_env from metrics.json;
(2) the smallest number m of calibration environments for which a split-conformal tolerance threshold set at the
largest calibration score is training-conditionally valid, (1 - gamma)^m <= delta, for gamma = delta = 0.10.
Writes results/design_power.json. No data access."""
import json, math
from pathlib import Path
from scipy.stats import beta
ROOT = Path(__file__).resolve().parents[1]
m = json.load(open(ROOT / "results/metrics.json"))
n = m["release_g2f_forward"]["rn_ridge"]["absolute"]["E-TOL"]["n_env"]
fail = [x for x in range(n) if beta.ppf(0.975, x + 1, n - x) < 0.90]
x_max = max(fail)
g = d = 0.10
out = {"h2_n_env": n, "h2_max_failing_count": x_max, "h2_max_failing_rate": x_max / n,
       "pac_min_m": math.ceil(math.log(d) / math.log(1 - g)), "pac_gamma": g, "pac_delta": d}
json.dump(out, open(ROOT / "results/design_power.json", "w"), indent=1)
print(out)
