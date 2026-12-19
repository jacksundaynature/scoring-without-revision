"""Boundary-exchange sensitivity of the Section 12.6 revision V1 (checks ANS-289, R106).
Same draws and exchange as runoff.py (acts ranked 3rd and 4th by the *revised* totals exchange all
act-level draws); P(selected set changes), overall and given margin <= 1. J = 9, regime A.
usage: python3 runoff_v1swap.py [N]   (seed 2851501, batches of 25000)
"""
import sys
import numpy as np
import m1order as M
from runoff import MECH, A0, load, swap, select

N = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
B = 25000
for lab, base, kw in MECH:
    p = load(base); p.update(kw); p.update(A0); p["J"] = 9; p["rev"] = "V1"
    ch = sm = n1 = 0
    for b in range(N // B):
        seed = 2851501 + 1000 * b
        R = M.draw(B, 10, 9, seed)
        g = np.random.default_rng(seed + 7)
        R["mem"] = g.standard_normal((B, 9, 10)); R["w"] = g.random((B, 9, 10))
        S = M.simulate(p, R)["S"]
        Tt = S.sum(1) + 0.5 * R["u"]; o = np.argsort(-Tt, 1); i3, i4 = o[:, 2], o[:, 3]
        r = np.arange(B); gap = S.sum(1)[r, i3] - S.sum(1)[r, i4]
        adv, _ = select(S, None, R, None, None)
        Rs = swap(R, i3, i4); a2, _ = select(M.simulate(p, Rs)["S"], None, Rs, None, None)
        a2b = a2.copy(); a2b[r, i3], a2b[r, i4] = a2[r, i4], a2[r, i3]
        c = (a2b != adv).any(1); small = gap <= 1
        ch += c.sum(); sm += c[small].sum(); n1 += small.sum()
    print(f"J=9 | A | {lab} | V1: P(set changes) {ch/N:.4f}, given margin<=1 {sm/n1:.4f} (n={n1})", flush=True)
