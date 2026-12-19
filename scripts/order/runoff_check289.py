"""Checks for the ANS-289 revision of Section 12.15.
(1) J_eff below c_J^2: replay of the generator of runoff_theory.py (seed 2851502 + 1, 200000 draws per J).
(2) Cubic term at J_eff = c_J^2 (referee's expansion): P_T - P_a vs (phi(0) c_J / 6)(1 + 2(J-1)/pi - c_J^2) u^3.
(3) Conditional overturn given the total difference g (referee's Section 6): Monte Carlo of judges'
    Gaussian score differences with several means, binned by g, vs P(#{Z_j - Zbar < -g/(J v)} > J/2).
usage: python3 runoff_check289.py   (seeds fixed below)
"""
from math import comb, sqrt, pi, exp, erf
import json
import numpy as np
import m1order as M

base = dict(M.DEFAULT); base.update(json.load(open("calib_base.json")))
Phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))
phi0 = 1 / sqrt(2 * pi)

print("## (1) J_eff < c_J^2 in the 200000-draw replay")
g = np.random.default_rng(2851502 + 1)
for J in (7, 9):
    nu = g.standard_normal((200000, J))
    kap = base["kappa"] * np.exp(base["omega"] * nu)
    Jeff = kap.sum(1) ** 2 / (kap ** 2).sum(1)
    c2 = (J * comb(J - 1, (J - 1) // 2) / 2 ** (J - 1)) ** 2
    print(f"J={J}: c_J^2 = {c2!r}; below: {(Jeff < c2).sum()} / 200000; min J_eff = {Jeff.min():.4f}")

print("\n## (2) At J_eff = c_J^2: exact P_T - P_a vs cubic term")
def BJ(p, J):
    return sum(comb(J, i) * p ** i * (1 - p) ** (J - i) for i in range(J // 2 + 1, J + 1))
for J in (7, 9):
    cJ = J * comb(J - 1, (J - 1) // 2) / 2 ** (J - 1)
    coef = phi0 * cJ / 6 * (1 + 2 * (J - 1) / pi - cJ ** 2)
    for u in (0.02, 0.05, 0.1):
        diff = Phi(cJ * u) - BJ(Phi(u), J)
        print(f"J={J} u={u}: exact {diff:.3e}, cubic {coef*u**3:.3e}, coefficient {coef:.5f}")

print("\n## (3) Conditional overturn probability given total difference g (v = SD of one judge's difference)")
rng = np.random.default_rng(2891503)
for J in (7, 9):
    Z = rng.standard_normal((400000, J)); dev = Z - Z.mean(1, keepdims=True)
    D = None
    rows = []
    for m in (0.0, 0.5, 1.0):
        Dm = m + rng.standard_normal((400000, J))          # v = 1
        rows.append(Dm)
    D = np.concatenate(rows); gsum = D.sum(1); over = (D < 0).sum(1) * 2 > J
    print(f"J={J}: | g/v bin | sim (pooled means 0, .5, 1) | formula |")
    for lo in (0.0, 1.0, 2.0, 3.0, 4.0):
        sel = (gsum > lo) & (gsum <= lo + 0.25)
        gm = gsum[sel].mean()
        f = ((dev < -gm / J).sum(1) * 2 > J).mean()
        se = sqrt(f * (1 - f) / sel.sum())
        print(f"  ({lo}, {lo+0.25}] | {over[sel].mean():.4f} (n={sel.sum()}) | {f:.4f} (sim SE {se:.4f})")
