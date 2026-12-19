#!/usr/bin/env python3
"""Validate the Borda / Copeland integer programmes and the score-rule attacks of data_exact.py against
exhaustive search over all rewrites of one judge (n = 5 acts, scale 0..4, J = 3 or 4, K = 2), random profiles.
usage: python3 check_data_methods.py > out/check_data_methods.txt"""
import itertools, random
import numpy as np
import data_exact as D

rng = random.Random(7)
n, K, R = 5, 2, 4
cols = [np.array(c, float) for c in itertools.product(range(R + 1), repeat=n)]
stats = {}
for it in range(40):
    J = rng.choice([3, 4])
    M = np.array([[rng.randint(0, R) for _ in range(n)] for _ in range(J)], float)
    rules = {"borda": (D.key_borda, D.tmin_borda, D.tmin_borda_R),
             "copeland": (D.key_copeland, D.tmin_copeland, D.tmin_copeland_R)}
    for name, (key, fB, fR) in rules.items():
        S0 = D.sure_top(key(M), K)
        if len(S0) != K: continue
        fin = sorted(S0)
        brB = brR = False
        for j in range(J):
            for c in cols:
                M2 = M.copy(); M2[j] = c
                s2 = D.sure_top(key(M2), K)
                if s2 != S0: brR = True
                if any(x not in S0 for x in s2): brB = True
            if brB and brR: break
        D.TMAX = 1
        mB = fB(M, fin, K) == 1; mR = fR(M, fin, K) == 1
        st = stats.setdefault(name, [0, 0, 0])
        st[0] += 1; st[1] += (mB == brB); st[2] += (mR == brR)
    for name in ("sum_plain", "trimmed_1", "median_MJ"):
        S0 = D.sure_score_rule(name, M, K)
        if len(S0) != K: continue
        fin = sorted(S0); brB = brR = False
        for j in range(J):
            for c in cols:
                M2 = M.copy(); M2[j] = c
                s2 = D.sure_score_rule(name, M2, K)
                if s2 != S0: brR = True
                if any(x not in S0 for x in s2): brB = True
        mB = D.tmin_score(name, M, fin, K, lambda j: (0, R)) == 1
        mR = D.tmin_score_R(name, M, fin, K, lambda j: (0, R)) == 1
        st = stats.setdefault(name, [0, 0, 0])
        st[0] += 1; st[1] += (mB == brB); st[2] += (mR == brR)
for k, (a, b, c) in stats.items():
    print(f"{k}: profiles {a}; breaking (B) agrees {b}/{a}; recovery (R) agrees {c}/{a}")


# ---- direct check of the Borda feasibility routine (ANS-294): all weak orders on C, t = 1 and 2
def weak_orders(items):
    """all weak orders as lists of tie-blocks, best first"""
    items = list(items)
    if not items:
        yield []; return
    for r in range(1, len(items) + 1):
        for first in itertools.combinations(items, r):
            rest = [a for a in items if a not in first]
            for w in weak_orders(rest):
                yield [list(first)] + w


def borda_points(blocks):
    pts, below = {}, sum(len(b) for b in blocks)
    for b in blocks:
        below -= len(b)
        for a in b: pts[a] = below + 0.5 * (len(b) - 1)
    return pts


rng2 = random.Random(29501)
agree = tot = 0
for it in range(300):
    n6, K2 = 6, 2
    t = rng2.choice([1, 1, 2])
    Mh = np.array([[rng2.randint(0, 5) for _ in range(n6)] for _ in range(rng2.choice([2, 3]))], float)
    x = 0; B = [1]; C = [2, 3, 4, 5]
    got = D.borda_feasible(Mh, x, B, C, t, K2)
    hb = np.array(D.key_borda(Mh))[:, 0]
    bx = hb[x] + t * (n6 - 1)
    WO = list(weak_orders(C))
    truth = False
    for combo in itertools.product(WO, repeat=t):
        tot_c = {c: hb[c] for c in C}
        for w in combo:
            p = borda_points(w)
            for c in C: tot_c[c] += p[c]
        if all(tot_c[c] < bx - 1e-9 for c in C): truth = True; break
    tot += 1; agree += (got == truth)
print(f"borda_feasible vs all weak orders on C (n=6, |C|=4, t in {{1,2}}): agrees {agree}/{tot}")

rng3 = random.Random(29502)
agree = tot = 0
for it in range(300):
    n6, K3 = 6, 3
    t = rng3.choice([1, 1, 2])
    Mh = np.array([[rng3.randint(0, 5) for _ in range(n6)] for _ in range(rng3.choice([2, 3]))], float)
    y = 0; A = [1, 2, 3]
    got = D.borda_feasible_R(Mh, y, A, t, K3)
    hb = np.array(D.key_borda(Mh))[:, 0]
    by = hb[y]
    WO = list(weak_orders(A))
    truth = False
    for combo in itertools.product(WO, repeat=t):
        tot_a = {a: hb[a] for a in A}
        for w in combo:
            p = borda_points(w)
            for a in A: tot_a[a] += p[a] + (n6 - len(A))
        if all(tot_a[a] >= by - 1e-9 for a in A): truth = True; break
    tot += 1; agree += (got == truth)
print(f"borda_feasible_R vs all weak orders on A (n=6, |A|=3, t in {{1,2}}): agrees {agree}/{tot}")
