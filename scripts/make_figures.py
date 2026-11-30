#!/usr/bin/env python3
"""Generate manuscript figures from results/ (no hand-entered numbers). 300 dpi TIFF + PDF, 180 mm wide.
Palette validated with the dataviz validator (blue = environment-level, orange = row-level, aqua = model-based);
family is also encoded by marker shape (secondary encoding)."""
import json
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from gxecp.utils import ROOT

RES, FIG = ROOT / "results", ROOT / "figures"
COL = {"Environment-level": "#257de0", "Row-level": "#f47230", "Model-based": "#00b894"}
MRK = {"Environment-level": "o", "Row-level": "s", "Model-based": "D"}
MAIN = ["LMM-SEP", "BayesRidge", "Param2L", "QGBM", "R-SCP", "R-CVplus", "R-CQR",
        "E-SCP", "E-CVplus", "E-CQR", "E-TOL", "E-TOL-CV", "EN-TOL-CV", "EW-TOL-CV", "EWN-TOL-CV"]
FAM = {m: ("Model-based" if m in ("LMM-SEP", "BayesRidge", "Param2L") else
           "Row-level" if m in ("QGBM", "R-SCP", "R-CVplus", "R-CQR") else "Environment-level") for m in MAIN}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.linewidth": 0.6, "xtick.major.width": 0.6,
                     "ytick.major.width": 0.6, "axes.edgecolor": "#666666", "xtick.color": "#191919",
                     "ytick.color": "#191919", "axes.labelcolor": "#191919"})
MM = 1 / 25.4
TITLES = {"release_g2f_forward": "G2F maize, new year (2017, locked test)",
          "release_soynam_loeo": "SoyNAM soybean, leave-one-environment-out (external)",
          "dev_g2f": "G2F maize, random new environments (development CV)"}


