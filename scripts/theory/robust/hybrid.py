#!/usr/bin/env python3
"""ANS-294 (8): a rule with the repetition-code radius that coincides with the sum in the model.
Rule H: if more than J/2 judges report numerically identical score rows, rank by that row; otherwise use the sum.
Noise-free (identical honest rows) and t < J/2 rewritten: the honest row is the unique majority row, so H recovers
[proved, one line].  Here: how often H differs from the sum in the calibrated model (same draws as sim.py).
usage: python3 hybrid.py N SEED > out/hybrid.txt"""
import sys, json
import numpy as np
import m1order as M

N, seed = int(sys.argv[1]), int(sys.argv[2])
base = json.load(open("calib_base.json"))
for J in (7, 9):
    p = dict(M.DEFAULT); p.update(base); p["J"] = J; p["n"] = 10
    R = M.draw(N, 10, J, seed + J)
    S = M.simulate(p, R)["S"]
    trig = 0
    for c0 in range(0, N, 20000):
        X = S[c0:c0 + 20000]
        eq = (X[:, :, None, :] == X[:, None, :, :]).all(-1).sum(-1)      # (N, J): judges with the same row
        trig += int((eq.max(1) > J / 2).sum())
    print(f"J={J}: N={N}, seed {seed + J}: contests where a majority of judges report identical rows: {trig} "
          f"(share {trig / N:.6f}); elsewhere H equals the sum by definition")
