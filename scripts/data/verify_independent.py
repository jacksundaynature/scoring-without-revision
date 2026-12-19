"""Independent re-computation of selected quantities by different methods.
Usage: python3 -I scripts/verify_independent.py data
 - Kemeny: brute force over all permutations for 9-act years (2002-2010, 2015, 2016).
 - Positional family game values: scipy.optimize.linprog (floating point) vs exact simplex.
"""
import itertools, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import analyze as A
import site
sys.path.append(site.getusersitepackages())  # numpy/scipy live in the user site (-I hides it)
import numpy as np
from scipy.optimize import linprog

S_all, order, judges, acts_tab, F = A.load(sys.argv[1])
bad = 0
for y in sorted(S_all):
    S = S_all[y]; J = judges[y]; acts = sorted(S, key=lambda a: order[y][a])
    K = 2 if y == 2001 else 3
    w = A.pairwise(S, J)
    opt, nopt, prefK, pref1, _ = A.kemeny(acts, w, K)
    if len(acts) == 9:
        best, cnt, tops = None, 0, set()
        for p in itertools.permutations(acts):
            c = sum(w[(p[j], p[i])] for i in range(9) for j in range(i + 1, 9))
            if best is None or c < best:
                best, cnt, tops = c, 1, {frozenset(p[:K])}
            elif c == best:
                cnt += 1; tops.add(frozenset(p[:K]))
        ok = (best == opt and cnt == nopt and tops == {frozenset(s) for s in prefK})
        print(y, "kemeny brute", best, cnt, "DP", opt, nopt, "OK" if ok else "MISMATCH")
        bad += not ok
    V = A.positional_vectors(S, J)
    for a in acts:
        M = [[float(V[k][a] - V[k][b]) for b in acts if b != a] for k in range(len(V))]
        R, C = len(M), len(M[0])
        # max t s.t. sum_k lam_k M[k][c] >= t, sum lam = 1
        cvec = np.zeros(R + 1); cvec[-1] = -1
        Aub = np.zeros((C, R + 1)); bub = np.zeros(C)
        for c in range(C):
            for k in range(R):
                Aub[c, k] = -M[k][c]
            Aub[c, -1] = 1
        Aeq = np.zeros((1, R + 1)); Aeq[0, :R] = 1
        res = linprog(cvec, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=[1], bounds=[(0, None)] * R + [(None, None)])
        exact = A.game_value([[V[k][a] - V[k][b] for b in acts if b != a] for k in range(len(V))])
        if abs(-res.fun - float(exact)) > 1e-7:
            print("LP MISMATCH", y, a, -res.fun, exact); bad += 1
print("verification failures:", bad)
