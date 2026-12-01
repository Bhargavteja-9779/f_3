#!/usr/bin/env python3
"""Figure 1: study design and method schematic. Panel A is drawn from the committed split files; panels B-C are a
schematic with simulated residuals (labelled as such in the caption; no result values)."""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from make_figures import save, MM, COL
from gxecp.utils import ROOT

sp = json.load(open(ROOT / "data/splits/g2f_splits.json"))
ss = json.load(open(ROOT / "data/splits/soynam_splits.json"))
fig = plt.figure(figsize=(180 * MM, 78 * MM))
gs = fig.add_gridspec(1, 3, width_ratios=[1.15, 1.2, 1.0], wspace=0.42)

# A: split design from split files
ax = fig.add_subplot(gs[0]); ax.set_axis_off(); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
ax.text(0, 9.6, "A  Evaluation splits", fontweight="bold", fontsize=8)
yrs = {}
for e in sp["development_envs"] + sp["locked_test_envs"]:
    yrs.setdefault(int(e[:4]), []).append(e)
for i, (y, es) in enumerate(sorted(yrs.items())):
    test = y == 2017
    ax.add_patch(Rectangle((0.2 + 2.2 * i, 5.2), 2.0, 2.6, color=COL["Row-level" if test else "Environment-level"],
                           alpha=0.85 if test else 0.35, lw=0))
    ax.text(1.2 + 2.2 * i, 6.9, str(y), ha="center", fontsize=7)
    ax.text(1.2 + 2.2 * i, 5.8, f"{len(es)} env", ha="center", fontsize=6.5)
ax.text(0.2, 3.9, "G2F maize: train 2014-2016,\nlocked test 2017", fontsize=6.5)
n = len(ss["loeo"])
for j in range(n):
    ax.add_patch(Rectangle((0.2 + j * 9.4 / n, 1.8), 9.4 / n - 0.08, 1.2,
                           color=COL["Row-level"] if j == 0 else COL["Environment-level"], alpha=0.85 if j == 0 else 0.35, lw=0))
ax.text(0.2, 0.0, f"SoyNAM soybean: leave one of\n{n} environments out (external)", fontsize=6.5)

# B: schematic residuals clustered by environment
rng = np.random.default_rng(3)
ax = fig.add_subplot(gs[1])
offs = rng.normal(0, 1.0, 8); xs, ys = [], []
for j, o in enumerate(offs):
    r = o + rng.normal(0, 0.6, 25); xs += [j] * 25; ys += list(r)
ax.scatter(np.array(xs) + rng.uniform(-0.25, 0.25, len(xs)), ys, s=3, color="#888888", lw=0)
q_row = np.quantile(np.abs(np.array(ys) - np.repeat(offs, 25)), 0.9)  # spread seen by row-level calibration
ax.axhspan(-q_row, q_row, color=COL["Row-level"], alpha=0.25, lw=0, label="row-level calibration")
q_env = np.quantile(np.abs(ys), 0.9)
ax.axhline(q_env, color=COL["Environment-level"], lw=1.2, label="environment-level calibration")
ax.axhline(-q_env, color=COL["Environment-level"], lw=1.2)
ax.set_xticks(range(8)); ax.set_xticklabels([f"E{j+1}" for j in range(8)], fontsize=6)
ax.set_xlabel("Calibration environments (schematic)"); ax.set_ylabel("Residual (schematic units)")
ax.set_title("B  Residuals by environment", loc="left", fontsize=8, fontweight="bold")
ax.legend(frameon=False, fontsize=6, loc="lower left")

# C: tolerance rule
ax = fig.add_subplot(gs[2])
T = np.sort(np.abs(rng.normal(0, 1.0, 12)) + 1.0 + rng.uniform(0, 0.5, 12)); m = len(T); delta = 0.1
k = int(np.ceil((1 - delta) * (m + 1)))
ax.bar(range(1, m + 1), T, color=[COL["Environment-level"] if i + 1 == min(k, m) else "#bbbbbb" for i in range(m)])
ax.set_xlabel("Calibration environments, sorted"); ax.set_ylabel(r"$T_j$ (covers $1-\alpha$ of env. $j$)")
ax.set_title("C  Tolerance threshold", loc="left", fontsize=8, fontweight="bold")
ax.text(0.5, T.max() * 1.04, r"$\lceil(1-\delta)(m+1)\rceil$-th smallest $T_j$", fontsize=6.5)
ax.set_xticks([1, 4, 8, 12])
save(fig, "fig1_design")
print("figure 1 written")
