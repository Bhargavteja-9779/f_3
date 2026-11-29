"""Genomes to Fields (G2F) 2014-2017 maize hybrid trials, 'Improved G2F' release
(Sarzaeim, Munoz-Arriola, Jarquin; Zenodo 10.5281/zenodo.6366736, CC-BY-4.0).

Processing (label-free, fixed before any modelling):
- SNP QC on the 376 genotyped inbred parents: missing rate <= 0.20 and MAF >= 0.05; then every k-th SNP is kept
  so that ~20,000 evenly spaced SNPs remain. Missing calls imputed with the SNP mean.
- Hybrid genotype = mean of its two parents' allele-frequency codes (0, 0.5, 1).
- Phenotype: plot-mean grain yield column `Ismean.x`; records with missing yield are dropped.
- Environmental covariates (EC): Wall.csv holds 15 blocks x 79 time steps per environment. All-missing and
  constant blocks are dropped; each remaining block is averaged over four consecutive periods (~20 steps each).
"""
import numpy as np, pandas as pd
from ..utils import RAW, PROC

DIR = RAW / "g2f" / "G2F"
N_SNP_TARGET = 20000
BLOCK_LEN = 79
N_PERIODS = 4

def _read_parent_genotypes():
    with open(DIR / "X.csv") as f:
        hdr = f.readline().rstrip("\n").split(",")[1:]
        ids, rows = [], []
        for line in f:
            p = line.rstrip("\n").split(",")
            ids.append(p[0])
            rows.append(np.array([float(v) if v != "" else np.nan for v in p[1:]], dtype=np.float32))
    return ids, hdr, np.vstack(rows)

def build(force=False):
    out = PROC / "g2f.npz"
    if out.exists() and not force:
        return load()
    ids, snps, X = _read_parent_genotypes()
    miss = np.isnan(X).mean(0)
    p = np.nanmean(X, 0)
    maf = np.minimum(p, 1 - p)
    keep = np.where((miss <= 0.20) & (maf >= 0.05))[0]
    step = max(1, len(keep) // N_SNP_TARGET)
    keep = keep[::step][:N_SNP_TARGET]
    Xk = X[:, keep]
    colmean = np.nanmean(Xk, 0)
    idx = np.where(np.isnan(Xk)); Xk[idx] = np.take(colmean, idx[1])
    par = {g: i for i, g in enumerate(ids)}
    y = pd.read_csv(DIR / "YP1P2.csv")
    y = y[y["Ismean.x"].notna() & y.P1.isin(par) & y.P2.isin(par)].copy()
    y["hybrid"] = y.P1 + "/" + y.P2
    hyb = sorted(y.hybrid.unique())
    hix = {h: i for i, h in enumerate(hyb)}
    P1 = np.array([par[h.split("/")[0]] for h in hyb]); P2 = np.array([par[h.split("/")[1]] for h in hyb])
    H = ((Xk[P1] + Xk[P2]) / 2).astype(np.float32)
    # environmental covariates
    w = pd.read_csv(DIR / "Wall.csv").set_index("Experiment")
    W = w.values.reshape(len(w), -1, BLOCK_LEN)
    feats, names = [], []
    edges = np.linspace(0, BLOCK_LEN, N_PERIODS + 1).astype(int)
    for b in range(W.shape[1]):
        blk = W[:, b, :]
        if np.isnan(blk).mean() > 0.5 or np.nanstd(blk) == 0:
            continue
        for k in range(N_PERIODS):
            v = np.nanmean(blk[:, edges[k]:edges[k + 1]], 1)
            feats.append(v); names.append(f"b{b:02d}_p{k}")
    EC = np.column_stack(feats)
    EC = np.where(np.isnan(EC), np.nanmean(EC, 0), EC)
    envs = list(w.index)
    y = y[y["Env.x"].isin(envs)]
    eix = {e: i for i, e in enumerate(envs)}
    PROC.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out, H=H, EC=EC.astype(np.float32), ec_names=np.array(names), envs=np.array(envs),
                        hybrids=np.array(hyb), snps=np.array(snps)[keep],
                        g_idx=y.hybrid.map(hix).values, e_idx=y["Env.x"].map(eix).values,
                        y=y["Ismean.x"].values.astype(np.float64), year=y["Year.x"].values,
                        env_year=np.array([int(e[:4]) for e in envs]))
    return load()

def load():
    d = np.load(PROC / "g2f.npz", allow_pickle=False)
    return {k: d[k] for k in d.files}
