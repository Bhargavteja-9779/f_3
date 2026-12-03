#!/usr/bin/env python3
"""Write results/data_summary.json: dataset descriptors, hardware and test-access counts used in the manuscript."""
import json, csv, sys
from collections import Counter
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def main():
    out = {"data": {}, "env": {}, "access": {}}
    g = np.load(ROOT / "data/processed/g2f.npz")
    per_env = Counter(g["e_idx"].tolist())
    yrs = Counter(int(y) for y in g["env_year"])
    sp = json.load(open(ROOT / "data/splits/g2f_splits.json"))
    test = [e for e in sp.get("test_envs", sp.get("locked_test_envs", []))]
    dev = sp["development_envs"]
    site = lambda e: e.split("_", 1)[1][:3]  # location code without trial number (e.g. IAH)
    site_full = lambda e: e.split("_", 1)[1]
    out["data"]["g2f"] = dict(
        n_records=int(len(g["y"])), n_hybrids=int(len(g["hybrids"])), n_env=int(len(g["envs"])),
        env_per_year="; ".join(f"{n} in {y}" for y, n in sorted(yrs.items())),
        min_per_env=int(min(per_env.values())), max_per_env=int(max(per_env.values())),
        n_snp=int(g["H"].shape[1]), n_ec=int(g["EC"].shape[1]), n_test_env=len(test), n_dev_env=len(dev),
        test_sites_seen=int(sum(site_full(e) in {site_full(d) for d in dev} for e in test)))
    s = np.load(ROOT / "data/processed/soynam.npz")
    out["data"]["soynam"] = dict(n_records=int(len(s["y"])), n_lines=int(len(s["hybrids"])),
                                 n_env=int(len(s["envs"])), n_snp=int(s["H"].shape[1]), n_ec=int(s["EC"].shape[1]),
                                 n_families=int(len(set(s["family"].tolist()))))
    # SD of yield across test plots (absolute and environment-centred), for the pre-registered width rule (Section 8)
    def ysd(y, e):
        yc = y - np.bincount(e, y)[e] / np.bincount(e)[e]
        sa, sc = float(np.std(y, ddof=1)), float(np.std(yc, ddof=1))
        return dict(absolute=sa, centred=sc, width_rule_absolute=2 * sa, width_rule_centred=2 * sc)
    gm = np.isin(np.asarray(g["envs"])[g["e_idx"]], test)
    out["data"]["g2f"]["yield_sd_test"] = ysd(g["y"][gm].astype(float), np.unique(g["e_idx"][gm], return_inverse=True)[1])
    out["data"]["soynam"]["yield_sd_test"] = ysd(s["y"].astype(float), np.unique(s["e_idx"], return_inverse=True)[1])
    envj = sorted((ROOT / "results/runs").glob("*/*/seed_*/env.json"))
    if envj:
        e = json.load(open(envj[0])); out["env"] = dict(cpu=e["cpu_count"], ram=round(e["ram_gb"]))
    rows = list(csv.DictReader(open(ROOT / "results/test_access_log.csv")))
    out["access"] = dict(n_access_log_rows=len(rows), by_experiment=dict(Counter(r["experiment"] for r in rows)))
    json.dump(out, open(ROOT / "results/data_summary.json", "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
