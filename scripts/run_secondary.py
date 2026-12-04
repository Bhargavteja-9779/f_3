#!/usr/bin/env python3
"""Pre-registered secondary analyses (resumable; one JSON per unit in results/secondary/).
  python scripts/run_secondary.py calsize                       # E4 (development)
  python scripts/run_secondary.py permec_dev                    # E6 on E1 design (development)
  python scripts/run_secondary.py sens_g2f --release --reason R # E5 + E6 + E7(G2F) + E8 on the locked G2F test
  python scripts/run_secondary.py sens_soynam --release --reason R   # E5 + E6 + E8 on SoyNAM LOEO
  python scripts/run_secondary.py cv00_soynam --release --reason R   # E7 SoyNAM new env x new family group
"""
import argparse, json, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from run_all import load, splits_for, log_access
from gxecp.analyses import core_pieces, intervals, evaluate
from gxecp.utils import ROOT

OUT = ROOT / "results" / "secondary"
ALPHAS, DELTAS = [0.05, 0.10, 0.20], [0.05, 0.10, 0.20]


def done(path):
    return path.exists()


def dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True); json.dump(obj, open(path, "w"), default=float)
    print("wrote", path.relative_to(ROOT))


def decision(p, iv):
    """E8: per environment, share of entries whose lower bound exceeds the environment's median prediction, and the
    share of those whose observed yield exceeds the environment's observed median (precision of 'safe' selection)."""
    out = {}
    for n, (lo, _) in iv.items():
        sel, prec = [], []
        for e in np.unique(p["ete"]):
            m = p["ete"] == e
            s = lo[m] > np.median(p["yhat"][m]); sel.append(s.mean())
            if s.any():
                prec.append(np.mean(p["yte"][m][s] > np.median(p["yte"][m])))
        out[n] = dict(selected_share=float(np.mean(sel)), precision=float(np.mean(prec)) if prec else None,
                      n_env_with_selection=len(prec))
    return out


def calsize(seeds=range(5)):
    d, sp, envs, eg, gpc = load("g2f")
    for s in seeds:
        for fi, (train, test) in enumerate(splits_for("dev_folds", sp, envs, s)):
            groups = np.unique(eg[train])
            for n in [10, 20, 30, 40, len(groups)]:
                f = OUT / "calsize" / f"seed{s}_fold{fi}_n{n}.json"
                if done(f):
                    continue
                rng = np.random.default_rng(10_000 + 100 * s + fi)
                keep = set(rng.choice(groups, min(n, len(groups)), replace=False))
                tr = np.array([e for e in train if eg[e] in keep])
                p = core_pieces(d, gpc, tr, np.array(test), "rn_ridge", s, env_group=eg, with_lmm=True)
                res = evaluate(p, intervals(p, 0.1, 0.1), 0.1)
                dump(f, {"seed": s, "fold": fi, "n_groups": n, "n_train_env": int(len(tr)),
                         "results": {k: v["summary"] for k, v in res.items()}})


def permec_dev(seeds=range(5)):
    d, sp, envs, eg, gpc = load("g2f")
    for s in seeds:
        for fi, (train, test) in enumerate(splits_for("dev_folds", sp, envs, s)):
            f = OUT / "permec_dev" / f"seed{s}_fold{fi}.json"
            if done(f):
                continue
            p = core_pieces(d, gpc, np.array(train), np.array(test), "rn_ridge", s, env_group=eg, with_lmm=False)
            perm = np.random.default_rng(20_000 + s).permutation(len(envs))
            iv = intervals(p, 0.1, 0.1, permute_ec=perm)
            dump(f, {"seed": s, "fold": fi, "results": {k: v for k, v in evaluate(p, iv, 0.1).items()}})


