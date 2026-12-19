"""n = h+2 case (h = floor(log2(m+1))), m in [2^h-1, 2^(h+1)-2].
(1) check closed form of the optimum
    1 - V = [2^(h+1) + (2^h - r) C_h + 2(2^(h-1) - floor(r/2))] / (h+2)!,
    r = m - (2^h - 1), C_h = (h+1)(h+2)/2 - 3,
(2) list optimal first labels (by the exact L recursion, = V there) and
    whether every optimal split is 'balanced' (both gaps >= 2^(h-1)-1).
Usage: python3 h2_case.py MMAX"""
import sys
from fractions import Fraction
from math import factorial
M = int(sys.argv[1]); N = M.bit_length() + 2
L = [[Fraction(1)] + [Fraction(0)] * N]
def conv(A, B, k): return sum(A[j] * B[k - j] for j in range(k + 1))
for g in range(1, M + 1):
    row = [Fraction(1)]
    for n in range(1, N + 1):
        row.append(max(conv(L[a], L[g - 1 - a], n - 1) for a in range(g)) / n)
    L.append(row)
bad = 0; unbal = 0
for m in range(3, M + 1):
    h = (m + 1).bit_length() - 1
    if m == 2 ** (h + 1) - 1: continue
    r = m - (2 ** h - 1); C = (h + 1) * (h + 2) // 2 - 3
    pred = Fraction(2 ** (h + 1) + (2 ** h - r) * C + 2 * (2 ** (h - 1) - r // 2), factorial(h + 2))
    n = h + 2
    if 1 - L[m][n] != pred: bad += 1; print("formula mismatch m=", m)
    vals = [conv(L[a], L[m - 1 - a], n - 1) for a in range(m)]
    mx = max(vals); opt = [a for a in range(m) if vals[a] == mx]
    if any(min(a, m - 1 - a) < 2 ** (h - 1) - 1 for a in opt): unbal += 1
    if m <= 70 or m in (101, 127, 200, 254):
        print(m, "h=%d r=%d" % (h, r), "optimal lower gaps:", opt)
print("m<=%d: formula mismatches %d, optima with an unbalanced split %d" % (M, bad, unbal))
