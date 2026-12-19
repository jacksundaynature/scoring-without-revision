"""Test 'dyadic endpoint' inequalities for A_n(x) = sum_{j<n} delta(j,x) (delta = 1 - L),
on each window x = 2^(k-1)-1 + r, r in [0, W], W = 2^(k-1):
  C1: phi(r1)+phi(r2) >= phi(0) + phi(r1+r2)        (r1+r2 <= W)
  C2: phi(r1)+phi(r2) >= phi(W) + phi(r1+r2-W)      (r1+r2 >= W)
Exact rationals from heap_U_table (U = L verified there).  Usage: python3 dyadic_test.py NMAX KMAX"""
import sys, json
from fractions import Fraction
NMAX = int(sys.argv[1]); KMAX = int(sys.argv[2])
d = json.load(open("heap_U_table_n16_m260.json"))
U = {int(g): [Fraction(c) for c in v] for g, v in d["U"].items()}
def A(n, x): return sum(1 - U[x][j] for j in range(n))
viol = 0; tested = 0
for n in range(1, NMAX + 1):
    for k in range(1, KMAX + 1):
        base = 2 ** (k - 1) - 1; W = 2 ** (k - 1)
        if base + W > 260: break
        phi = [A(n, base + r) for r in range(W + 1)]
        for r1 in range(W + 1):
            for r2 in range(r1, W + 1):
                tested += 1
                if r1 + r2 <= W:
                    if phi[r1] + phi[r2] < phi[0] + phi[r1 + r2]: viol += 1; print("C1 fails n=%d k=%d r=%d,%d" % (n, k, r1, r2)) if viol < 10 else None
                else:
                    if phi[r1] + phi[r2] < phi[W] + phi[r1 + r2 - W]: viol += 1; print("C2 fails n=%d k=%d r=%d,%d" % (n, k, r1, r2)) if viol < 10 else None
print("tested", tested, "violations", viol)
