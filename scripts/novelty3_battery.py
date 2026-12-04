#!/usr/bin/env python3
"""Amendment 6 experiment battery (STATE/DECISIONS.md 2026-12-04, pre-specified X1-X6) for check-informed genomic
tolerance intervals. Reuses the Amendment 5 harness (scripts/novelty2_dev.py).

Experiments (--exp):
  x1  number of revealed entries k in {0,1,2,3,5,10,20}, centres C1/C2/C3, random placement
  x2  placement rule of the revealed entries: random | tested | diverse | central (C3, k in {3,5,10})
  x3  common year shift m*SD(training env means), m in {-2,-1,0,1,2}, added to test yields after fitting (C2/C3, k 0/5)
  x4  number of training environments {10,20,30,all} (C3, k 0/5; dev design a only)
  x5  conditional coverage for genotypes tested in >= 1 training environment vs never tested (C3, k 0/5)
Designs (--design): a, b (development); tg (G2F 2017), ts (SoyNAM LOEO), ly (G2F leave-one-year-out, all 4 years) are
locked and need --release (logged).
Output: results/novelty3/<exp>_<design>_raw.json and _summary.json (seed-averaged per-environment summaries).
"""
import argparse, json, sys, time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy.stats import beta, wilcoxon
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import novelty2_dev as N2  # noqa: E402
OUT = ROOT / "results/novelty3"
A = D = 0.10

EXPS = {
    "x1": dict(centres=["C1", "C2", "C3"], ks=[1, 2, 3, 5, 10, 20], places=["random"], shifts=[0.0]),
    "x2": dict(centres=["C3"], ks=[3, 5, 10], places=["random", "tested", "diverse", "central"], shifts=[0.0]),
    "x3": dict(centres=["C2", "C3"], ks=[5], places=["random"], shifts=[-2.0, -1.0, 0.0, 1.0, 2.0]),
    "x4": dict(centres=["C3"], ks=[5], places=["random"], shifts=[0.0], calsizes=[10, 20, 30, None]),
    "x5": dict(centres=["C3"], ks=[5], places=["random"], shifts=[0.0], groups=True),
}


def place_mask(env, k, rng, rule, cnt, P):
    """k revealed rows per environment (all but one in tiny environments) by a placement rule applied identically
    in every environment. cnt: number of training environments of each row's genotype; P: marker-PC coordinates."""
    m = np.zeros(len(env), bool)
    for ev in np.unique(env):
        idx = np.where(env == ev)[0]; kk = min(k, len(idx) - 1)
        if kk <= 0:
            continue
        if rule == "random":
            sel = rng.choice(idx, kk, replace=False)
        elif rule == "tested":
            sel = idx[np.argsort(-(cnt[idx] + rng.uniform(0, 0.5, len(idx))))[:kk]]
        elif rule == "central":
            c = P[idx].mean(0); dist = ((P[idx] - c) ** 2).sum(1) + rng.uniform(0, 1e-9, len(idx))
            sel = idx[np.argsort(dist)[:kk]]
        elif rule == "diverse":  # farthest-point sampling, started at the most central entry
            c = P[idx].mean(0); first = int(np.argmin(((P[idx] - c) ** 2).sum(1)))
            chosen = [first]; dmin = ((P[idx] - P[idx[first]]) ** 2).sum(1)
            while len(chosen) < kk:
                j = int(np.argmax(dmin)); chosen.append(j); dmin = np.minimum(dmin, ((P[idx] - P[idx[j]]) ** 2).sum(1))
            sel = idx[chosen]
        else:
            raise ValueError(rule)
        m[sel] = True
    return m


def env_count(g_rows, e_rows, g_query):
    cnt = defaultdict(int)
    for g_, e_ in set(zip(g_rows.tolist(), e_rows.tolist())):
        cnt[g_] += 1
    return np.array([cnt.get(int(x), 0) for x in g_query])


