#!/usr/bin/env python3
"""Fill {{namespace/path/...|fmt}} placeholders in manuscript/source/*.md from machine-generated results files (Part I.3).
Namespaces: data, env, access (results/data_summary.json); metrics (results/metrics.json); stats
(results/statistics.json, path exp/learner/target/family/A~B/field); point (results/point_summary.json); diag (results/diagnostics/enviromic_diag.json); dist (results/distance_analysis.json); sec (results/secondary_summary.json); supp (fixed
supplement numbering in manuscript/supp_numbering.json); grid (results/grid_edge.json, scripts/grid_edge.py). Writes manuscript/build/manuscript.md and a sidecar
manuscript/build/rendered_values.json (every substituted string with its source path) used by check_numbers.py.
Fails on any unresolved placeholder."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PH = re.compile(r"\{\{([^}|]+)(?:\|([^}]+))?\}\}")


def sources():
    ds = json.load(open(ROOT / "results/data_summary.json"))
    ns = {"data": ds["data"], "env": ds["env"], "access": ds["access"],
          "metrics": json.load(open(ROOT / "results/metrics.json")),
          "stats": json.load(open(ROOT / "results/statistics.json"))}
    for name, f in [("sec", "results/secondary_summary.json"), ("point", "results/point_summary.json"), ("diag", "results/diagnostics/enviromic_diag.json"), ("dist", "results/distance_analysis.json"), ("supp", "manuscript/supp_numbering.json"), ("grid", "results/grid_edge.json"), ("shift", "results/secondary/shift_dev_summary.json"), ("loyo", "results/loyo_summary.json"), ("wf", "results/width_frontier.json")]:
        if (ROOT / f).exists():
            ns[name] = json.load(open(ROOT / f))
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


def render(text, ns, log, mark=False):
    def sub(m):
        try:
            v = fmt(resolve(ns, m.group(1)), m.group(2))
        except Exception as e:
            raise SystemExit(f"unresolved placeholder {m.group(0)}: {e!r}")
        log.append({"placeholder": m.group(0), "value": v}); return f"\u27e6{v}\u27e7" if mark else v
    return PH.sub(sub, text)


def main():
    ns = sources(); log = []
    parts = [render(open(f).read(), ns, log) for f in sorted((ROOT / "manuscript/source").glob("*.md"))]
    out = ROOT / "manuscript/build"; out.mkdir(exist_ok=True)
    (out / "manuscript.md").write_text("\n\n".join(parts))
    marked = [render(open(f).read(), ns, [], mark=True) for f in sorted((ROOT / "manuscript/source").glob("*.md"))]
    (out / "manuscript_marked.md").write_text("\n\n".join(marked))
    json.dump(log, open(out / "rendered_values.json", "w"), indent=0)
    print(f"rendered {len(log)} placeholders into manuscript/build/manuscript.md")


if __name__ == "__main__":
    main()
