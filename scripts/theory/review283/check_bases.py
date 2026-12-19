"""Recompute the finite bases table (2.15) of the referee's report: C(n,m) = n! L(n,m),
the gap to the next smaller root numerator, and the optimal first labels."""
from math import comb
NM, MM = 8, 30
C = [[0] * (MM + 1) for _ in range(NM + 1)]
for m in range(MM + 1): C[0][m] = 1
rows = []
for n in range(1, NM + 1):
    for m in range(1, MM + 1):
        if n > m: continue
        vals = [sum(comb(n - 1, j) * C[j][a] * C[n - 1 - j][m - 1 - a] for j in range(n) if j <= a and n - 1 - j <= m - 1 - a) for a in range(m)]
        C[n][m] = max(vals)
        if (n == 6 and m == 6) or (n == 7 and 7 <= m <= 14) or (n == 8 and 15 <= m <= 30):
            mx = max(vals); sm = sorted(set(vals)); gap = mx - sm[-2] if len(sm) > 1 else None
            rows.append((n, m, mx, gap, [a + 1 for a in range(m) if vals[a] == mx]))
for r in rows: print(*r)
