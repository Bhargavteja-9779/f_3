#!/usr/bin/env python3
"""Create the pre-registered split files (environment IDs) in data/splits/. Label-free: uses only
environment names/years. Run once; files are committed and never regenerated after prereg-v1."""
import json
import numpy as np
from gxecp.data import g2f, soynam
from gxecp.utils import SPLITS

SEEDS = list(range(10))
N_FOLDS = 5

def main():
    SPLITS.mkdir(parents=True, exist_ok=True)
    d = g2f.load(); envs = d["envs"].tolist(); yr = d["env_year"]
    dev = [e for e, y in zip(envs, yr) if y <= 2016]; test = [e for e, y in zip(envs, yr) if y == 2017]
    # trials sharing a site-year (identical weather covariates) form one group and stay in the same fold
    ec = np.round(d["EC"], 4); key = {}
    for e, r in zip(envs, ec): key.setdefault(r.tobytes(), []).append(e)
    group_of = {e: min(v) for v in key.values() for e in v}
    groups = sorted({group_of[e] for e in dev})
    folds = {}
    for s in SEEDS:
        rng = np.random.default_rng(1000 + s); perm = rng.permutation(groups)
        folds[str(s)] = [sorted(e for e in dev if group_of[e] in set(perm[k::N_FOLDS].tolist())) for k in range(N_FOLDS)]
    json.dump({"dataset": "g2f", "development_envs": sorted(dev), "locked_test_envs": sorted(test),
               "dev_random_env_folds": folds, "site_year_groups": {e: group_of[e] for e in envs},
               "note": "locked_test_envs (all 2017 trials) are evaluated only in --release runs"},
              open(SPLITS / "g2f_splits.json", "w"), indent=1)
    s = soynam.load(); senv = s["envs"].tolist(); syr = s["env_year"]
    json.dump({"dataset": "soynam", "external_envs": sorted(senv),
               "loeo": sorted(senv),
               "forward_train_envs": sorted([e for e, y in zip(senv, syr) if y <= 2012]),
               "forward_test_envs": sorted([e for e, y in zip(senv, syr) if y == 2013]),
               "note": "external dataset: never used for any development decision; evaluated only in --release runs"},
              open(SPLITS / "soynam_splits.json", "w"), indent=1)
    print(len(dev), len(test), len(senv))

if __name__ == "__main__":
    main()
