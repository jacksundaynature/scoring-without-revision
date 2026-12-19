"""m = n case: f(n) = min over binary trees of prod of subtree sizes,
f(0)=1, f(n) = n * min_a f(a) f(n-1-a).  Check that the heap split attains the
min, and record all minimising splits.  Exact integers.  Usage: python3 mn_case.py N"""
import sys
N = int(sys.argv[1])
def hs(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s
f = [1]
bad = 0; multi = []
for n in range(1, N + 1):
    vals = [f[a] * f[n - 1 - a] for a in range(n)]
    mn = min(vals)
    s, t = hs(n)
    if vals[s] != mn: bad += 1; print("heap not optimal at", n)
    am = [a for a in range(n) if vals[a] == mn and a <= n - 1 - a]
    if am != [min(s, t)]: multi.append((n, am))
    f.append(n * mn)
print("checked n<=%d, heap-not-optimal: %d" % (N, bad))
print("n with other minimising splits (a<=b listed):", multi[:40], "... total", len(multi))
