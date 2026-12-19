"""Check the inequalities of the proof of Theorem 4 (steps (3)-(6)) using only the
lower bounds used in the proof (integers, unit 1/(h+1)!), for all r and a, 3<=h<=HMAX."""
import sys
from math import factorial
HMAX = int(sys.argv[1])
def C(h): return (h + 1) * (h + 2) // 2 - 3
def dstar(hp, x):   # delta(hp+2, x) * (hp+2)!  for h(x)=hp, 0<=r_x<2^hp ; also valid r_x=2^hp
    r = x - (2 ** hp - 1)
    return (2 ** hp - r) * C(hp) + 3 * 2 ** hp - 2 * (r // 2)
def A_exact(h, x):  # A(x)*(h+1)! for 2^(h-1)-1 <= x <= 2^(h+1)-2
    if x >= 2 ** h:
        return 2 ** (h + 1) - 1 - x
    rx = x - (2 ** (h - 1) - 1)
    return (2 ** (h - 1) - rx) * C(h) + 3 * 2 ** (h - 1) - 2 * (rx // 2)
def A_lower(h, a):  # lower bound used for a <= 2^(h-1)-2
    F = factorial(h + 1)
    if a >= 2 ** (h - 2) - 1:   # h(a) = h-2
        t1 = (2 ** (h - 1) - 1 - a) * F // factorial(h - 1)          # delta(h-1,a)
        t2 = dstar(h - 2, a) * F // factorial(h)                      # delta(h,a)
        t3 = 2 ** (h - 2) * F // factorial(h - 1)                     # >= delta(h+1, 2^(h-1)-1)
        return t1 + t2 + t3
    a1 = 2 ** (h - 2) - 1
    return A_lower(h, a1)
bad = 0
for h in range(3, HMAX + 1):
    for r in range(0, 2 ** h):
        m = 2 ** h - 1 + r
        T = (2 ** h - r) * C(h) + 3 * 2 ** h - 2 * (r // 2)
        for a in range(0, m):
            b = m - 1 - a
            if a > b: break
            if a == 0:
                ok = (h + 1) * factorial(h + 1) > T
            elif a <= 2 ** (h - 1) - 2:
                if h == 3 and a < 2 ** (h - 2) - 1: continue
                ok = A_lower(h, a) + (A_exact(h, b) if b <= 2 ** (h + 1) - 2 else 0) > T
            else:
                tot = A_exact(h, a) + A_exact(h, b)
                ok = tot >= T
                if tot == T and not (a <= 2 ** h - 1 and b <= 2 ** h - 1): ok = False
            if not ok: bad += 1; print("FAIL h=%d r=%d a=%d" % (h, r, a))
    print("h=%d done" % h, flush=True)
print("failures:", bad)
