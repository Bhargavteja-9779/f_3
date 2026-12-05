#!/usr/bin/env python3
"""X7 (Amendment 6, STATE/DECISIONS.md 2026-12-04): simulation with known truth.
Genotypes and their relatedness come from the G2F marker principal components (no observed yields are used).
Model for plot i of genotype g in environment j:
    y = E_j + G_g + u_g w_j + e_i,  E_j ~ N(m_j, sE^2), G = Z b (var 1), u = Z c (var 1), w_j ~ N(0, sGE^2),
    e_i ~ N(0, sd_j^2), sd_j = sigma * exp(N(0, tau^2)); new environments have m_j = m * sE (common shift), training 0.
Methods: E-TOL-CV around null / GBLUP (k = 0); check offset + E-TOL-CV (k = 5); parametric mixed-model interval
(homoscedastic moments) without (LMM-SEP) and with check BLUP (CHK-LMM); post hoc (review C2-7) a parametric
per-environment tolerance-type interval LMM-TOL from the same moments (run separately: --reps 100 --out x7_lmmtol.json).
Output: results/simulation/x7.json (per cell: share of new environments with coverage >= 0.90, mean width).
Usage: python scripts/simulation_x7.py [--reps 200] [--jobs 3]
"""
import argparse, itertools, json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "scripts"))
OUT = ROOT / "results/simulation"
A = D = 0.10; K = 5; N_PER = 100; N_NEW = 20; SE2 = 4.0; SIGMA = 1.2
_Z = {}


def init():
    from gxecp.data import g2f
    from gxecp.features import GenotypePCs
    d = g2f.load(); Z = GenotypePCs(200).fit(d["H"]).scores_
    _Z["Z"] = Z / np.sqrt((Z ** 2).sum(1).mean())


def gblup_fit(Z, g, e, y):
    from novelty2_dev import reml_ridge
    ue, ie = np.unique(e, return_inverse=True); em = np.bincount(ie, y) / np.bincount(ie)
    mu = float(em.mean()); dlt = y - em[ie]
    ug, ig = np.unique(g, return_inverse=True); a = np.bincount(ig, dlt) / np.bincount(ig)
    a0, b, zc = reml_ridge(Z[ug], a)
    return lambda gq: mu + a0 + (Z[gq] - zc) @ b


