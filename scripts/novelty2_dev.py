#!/usr/bin/env python3
"""Novelty iteration 2 (session 22, STATE/DECISIONS.md 2026-12-04): development-only comparison of check-informed
interval variants on the G2F development environments (2014-2016). The locked test year is never loaded here.

Centres (fitted on training environments only):
  C1 rn_ridge + check offset   C2 null + check offset   C3 GBLUP + check offset
  C4 CHK-RN genomic reaction norm: y = mu + a_g + (1 + b_g) h_e; a_g, b_g by REML ridge on marker PCs; h_e of a new
     environment by least squares from its k revealed entries.
Scales: S0 none; S1 environment scale from the revealed residuals, shrunk to the pooled scale (nu = 4 pseudo-dof).
Calibration: environment-grouped out-of-fold residuals of the training environments; the same reveal rule is applied
in every calibration environment and in the test environment, so environments stay exchangeable.
Designs: (a) dev env folds, seeds 0-4; (b) leave-one-development-year-out. Output: results/novelty2/dev_*.json
Usage: python scripts/novelty2_dev.py [--design a|b|both] [--jobs 3] [--quick]\n       Amendment 5 (once): --design tg|ts --release --reason amendment5_selected_C3-S0 --centres C1,C2,C3
"""
import argparse, json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
OUT = ROOT / "results/novelty2"
ALPHA = DELTA = 0.10
KS = (1, 3, 5, 10)
NU = 4.0
_D = {}


def reml_ridge(Z, yv):
    """REML ridge of yv on columns of Z (centred); returns (intercept, beta, zc). Same estimator as GBLUPModel."""
    from scipy.optimize import minimize_scalar
    zc = Z.mean(0); Zc = Z - zc; m0 = float(yv.mean()); yc = yv - m0
    U, d, Vt = np.linalg.svd(Zc, full_matrices=False)
    d2 = d ** 2; w = U.T @ yc; ss0 = max(float(yc @ yc - w @ w), 0.0); n = len(yc); r = len(d)

    def nll(loglam):
        lam = np.exp(loglam); q = float((w ** 2 / (d2 + lam)).sum() + ss0 / lam)
        return (n - 1) * np.log(q / (n - 1)) + np.log(d2 + lam).sum() + (n - 1 - r) * np.log(lam)
    grid = np.linspace(-12, 18, 61) + np.log(np.mean(d2))
    x0 = grid[int(np.argmin([nll(v) for v in grid]))]
    lam = float(np.exp(minimize_scalar(nll, bounds=(x0 - 0.5, x0 + 0.5), method="bounded").x))
    return m0, Vt.T @ (d / (d2 + lam) * w), zc


class GenoRN:
    """Genomic reaction norm. fit on training rows; components(g) -> (base0 = mu + a_g, slope = 1 + b_g)."""

    def __init__(self, Zall, slopes=True):
        self.Z, self.slopes = Zall, slopes

    def fit(self, g, e, y):
        ue, ie = np.unique(e, return_inverse=True)
        em = np.bincount(ie, y) / np.bincount(ie)
        self.mu = float(em.mean()); h = em[ie] - self.mu; d = y - em[ie]
        ug, ig = np.unique(g, return_inverse=True)
        a = np.bincount(ig, d) / np.bincount(ig)
        self.a0, self.ba, self.za = reml_ridge(self.Z[ug], a)
        self.b0, self.bb, self.zb = 0.0, np.zeros(self.Z.shape[1]), self.Z.mean(0)
        if self.slopes:
            n = np.bincount(ig); sh = np.bincount(ig, h); shh = np.bincount(ig, h * h); shd = np.bincount(ig, h * d)
            vh = shh - sh ** 2 / n
            ok = (n >= 4) & (vh > 1e-9 * max(vh.max(), 1))
            braw = (shd - sh * (np.bincount(ig, d)) / n)[ok] / vh[ok]
            self.b0, self.bb, self.zb = reml_ridge(self.Z[ug[ok]], braw)
        return self

    def components(self, g):
        base = self.mu + self.a0 + (self.Z[g] - self.za) @ self.ba
        slope = 1.0 + (self.b0 + (self.Z[g] - self.zb) @ self.bb if self.slopes else 0.0)
        return base, np.clip(slope, 0.2, 3.0) if self.slopes else np.ones(len(g))


