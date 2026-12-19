#!/usr/bin/env python3
"""Trade-off table from out/sim.json: accuracy without rewrites against the worst of the three fixed rewrites
at t = 1, 2, and the noise-free radius (C.3-C.7).  usage: python3 tradeoff.py > out/tradeoff.md"""
import json
S = json.load(open("out/sim.json"))
def g(J, a, t, r, i=0): return S[f"{J}|{a}|{t}|{r}"][i]
for J in (7, 9):
    rules = ["sum"] + [f"trim{k}" for k in range(1, (J - 1) // 2)] + ["median", "borda", "copeland", "kemeny"]
    rad = {"sum": "0 (unbounded) / $\\lceil Jg/(g+R)\\rceil-1$", "median": str((J - 1) // 2), "borda": "0",
           "copeland": str((J - 1) // 2), "kemeny": str((J - 1) // 2)}
    print(f"\n| J={J} rule | P(correct), no rewrite | worst of (a)–(c), t=1 | worst, t=2 | worst, t=3 | noise-free radius |")
    print("|---|---|---|---|---|---|")
    for r in rules:
        w = [min(g(J, a, t, r) for a in ("push", "rand", "swap")) for t in (1, 2, 3)]
        print(f"| {r} | {g(J,'none',0,r):.4f} | {w[0]:.4f} | {w[1]:.4f} | {w[2]:.4f} | {rad.get(r, r[4:] + ' (unbounded)')} |")