def one_rep(args):
    from gxecp import conformal as C
    tau, shift, sge2, n_train, rep = args
    rng = np.random.default_rng(hash((tau, shift, sge2, n_train, rep)) % 2 ** 32)
    Z = _Z["Z"]; ng, p = Z.shape
    G = Z @ rng.normal(size=p); G = (G - G.mean()) / G.std()
    U = Z @ rng.normal(size=p); U = (U - U.mean()) / U.std()
    nE = n_train + N_NEW
    Ej = rng.normal(0, np.sqrt(SE2), nE); Ej[n_train:] += shift * np.sqrt(SE2)
    wj = rng.normal(0, np.sqrt(sge2), nE); sdj = SIGMA * np.exp(rng.normal(0, tau, nE))
    g = np.concatenate([rng.choice(ng, N_PER, replace=False) for _ in range(nE)]); e = np.repeat(np.arange(nE), N_PER)
    y = Ej[e] + G[g] + U[g] * wj[e] + rng.normal(0, 1, len(e)) * sdj[e]
    tr = e < n_train; te = ~tr
    out = {}
    folds = np.arange(n_train) % 5; rng.shuffle(folds); fe = folds[e[tr]]
    for cname in ("null", "gblup"):
        if cname == "null":
            mu = np.mean([y[tr][e[tr] == j].mean() for j in range(n_train)])
            pred_te = np.full(te.sum(), mu); oof = np.empty(tr.sum())
            for f in range(5):
                m = fe != f; mu_f = np.mean([y[tr][m][e[tr][m] == j].mean() for j in np.unique(e[tr][m])]); oof[~m] = mu_f
        else:
            pred_te = gblup_fit(Z, g[tr], e[tr], y[tr])(g[te]); oof = np.empty(tr.sum())
            for f in range(5):
                m = fe != f; oof[~m] = gblup_fit(Z, g[tr][m], e[tr][m], y[tr][m])(g[tr][~m])
        r = y[tr] - oof
        t0 = C.env_tolerance_threshold(np.abs(r), e[tr], A, D)
        res = {f"{cname}-E-TOL-CV k=0": (pred_te - t0, pred_te + t0, np.ones(te.sum(), bool))}
        # check offset, same random reveal rule in calibration and new environments
        rv_tr = np.zeros(tr.sum(), bool); rv_te = np.zeros(te.sum(), bool)
        for j in range(n_train):
            rv_tr[rng.choice(np.where(e[tr] == j)[0], K, replace=False)] = True
        for j in range(n_train, nE):
            rv_te[rng.choice(np.where(e[te] == j)[0], K, replace=False)] = True
        b_tr = {j: r[(e[tr] == j) & rv_tr].mean() for j in range(n_train)}
        s = np.abs(r - np.array([b_tr[j] for j in e[tr]]))[~rv_tr]
        thr = C.env_tolerance_threshold(s, e[tr][~rv_tr], A, D)
        rte = y[te] - pred_te; b_te = {j: rte[(e[te] == j) & rv_te].mean() for j in range(n_train, nE)}
        cen = pred_te + np.array([b_te[j] for j in e[te]])
        res[f"{cname}-CHK-E-TOL-CV k=5"] = (cen - thr, cen + thr, ~rv_te)
        if cname == "gblup":  # parametric mixed-model intervals (homoscedastic moment estimates from training)
            em = np.array([r[e[tr] == j].mean() for j in range(n_train)]); within = np.array([r[e[tr] == j].var(ddof=1) for j in range(n_train)])
            s2e = float(within.mean()); s2E = max(float(em.var(ddof=1) - s2e / N_PER), 1e-6); z = norm.ppf(1 - A / 2)
            sd0 = np.sqrt(s2E + s2e); res["LMM-SEP k=0"] = (pred_te - z * sd0, pred_te + z * sd0, np.ones(te.sum(), bool))
            sh = s2E / (s2E + s2e / K); cl = pred_te + sh * np.array([b_te[j] for j in e[te]]); sd1 = np.sqrt(s2e + s2E * (1 - sh))
            res["CHK-LMM k=5"] = (cl - z * sd1, cl + z * sd1, ~rv_te)
            # POST HOC (review C2-7): parametric per-environment (tolerance-type) interval from the same moment
            # estimates; half-width covers 1 - A of an environment whose offset is z_{1-D/2} * sE (no RNG used,
            # so the other methods' results are unchanged)
            bst = norm.ppf(1 - D / 2) * np.sqrt(s2E); swt = np.sqrt(s2e)
            ht = brentq(lambda h: norm.cdf((h - bst) / swt) - norm.cdf((-h - bst) / swt) - (1 - A), 0.0, bst + 10 * swt)
            res["LMM-TOL k=0"] = (pred_te - ht, pred_te + ht, np.ones(te.sum(), bool))
        for n, (lo, hi, keep) in res.items():
            cov = [np.mean((y[te][keep & (e[te] == j)] >= lo[keep & (e[te] == j)]) & (y[te][keep & (e[te] == j)] <= hi[keep & (e[te] == j)])) for j in range(n_train, nE)]
            out[n] = (float(np.mean(np.array(cov) >= 0.9 - 1e-9)), float(np.mean(hi[keep] - lo[keep])), float(np.mean(cov)))
    return (tau, shift, sge2, n_train), out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--reps", type=int, default=200); ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--out", default="x7.json")  # post hoc C2-7 run: --reps 100 --out x7_lmmtol.json
    a = ap.parse_args(); OUT.mkdir(parents=True, exist_ok=True); t = time.time()
    cells = list(itertools.product([0.0, 0.35], [0.0, 2.0], [0.25, 1.0], [20, 60]))
    tasks = [c + (r,) for c in cells for r in range(a.reps)]
    agg = {}
    with ProcessPoolExecutor(a.jobs, initializer=init) as ex:
        for cell, out in ex.map(one_rep, tasks, chunksize=8):
            for n, v in out.items():
                agg.setdefault(str(cell), {}).setdefault(n, []).append(v)
    res = {}
    for cell, d in agg.items():
        res[cell] = {n: dict(rate=float(np.mean([x[0] for x in v])), rate_se=float(np.std([x[0] for x in v]) / np.sqrt(len(v))),
                             width=float(np.mean([x[1] for x in v])), coverage=float(np.mean([x[2] for x in v])), reps=len(v))
                     for n, v in d.items()}
    json.dump(dict(cells="(tau, shift_in_sE, sGE2, n_train_envs)", K=K, n_per_env=N_PER, n_new_envs=N_NEW, sE2=SE2,
                   sigma=SIGMA, results=res), open(OUT / a.out, "w"), indent=1)
    print(f"{len(tasks)} replicates in {time.time() - t:.0f}s")
    for cell in sorted(res):
        print(cell, {n: (round(v['rate'], 2), round(v['width'], 2)) for n, v in res[cell].items()})


if __name__ == "__main__":
    main()