def run_fold(args):
    from gxecp import models as M, conformal as C
    from gxecp.evaluation import per_env_metrics
    exp, design, seed, fi, train, test = args
    cfg = EXPS[exp]; d = N2._D["d"]; e, g, y = d["e_idx"], d["g_idx"], d["y"].astype(float); grp = N2._D["env_group"]
    P = N2._D["Zfull"][:, :10] / np.sqrt((N2._D["Zfull"][:, :10] ** 2).sum(1).mean())
    res = {}
    for cs in cfg.get("calsizes", [None]):
        tr_envs = np.asarray(train)
        if cs is not None:
            if cs >= len(tr_envs):
                continue
            tr_envs = np.random.default_rng(seed * 31 + fi).choice(tr_envs, cs, replace=False)
        tri = np.where(np.isin(e, tr_envs))[0]; tei = np.where(np.isin(e, test))[0]
        params = M.tune("rn_ridge", N2._D["X"][tri], y[tri], grp[e[tri]], seed)[0] if ("C1" in cfg["centres"] and "X" in N2._D) else None
        fold, K = M.env_folds(grp[e[tri]], 5, seed)
        cnt_te = env_count(g[tri], e[tri], g[tei]); cnt_tr = np.empty(len(tri), int)
        for kf in range(K):
            inn = fold == kf; cnt_tr[inn] = env_count(g[tri][~inn], e[tri][~inn], g[tri][inn])
        em = [y[tri][e[tri] == x].mean() for x in np.unique(e[tri])]; sd_env = float(np.std(em, ddof=1))
        cs_tag = "" if cs is None else f"|cal={cs}"
        for c in [c for c in cfg["centres"] if not (c == "C1" and "X" not in N2._D)]:  # no EC ridge on SoyNAM
            b_te, s_te = N2.base_predictions(c, d, tri, tei, seed, params)
            b_tr = np.empty(len(tri)); s_tr = np.empty(len(tri))
            for kf in range(K):
                inn = fold == kf
                b_tr[inn], s_tr[inn] = N2.base_predictions(c, d, tri[~inn], tri[inn], seed, params)
            t0 = C.env_tolerance_threshold(np.abs(y[tri] - b_tr), e[tri], A, D)
            for m in cfg["shifts"]:
                yt = y[tei] + m * sd_env
                key0 = f"{c}|none|k=0|m={m:g}{cs_tag}"
                res[key0] = per_env_metrics(yt, b_te - t0, b_te + t0, e[tei], A)
                if cfg.get("groups"):
                    for gname, gm in (("tested", cnt_te > 0), ("new", cnt_te == 0)):
                        if gm.any():
                            res[key0 + f"|grp={gname}"] = per_env_metrics(yt[gm], (b_te - t0)[gm], (b_te + t0)[gm], e[tei][gm], A)
                for place in cfg["places"]:
                    for k in cfg["ks"]:
                        rng = np.random.default_rng(seed * 1000 + k + 7919 * fi)
                        rv_tr = place_mask(e[tri], k, rng, place, cnt_tr, P[g[tri]])
                        rv_te = place_mask(e[tei], k, rng, place, cnt_te, P[g[tei]])
                        cen_tr, _, _ = N2.apply_reveal(y[tri], b_tr, s_tr, e[tri], rv_tr)
                        cen_te, _, _ = N2.apply_reveal(yt, b_te, s_te, e[tei], rv_te)
                        sc = np.abs(y[tri] - cen_tr)[~rv_tr]
                        thr = C.env_tolerance_threshold(sc, e[tri][~rv_tr], A, D)
                        keep = ~rv_te; key = f"{c}|{place}|k={k}|m={m:g}{cs_tag}"
                        lo, hi = cen_te - thr, cen_te + thr
                        res[key] = per_env_metrics(yt[keep], lo[keep], hi[keep], e[tei][keep], A)
                        if cfg.get("groups"):
                            for gname, gm in (("tested", cnt_te > 0), ("new", cnt_te == 0)):
                                gm = gm & keep
                                if gm.any():
                                    res[key + f"|grp={gname}"] = per_env_metrics(yt[gm], lo[gm], hi[gm], e[tei][gm], A)
    return dict(design=design, seed=seed, fold=fi, res=res)


