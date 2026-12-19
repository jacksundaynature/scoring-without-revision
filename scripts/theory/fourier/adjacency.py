#!/usr/bin/env python3
"""Exact decomposition of adjacency functions (no simulation).

Focal act i, types: i has type A; the other acts alternate.  pred(pi) = act at position pi(i)-1.
  h_prev(pi) = 1[pi(i) >= 2 and pred has the other type]
  h_int(pi)  = h_prev(pi) * s(pi(i)),  s = +1 at position k1, -1 at position k2, 0 elsewhere
             (n=7: k1=3, k2=6; n=10: k1=3, k2=8).  This is the 'reversal' pattern: following an act of
             the other type helps at k1 and hurts at k2.
  h_pos(pi)  = s(pi(i))        (own position only, for comparison)
n=7: projections onto U1, U2u, U2o computed on all 5040 orders.  n=10: exact second moments
by enumeration of the few constrained acts and exact Gram matrices (gram.py).
usage: python3 adjacency.py > out/adjacency.txt
"""
import math, itertools, warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
import numpy as np
import gram
import fourier as FO


def types_for(n, i):
    t = np.array([(a + 1) % 2 for a in range(n)])
    t[i] = 0
    return t


def funcs(n, i, k1, k2, t):
    def s(p): return 1.0 if p == k1 - 1 else (-1.0 if p == k2 - 1 else 0.0)
    def hprev(p, b0): return 1.0 if (b0 is not None and t[b0] != t[i]) else 0.0
    c = float(sum(t[a] != t[i] for a in range(n) if a != i)) / (n - 1)   # P(predecessor of the other type | pi(i) >= 2)
    return {"h_prev": lambda p, b0: hprev(p, b0),
            "h_rev": lambda p, b0: s(p) * (hprev(p, b0) - c) if p > 0 else 0.0,
            "h_int": lambda p, b0: hprev(p, b0) * s(p),
            "h_pos": lambda p, b0: s(p)}


def exhaustive(n, i, k1, k2):
    P, pos, Q = FO.bases(n)
    t = types_for(n, i)
    F = funcs(n, i, k1, k2, t)
    S = len(P)
    print(f"## n={n} (all {S} orders), focal act {i}, types {t.tolist()} (0 = A), k1={k1}, k2={k2}")
    print("| function | variance | alpha (own position) | (n-1,1) | (n-2,2) | (n-2,1,1) | rest |")
    print("|---|---|---|---|---|---|---|")
    for name, h in F.items():
        v = np.array([h(pos[s, i], P[s, pos[s, i] - 1] if pos[s, i] > 0 else None) for s in range(S)])
        mu = v.mean(); tot = ((v - mu) ** 2).mean()
        pr = {k: ((Q[k].T @ v) ** 2).sum() / S for k in Q}
        a = np.array([v[pos[:, i] == k].mean() for k in range(n)])
        alpha = ((a - mu) ** 2).mean()
        sh = [alpha, pr["U1"] - mu ** 2, pr["U2u"] - pr["U1"], pr["U2o"] - pr["U2u"], (v ** 2).mean() - pr["U2o"]]
        print(f"| {name} | {tot:.5f} | " + " | ".join(f"{x / tot:.4f}" for x in sh) + " |")
    # separate averages
    v = np.array([F["h_int"](pos[s, i], P[s, pos[s, i] - 1] if pos[s, i] > 0 else None) for s in range(S)])
    pred_other = np.array([1 if pos[s, i] > 0 and t[P[s, pos[s, i] - 1]] != t[i] else 0 for s in range(S)])
    print(f"\nseparate averages of h_int: E[h | pi(i)=k] = {[round(v[pos[:, i] == k].mean(), 4) for k in range(n)]}")
    print(f"E[h | predecessor other type] = {v[pred_other == 1].mean():.4f}, E[h | not] = {v[pred_other == 0].mean():.4f}\n")


def exact_n(n, i, k1, k2):
    t = types_for(n, i)
    F = funcs(n, i, k1, k2, t)
    Gsa = gram.gram_sa(n); C2 = Gsa.shape[0] // 2
    Wo, ro = gram.pinv_factor(Gsa); Wu, ru = gram.pinv_factor(Gsa[:C2, :C2].copy()); del Gsa
    fc = gram.columns(n, "first")
    Wf, rf = gram.pinv_factor(np.array([[gram.prob([c1[0], c2[0]], n) for c2 in fc] for c1 in fc]))
    Tf = gram.transform(n, "first")
    A, K = gram._ord_arrays(n)
    print(f"## n={n} (exact), focal act {i}, types {t.tolist()}, k1={k1}, k2={k2}; ranks U1={rf} U2u={ru} U2o={ro}")
    print("| function | variance | alpha (own position) | (n-1,1) | (n-2,2) | (n-2,1,1) | rest |")
    print("|---|---|---|---|---|---|---|")
    for name, h in F.items():
        # (p, b0, prob) atoms: pi(i)=p, pred = b0 (or None)
        atoms = [(0, None, 1.0 / n)] + [(p, b0, 1.0 / (n * (n - 1))) for p in range(1, n) for b0 in range(n) if b0 != i]
        mu = sum(w * h(p, b0) for p, b0, w in atoms)
        m2 = sum(w * h(p, b0) ** 2 for p, b0, w in atoms)
        b = np.zeros(len(A))
        for c in range(len(A)):
            a1, a2 = A[c]; q1, q2 = K[c]
            tot = 0.0
            for p, b0, w in atoms:
                v = h(p, b0)
                if v == 0: continue
                cons = [(i, p)] + ([(b0, p - 1)] if b0 is not None else []) + [(a1, q1), (a2, q2)]
                tot += v * gram.prob(cons, n)
            b[c] = tot
        bs = gram.to_sa(b, n)
        q = lambda W, x: ((W.T @ x) ** 2).sum()
        p1, pu, po = q(Wf, Tf @ b), q(Wu, bs[:C2]), q(Wo, bs)
        alpha = sum((sum(w * h(p, b0) for p, b0, w in atoms if p == k) * n - mu) ** 2 for k in range(n)) / n
        tot = m2 - mu ** 2
        sh = [alpha, p1 - mu ** 2, pu - p1, po - pu, m2 - po]
        print(f"| {name} | {tot:.5f} | " + " | ".join(f"{x / tot:.4f}" for x in sh) + " |")
    print()


if __name__ == "__main__":
    exhaustive(7, 3, 3, 6)
    exact_n(10, 4, 3, 8)
