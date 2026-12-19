"""Theory for section 12.11 (pair comparison under R0 with an additive position penalty) and
half-widths of the swap effect.

Pair formula (Theorem 12.7): with judge slopes kappa_j fixed, K = sum kappa_j, Q = sum kappa_j^2,
  P(T_D > T_U | U at a, D at b) = Phi( (eps_ab - Delta) / nu ),
  eps_ab = s0 * J * (p_a - p_b) / K,   nu^2 = 2 tau^2 + 2 sigma^2 Q / K^2.
Unconditional values average Phi over slope draws kappa_j = kappa exp(omega nu_j) (Monte Carlo over
slopes only, 400000 draws, seed 7; the Gaussian part is exact).
Also: half-widths Delta_1/2 at which S_rev falls to half its value at Delta = 0 (bisection), and the
same from the simulations of gap_swap.py (linear interpolation on the Delta grid).
usage: python3 gap_theory.py
"""
import json
import numpy as np
from math import erf, sqrt, log



def load(name):
    return json.load(open(f"calib_{name}.json"))


def ncdf(z):
    """Standard normal cdf, Abramowitz-Stegun 7.1.26 for erf (absolute error < 1.5e-7)."""
    x = np.abs(z) / sqrt(2)
    t = 1 / (1 + 0.3275911 * x)
    y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * np.exp(-x * x)
    return 0.5 * (1 + np.sign(z) * y)


_KQ = {}


def rev_formula_np(p, eta, a_pen, b_pen, Delta, J=7, ndraw=400000, seed=7, sig_mult=1.0, tau=None):
    key = (ndraw, seed, J)
    if key not in _KQ:
        rng = np.random.default_rng(seed)
        _KQ[key] = rng.standard_normal((ndraw, J))
    kap = p["kappa"] * np.exp(p["omega"] * _KQ[key])
    sigma = p["sigma"] * sig_mult
    tau = p["tau"] if tau is None else tau
    s0 = sqrt(1 + tau ** 2 + sigma ** 2 + p["delta"] ** 2)
    K, Q = kap.sum(1), (kap ** 2).sum(1)
    eps = s0 * J * eta * (a_pen - b_pen) / K
    nu = np.sqrt(2 * tau ** 2 + 2 * sigma ** 2 * Q / K ** 2)
    return float(ncdf((eps - Delta) / nu).mean()), float(np.mean(np.abs(eps))), float(np.sqrt(np.mean(nu ** 2)))


def half_width(f, lo=0.0, hi=6.0):
    f0 = f(0.0)
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if f(mid) > f0 / 2: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)


if __name__ == "__main__":
    p = load("anchor")
    sim = json.load(open("out_gap_swap.json"))
    print("## Pair reversal under R0 + step eta=1.5 (anchor set): formula vs simulation (gap_swap.py)")
    print("| Delta | (a,b) | formula rev(a,b) | simulated rev(a,b) | formula rev(b,a) | simulated rev(b,a) |")
    print("|---|---|---|---|---|---|")
    pen = lambda k: 1.0 if k <= 3 else 0.0
    lab = "R0 + step eta=1.5 (anchor set; continuous)"
    for D in [0.0, 0.25, 0.5, 1.0, 1.5]:
        for a, b in [(1, 10), (5, 6)]:
            f1, eps, nu = rev_formula_np(p, 1.5, pen(a), pen(b), D, ndraw=100000)
            f2, _, _ = rev_formula_np(p, 1.5, pen(b), pen(a), D, ndraw=100000)
            v = sim[f"{lab}|{D}|{a}|{b}"]
            print(f"| {D} | ({a},{b}) | {f1:.4f} | {v[2]:.4f} | {f2:.4f} | {v[4]:.4f} |")
    _, eps, nu = rev_formula_np(p, 1.5, 1, 0, 0.0, ndraw=100000)
    print(f"\nanchor set: mean eps = {eps:.4f} quality SD (penalty 1.5 points per judge), rms nu = {nu:.4f}; "
          f"eps/nu = {eps/nu:.3f}")
    print(f"small-penalty limit of the half-width: nu*sqrt(2 ln 2) = {nu*sqrt(2*log(2)):.4f}")

    print("\n## Half-width Delta_1/2 of the pairwise swap effect S_rev (formula, R0, pair (1,10))")
    print("| setting | eta per judge | eps | nu | S_rev(0) | Delta_1/2 | Delta_1/2 / nu |")
    print("|---|---|---|---|---|---|---|")
    for name, sm, tau in [("anchor", 1.0, None), ("anchor, sigma x0.7", 0.7, None), ("anchor, sigma x1.3", 1.3, None), ("anchor, tau=0.5", 1.0, 0.5)]:
        for eta in [0.25, 0.5, 1.0, 1.5, 3.0]:
            f = lambda D: rev_formula_np(p, eta, 1, 0, D, ndraw=20000, sig_mult=sm, tau=tau)[0] - rev_formula_np(p, eta, 0, 1, D, ndraw=20000, sig_mult=sm, tau=tau)[0]
            _, eps, nu = rev_formula_np(p, eta, 1, 0, 0.0, ndraw=20000, sig_mult=sm, tau=tau)
            hw = half_width(f)
            print(f"| {name} | {eta} | {eps:.3f} | {nu:.3f} | {f(0.0):.3f} | {hw:.3f} | {hw/nu:.3f} |", flush=True)

    print("\n## Half-widths from the simulations (pair (1,10); linear interpolation on the grid 0,0.1,0.25,0.5,0.75,1,1.5,2)")
    print("| mechanism | S_adv max (at Delta) | Delta where |S_adv| falls to half its max | S_rev(0) | Delta_1/2 of S_rev |")
    print("|---|---|---|---|---|")
    grid = [0.0, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
    mechs = []
    for k in sim:
        m = k.split("|")[0]
        if m not in mechs: mechs.append(m)

    def interp_half(vals, ref, start):
        for i in range(start, len(grid) - 1):
            if vals[i] >= ref / 2 >= vals[i + 1]:
                return grid[i] + (grid[i + 1] - grid[i]) * (vals[i] - ref / 2) / (vals[i] - vals[i + 1])
        return float("nan")

    for m in mechs:
        sa = [abs(sim[f"{m}|{D}|1|10"][5]) for D in grid]
        sr = [sim[f"{m}|{D}|1|10"][6] for D in grid]
        i = int(np.argmax(sa))
        if sa[i] < 0.01:
            print(f"| {m} | {sa[i]:.3f} | — | {sr[0]:+.3f} | — |"); continue
        print(f"| {m} | {sa[i]:.3f} ({grid[i]}) | {interp_half(sa, sa[i], i):.2f} | {sr[0]:+.3f} | {interp_half(sr, sr[0], 0):.2f} |")
