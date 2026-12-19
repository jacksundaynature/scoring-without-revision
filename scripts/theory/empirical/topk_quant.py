"""Cardinal model, objective 'separate the true top K': n i.i.d. qualities, monotone
quantiser with bin masses p_1..p_m (bottom to top).  Success iff the K-th and (K+1)-th
largest qualities fall in different bins.  Exact formula (multinomial sum), evaluated in
floating point; optimisation over the simplex (scipy, several starts).
Prints: success for uniform p, for the empirical p (m = 20), and the optimum with its bins.
Usage: python3 topk_quant.py n K m
"""
import sys, os, json
import numpy as np
from math import comb, factorial
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
n, K, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])


def fail(p):
    p = np.asarray(p, float); tot = 0.0; above = 0.0
    for i in range(m - 1, -1, -1):
        c = p[i]; B = max(0.0, 1.0 - above - c)
        for u in range(0, K):
            for w in range(K + 1 - u, n - u + 1):
                tot += factorial(n) / (factorial(u) * factorial(w) * factorial(n - u - w)) * above ** u * c ** w * B ** (n - u - w)
        above += c
    return tot


def from_z(z):
    e = np.exp(z - z.max()); return e / e.sum()


best = None
rng = np.random.default_rng(1)
for start in range(12):
    z0 = rng.normal(0, 1, m) if start else np.zeros(m)
    r = minimize(lambda z: fail(from_z(z)), z0, method="L-BFGS-B")
    if best is None or r.fun < best.fun: best = r
popt = from_z(best.x)
print("n=%d K=%d m=%d" % (n, K, m))
print("  uniform p: P(top-%d separated) = %.6f" % (K, 1 - fail([1 / m] * m)))
if m == 20:
    pe = json.load(open(os.path.join(HERE, "hist_2015.json")))["p_all"]
    print("  empirical p (2015-2025 pooled): %.6f" % (1 - fail(pe)))
print("  optimum: %.6f" % (1 - best.fun))
cum = np.cumsum(popt)
print("  optimal bin masses (bottom->top):", " ".join("%.4f" % x for x in popt))
print("  optimal cut points (quantiles):", " ".join("%.4f" % x for x in cum[:-1]))
if m == 2:
    t = 1 - K / n
    print("  closed form for m=2: cut at 1-K/n = %.4f, value C(n,K)(K/n)^K(1-K/n)^(n-K) = %.6f"
          % (t, comb(n, K) * (K / n) ** K * (1 - K / n) ** (n - K)))
