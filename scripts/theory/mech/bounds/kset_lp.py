"""Noiseless selection of K of n acts by J strategic reviewers (each reviewer knows the true top-K set).
Mechanism: for each report profile (V_1..V_J) of K-sets, a distribution over K-sets.
Ex-post (dominant-strategy) delta-IC with 0/1 inclusion utilities: changing one reviewer's report moves
every marginal P(a in S) by at most delta.  Objective: worst case over the true set of P(S != S*),
under truthful reports.

Proposition K (section_bounds.md): the optimum is max(K, n-K)/n * (1 - J delta) for J delta <= 1.
Exact: rational two-phase simplex (xlp.solve_general) with checked primal and dual certificates for small
instances; the larger ones are checked in floating point (HiGHS) only.
Usage: python3 kset_lp.py  -> out_kset_lp.txt
"""
import itertools
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
import xlp


def build(n, K, J, delta):
    sets = list(itertools.combinations(range(n), K)); N = len(sets)
    prof = list(itertools.product(range(N), repeat=J)); pid = {p: i for i, p in enumerate(prof)}
    nv = len(prof) * N + 1; t = nv - 1
    var = lambda p, s: pid[p] * N + s
    Aub, bub, Aeq, beq = [], [], [], []
    for p in prof:
        row = [Fr(0)] * nv
        for s in range(N): row[var(p, s)] = Fr(1)
        Aeq.append(row); beq.append(Fr(1))
    for s in range(N):
        row = [Fr(0)] * nv; row[var((s,) * J, s)] = Fr(-1); row[t] = Fr(-1)
        Aub.append(row); bub.append(Fr(-1))
    for p in prof:
        for j in range(J):
            for s2 in range(N):
                p2 = p[:j] + (s2,) + p[j + 1:]
                if pid[p2] <= pid[p]: continue
                for a in range(n):
                    row = [Fr(0)] * nv
                    for s in range(N):
                        if a in sets[s]:
                            row[var(p, s)] += 1; row[var(p2, s)] -= 1
                    Aub.append(row); bub.append(delta)
                    Aub.append([-v for v in row]); bub.append(delta)
    c = [Fr(0)] * nv; c[t] = Fr(1)
    return Aub, bub, Aeq, beq, c


def float_opt(Aub, bub, Aeq, beq, c):
    r = linprog(np.array(c, float), A_ub=np.array(Aub, float), b_ub=np.array(bub, float),
                A_eq=np.array(Aeq, float), b_eq=np.array(beq, float), method="highs")
    return r.fun


def main():
    out = []
    pr = lambda s: (print(s), out.append(s))
    pr("n K J delta | optimum | method | max(K,n-K)/n (1-J delta) | match")
    exact_cases = [(3, 1, 1), (4, 1, 1), (4, 2, 1), (5, 1, 1), (3, 2, 1), (3, 1, 2), (4, 3, 1)]
    float_cases = [(5, 2, 1), (4, 1, 2), (4, 2, 2), (5, 2, 2), (3, 1, 3), (6, 2, 1), (6, 3, 1)]
    for cases, mode in ((exact_cases, "exact"), (float_cases, "float")):
        for (n, K, J) in cases:
            for d in (Fr(1, 10), Fr(1, 5), Fr(3, 10)):
                if J * d > 1: continue
                L = build(n, K, J, d)
                pred = Fr(max(K, n - K), n) * (1 - J * d)
                if mode == "exact":
                    v = xlp.solve_general(*L)[0]
                    pr(f"{n} {K} {J} {d} | {v} | exact (certified) | {pred} | {v == pred}")
                else:
                    v = float_opt(*L)
                    pr(f"{n} {K} {J} {d} | {v:.9f} | float | {float(pred):.9f} | {abs(v - float(pred)) < 1e-8}")
    with open("out_kset_lp.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
