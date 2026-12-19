"""Two poles on the same (n, m): rank-only judge (the paper's model, no prior) versus
cardinal judge (knows the quality distribution, quantises; uniform bins are optimal).
  strict order:  rank-only V(n,m) = L(n,m)  vs  cardinal n! C(m,n) / m^n
  ties:          rank-only min E[tied pairs] W(n,m) (objective B)  vs  cardinal C(n,2)/m
Exact rationals.  Usage: python3 two_poles.py n mmin mmax
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.setrecursionlimit(100000)
from fractions import Fraction as Fr
from math import comb, factorial
import dp_perfect as DP
import dp_ties as DT

n = int(sys.argv[1]); a = int(sys.argv[2]); b = int(sys.argv[3])
print("# n m | rank V | cardinal P(distinct) | rank min E[ties] | cardinal E[ties] | better(A) better(B)")
for m in range(a, b + 1):
    V = DP.L(n, m); C = Fr(factorial(n) * comb(m, n), m ** n)
    W = DT.W((m,), n); T = Fr(comb(n, 2), m)
    print(n, m, "| %.5f | %.5f | %.4f | %.4f | %s %s" % (V, C, W, T, "rank" if V > C else "card", "rank" if W < T else "card"), flush=True)