def save(fig, name):
    FIG.mkdir(exist_ok=True)
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(FIG / f"{name}.tiff", dpi=300, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"})
    fig.savefig(FIG / f"{name}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def coverage_panel(ax, M, exp, lr, tg, alpha=0.1):
    S = M[exp][lr][tg]; ms = [m for m in MAIN if m in S]
    y = np.arange(len(ms))[::-1]
    for yi, m in zip(y, ms):
        s = S[m]; c = COL[FAM[m]]
        lo, hi = s["coverage_env_mean_ci"]
        ax.plot([lo, hi], [yi, yi], color=c, lw=2, solid_capstyle="round")
        ax.plot(s["coverage_env_mean"], yi, MRK[FAM[m]], color=c, ms=5, mec="white", mew=0.8)
    ax.axvline(1 - alpha, color="#666666", lw=0.8, ls="--")
    ax.set_yticks(y); ax.set_yticklabels(ms)
    ax.set_xlabel("Mean within-environment coverage (target 0.90)")
    ax.set_title(TITLES.get(exp, exp), fontsize=8, loc="left")
    ax.grid(axis="x", color="#e6e6e6", lw=0.5); ax.set_axisbelow(True)


def fig_coverage(M, exps, lr="rn_ridge", tg="absolute", name="fig2_coverage"):
    exps = [e for e in exps if e in M and lr in M[e] and tg in M[e][lr]]
    if not exps:
        return
    fig, axes = plt.subplots(1, len(exps), figsize=(180 * MM, 95 * MM), sharey=True, squeeze=False)
    for ax, e in zip(axes[0], exps):
        coverage_panel(ax, M, e, lr, tg)
    handles = [plt.Line2D([], [], marker=MRK[k], color=COL[k], ls="", label=k) for k in COL]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(0.5, -0.04))
    fig.tight_layout(rect=(0, 0.04, 1, 1)); save(fig, name)


def fig_env_coverage(pe, exps, lr="rn_ridge", tg="absolute", name="fig3_env_coverage"):
    exps = [e for e in exps if ((pe.experiment == e) & (pe.learner == lr) & (pe.target == tg)).any()]
    if not exps:
        return
    fig, axes = plt.subplots(len(exps), 1, figsize=(180 * MM, 62 * MM * len(exps)), squeeze=False)
    rng = np.random.default_rng(0)
    for ax, e in zip(axes[:, 0], exps):
        d = pe[(pe.experiment == e) & (pe.learner == lr) & (pe.target == tg)]
        ms = [m for m in MAIN if m in set(d.method)]
        for i, m in enumerate(ms):
            v = d[d.method == m].coverage.values; c = COL[FAM[m]]
            ax.scatter(i + rng.uniform(-0.18, 0.18, len(v)), v, s=9, color=c, alpha=0.75, lw=0, marker=MRK[FAM[m]])
            ax.plot([i - 0.28, i + 0.28], [np.median(v)] * 2, color="#191919", lw=1.2)
        ax.axhline(0.9, color="#666666", lw=0.8, ls="--")
        ax.set_xticks(range(len(ms))); ax.set_xticklabels(ms, rotation=45, ha="right")
        ax.set_ylabel("Coverage within environment"); ax.set_ylim(-0.02, 1.02)
        ax.set_title(TITLES.get(e, e) + " (one point per test environment; bar = median)", fontsize=8, loc="left")
        ax.grid(axis="y", color="#e6e6e6", lw=0.5); ax.set_axisbelow(True)
    fig.tight_layout(); save(fig, name)


def fig_tradeoff(M, exps, lr="rn_ridge", tg="absolute", name="fig4_tradeoff"):
    exps = [e for e in exps if e in M and lr in M[e] and tg in M[e][lr]]
    if not exps:
        return
    fig, axes = plt.subplots(1, len(exps), figsize=(180 * MM, 80 * MM), squeeze=False)
    for ax, e in zip(axes[0], exps):
        S = M[e][lr][tg]
        for m in MAIN:
            if m not in S or not np.isfinite(S[m]["width_env_mean"]):
                continue
            s = S[m]; c = COL[FAM[m]]
            ax.plot(s["width_env_mean"], s["env_guarantee_rate"], MRK[FAM[m]], color=c, ms=6, mec="white", mew=0.8)
            if m in ("LMM-SEP", "R-CVplus", "E-CVplus", "E-TOL-CV", "EWN-TOL-CV", "R-CQR"):
                ax.annotate(m, (s["width_env_mean"], s["env_guarantee_rate"]), xytext=(4, 3),
                            textcoords="offset points", fontsize=7, color="#191919")
        ax.axhline(0.9, color="#666666", lw=0.8, ls="--")
        ax.set_xlabel("Mean interval width (trait units)"); ax.set_ylabel("Share of environments with coverage ≥ 0.90")
        ax.set_title(TITLES.get(e, e), fontsize=8, loc="left"); ax.set_ylim(-0.02, 1.05)
        ax.grid(color="#e6e6e6", lw=0.5); ax.set_axisbelow(True)
    handles = [plt.Line2D([], [], marker=MRK[k], color=COL[k], ls="", label=k) for k in COL]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(0.5, -0.05))
    fig.tight_layout(rect=(0, 0.05, 1, 1)); save(fig, name)


def main():
    M = json.load(open(RES / "metrics.json")); pe = pd.read_csv(RES / "per_env_seed_avg.csv")
    rel = ["release_g2f_forward", "release_soynam_loeo"]
    fig_coverage(M, rel); fig_env_coverage(pe, rel); fig_tradeoff(M, rel)
    fig_coverage(M, ["dev_g2f"], name="figS1_dev_coverage"); fig_env_coverage(pe, ["dev_g2f"], name="figS2_dev_env_coverage")
    for tg in ("centred",):
        fig_coverage(M, rel + ["dev_g2f"], tg=tg, name=f"figS3_coverage_{tg}")
    print("figures:", sorted(p.name for p in FIG.glob("*.png")))


if __name__ == "__main__":
    main()
