"""Checks of the referee's new arguments (ANS-286):
(1) K=1 optimal quantiser recurrence t_m=(n-1)/(n-1+f_{m-1}), f_m=1-t_m^{n-1};
(2) S(n) - c n <= 0 for the heap (diagonal), and V(n,n) > n!/n^n for n<=63 (exact);
(3) c < 209/210 and c < 19/20."""
import math
from fractions import Fraction as Fr
from functools import lru_cache

n = 10; f = 1.0; masses = []
cuts = [1.0]
for m in range(2, 21):
    t = (n - 1) / (n - 1 + f); f = 1 - t ** (n - 1)
    cuts = [x * t for x in cuts] + [1.0]
p = [cuts[0]] + [cuts[i] - cuts[i - 1] for i in range(1, len(cuts))]
print("(1) K=1, n=10, m=20: optimum %.6f; first, second, last masses %.6f %.6f %.6f" % (1 - f, p[0], p[1], p[-1]))


def hs(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s


@lru_cache(maxsize=None)
def S(g):
    if g <= 0: return 0.0
    a, b = hs(g); return math.log(g) + S(a) + S(b)


@lru_cache(maxsize=None)
def P(g):            # exact product of subtree sizes
    if g <= 0: return 1
    a, b = hs(g); return g * P(a) * P(b)


c = sum(2 ** -j * math.log(2 ** j - 1) for j in range(1, 200))
mx = max(S(k) - c * k for k in range(1, 200001))
print("(2) c = %.12f; max_{n<=2e5} S(n)-cn = %.3e (<=0: %s)" % (c, mx, mx <= 1e-9))
bad = [k for k in range(1, 64) if not Fr(1, P(k)) > Fr(math.factorial(k), k ** k)]
print("    V(n,n) > n!/n^n for 1<=n<=63 except:", bad)
print("(3) c < 209/210:", c < 209 / 210, " c < 19/20:", c < 0.95, "  S(1e5)/1e5 = %.6f" % (S(100000) / 100000))
