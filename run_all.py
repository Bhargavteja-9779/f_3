#!/usr/bin/env python3
"""Run the pre-registered experiments (resumable).

  python run_all.py --mode quick                       # minutes on CPU; development data only
  python run_all.py --mode full --experiment dev_g2f   # development experiments (validation data)
  python run_all.py --mode full --experiment release_g2f_forward --release --reason "prereg release run"

Every unit (experiment x learner x target x seed) writes results/runs/<experiment>/<config_hash>/seed_<k>/ with
config.yaml, metrics.json, predictions.csv.gz, log.txt, env.json and a DONE marker; units with DONE are skipped.
Locked test environments (G2F 2017) and the external dataset (SoyNAM) are only touched by release_* experiments,
which require --release and --reason; each access is appended to results/test_access_log.csv.
"""
import argparse, datetime, json, subprocess, sys, time, warnings
import numpy as np, pandas as pd, yaml

warnings.filterwarnings("ignore")
from gxecp import __version__
from gxecp.data import g2f, soynam
from gxecp.features import GenotypePCs
from gxecp.pipeline import run_split
from gxecp.pipeline_reveal import run_split_reveal
from gxecp.pipeline_lmmbase import run_split_lmmbase
from gxecp.utils import ROOT, SPLITS, config_hash, env_info, seed_everything

RUNS = ROOT / "results" / "runs"
ACCESS_LOG = ROOT / "results" / "test_access_log.csv"
ALPHA, DELTA = 0.10, 0.10

EXPERIMENTS = {
    # development: random untested environments within 2014-2016 (5-fold, environment-grouped)
    "dev_g2f": dict(dataset="g2f", design="dev_folds", seeds=list(range(5)),
                    units=[("rn_ridge", "absolute"), ("rn_ridge", "centred"), ("main_ridge", "absolute"),
                           ("lgbm", "absolute")], release=False),
    # locked test: forward in time, train 2014-2016 -> test 2017
    "release_g2f_forward": dict(dataset="g2f", design="forward", seeds=list(range(10)),
                                units=[("rn_ridge", "absolute"), ("rn_ridge", "centred"), ("main_ridge", "absolute"),
                                       ("lgbm", "absolute")], release=True),
    # external: SoyNAM leave-one-environment-out (CV0)
    "release_soynam_loeo": dict(dataset="soynam", design="loeo", seeds=list(range(5)),
                                units=[("rn_ridge", "absolute"), ("rn_ridge", "centred"), ("main_ridge", "absolute")],
                                release=True),
    # Amendment 1: check-informed intervals (k revealed entries per new trial)
    "dev_g2f_reveal": dict(dataset="g2f", design="dev_folds", seeds=list(range(5)), units=[("rn_ridge", "absolute")],
                           release=False, reveal=True),
    "release_g2f_forward_reveal": dict(dataset="g2f", design="forward", seeds=list(range(10)),
                                       units=[("rn_ridge", "absolute")], release=True, reveal=True),
    "release_soynam_loeo_reveal": dict(dataset="soynam", design="loeo", seeds=list(range(5)),
                                       units=[("rn_ridge", "absolute")], release=True, reveal=True),
    # Amendment 2: environment-level calibration around the LMM point predictor (same centre as LMM-SEP)
    "dev_g2f_lmmbase": dict(dataset="g2f", design="dev_folds", seeds=list(range(5)), units=[("lmm", "absolute")],
                            release=False, lmmbase=True),
    "release_g2f_forward_lmmbase": dict(dataset="g2f", design="forward", seeds=list(range(10)),
                                        units=[("lmm", "absolute")], release=True, lmmbase=True),
    "release_soynam_loeo_lmmbase": dict(dataset="soynam", design="loeo", seeds=list(range(5)),
                                        units=[("lmm", "absolute")], release=True, lmmbase=True),
    # POST HOC (Deviation D4, after R0-R13 review): predictor-free reference = training grand mean with the same
    # interval methods. Disclosed as post hoc; not used for any method decision.
    "release_g2f_forward_null": dict(dataset="g2f", design="forward", seeds=list(range(10)),
                                     units=[("null", "absolute")], release=True),
    "release_soynam_loeo_null": dict(dataset="soynam", design="loeo", seeds=list(range(5)),
                                     units=[("null", "absolute")], release=True),
    # POST HOC (Amendment 4, after reviews R0-R13): E16 GBLUP, E17 LMM-SEP-het (in every new run_split),
    # E18 SoyNAM forward split, E20 check-based reveal. Disclosed as post hoc; no method decision uses them.
    "posthoc_g2f_forward_gblup": dict(dataset="g2f", design="forward", seeds=list(range(10)),
                                      units=[("gblup", "absolute"), ("gblup", "centred")], release=True),
    "posthoc_soynam_loeo_gblup": dict(dataset="soynam", design="loeo", seeds=list(range(5)),
                                      units=[("gblup", "absolute"), ("gblup", "centred")], release=True),
    "posthoc_soynam_forward": dict(dataset="soynam", design="soy_forward", seeds=list(range(5)),
                                   units=[("rn_ridge", "absolute"), ("gblup", "absolute"), ("null", "absolute")],
                                   release=True),
    "posthoc_g2f_forward_reveal_checks": dict(dataset="g2f", design="forward", seeds=list(range(10)),
                                              units=[("rn_ridge", "absolute")], release=True, reveal=True,
                                              reveal_mode="checks"),
    "posthoc_soynam_loeo_reveal_checks": dict(dataset="soynam", design="loeo", seeds=[0, 1],
                                              units=[("rn_ridge", "absolute")], release=True, reveal=True,
                                              reveal_mode="checks"),
    # POST HOC (Deviation D5, after review R05): leave-one-year-out over 2014-2017 (2017 as training for other years)
    "posthoc_g2f_loyo": dict(dataset="g2f", design="loyo", seeds=list(range(5)),
                             units=[("rn_ridge", "absolute"), ("null", "absolute")], release=True),
}


