#!/usr/bin/env python3
"""Fill {{namespace/path/...|fmt}} placeholders in manuscript/source/*.md from machine-generated results files (Part I.3).
Namespaces: data, env, access (results/data_summary.json); metrics (results/metrics.json); stats
(results/statistics.json, path exp/learner/target/family/A~B/field); point (results/point_summary.json); diag (results/diagnostics/enviromic_diag.json); dist (results/distance_analysis.json); sec (results/secondary_summary.json); supp (fixed
supplement numbering in manuscript/supp_numbering.json); grid (results/grid_edge.json, scripts/grid_edge.py);
n2 (results/novelty2: dev_a, dev_b, tg = dev_tg_summary, ts = dev_ts_summary); n3 (results/novelty3/<x>_<design>_summary.json
as n3/<x>_<design>/...); sim (results/simulation/x7.json plus derived ranges over cells, sim/range/<method>/<shift0|shift2|all>/
<rate|width>_<min|max>); sim2 (same for results/simulation/x7_lmmtol.json, post hoc C2-7); seedr (results/per_seed_rates.json,
scripts/per_seed_rates.py: per-seed rates, seedr/<exp>/<learner>/<target>/<method>/<mean|min|max>); lmmtol
(results/posthoc_lmm_tol.json, scripts/posthoc_lmm_tol.py). In n2/n3 keys, '|' is written ':' (e.g. n3/x1_tg/C3:random:k=5:m=0/env_guarantee_rate). The access
namespace is counted live from results/test_access_log.csv. Writes manuscript/build/manuscript.md and a sidecar
manuscript/build/rendered_values.json (every substituted string with its source path) used by check_numbers.py.
Fails on any unresolved placeholder, except placeholders that point to an experiment in PENDING (runs still in progress):
these render as "[pending]" followed by a TODO comment (so build_docx.py builds only with --draft) and are listed in
manuscript/build/pending.json."""
import csv, json, re, sys
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PH = re.compile(r"\{\{([^}|]+)(?:\|([^}]+))?\}\}")
PENDING = ("posthoc_soynam_loeo_gblup", "posthoc_soynam_loeo_reveal_checks", "posthoc_soynam_forward")  # SoyNAM runs in progress


def colon_keys(d):
    if isinstance(d, dict):
        return {str(k).replace("|", ":"): colon_keys(v) for k, v in d.items()}
    return [colon_keys(x) for x in d] if isinstance(d, list) else d


def sim_ns(x7):
    """x7 results plus min/max of rate and width over cells, by shift (cell tuple: tau, shift, sGE2, n_train)."""
    rng = {}
    for cell, meths in x7["results"].items():
        shift = float(cell.strip("()").split(",")[1])
        for m, v in meths.items():
            for grp in (f"shift{shift:g}", "all"):
                r = rng.setdefault(m, {}).setdefault(grp, {})
                for f in ("rate", "width", "coverage"):
                    r[f"{f}_min"] = min(r.get(f"{f}_min", float("inf")), v[f]); r[f"{f}_max"] = max(r.get(f"{f}_max", -float("inf")), v[f])
    return dict(x7, range=rng, n_cells=len(x7["results"]), reps=next(iter(next(iter(x7["results"].values())).values()))["reps"])