def base_predictions(centre, d, tr_rows, te_rows, seed, params=None):
    """Return (base0, slope) for te_rows from a model fitted on tr_rows."""
    from gxecp import models as M
    g, e, y = d["g_idx"], d["e_idx"], d["y"].astype(float)
    if centre in ("C3", "C4"):
        m = GenoRN(_D["Zfull"], slopes=(centre == "C4")).fit(g[tr_rows], e[tr_rows], y[tr_rows])
        return m.components(g[te_rows])
    if centre == "C2":
        em = [y[tr_rows][e[tr_rows] == k].mean() for k in np.unique(e[tr_rows])]
        return np.full(len(te_rows), float(np.mean(em))), np.ones(len(te_rows))
    if centre == "C1":
        X = _D["X"]
        mdl = M.make("rn_ridge", params, seed).fit(X[tr_rows], y[tr_rows])
        return mdl.predict(X[te_rows]), np.ones(len(te_rows))
    raise ValueError(centre)


def reveal_mask(env, k, rng):
    m = np.zeros(len(env), bool)
    for ev in np.unique(env):
        idx = np.where(env == ev)[0]; kk = min(k, len(idx) - 1)
        if kk > 0:
            m[rng.choice(idx, kk, replace=False)] = True
    return m


def apply_reveal(y, base, slope, env, rev):
    """Per environment: h = LS estimate from revealed rows; centre = base + slope*h; residual-scale^2 from revealed."""
    cen = np.empty(len(y)); s2r = {}; kr = {}
    for ev in np.unique(env):
        m = env == ev; r = m & rev
        if r.any():
            h = float((slope[r] * (y[r] - base[r])).sum() / (slope[r] ** 2).sum())
            res = y[r] - base[r] - slope[r] * h
            kr[ev] = int(r.sum()); s2r[ev] = float((res ** 2).sum() / max(kr[ev] - 1, 1)) if kr[ev] > 1 else np.nan
        else:
            h = 0.0; kr[ev] = 0; s2r[ev] = np.nan
        cen[m] = base[m] + slope[m] * h
    return cen, s2r, kr


def scale_vec(env, s2r, kr, s2pool):
    out = np.empty(len(env))
    for ev in np.unique(env):
        k = kr[ev]
        s2 = s2pool if (k <= 1 or not np.isfinite(s2r[ev])) else ((k - 1) * s2r[ev] + NU * s2pool) / (k - 1 + NU)
        out[env == ev] = np.sqrt(s2)
    return out


def run_fold(args):
    """One outer split. Returns per-environment metrics for every centre x scale x k (tolerance and pooled)."""
    from gxecp import models as M, conformal as C
    from gxecp.evaluation import per_env_metrics
    design, seed, fi, train, test, centres = args
    d = _D["d"]; e, y = d["e_idx"], d["y"].astype(float); grp = _D["env_group"]
    tri = np.where(np.isin(e, train))[0]; tei = np.where(np.isin(e, test))[0]
    params = None
    if "C1" in centres:
        params, _ = M.tune("rn_ridge", _D["X"][tri], y[tri], grp[e[tri]], seed)
    fold, K = M.env_folds(grp[e[tri]], 5, seed)
    res = {}
    for c in centres:
        b_te, s_te = base_predictions(c, d, tri, tei, seed, params)
        b_tr = np.empty(len(tri)); s_tr = np.empty(len(tri))
        for k in range(K):
            inn = fold == k
            b_tr[inn], s_tr[inn] = base_predictions(c, d, tri[~inn], tri[inn], seed, params)
        for k in KS:
            rng = np.random.default_rng(seed * 1000 + k + 7919 * fi)
            rv_tr = reveal_mask(e[tri], k, rng); rv_te = reveal_mask(e[tei], k, rng)
            cen_tr, s2r_tr, kr_tr = apply_reveal(y[tri], b_tr, s_tr, e[tri], rv_tr)
            cen_te, s2r_te, kr_te = apply_reveal(y[tei], b_te, s_te, e[tei], rv_te)
            r_tr = (y[tri] - cen_tr); keep_tr = ~rv_tr
            s2pool = float(np.mean(r_tr[keep_tr] ** 2))
            for sname in ("S0", "S1"):
                if sname == "S0":
                    sc_tr, sc_te = np.ones(len(tri)), np.ones(len(tei))
                else:
                    sc_tr, sc_te = scale_vec(e[tri], s2r_tr, kr_tr, s2pool), scale_vec(e[tei], s2r_te, kr_te, s2pool)
                sc = np.abs(r_tr / sc_tr)[keep_tr]; es = e[tri][keep_tr]
                thr = {"TOL": C.env_tolerance_threshold(sc, es, ALPHA, DELTA), "POOL": C.env_pooled_threshold(sc, es, ALPHA)}
                keep = ~rv_te
                for tn, t in thr.items():
                    lo, hi = cen_te - t * sc_te, cen_te + t * sc_te
                    pe = per_env_metrics(y[tei][keep], lo[keep], hi[keep], e[tei][keep], ALPHA)
                    res[f"{c}-{sname}-{tn}|k={k}"] = pe
        # no-reveal reference (k = 0): tolerance around the base prediction
        sc = np.abs(y[tri] - b_tr); t0 = C.env_tolerance_threshold(sc, e[tri], ALPHA, DELTA)
        res[f"{c}-S0-TOL|k=0"] = per_env_metrics(y[tei], b_te - t0, b_te + t0, e[tei], ALPHA)
    return dict(design=design, seed=seed, fold=fi, res=res)


