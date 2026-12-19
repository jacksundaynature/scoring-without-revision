"""Start phase of the worst-case top-K game: c < K real items seen, labels
1 <= x_c <= ... <= x_1 <= m (order-preserving form), M = 0, no item below the top yet.
Gaps h_0 = x_c - 0, h_1 = x_{c-1} - x_c, ..., h_c = m - x_1  (c+1 gaps).
An arrival may land in any of the c+1 slots between real items (no 'below top' slot).
When c reaches K the game continues as in win_region.py (g_0 = x_K - M with M = 0).
Prints minimal winning gap vectors h for each (c, r).
Usage: python3 win_region_start.py K RMAX GMAX"""
import sys
from functools import lru_cache
from itertools import product
from win_region import W as Wfull   # noqa (uses its own K from argv)

K = int(sys.argv[1]); RMAX = int(sys.argv[2]); GMAX = int(sys.argv[3])


@lru_cache(maxsize=None)
def S(r, h):
    c = len(h) - 1
    if c == K:
        return Wfull(r, h)
    if r == 0:
        return False           # fewer than K items in total: not applicable
    for i in range(c + 1):     # slot i: above the item whose gap below is h_i ... new item splits gap h_i
        G = h[i]
        lo = 1 if i == 0 else 0   # lowest real label must be >= 1
        if not any(S(r - 1, h[:i] + (a, G - a) + h[i + 1:]) for a in range(lo, G + 1)):
            return False
    return True


for c in range(0, K):
    for r in range(K - c, RMAX + 1):
        wins = [h for h in product(range(GMAX + 1), repeat=c + 1) if S(r, h)]
        mins = [h for h in wins if not any(g != h and all(g[i] <= h[i] for i in range(c + 1)) for g in wins)]
        print("c=%d r=%d minimal winning:" % (c, r), sorted(mins), flush=True)
