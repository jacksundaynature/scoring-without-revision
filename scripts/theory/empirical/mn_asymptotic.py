"""m = n: rank-only optimum V(n,n) = 1 / prod_v |T_v| over the heap-shaped tree
(Dobrow-Fill; paper Prop. 6.1) versus the cardinal optimum n!/n^n.
Prints (1/n) log of both and the ratio, for n up to NMAX (floating point logs)."""
import sys, math
from functools import lru_cache
sys.setrecursionlimit(10000)
NMAX = int(sys.argv[1])


def heap_split(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s


@lru_cache(maxsize=None)
def logprod(g):
    if g <= 0: return 0.0
    s, t = heap_split(g)
    return math.log(g) + logprod(s) + logprod(t)


for n in [10, 20, 50, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6, 2 ** 20 - 1, 3 * 2 ** 19]:
    if n > NMAX: break
    a = logprod(n); b = math.lgamma(n + 1) - n * math.log(n)
    print("n=%d  -log V(n,n)/n = %.5f   -log card/n = %.5f   log(V/card) = %.3f" % (n, a / n, -b / n, -a - b))
c = 2 * math.log(2) + sum(2 ** -j * math.log(1 - 2 ** -j) for j in range(1, 200))
print("perfect-tree limit constant 2 log 2 + sum 2^-j log(1-2^-j) = %.6f (cardinal: 1)" % c)
