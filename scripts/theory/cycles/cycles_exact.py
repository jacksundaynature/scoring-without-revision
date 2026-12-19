"""Majority cycles among three acts: exact finite-J computations.

Each of J judges independently ranks acts a,b,c strictly; order o (one of 6) has probability P[o].
Cyclic margins M1 = #(a>b) - #(b>a), M2 = #(b>c) - #(c>b), M3 = #(c>a) - #(a>c).
A majority cycle = all three margins > 0 or all three < 0.  The exact distribution of (M1,M2,M3)
is computed by convolution (dynamic programming over judges).

Parts:
 (1) impartial culture (P uniform): exact P(cycle) for odd J, and the limit 1/4 - 3/(2 pi) asin(1/3).
 (2) perception model: x_ij = mu_i + sigma e_ij (mu_i = common value q_i + tau c_i, e Gaussian).
     Given gaps d1 = mu_a - mu_b, d2 = mu_b - mu_c (in units of sigma), the order probabilities are
     bivariate-normal orthants; exact P(cycle | d1, d2, J).  Unconditional P(cycle) for i.i.d.
     common values N(0, s^2), s^2 = 1 + tau^2: average over gap draws (Monte Carlo over mu, exact in e).
     Local limit: J * P(cycle) -> C = sigma^2/(2 sqrt(3) s^2) * Int Int G(m1, m2) dm1 dm2, where G is
     the probability that a normal vector with means (m1, m2, -m1-m2), unit variances and correlations
     -1/3 has all coordinates of one sign.
usage: python3 cycles_exact.py
"""
import itertools, math, sys
import numpy as np
from scipy.stats import multivariate_normal, norm

ORDERS = list(itertools.permutations("abc"))      # each: tuple best..worst


def margins_of(o):
    pos = {x: k for k, x in enumerate(o)}
    s = lambda u, v: 1 if pos[u] < pos[v] else -1
    return (s("a", "b"), s("b", "c"), s("c", "a"))


STEPS = [margins_of(o) for o in ORDERS]


def cycle_prob(P, J):
    """P: 6 order probabilities (ORDERS order). Returns (P(cycle), P(some zero margin))."""
    L = 2 * J + 1
    D = np.zeros((L, L, L)); D[J, J, J] = 1.0
    for _ in range(J):
        N = np.zeros_like(D)
        for p, (s1, s2, s3) in zip(P, STEPS):
            if p == 0: continue
            N += p * np.roll(np.roll(np.roll(D, s1, 0), s2, 1), s3, 2)
        D = N
    idx = np.arange(L) - J
    pos = idx > 0; neg = idx < 0; zero = idx == 0
    cyc = D[np.ix_(pos, pos, pos)].sum() + D[np.ix_(neg, neg, neg)].sum()
    tie = 1 - D[np.ix_(~zero, ~zero, ~zero)].sum()
    return cyc, tie


def order_probs(mu, sigma=1.0):
    """P(order) for x_i = mu_i + sigma e_i, e i.i.d. N(0,1)."""
    out = []
    cov = sigma ** 2 * np.array([[2.0, -1.0], [-1.0, 2.0]])
    for o in ORDERS:
        i, j, k = ["abc".index(x) for x in o]
        m = np.array([mu[i] - mu[j], mu[j] - mu[k]])
        # P(D1 > 0, D2 > 0) = P(-D1 < 0, -D2 < 0)
        out.append(multivariate_normal(mean=-m, cov=cov).cdf(np.zeros(2)))
    P = np.array(out); return P / P.sum()


SIG3 = np.array([[1, -1 / 3, -1 / 3], [-1 / 3, 1, -1 / 3], [-1 / 3, -1 / 3, 1]])


def G(m1, m2):
    m = np.array([m1, m2, -m1 - m2])
    pp = multivariate_normal(mean=-m, cov=SIG3).cdf(np.zeros(3))
    nn = multivariate_normal(mean=m, cov=SIG3).cdf(np.zeros(3))
    return pp + nn


if __name__ == "__main__":
    print("(1) impartial culture: exact P(cycle) among 3 alternatives, J judges")
    lim = 0.25 - 3 / (2 * math.pi) * math.asin(1 / 3)
    for J in [3, 5, 7, 9, 15, 25, 51]:
        c, t = cycle_prob(np.full(6, 1 / 6), J)
        print(f"  J={J:3d}  P(cycle)={c:.6f}")
    print(f"  J=inf  1/4 - 3/(2pi) asin(1/3) = {lim:.6f}")

    print("\n(2a) perception model: P(cycle | gaps), gaps d1=mu_a-mu_b, d2=mu_b-mu_c in units of sigma")
    Js = [5, 7, 9, 15, 51]
    grid = [(0, 0), (0.05, 0.05), (0.1, 0.1), (0.2, 0.2), (0.1, 0.3), (0.3, 0.3), (0.5, 0.5), (0.2, 1.0), (1.0, 1.0)]
    print("  d1    d2   " + " ".join(f"J={J:<7d}" for J in Js) + " J=inf")
    for d1, d2 in grid:
        P = order_probs([d1 + d2, d2, 0.0])
        row = [cycle_prob(P, J)[0] for J in Js]
        lim = lim if (d1, d2) == (0, 0) else 0.0
        print(f"  {d1:4.2f} {d2:4.2f} " + " ".join(f"{r:.5f}  " for r in row) + (f"{0.25 - 3/(2*math.pi)*math.asin(1/3):.5f}" if (d1, d2) == (0, 0) else "0"))

    print("\n(2b) unconditional P(cycle), common values i.i.d. N(0, s^2), Gaussian perception noise sigma")
    print("     (Monte Carlo over values and judges: N triples per cell, seed 20261219; SE in parentheses)")
    h = 0.1; g = np.arange(-6, 6 + h / 2, h)
    IG = np.array([[G(a, b) for b in g] for a in g]).sum() * h * h
    print(f"  Int Int G = {IG:.4f}")
    Nmc = 400000
    for sigma, tau in [(0.83, 0.0), (0.83, 0.5), (1.5, 0.0)]:
        s2 = 1 + tau ** 2
        C = sigma ** 2 / (2 * math.sqrt(3) * s2) * IG
        out = []
        for J in Js + [151]:
            rng = np.random.default_rng(20261219 + J)
            cyc = 0; tot = 0
            for _ in range(Nmc // 20000):
                mu = rng.normal(0, math.sqrt(s2), (20000, 1, 3))
                x = mu + sigma * rng.standard_normal((20000, J, 3))
                m1 = np.sign(x[..., 0] - x[..., 1]).sum(1); m2 = np.sign(x[..., 1] - x[..., 2]).sum(1); m3 = np.sign(x[..., 2] - x[..., 0]).sum(1)
                cyc += (((m1 > 0) & (m2 > 0) & (m3 > 0)) | ((m1 < 0) & (m2 < 0) & (m3 < 0))).sum(); tot += 20000
            p = cyc / tot
            out.append(f"J={J}: {p:.5f}({math.sqrt(p*(1-p)/tot):.5f}) J*P={J*p:.3f}")
        print(f"  sigma={sigma} tau={tau}: " + "; ".join(out) + f";  local limit C = {C:.3f}")
        sys.stdout.flush()
