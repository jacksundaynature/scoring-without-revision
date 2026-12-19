#!/usr/bin/env python3
"""Collect the pooled shares from out/ex_*.txt, out/sa_*.txt, out/step120_*.txt (v2 output format) into
markdown tables.  Shares and SEs are copied from the programs' output (pooled-ratio jackknife).
'unresolved' = the component's pooled sum is not larger than its SE (share not reported).
'missed by own position' = 1 - (alpha); 'missed by first order' = 1 - (n-1,1) (only when resolved).
usage: python3 tables.py FILES... > out/tables.md"""
import re, sys

KEYS = ["alpha", "(n-1,1)", "(n-2,2)", "(n-2,1,1)", "rest"]
for fn in sys.argv[1:]:
    txt = open(fn, encoding="utf-8").read()
    head = txt.splitlines()[0]
    m = re.search(r"n=(\d+) field=?\s*(\w+)", head)
    n, fld = (m.group(1), m.group(2)) if m else ("10", "E")
    print(f"\n**n = {n}, field {fld}** (`{fn}`)\n")
    print("| mechanism | total variance (sum over acts) | (α) own position | (n−1,1) all first order | (n−2,2) | (n−2,1,1) | rest | missed by own position | missed by first order |")
    print("|---|---|---|---|---|---|---|---|---|")
    for blk in re.split(r"\n## mechanism ", txt)[1:]:
        name = blk.split(":")[0].split()[0]
        tv = re.search(r"total variance summed over acts ([-\d.e+]+) \(SE ([\d.e+-]+)\)", blk)
        if "NOT MEASURABLE" in blk:
            print(f"| {name} | {float(tv.group(1)):.2e} (SE {float(tv.group(2)):.1e}) | not measurable | | | | | | |"); continue
        d = {}
        for k, sm, ssm, ok, r, sr in re.findall(r"^\| ((?:\(alpha\)[^|]*)|\(n-1,1\)|\(n-2,2\)|\(n-2,1,1\)|rest) \| ([+-][\d.e+-]+) \| ([\d.e+-]+) \| (yes|NO) \| ([^|]+) \| ([^|]+) \|", blk, re.M):
            key = "alpha" if k.startswith("(alpha)") else k
            d[key] = (ok == "yes", r.strip(), sr.strip())
        def cell(k):
            if k == "(n-2,1,1)" and name == "step" and "step120" in fn: return "0 (Prop. F.5)"
            ok, r, sr = d[k]
            return f"{float(r):.3f} ({float(sr):.3f})" if ok else "unresolved"
        miss = lambda k: f"{1-float(d[k][1]):.3f}" if d[k][0] else "—"
        print(f"| {name} | {float(tv.group(1)):.2e} (SE {float(tv.group(2)):.1e}) | " + " | ".join(cell(k) for k in KEYS) +
              f" | {miss('alpha')} | {miss('(n-1,1)')} |")
