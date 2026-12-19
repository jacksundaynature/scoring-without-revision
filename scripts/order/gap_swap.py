"""Part A of section 12.11: quality gap between two acts near the cut, and the effect of swapping their
running positions.

Design of one simulated contest (n=10, J=7, regime N):
  draw 10 i.i.d. N(0,1) values by position (generator default_rng(seed), the first array of M.draw);
  let m be the mean of the 3rd and 4th largest; the 3rd-largest index and the 4th-largest index are
  replaced by an "upper" act U with quality m + Delta/2 and a "lower" act D with quality m - Delta/2.
  The other 8 values keep their (random) positions.  U is then moved to position a and D to position b
  by exchanging quality values with whatever was there (the other acts keep exchangeable positions).
  All other random inputs (noise e, judge effects, tie-break u) stay attached to positions.
  The swapped design (U at b, D at a) uses the same draws (common random numbers).
Outputs per mechanism, Delta and (a,b):
  pU = P(U advances), pD = P(D advances), rev = P(T_D > T_U) (ties count 1/2), and the swap effects
  S_adv = pU(a,b) - pU(b,a), S_rev = rev(a,b) - rev(b,a), with SE from per-contest paired differences.
usage: python3 gap_swap.py [N] [seed]
"""
import sys, json, time
import numpy as np
from math import erf, sqrt, log
import m1order as M

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 2851101


def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p


STEP = dict(eta_shape="step", eta_len=3)
MECH = [
    ("R1, no low start (base set)", "base", dict(rule="R1")),
    ("R3 base (fitted theta)", "base", dict(rule="R3")),
    ("R0 + step eta=1.5 (anchor set; continuous)", "anchor", dict(rule="R0", eta=1.5, **STEP)),
    ("R1 + step eta=1.5 (anchor set; gap-matched)", "anchor", dict(rule="R1", eta=1.5, **STEP)),
    ("R3 + step eta=1.5 (anchor set)", "anchor", dict(rule="R3", eta=1.5, **STEP)),
    ("R3 theta=0.5 + step eta=2 (anchor set; not rejected)", "anchor", dict(rule="R3", theta=0.5, eta=2.0, **STEP)),
    ("HEAP-b (base set)", "base", dict(rule="HEAP", tie="block")),
    ("R1 + step eta=1.5, sigma x0.7", "anchor", dict(rule="R1", eta=1.5, sigma_mult=0.7, **STEP)),
    ("R1 + step eta=1.5, sigma x1.3", "anchor", dict(rule="R1", eta=1.5, sigma_mult=1.3, **STEP)),
    ("R1 + step eta=1.5, tau=0.5", "anchor", dict(rule="R1", eta=1.5, tau=0.5, **STEP)),
]
DELTAS = [0.0, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
PAIRS = [(1, 10), (3, 4), (5, 6)]


def place(R, Delta, a, b):
    q = R["q"].copy()
    o = np.argsort(-q, axis=1)
    i3, i4 = o[:, 2], o[:, 3]
    rows = np.arange(q.shape[0])
    m = 0.5 * (q[rows, i3] + q[rows, i4])
    q[rows, i3] = m + Delta / 2; q[rows, i4] = m - Delta / 2
    # move U (at i3) to a-1 and D (at i4) to b-1 by swapping values
    qa = q.copy()
    # U
    tmp = qa[rows, a - 1].copy(); qa[rows, a - 1] = qa[rows, i3]; qa[rows, i3] = tmp
    # D may have been moved if i4 == a-1
    i4b = np.where(i4 == a - 1, i3, i4)
    tmp = qa[rows, b - 1].copy(); qa[rows, b - 1] = qa[rows, i4b]; qa[rows, i4b] = tmp
    R2 = dict(R); R2["q"] = qa
    return R2


def run(p, R, a, b):
    S = M.simulate(p, R)["S"]
    T = S.sum(1) + (0.5 * R["u"] if p["rule"] != "R0" else 0.0)
    rk = (-T).argsort(1).argsort(1)            # 0 = highest
    U, D = rk[:, a - 1] < 3, rk[:, b - 1] < 3
    TU, TD = S[:, :, a - 1].sum(1), S[:, :, b - 1].sum(1)
    rev = (TD > TU) + 0.5 * (TD == TU)
    return U.astype(float), D.astype(float), rev, TU - TD


def mean_se(x):
    return x.mean(), x.std() / np.sqrt(len(x))


if __name__ == "__main__":
    t0 = time.time()
    R0 = M.draw(N, 10, 7, SEED)
    print(f"N = {N} contests per cell, seed {SEED}; SE in parentheses\n")
    res = {}
    for lab, base, kw in MECH:
        p = load(base); p.update(kw)
        if "sigma_mult" in p: p["sigma"] *= p.pop("sigma_mult")
        print(f"### {lab}")
        print("| Delta | (a,b) | pU(a,b) | pD(a,b) | rev(a,b) | pU(b,a) | rev(b,a) | S_adv | S_rev |")
        print("|---|---|---|---|---|---|---|---|---|")
        for Dl in DELTAS:
            for a, b in PAIRS:
                U1, D1, r1, _ = run(p, place(R0, Dl, a, b), a, b)
                U2, D2, r2, _ = run(p, place(R0, Dl, b, a), b, a)
                sa, sr = U1 - U2, r1 - r2
                res[(lab, Dl, a, b)] = (U1.mean(), D1.mean(), r1.mean(), U2.mean(), r2.mean(), sa.mean(), sr.mean())
                print(f"| {Dl} | ({a},{b}) | {U1.mean():.4f} | {D1.mean():.4f} | {r1.mean():.4f} | {U2.mean():.4f} | {r2.mean():.4f} | "
                      f"{sa.mean():+.4f} ({sa.std()/np.sqrt(N):.4f}) | {sr.mean():+.4f} ({sr.std()/np.sqrt(N):.4f}) |", flush=True)
        print()
    json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open("out_gap_swap.json", "w"))
    print(f"elapsed {time.time()-t0:.0f}s")