def sources():
    ds = json.load(open(ROOT / "results/data_summary.json"))
    ns = {"data": ds["data"], "env": ds["env"], "access": ds["access"],
          "metrics": json.load(open(ROOT / "results/metrics.json")),
          "stats": json.load(open(ROOT / "results/statistics.json"))}
    for name, f in [("sec", "results/secondary_summary.json"), ("point", "results/point_summary.json"), ("diag", "results/diagnostics/enviromic_diag.json"), ("dist", "results/distance_analysis.json"), ("supp", "manuscript/supp_numbering.json"), ("grid", "results/grid_edge.json"), ("shift", "results/secondary/shift_dev_summary.json"), ("loyo", "results/loyo_summary.json"), ("wf", "results/width_frontier.json"), ("seedr", "results/per_seed_rates.json"), ("lmmtol", "results/posthoc_lmm_tol.json"), ("pow", "results/design_power.json")]:
        if (ROOT / f).exists():
            ns[name] = json.load(open(ROOT / f))
    n2 = ROOT / "results/novelty2"
    ns["n2"] = colon_keys({k: json.load(open(n2 / f)) for k, f in (("dev_a", "dev_a.json"), ("dev_b", "dev_b.json"),
                           ("tg", "dev_tg_summary.json"), ("ts", "dev_ts_summary.json")) if (n2 / f).exists()})
    ns["n3"] = colon_keys({f.name[:-len("_summary.json")]: json.load(open(f)) for f in sorted((ROOT / "results/novelty3").glob("*_summary.json"))})
    if (ROOT / "results/simulation/x7.json").exists():
        ns["sim"] = sim_ns(json.load(open(ROOT / "results/simulation/x7.json")))
    if (ROOT / "results/simulation/x7_lmmtol.json").exists():  # post hoc C2-7 rerun with LMM-TOL (100 replicates per cell)
        ns["sim2"] = sim_ns(json.load(open(ROOT / "results/simulation/x7_lmmtol.json")))
    rows = list(csv.DictReader(open(ROOT / "results/test_access_log.csv")))
    ns["access"] = dict(n_access_log_rows=len(rows), by_experiment=dict(Counter(r["experiment"] for r in rows)))
    return ns


def resolve(ns, path):
    parts = path.strip().split("/")
    cur = ns
    for i, p in enumerate(parts):
        if isinstance(cur, list) and "~" in p:  # stats list: pick comparison A~B
            a, b, *mt = p.split("~")  # optional third part selects the metric (A~B~metric)
            cur = next(x for x in cur if x["a"] == a and x["b"] == b and (not mt or x.get("metric") == mt[0]))
        elif isinstance(cur, list):
            cur = cur[int(p)]
        else:
            cur = cur[p]
    return cur


def fmt(v, f):
    if f is None:
        return str(v)
    if f == "pct":
        return f"{100 * v:.0f}"
    if f == "pct1":
        return f"{100 * v:.1f}"
    if f == "p":  # p-value
        return "< 0.001" if v < 0.001 else f"{v:.3f}"
    if f == "peq":  # p-value with its relation sign
        return "< 0.001" if v < 0.001 else f"= {v:.3f}"
    if f == "int":
        return f"{int(round(v)):,}"
    return format(v, f)


def render(text, ns, log, mark=False, pending=None):
    def sub(m):
        try:
            v = fmt(resolve(ns, m.group(1)), m.group(2))
        except Exception as e:
            if any(p in m.group(1).split("/")[1:2] or m.group(1).split("/")[1].startswith(p + "_") for p in PENDING):
                if pending is not None:
                    pending.append(m.group(1))
                return "[pending]<!-- TODO pending SoyNAM post hoc result -->"
            raise SystemExit(f"unresolved placeholder {m.group(0)}: {e!r}")
        log.append({"placeholder": m.group(0), "value": v}); return f"\u27e6{v}\u27e7" if mark else v
    return PH.sub(sub, text)


def main():
    ns = sources(); log = []; pend = []
    parts = [render(open(f).read(), ns, log, pending=pend) for f in sorted((ROOT / "manuscript/source").glob("*.md"))]
    out = ROOT / "manuscript/build"; out.mkdir(exist_ok=True)
    (out / "manuscript.md").write_text("\n\n".join(parts))
    marked = [render(open(f).read(), ns, [], mark=True) for f in sorted((ROOT / "manuscript/source").glob("*.md"))]
    (out / "manuscript_marked.md").write_text("\n\n".join(marked))
    json.dump(log, open(out / "rendered_values.json", "w"), indent=0)
    json.dump(pend, open(out / "pending.json", "w"), indent=0)
    print(f"rendered {len(log)} placeholders into manuscript/build/manuscript.md")
    if pend:
        print(f"{len(pend)} placeholders pending (runs in progress: {', '.join(sorted({p.split('/')[1] for p in pend}))})")


if __name__ == "__main__":
    main()
