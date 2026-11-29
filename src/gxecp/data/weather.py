"""NASA POWER daily weather (https://power.larc.nasa.gov, public domain) for SoyNAM environments.

Exact SoyNAM plot coordinates are not published; each location code is mapped to the main agricultural research
farm of the cooperating state university (documented approximation, see data/DATASETS.md). POWER data are on a
0.5 x 0.625 degree grid, so sub-grid location error has limited effect on seasonal aggregates.
"""
import json, time, urllib.request
import numpy as np, pandas as pd
from ..utils import ROOT

SITES = {  # code: (lat, lon, assumed site)
    "IA": (42.01, -93.77, "Iowa State Univ. Agronomy Farm, Boone Co., IA"),
    "IL": (40.06, -88.23, "Univ. of Illinois Crop Sciences Research Farm, Urbana, IL"),
    "IN": (40.47, -86.99, "Purdue ACRE, West Lafayette, IN"),
    "KS": (39.21, -96.59, "Kansas State Agronomy North Farm, Manhattan, KS"),
    "MI": (42.67, -84.49, "Michigan State Agronomy Farm, East Lansing, MI"),
    "MO": (38.90, -92.28, "Univ. of Missouri Bradford Farm, Columbia, MO"),
    "NE": (40.85, -96.61, "Univ. of Nebraska Havelock Farm, Lincoln, NE"),
    "OHmc": (41.03, -83.24, "OSU North Central Agricultural Research Station area, OH (assumed for 'mc')"),
    "OHmi": (40.78, -81.93, "OSU OARDC Wooster, OH (assumed for 'mi')"),
}
PARAMS = ["T2M", "T2M_MAX", "T2M_MIN", "T2MDEW", "RH2M", "PRECTOTCORR", "ALLSKY_SFC_SW_DWN", "WS2M"]
CACHE = ROOT / "data" / "derived" / "soynam_power_daily.csv"
SEASON_DAYS = 120
N_PERIODS = 4

def fetch_daily(loc, year):
    lat, lon, _ = SITES[loc]
    url = ("https://power.larc.nasa.gov/api/temporal/daily/point?parameters=" + ",".join(PARAMS) +
           f"&community=AG&longitude={lon}&latitude={lat}&start={year}0401&end={year}1031&format=JSON")
    for t in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                js = json.load(r)
            break
        except Exception:
            time.sleep(5 * (t + 1))
    else:
        raise RuntimeError(f"POWER unreachable for {loc} {year}")
    par = js["properties"]["parameter"]
    df = pd.DataFrame({k: pd.Series(v) for k, v in par.items()})
    df.index = pd.to_datetime(df.index, format="%Y%m%d"); df = df.replace(-999.0, np.nan)
    df["loc"], df["year"] = loc, year
    return df

def daily_table(envs):
    if CACHE.exists():
        return pd.read_csv(CACHE, parse_dates=["date"])
    frames = []
    for e in envs:
        loc, yr = e.rsplit("_", 1)
        frames.append(fetch_daily(loc, int(yr)).rename_axis("date").reset_index())
    out = pd.concat(frames); CACHE.parent.mkdir(parents=True, exist_ok=True); out.to_csv(CACHE, index=False)
    return out

def seasonal_ec(envs, planting_mmdd):
    """planting_mmdd: dict env -> SoyNAM planting code (501 = May 1; values > 531 run into June)."""
    daily = daily_table(envs)
    rows, names = [], None
    for e in envs:
        loc, yr = e.rsplit("_", 1); yr = int(yr)
        md = int(planting_mmdd[e])  # SoyNAM code: 501 = May 1, 532 = May 32 = June 1 (offset from May 1)
        start = pd.Timestamp(year=yr, month=5, day=1) + pd.Timedelta(days=md - 501)
        d = daily[(daily["loc"] == loc) & (daily["year"] == yr) & (daily.date >= start)].sort_values("date")
        d = d.head(SEASON_DAYS)
        edges = np.linspace(0, SEASON_DAYS, N_PERIODS + 1).astype(int)
        v, nm = [], []
        for p in PARAMS:
            for k in range(N_PERIODS):
                seg = d[p].values[edges[k]:edges[k + 1]]
                v.append(np.nansum(seg) if p == "PRECTOTCORR" else np.nanmean(seg)); nm.append(f"{p}_p{k}")
        rows.append(v); names = nm
    return np.array(rows, dtype=np.float32), names
