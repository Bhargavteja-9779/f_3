#!/usr/bin/env python3
"""Count folds whose tuned ridge penalty hit the edge of the grid (src/gxecp/models.py RIDGE_GRID), per experiment and
learner, from results/runs/*/*/seed_*/log.txt (fold lines carry the tuned 'params'). Writes results/grid_edge.json."""
import ast, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gxecp.models import RIDGE_GRID  # noqa: E402

LINE = re.compile(r"^fold (\d+): [\d.]+s (\{.*\})\s*$")
out = {}
for log in sorted(ROOT.glob("results/runs/*/*/seed_*/log.txt")):
    exp, seed = log.parts[-4], log.parts[-2]
    for ln in log.read_text().splitlines():
        m = LINE.match(ln)
        if not m:
            continue
        info = ast.literal_eval(m.group(2))
        a = info.get("params", {}).get("alpha")
        if a is None:
            continue
        key = f"{exp}/{info.get('learner')}/{info.get('target')}"
        r = out.setdefault(key, {"n_folds": 0, "at_max": 0, "at_min": 0, "seeds": set(), "_seen": set()})
        if (log.parent, m.group(1)) in r["_seen"]:  # a fold logged twice (re-run after a restart) counts once
            continue
        r["_seen"].add((log.parent, m.group(1))); r["n_folds"] += 1; r["seeds"].add(seed)
        r["at_max"] += a >= max(RIDGE_GRID); r["at_min"] += a <= min(RIDGE_GRID)
for r in out.values():
    r.pop("_seen"); r["seeds"] = sorted(r["seeds"]); r["share_at_max"] = round(r["at_max"] / r["n_folds"], 3)
nested = {}
for k, r in out.items():  # exp -> learner -> target, so render_manuscript paths read grid/by_run/<exp>/<learner>/<target>/...
    e, l, t = k.split("/"); nested.setdefault(e, {}).setdefault(l, {})[t] = r
json.dump({"grid": RIDGE_GRID, "by_run": nested}, open(ROOT / "results/grid_edge.json", "w"), indent=1)
for k, r in out.items():
    print(f"{k}: {r['at_max']}/{r['n_folds']} folds at max, {r['at_min']} at min")