def git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
    except Exception:
        return "unknown"


def log_access(experiment, reason):
    ACCESS_LOG.parent.mkdir(parents=True, exist_ok=True)
    new = not ACCESS_LOG.exists()
    with open(ACCESS_LOG, "a") as f:
        if new:
            f.write("timestamp_utc,commit,method_version,experiment,reason\n")
        f.write(f"{datetime.datetime.now(datetime.UTC).isoformat()},{git_commit()},{__version__},{experiment},"
                f"\"{reason}\"\n")


def load(dataset):
    d = g2f.load() if dataset == "g2f" else soynam.load()
    sp = json.load(open(SPLITS / f"{dataset}_splits.json"))
    envs = list(d["envs"])
    if dataset == "g2f":
        groups = sorted(set(sp["site_year_groups"].values()))
        gi = {g: i for i, g in enumerate(groups)}
        env_group = np.array([gi[sp["site_year_groups"][e]] for e in envs])
    else:
        env_group = np.arange(len(envs))
    gpc = GenotypePCs(100).fit(d["H"]).scores_
    # E16 GBLUP kernel: marker PCs of all genotypes, up to 1000 (G2F: full rank; SoyNAM: share of variance logged)
    gfull = GenotypePCs(1000).fit(d["H"])
    from gxecp import models as _M
    _M.set_genomic(gfull.scores_); _M.GENO_VAR_EXPLAINED = float(gfull.var_ratio_.sum())
    return d, sp, envs, env_group, gpc


def splits_for(design, sp, envs, seed, quick=False):
    eix = {e: i for i, e in enumerate(envs)}
    if design == "dev_folds":
        folds = sp["dev_random_env_folds"][str(seed)]
        out = []
        for f in folds[: 1 if quick else len(folds)]:
            test = [eix[e] for e in f]; train = [eix[e] for e in sp["development_envs"] if e not in f]
            out.append((train, test))
        return out
    if design == "forward":
        return [([eix[e] for e in sp["development_envs"]], [eix[e] for e in sp["locked_test_envs"]])]
    if design == "loeo":
        return [([eix[x] for x in sp["loeo"] if x != e], [eix[e]]) for e in sp["loeo"]]
    if design == "soy_forward":  # pre-defined SoyNAM forward split (data/splits/soynam_splits.json), unreported before
        return [([eix[e] for e in sp["forward_train_envs"]], [eix[e] for e in sp["forward_test_envs"]])]
    if design == "loyo":  # post hoc D5: leave one year out over all G2F years (environment names start with the year)
        allenv = list(sp["development_envs"]) + list(sp["locked_test_envs"])
        years = sorted({e[:4] for e in allenv})
        return [([eix[e] for e in allenv if e[:4] != yr], [eix[e] for e in allenv if e[:4] == yr]) for yr in years]
    raise ValueError(design)


