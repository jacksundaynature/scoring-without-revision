"""Summarise out_enum_n*.jsonl: per (n, mechanism) averages over instances.
Columns: share of instances where the map is constant; mean boundary fraction per edge label k;
mean total boundary fraction; classes, components (mean, and share of instances with a
disconnected class = comps > classes); eff. number of classes; stable-vertex share; truth share."""
import json, sys, glob
from collections import defaultdict
import numpy as np

for f in sorted(glob.glob("out_enum_n*.jsonl"), key=lambda s: int(s.split("_n")[1].split(".")[0])):
    rows = defaultdict(list)
    for l in open(f):
        d = json.loads(l); rows[(d["n"], d["mech"])].append(d)
    for (n, m), L in rows.items():
        B = np.array([d["bnd"] for d in L])
        const = np.mean([d["classes"] == 1 for d in L])
        disc = np.mean([d["comps"] > d["classes"] for d in L])
        nc = [d for d in L if d["classes"] > 1]
        def mm(key, src=L): return np.mean([d[key] for d in src]) if src else float("nan")
        print(f"n={n} {m:11s} inst={len(L):3d} const={const:.2f} bnd_k=" + ",".join(f"{x:.3f}" for x in B.mean(0))
              + f" bnd_all={B.mean():.4f} classes={mm('classes'):.2f} comps={mm('comps'):.2f} discon={disc:.2f}"
              + f" eff={mm('eff'):.2f} big={mm('big'):.3f} stable={mm('stable'):.3f} truth={mm('truth'):.3f}"
              + (f" | nonconst: n={len(nc)} bnd_all={np.mean([np.mean(d['bnd']) for d in nc]):.4f} classes={mm('classes',nc):.2f} comps={mm('comps',nc):.2f} stable={mm('stable',nc):.3f} truth={mm('truth',nc):.3f}" if nc else ""))
