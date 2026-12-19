#!/usr/bin/env python3
"""Controlled swaps (common random numbers) in the paired field (n=10, five quality levels, each with
one type-A and one type-B act of equal quality).  Swapping an act with its equal-quality twin changes
only the type sequence, never the qualities by position, so with no type mechanism the outcome is
unchanged draw by draw.

For the focal act i at position k (k = 2, 3, 5, 8, 10):
  adjacent swap : the predecessor b (position k-1) is exchanged with its twin b' (taken from a position
                  at distance >= 2 from k).  D_adj = Y_i(predecessor of the other type) - Y_i(predecessor
                  of the same type), signed so that positive = following the other type helps.
  far swap      : a random non-adjacent act c (distance >= 2 from k, c not i or its twin) is exchanged
                  with its twin c' (also at distance >= 2).  D_far = Y_i(after) - Y_i(before), signed by
                  whether the type at c's position becomes equal to type(i) (+) or not.
Output: mean D with SE (paired), per mechanism and k.
v2 (after review): the earlier far contrast chose a random far act and was symmetric under the choice
of twin, so its expectation was 0 by construction; it is replaced by contrasts at prespecified positions.
usage: python3 swap.py MECHS N SEED > out/swap.txt
"""
import sys, time
import numpy as np
import fourier as FO

n = 10
qual, types = FO.field("Tpair", n)
twin = np.array([a ^ 1 for a in range(n)])
I = 2                      # focal: second quality level, type A


def make(N, k, rng):
    P = np.argsort(rng.random((N, n)), axis=1)
    pos = np.argsort(P, axis=1)
    rows = np.arange(N)
    cur = P[rows, k - 1]                      # act currently at position k
    pi = pos[:, I]
    P[rows, k - 1] = I; P[rows, pi] = cur     # put I at position k
    return P


def far_positions(k):
    """prespecified far positions (1-based) for focal position k: two before if possible, else after."""
    out = []
    for dist in (2, 3):
        d = k - dist if k - dist >= 1 else k + dist
        out.append(d)
    return out


def contrast(P, d, k, rng_unused=None):
    """Swap the act at position d (1-based) with its twin, wherever the twin is; rows where the twin is
    adjacent to k, or the act at d is I or I's twin, are dropped.  Returns (P2, ok, other_at_d) where
    other_at_d tells whether the ORIGINAL order P has a type different from I's at position d."""
    N = len(P); rows = np.arange(N)
    pos = np.argsort(P, axis=1)
    b = P[:, d - 1]; bt = twin[b]
    tpos = pos[rows, bt]
    ok = (b != I) & (b != twin[I]) & (np.abs(tpos - (k - 1)) >= 2) & (tpos != d - 1)
    P2 = P.copy(); P2[rows, d - 1] = bt; P2[rows, tpos] = b
    return P2, ok, types[b] != types[I]


def run(mechs, N, seed):
    rng = np.random.default_rng(seed)
    print(f"# swap experiment v2, field Tpair n=10, focal act {I} (type {types[I]}, quality {qual[I]:.3f}); N={N} per (k), seed {seed}")
    print("# every contrast: act at a PRESPECIFIED position d is exchanged with its equal-quality twin (the twin sits at a")
    print("# random position not adjacent to k); D(d) = Y_I(type at d differs from I's) - Y_I(type at d equals I's).")
    print("# d = k-1 is the predecessor; the far positions are fixed in advance (k-2, k-3, or k+2, k+3 when k<=3).")
    print("| mechanism | k | d | distance | D(d) | SE | rows |")
    print("|---|---|---|---|---|---|---|")
    for k in (2, 3, 5, 8, 10):
        P = make(N, k, rng)
        ds = [k - 1] + far_positions(k)
        cons = [contrast(P, d, k) for d in ds]
        for mi, name in enumerate(mechs):
            sd = seed + 101 * mi + k
            Y0 = FO.simulate_acts(P, qual, types, name, sd)[:, I]
            for d, (P2, ok, other) in zip(ds, cons):
                Y2 = FO.simulate_acts(P2, qual, types, name, sd)[:, I]
                D = np.where(other, Y0 - Y2, Y2 - Y0)[ok]
                print(f"| {name} | {k} | {d} | {abs(d-k)} | {D.mean():+.5f} | {D.std(ddof=1)/np.sqrt(len(D)):.5f} | {len(D)} |", flush=True)


if __name__ == "__main__":
    t0 = time.time()
    run(sys.argv[1].split(","), int(sys.argv[2]), int(sys.argv[3]))
    print(f"elapsed {time.time()-t0:.0f}s")