def sens(dataset, design, seeds=range(5)):
    d, sp, envs, eg, gpc = load(dataset)
    for s in seeds:
        for fi, (train, test) in enumerate(splits_for(design, sp, envs, s)):
            f = OUT / f"sens_{dataset}" / f"seed{s}_fold{fi}.json"
            if done(f):
                continue
            p = core_pieces(d, gpc, np.array(train), np.array(test), "rn_ridge", s, env_group=eg, with_lmm=True)
            grid = {}
            for a in ALPHAS:
                for dl in DELTAS:
                    grid[f"a{a}_d{dl}"] = {k: v["summary"] for k, v in evaluate(p, intervals(p, a, dl), a).items()}
            perm = np.random.default_rng(20_000 + s).permutation(len(envs))
            iv = intervals(p, 0.1, 0.1, permute_ec=perm)
            permres = evaluate(p, iv, 0.1)
            res = {"seed": s, "fold": fi, "test_envs": [envs[i] for i in test], "grid": grid,
                   "permec": {k: v for k, v in permres.items()}, "decision": decision(p, iv)}
            if dataset == "g2f":  # E7: hybrids never observed in training environments
                e_all, g_all = d["e_idx"], d["g_idx"]
                seen = set(np.unique(g_all[np.isin(e_all, train)]))
                new = np.array([g not in seen for g in p["g_te"]])
                res["cv00_n_plots"] = int(new.sum())
                res["cv00"] = {k: v["summary"] for k, v in evaluate(p, iv, 0.1, mask=new).items()} if new.sum() else {}
            dump(f, res)


def cv00_soynam(seeds=range(5), n_groups=5):
    d, sp, envs, eg, gpc = load("soynam")
    fams = np.array(sorted(set(d["family"])))
    for s in seeds:
        rng = np.random.default_rng(30_000 + s); perm = rng.permutation(fams)
        groups = [set(perm[i::n_groups]) for i in range(n_groups)]
        for fi, (train, test) in enumerate(splits_for("loeo", sp, envs, s)):
            for gi, G in enumerate(groups):
                f = OUT / "cv00_soynam" / f"seed{s}_env{fi}_grp{gi}.json"
                if done(f):
                    continue
                famrow = d["family"][d["g_idx"]]
                keep = ~(np.isin(d["e_idx"], test) & ~np.isin(famrow, list(G)))  # test env: only group's families
                keep &= ~(np.isin(d["e_idx"], train) & np.isin(famrow, list(G)))  # training: group's families removed
                dd = dict(d); dd.update(e_idx=d["e_idx"][keep], g_idx=d["g_idx"][keep], y=d["y"][keep])
                p = core_pieces(dd, gpc, np.array(train), np.array(test), "rn_ridge", s, with_lmm=True)
                dump(f, {"seed": s, "env": envs[test[0]], "family_group": sorted(G),
                         "results": {k: v["summary"] for k, v in evaluate(p, intervals(p, 0.1, 0.1), 0.1).items()}})


def shift_dev(seeds=range(5), ms=(0.0, 0.5, 1.0, 2.0)):
    """E15 (Amendment 3): common additive shift of test-environment yields, development folds only."""
    from gxecp.pipeline_reveal import run_split_reveal
    d, sp, envs, eg, gpc = load("g2f")
    for s in seeds:
        for fi, (train, test) in enumerate(splits_for("dev_folds", sp, envs, s)):
            f = OUT / "shift_dev" / f"seed{s}_fold{fi}.json"
            if done(f):
                continue
            r = run_split_reveal(d, gpc, np.array(train), np.array(test), "rn_ridge", s, ks=(5,), env_group=eg, shifts=list(ms))
            dump(f, {"seed": s, "fold": fi, "s2ENV": r["info"]["s2ENV"],
                     "results": {m: {n: v["summary"] for n, v in r["by_shift"][m]["5"].items()} for m in r["by_shift"]}})


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("analysis")
    ap.add_argument("--release", action="store_true"); ap.add_argument("--reason", default="")
    ap.add_argument("--seeds", default=None)
    a = ap.parse_args()
    seeds = [int(x) for x in a.seeds.split(",")] if a.seeds else range(5)
    if a.analysis in ("sens_g2f", "sens_soynam", "cv00_soynam"):
        if not (a.release and a.reason):
            sys.exit("touches locked test/external data: requires --release and --reason")
        log_access(f"secondary_{a.analysis}", a.reason)
    {"calsize": lambda: calsize(seeds), "permec_dev": lambda: permec_dev(seeds),
     "sens_g2f": lambda: sens("g2f", "forward", seeds), "sens_soynam": lambda: sens("soynam", "loeo", seeds),
     "cv00_soynam": lambda: cv00_soynam(seeds), "shift_dev": lambda: shift_dev(seeds)}[a.analysis]()


if __name__ == "__main__":
    main()