def init(dsg):
    import run_all
    from gxecp import models as M
    from gxecp.features import ECScaler, design
    ds = "soynam" if dsg == "ts" else "g2f"
    d, sp, envs, env_group, gpc = run_all.load(ds)
    _D.update(d=d, sp=sp, envs=envs, env_group=env_group, Zfull=M.GENO_FULL)
    if ds == "g2f":
        dev = [envs.index(x) for x in sp["development_envs"]]
        sc = ECScaler().fit(d["EC"], np.asarray(dev), n_pc=5)
        _D["X"] = design(gpc, sc.transform(d["EC"]), d["g_idx"], d["e_idx"], "rn")


def splits(design, quick):
    sp, envs = _D["sp"], _D["envs"]; eix = {x: i for i, x in enumerate(envs)}
    out = []
    if design == "tg":  # Amendment 5 locked test: G2F forward 2014-2016 -> 2017, seeds 0-9 (as E2)
        return [("tg", s, 0, [eix[x] for x in sp["development_envs"]], [eix[x] for x in sp["locked_test_envs"]])
                for s in range(10)]
    if design == "ts":  # Amendment 5 external: SoyNAM leave-one-environment-out, seeds 0-4 (as E3)
        return [("ts", s, fi, [eix[x] for x in sp["loeo"] if x != ev], [eix[ev]])
                for s in range(5) for fi, ev in enumerate(sp["loeo"])]
    dev = list(sp["development_envs"])
    if design == "a":
        for s in range(1 if quick else 5):
            for fi, f in enumerate(sp["dev_random_env_folds"][str(s)][: 1 if quick else None]):
                out.append(("a", s, fi, [eix[x] for x in dev if x not in f], [eix[x] for x in f]))
    else:
        for s in range(1 if quick else 3):
            for fi, yr in enumerate(sorted({x[:4] for x in dev})):
                out.append(("b", s, fi, [eix[x] for x in dev if x[:4] != yr], [eix[x] for x in dev if x[:4] == yr]))
    return out


def summarise(rows):
    out = {}
    keys = sorted({k for r in rows for k in r["res"]})
    for key in keys:
        pes = [v for r in rows for v in r["res"][key].values()]
        cov = np.array([p["coverage"] for p in pes]); wid = np.array([p["width"] for p in pes]); IS = np.array([p["interval_score"] for p in pes])
        out[key] = dict(n=len(pes), rate=float(np.mean(cov >= 1 - ALPHA - 1e-12)), cov=float(cov.mean()),
                        cov_min=float(cov.min()), width=float(wid.mean()), IS=float(IS.mean()))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--design", default="both"); ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--quick", action="store_true"); ap.add_argument("--centres", default="C1,C2,C3,C4")
    ap.add_argument("--release", action="store_true"); ap.add_argument("--reason", default="")
    a = ap.parse_args(); OUT.mkdir(parents=True, exist_ok=True)
    centres = a.centres.split(",")
    for dsg in (["a", "b"] if a.design == "both" else [a.design]):
        t = time.time()
        if dsg in ("tg", "ts"):
            if not a.release:
                raise SystemExit("locked designs need --release (logged in results/test_access_log.csv)")
            import run_all
            run_all.log_access(f"amendment5_{'g2f_forward' if dsg == 'tg' else 'soynam_loeo'}", a.reason)
        init(dsg)
        tasks = [(x[0], x[1], x[2], x[3], x[4], centres) for x in splits(dsg, a.quick)]
        with ProcessPoolExecutor(a.jobs, initializer=init, initargs=(dsg,)) as ex:
            rows = list(ex.map(run_fold, tasks))
        tag = f"dev_{dsg}{'_quick' if a.quick else ''}"
        json.dump(dict(rows=rows), open(OUT / f"{tag}_raw.json", "w"), default=float)
        json.dump(summarise(rows), open(OUT / f"{tag}.json", "w"), indent=1)
        print(f"design {dsg}: {len(rows)} folds in {time.time() - t:.0f}s -> {OUT / tag}.json")


if __name__ == "__main__":
    main()
