#!/usr/bin/env python3
"""Figures for Amendments 5-6 (check-informed genomic tolerance intervals) from results/novelty3 and
results/simulation/x7.json. Writes figures/fig_n3_kcurve.png|pdf, fig_n3_shift.png|pdf, fig_n3_simulation.png|pdf."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]; R = ROOT / "results/novelty3"; F = ROOT / "figures"; F.mkdir(exist_ok=True)
COL = {"C1": "#257de0", "C2": "#f47230", "C3": "#00b894", "LMM": "#f2a600"}   # validated categorical slots 1-4
MK = {"C1": "s", "C2": "^", "C3": "o", "LMM": "D"}
NAME = {"C1": "Ridge", "C2": "Null", "C3": "GBLUP"}
INK, INK2, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": 0.6, "legend.frameon": False})
PANELS = [("tg", "G2F 2017 (locked test year)"), ("ly", "G2F leave-one-year-out (4 years)"), ("ts", "SoyNAM (leave one environment out)")]


def load(x, d):
    f = R / f"{x}_{d}_summary.json"
    return json.load(open(f)) if f.exists() else None


def save(fig, name):
    fig.savefig(F / f"{name}.png", dpi=300, bbox_inches="tight"); fig.savefig(F / f"{name}.pdf", bbox_inches="tight"); plt.close(fig)


def kcurve():
    ks = [0, 1, 2, 3, 5, 10, 20]
    fig, ax = plt.subplots(2, 3, figsize=(10, 5.2), sharex=True)
    for j, (d, title) in enumerate(PANELS):
        S = load("x1", d)
        if S is None:
            continue
        for c in ("C1", "C2", "C3"):
            pts = [(k, S.get(f"{c}|none|k=0|m=0" if k == 0 else f"{c}|random|k={k}|m=0")) for k in ks]
            pts = [(k, v) for k, v in pts if v]
            if not pts:
                continue
            xs = [k for k, _ in pts]
            for i, fld in enumerate(("interval_score_env_mean", "env_guarantee_rate")):
                ys = [v[fld] for _, v in pts]
                ax[i, j].plot(xs, ys, color=COL[c], marker=MK[c], ms=5, lw=1.6, label=NAME[c])
                if j == 0 and i == 0:
                    ax[i, j].annotate(NAME[c], (xs[-1], ys[-1]), xytext=(4, 0), textcoords="offset points", color=INK, va="center", fontsize=8)
        ax[0, j].set_title(title, fontsize=9, color=INK, loc="left")
        ax[1, j].axhline(0.9, color=INK2, lw=0.9, ls="--"); ax[1, j].set_ylim(0.5, 1.02)
        ax[1, j].set_xscale("symlog", linthresh=1); ax[1, j].set_xticks(ks); ax[1, j].set_xticklabels(ks)
        ax[1, j].set_xlabel("Revealed entries per new trial (k)")
    ax[0, 0].set_ylabel("Mean interval score\n(lower is better)"); ax[1, 0].set_ylabel("Share of environments\nwith coverage ≥ 0.90")
    ax[0, 2].legend(loc="upper right", fontsize=8)
    fig.tight_layout(); save(fig, "fig_n3_kcurve")


def shift():
    ms = [-2, -1, 0, 1, 2]
    fig, ax = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
    for j, (d, title) in enumerate(PANELS):
        S = load("x3", d)
        if S is None:
            continue
        for c, ls_lbl in (("C3", "GBLUP"), ("C2", "Null")):
            for k, ls in ((0, ":"), (5, "-")):
                key = lambda m: f"{c}|none|k=0|m={m}" if k == 0 else f"{c}|random|k=5|m={m}"
                xs = [m for m in ms if key(m) in S]
                ys = [S[key(m)]["env_guarantee_rate"] for m in xs]
                lab = f"{ls_lbl}, {'no checks' if k == 0 else '5 checks'}"
                ax[j].plot(xs, ys, color=COL[c], ls=ls, marker=MK[c], ms=5, lw=1.6, label=lab)
        ax[j].axhline(0.9, color=INK2, lw=0.9, ls="--"); ax[j].set_title(title, fontsize=9, color=INK, loc="left")
        ax[j].set_xlabel("Common shift of the new year (SD of environment means)"); ax[j].set_xticks(ms)
    ax[0].set_ylabel("Share of environments\nwith coverage ≥ 0.90"); ax[0].set_ylim(0, 1.02)
    ax[2].legend(loc="lower center", fontsize=7.5)
    fig.tight_layout(); save(fig, "fig_n3_shift")


def simulation():
    S = json.load(open(ROOT / "results/simulation/x7.json"))["results"]
    meths = [("gblup-CHK-E-TOL-CV k=5", "GBLUP + 5 checks", "C3"), ("null-CHK-E-TOL-CV k=5", "Null + 5 checks", "C2"),
             ("gblup-E-TOL-CV k=0", "GBLUP, no checks", "C1"), ("CHK-LMM k=5", "Mixed model + 5 checks", "LMM"),
             ("LMM-SEP k=0", "Mixed model, no checks", "LMM")]
    fig, ax = plt.subplots(1, 2, figsize=(10, 2.9), sharey=True)
    for j, (sh, title) in enumerate(((0.0, "Exchangeable years"), (2.0, "New year shifted by 2 SD"))):
        for i, (m, lab, c) in enumerate(meths):
            vals = [v[m]["rate"] for cell, v in S.items() if float(cell.strip("()").split(",")[1]) == sh]
            hollow = "no checks" in lab
            ax[j].scatter(vals, [i] * len(vals), marker=MK[c], s=30, zorder=3, linewidths=1.2,
                          facecolors="white" if hollow else COL[c], edgecolors=COL[c] if hollow else "white")
        ax[j].axvline(0.9, color=INK2, lw=0.9, ls="--"); ax[j].set_xlim(0, 1); ax[j].set_title(title, fontsize=9, color=INK, loc="left")
        ax[j].set_xlabel("Share of new environments with coverage ≥ 0.90")
    ax[0].set_yticks(range(len(meths))); ax[0].set_yticklabels([m[1] for m in meths]); ax[0].invert_yaxis()
    fig.text(0.01, -0.04, "Simulation with known truth: 200 replicates per cell; points are the 8 cells (environment-scale "
             "heterogeneity × G×E size × training environments) of each panel.", fontsize=7, color=INK2)
    fig.tight_layout(); save(fig, "fig_n3_simulation")


if __name__ == "__main__":
    kcurve(); shift(); simulation(); print("wrote figures/fig_n3_*.png|pdf")
