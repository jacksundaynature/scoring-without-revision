#!/usr/bin/env python3
"""Numerical check of Proposition 2 (second-order cancellation of the running-order term).
Pre-draw probability f_i(gamma) = mean over the 120 early sets S of g_i(a + gamma 1_S).
Claim: f_i(gamma) = g_i(a) + (7/60) gamma^2 Lap g_i(a) + O(gamma^3)   (m=3 early slots of n=10).
Usage: python3 theorem_check.py > out/theorem_check.txt"""
import itertools
import numpy as np
import exact as E

events, history = E.load()
feats, pool = E.features_2026(events, history)
D1, D2 = E.make_data(events, "full")
b1, b2 = E.fit(D1, 6), E.fit(D2, 2)
base = E.Model(b1, b2, feats, pool, gamma=0.0)

def g(offset, which):
    """win (which=0) or top-3 (which=1) probabilities with utilities a + offset (gamma=0 model)."""
    W = np.zeros(E.N); T = np.zeros(E.N)
    tr = E.TRIPLES; i, j, k = tr[:, 0], tr[:, 1], tr[:, 2]
    for a, lnp in base.variants:
        u = a + offset; e = np.exp(u - u.max()); Z = e.sum()
        p = e[i] / Z * e[j] / (Z - e[i]) * e[k] / (Z - e[i] - e[j])
        v = np.stack([b2[0] + b2[1] * lnp[i], b2[1] * lnp[j], b2[1] * lnp[k]], 1)
        q = np.exp(v - v.max(1, keepdims=True)); q /= q.sum(1, keepdims=True)
        for c in range(3):
            np.add.at(W, tr[:, c], p * q[:, c]); np.add.at(T, tr[:, c], p)
    return (W if which == 0 else T) / len(base.variants)

def predraw(gamma, which):
    acc = np.zeros(E.N)
    for S in E.SETS:
        off = np.zeros(E.N); off[list(S)] = gamma
        acc += g(off, which)
    return acc / len(E.SETS)

h = 1e-3
for which, lab in [(0, "win"), (1, "top-3")]:
    g0 = g(np.zeros(E.N), which)
    lap = np.zeros(E.N)
    for d in range(E.N):
        e = np.zeros(E.N); e[d] = h
        lap += (g(e, which) - 2 * g0 + g(-e, which)) / h ** 2
    # first-order check: sum of partial derivatives (should be 0 by shift invariance)
    grad_sum = (g(np.full(E.N, h), which) - g(np.full(E.N, -h), which)) / (2 * h)
    print(f"## {lab}: max |sum_j d g_i/d u_j| = {np.abs(grad_sum).max():.2e}")
    print("| gamma | max_i |f_i(gamma) - g_i(a)| | max_i |f_i - g_i - (7/60) gamma^2 Lap g_i| | ratio of the two |")
    print("|---|---|---|---|")
    for gam in [-0.1, -0.2, -0.4, -0.813]:
        f = predraw(gam, which)
        d1 = np.abs(f - g0).max(); d2 = np.abs(f - g0 - 7 / 60 * gam ** 2 * lap).max()
        print(f"| {gam} | {d1:.2e} | {d2:.2e} | {d2/d1:.3f} |")
    print()