def run_unit(exp, cfg, d, sp, envs, env_group, gpc, learner, target, seed, quick):
    conf = dict(experiment=exp, dataset=cfg["dataset"], design=cfg["design"], learner=learner, target=target,
                alpha=ALPHA, delta=DELTA, quick=quick, version=__version__)
    h = config_hash(conf)
    out_dir = RUNS / exp / h / f"seed_{seed}"
    if (out_dir / "DONE").exists():
        print(f"skip {out_dir.relative_to(ROOT)} (DONE)"); return
    out_dir.mkdir(parents=True, exist_ok=True)
    yaml.safe_dump(dict(conf, seed=seed, config_hash=h), open(out_dir / "config.yaml", "w"))
    seed_everything(seed)
    logf = open(out_dir / "log.txt", "a")
    folds, preds = [], []
    t0 = time.time()
    for k, (train, test) in enumerate(splits_for(cfg["design"], sp, envs, seed, quick)):
        ck, ckp = out_dir / f"fold_{k}.json", out_dir / f"fold_{k}_pred.csv.gz"
        if ck.exists():  # fold-level checkpoint (resume within a long unit)
            folds.append(json.load(open(ck)))
            if ckp.exists():
                preds.append(pd.read_csv(ckp))
            print(f"fold {k}: resumed from checkpoint"); continue
        t = time.time()
        if cfg.get("lmmbase"):
            o = run_split_lmmbase(d, gpc, np.array(train), np.array(test), seed, alpha=ALPHA, delta=DELTA,
                                  env_group=env_group)
        elif cfg.get("reveal"):
            o = run_split_reveal(d, gpc, np.array(train), np.array(test), learner, seed, alpha=ALPHA, delta=DELTA,
                                 target=target, env_group=env_group, reveal_mode=cfg.get("reveal_mode", "random"))
        else:
            o = run_split(d, gpc, np.array(train), np.array(test), learner, seed, alpha=ALPHA, delta=DELTA,
                          target=target, env_group=env_group)
            p = pd.DataFrame(o.pop("predictions")); p["fold"] = k; preds.append(p)
            p.to_csv(ckp, index=False, float_format="%.4f")
        o["fold"] = k; o["test_envs"] = [envs[i] for i in test]
        json.dump(o, open(ck, "w"), default=float); folds.append(json.load(open(ck)))
        msg = f"fold {k}: {time.time() - t:.1f}s {o['info']}"
        print(msg); logf.write(msg + "\n"); logf.flush()
    json.dump({"config": conf, "seed": seed, "folds": folds, "seconds": time.time() - t0},
              open(out_dir / "metrics.json", "w"), default=float)
    if preds:
        pd.concat(preds).to_csv(out_dir / "predictions.csv.gz", index=False, float_format="%.4f")
    else:  # reveal / lmmbase runs store per-environment metrics only
        pd.DataFrame({"note": ["per-environment metrics in metrics.json"]}).to_csv(out_dir / "predictions.csv.gz", index=False)
    json.dump(env_info(), open(out_dir / "env.json", "w"))
    (out_dir / "DONE").write_text(datetime.datetime.now(datetime.UTC).isoformat())
    for f in list(out_dir.glob("fold_*.json")) + list(out_dir.glob("fold_*_pred.csv.gz")):
        f.unlink()
    print(f"DONE {out_dir.relative_to(ROOT)} in {time.time() - t0:.0f}s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["quick", "full"], default="quick")
    ap.add_argument("--experiment", default=None)
    ap.add_argument("--release", action="store_true")
    ap.add_argument("--reason", default="")
    ap.add_argument("--learner", default=None)
    ap.add_argument("--target", default=None)
    ap.add_argument("--seeds", default=None, help="comma list subset of pre-registered seeds")
    ap.add_argument("--resume", action="store_true", default=True)
    a = ap.parse_args()
    if a.mode == "quick":
        exp, cfg = "quick_dev_g2f", dict(EXPERIMENTS["dev_g2f"], seeds=[0])
        d, sp, envs, eg, gpc = load("g2f")
        for learner, target in [("rn_ridge", "absolute"), ("lgbm", "absolute"), ("main_ridge", "centred"), ("null", "absolute"), ("gblup", "absolute")]:
            run_unit(exp, cfg, d, sp, envs, eg, gpc, learner, target, 0, quick=True)
        for name in ("dev_g2f_reveal", "dev_g2f_lmmbase"):  # Amendments 1-2 code paths
            run_unit(f"quick_{name}", dict(EXPERIMENTS[name], seeds=[0]), d, sp, envs, eg, gpc,
                     *EXPERIMENTS[name]["units"][0], 0, quick=True)
        return
    names = [a.experiment] if a.experiment else [k for k, v in EXPERIMENTS.items() if not v["release"]]
    for exp in names:
        cfg = EXPERIMENTS[exp]
        if cfg["release"]:
            if not a.release or not a.reason:
                sys.exit(f"{exp} touches locked test/external data: requires --release and --reason")
            log_access(exp, a.reason)
        d, sp, envs, eg, gpc = load(cfg["dataset"])
        seeds = [int(s) for s in a.seeds.split(",")] if a.seeds else cfg["seeds"]
        assert set(seeds) <= set(cfg["seeds"]), "seeds must be pre-registered"
        for learner, target in cfg["units"]:
            if (a.learner and learner != a.learner) or (a.target and target != a.target):
                continue
            for s in seeds:
                run_unit(exp, cfg, d, sp, envs, eg, gpc, learner, target, s, quick=False)


if __name__ == "__main__":
    main()
