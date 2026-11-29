"""SoyNAM soybean nested association mapping panel (R package SoyNAM 1.6.1, CRAN; quality-assured 'soybase'
objects). 40 bi-parental families sharing IA3023; 4,312 QA SNPs; yield (kg/ha) in 19 location-years 2011-2013.

Processing (label-free, fixed before modelling):
- Markers: drop SNPs with missing rate > 0.50 or MAF < 0.05; impute missing calls with the family mean
  (bi-parental families), falling back to the SNP mean;
  code 0/1/2 -> 0, 0.5, 1 to match the G2F scale.
- Phenotype: yield; duplicated (strain, environment) records averaged; lines without genotypes dropped.
- EC: NASA POWER daily weather from the environment's median planting date (missing -> overall median) for 120 days,
  averaged (precipitation summed) over four 30-day periods.
"""
import numpy as np, pandas as pd, pyreadr
from ..utils import RAW, PROC
from . import weather

def build(force=False):
    out = PROC / "soynam.npz"
    if out.exists() and not force:
        return load()
    r = pyreadr.read_r(str(RAW / "cran" / "SoyNAM" / "data" / "soybase.RData"))
    g = r["gen.qa"]; d = r["data.line.qa"]
    G = g.values.astype(np.float32)
    miss = np.isnan(G).mean(0); p = np.nanmean(G, 0) / 2; maf = np.minimum(p, 1 - p)
    keep = (miss <= 0.50) & (maf >= 0.05)
    G = G[:, keep] / 2.0
    # family-wise mean imputation (bi-parental families), then global mean as fallback
    fam_of = r["data.line.qa"].groupby("strain", observed=True).family.first()
    fams = np.array([str(fam_of.get(s, "NA")) for s in g.index])
    for f in np.unique(fams):
        rows = np.where(fams == f)[0]
        sub = G[rows]; fm = np.nanmean(sub, 0) if len(rows) > 1 else np.full(sub.shape[1], np.nan)
        ii = np.where(np.isnan(sub)); sub[ii] = np.take(fm, ii[1]); G[rows] = sub
    cm = np.nanmean(G, 0); idx = np.where(np.isnan(G)); G[idx] = np.take(cm, idx[1])
    d = d[d["yield"].notna() & d.strain.isin(g.index)].copy()
    d["strain"] = d.strain.astype(str); d["environ"] = d.environ.astype(str)
    d = d.groupby(["strain", "environ"], as_index=False).agg(y=("yield", "mean"), family=("family", "first"))
    lines = sorted(d.strain.unique()); gi = {s: i for i, s in enumerate(g.index)}
    G = G[[gi[s] for s in lines]]
    lix = {s: i for i, s in enumerate(lines)}
    envs = sorted(d.environ.unique()); eix = {e: i for i, e in enumerate(envs)}
    raw = r["data.line.qa"]
    pl = pd.to_numeric(raw.planting, errors="coerce").groupby(raw.environ).median()
    med = float(np.nanmedian(pl.values))
    planting = {e: (pl.get(e) if pd.notna(pl.get(e)) else med) for e in envs}
    planting = {e: int(round(v)) for e, v in planting.items()}
    EC, names = weather.seasonal_ec(envs, planting)
    fam = np.array([str(x) for x in d.groupby("strain").family.first().reindex(lines).values], dtype=str)
    PROC.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out, H=G.astype(np.float32), EC=EC, ec_names=np.array(names), envs=np.array(envs),
                        hybrids=np.array(lines), family=fam, g_idx=d.strain.map(lix).values.astype(np.int64),
                        e_idx=d.environ.map(eix).values.astype(np.int64), y=d.y.values.astype(np.float64),
                        env_year=np.array([int(e.rsplit("_", 1)[1]) for e in envs]),
                        planting=np.array([planting[e] for e in envs]))
    return load()

def load():
    d = np.load(PROC / "soynam.npz", allow_pickle=False)
    return {k: d[k] for k in d.files}
