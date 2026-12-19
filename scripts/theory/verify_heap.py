"""Rigorous (exact-rational) check that the heap-split tree U is optimal.
Polynomials: F_T(z)=sum_n P(random BST of size n embeds in T) z^n,  F_T' = F_left*F_right.
L(n,m) = clairvoyant upper bound on the optimal success probability (>= V(n,m)).
U(n,m) = success probability of the heap-split policy (<= V(n,m)).
If U == L then U is optimal and V == L.
heap split of g labels: H = bit_length(g+1)-1 (2^H <= g+1 < 2^(H+1));
  s = max(2^(H-1)-1, g-2^H), t = g-1-s.
Usage: python3 verify_heap.py NMAX MMAX"""
import sys
from fractions import Fraction

def heap_split(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s

NMAX = int(sys.argv[1]); MMAX = int(sys.argv[2])
# coefficient lists truncated at NMAX
U = [[Fraction(1)] + [Fraction(0)] * NMAX]
Lb = [[Fraction(1)] + [Fraction(0)] * NMAX]
def conv_coef(A, B, k):
    return sum(A[j] * B[k - j] for j in range(k + 1))
bad = 0
uniq = {}
for g in range(1, MMAX + 1):
    s, t = heap_split(g)
    u = [Fraction(1)] + [conv_coef(U[s], U[t], n - 1) / n for n in range(1, NMAX + 1)]
    l = [Fraction(1)]
    argmax_all = None
    for n in range(1, NMAX + 1):
        vals = [conv_coef(Lb[a], Lb[g - 1 - a], n - 1) for a in range(g)]
        mx = max(vals)
        l.append(mx / n)
        am = {a for a in range(g) if vals[a] == mx}
        argmax_all = am if argmax_all is None else argmax_all & am
    U.append(u); Lb.append(l)
    if u != l:
        bad += 1
        print("MISMATCH g=", g, [float(x) for x in u], [float(x) for x in l])
    uniq[g] = sorted(argmax_all)
print("checked n<=%d, m<=%d; mismatches:" % (NMAX, MMAX), bad)
import json
json.dump({"U": {g: [str(x) for x in U[g]] for g in range(MMAX + 1)},
           "universal_lower_gap": uniq}, open("heap_U_table_n%d_m%d.json" % (NMAX, MMAX), "w"))