def cp(k, n):
    return [float(beta.ppf(0.025, k, n - k + 1)) if k > 0 else 0.0, float(beta.ppf(0.975, k + 1, n - k)) if k < n else 1.0]


def summarise(rows):
    pe = defaultdict(lambda: defaultdict(list))
    for r in rows:
        for key, dd in r["res"].items():
            for ev, p in dd.items():
                pe[key][ev].append(p)
    S = {}
    for key, dd in pe.items():
        envs = sorted(dd)
        cov = np.array([np.mean([p["coverage"] for p in dd[x]]) for x in envs])
        wid = np.array([np.mean([p["width"] for p in dd[x]]) for x in envs])
        IS = np.array([np.mean([p["interval_score"] for p in dd[x]]) for x in envs])
        k = int((cov >= 1 - A - 1e-9).sum())
        S[key] = dict(n_env=len(envs), env_guarantee_rate=k / len(envs), env_guarantee_rate_ci=cp(k, len(envs)),
                      coverage_env_mean=float(cov.mean()), coverage_env_min=float(cov.min()),
                      width_env_mean=float(wid.mean()), interval_score_env_mean=float(IS.mean()),
                      per_env_IS=dict(zip(envs, IS.tolist())), per_env_cov=dict(zip(envs, cov.tolist())))
    return S


def paired(S, a, b, field="per_env_IS"):
    envs = sorted(set(S[a][field]) & set(S[b][field]))
    dl = np.array([S[a][field][x] - S[b][field][x] for x in envs])
    w = (dl[:, None] + dl[None, :]) / 2; hl = float(np.median(w[np.triu_indices(len(dl))]))
    return dict(hodges_lehmann=hl, p=float(wilcoxon(dl).pvalue) if np.any(dl != 0) else 1.0, n=len(envs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True); ap.add_argument("--design", required=True)
    ap.add_argument("--jobs", type=int, default=3); ap.add_argument("--release", action="store_true")
    ap.add_argument("--reason", default=""); ap.add_argument("--quick", action="store_true")
    a = ap.parse_args(); OUT.mkdir(parents=True, exist_ok=True)
    locked = a.design in ("tg", "ts", "ly")
    if locked:
        if not a.release:
            raise SystemExit("locked design needs --release")
        import run_all
        run_all.log_access(f"amendment6_{a.exp}_{a.design}", a.reason)
    t = time.time()
    init_tag = "ts" if a.design == "ts" else "a"
    N2.init(init_tag)
    if a.design == "ly":
        sp, envs = N2._D["sp"], N2._D["envs"]; eix = {x: i for i, x in enumerate(envs)}
        allenv = list(sp["development_envs"]) + list(sp["locked_test_envs"])
        sp_list = [("ly", s, fi, [eix[x] for x in allenv if x[:4] != yr], [eix[x] for x in allenv if x[:4] == yr])
                   for s in range(3) for fi, yr in enumerate(sorted({x[:4] for x in allenv}))]
    else:
        sp_list = N2.splits(a.design, a.quick)
    tasks = [(a.exp,) + tuple(x) for x in sp_list]
    with ProcessPoolExecutor(a.jobs, initializer=N2.init, initargs=(init_tag,)) as ex:
        rows = list(ex.map(run_fold, tasks))
    tag = f"{a.exp}_{a.design}{'_quick' if a.quick else ''}"
    json.dump(dict(rows=rows), open(OUT / f"{tag}_raw.json", "w"), default=float)
    S = summarise(rows)
    json.dump(S, open(OUT / f"{tag}_summary.json", "w"), indent=1)
    print(f"{tag}: {len(rows)} folds in {time.time() - t:.0f}s")
    for key in sorted(S):
        v = S[key]
        print(f"  {key:34s} n={v['n_env']:3d} rate={v['env_guarantee_rate']:.2f} cov={v['coverage_env_mean']:.3f} "
              f"min={v['coverage_env_min']:.2f} w={v['width_env_mean']:7.0f} IS={v['interval_score_env_mean']:7.0f}")


if __name__ == "__main__":
    main()
