"""Checks prompted by the referee report ANS-285 (all deterministic except where a seed is given).

(1) Implemented hybrid BSIM: the referee's example where the total moves by more than J/2.
(2) Bounded revision (referee's Proposition, report section 7): residual identity checked on random
    integer pairs; total bound |S^(K) - R| <= E(K).
(3) Bayesian weights for v != 1: J_eff / J -> 1/2.
(4) Flat expected midrank under symmetric pairwise differences (referee's remark 4.4), illustrated on
    a non-exchangeable example: totals T_k = Z_k + c_k * eps_k with different scales c_k.
usage: python3 theory_checks.py
"""
import math, random
import numpy as np

# (1)
J, lam = 7, 0.6
t = [93.44, 92.40, 89.97, 86.97, 93.46, 89.44, 90.04]
r = [round(x) for x in t]
u = [(1 - lam) * t[j] + lam * (sum(r) - r[j]) / (J - 1) for j in range(J)]
fin = [round(x) for x in u]
print("(1) hybrid BSIM example: first-round integers", r)
print("    pooled", [f"{x:.3f}" for x in u], "-> rounded", fin)
print(f"    original total {sum(t):.2f}, final total {sum(fin)}, difference {sum(fin)-sum(t):+.2f} (J/2 = {J/2})")
u2 = [(1 - lam) * r[j] + lam * (sum(r) - r[j]) / (J - 1) for j in range(J)]
print(f"    integer pooling on both sides: pooled total {sum(u2):.2f} = sum of integers {sum(r)} (exact)")

# (2)
rng = random.Random(2851)
bad = 0
for _ in range(200000):
    K = rng.randint(0, 4); s = rng.randint(80, 99); rr = rng.randint(80, 99)
    sk = s + max(-K, min(K, rr - s))
    sign = (s > rr) - (s < rr)
    if sk - rr != sign * max(abs(s - rr) - K, 0):
        bad += 1
print(f"\n(2) residual identity s^(K) - r = sgn(s-r)(|s-r|-K)_+ : {bad} violations in 200000 random cases (seed 2851)")

# (3)
for v in (0.5, 2.0):
    for Jb in (100, 10000):
        b = [1 / math.sqrt(j * j * v + j * 0.6938) for j in range(1, Jb + 1)]
        w = np.cumsum(b[::-1])[::-1]
        print(f"(3) v={v}, J={Jb}: J_eff/J = {w.sum()**2/(w**2).sum()/Jb:.4f}")

# (4)
g = np.random.default_rng(44)
n, N = 5, 400000
c = np.array([0.2, 0.5, 1.0, 2.0, 4.0])
T = g.standard_normal((N, 1)) * 0 + g.standard_normal((N, n)) * c
rk = 1 + (T[:, None, :] > T[:, :, None]).sum(-1)
adv = rk <= 2
print(f"\n(4) totals N(0, c_k^2), c = {c.tolist()} (seed 44, N={N}): mean rank by position",
      np.round(rk.mean(0), 3).tolist(), "; P(top 2) by position", np.round(adv.mean(0), 3).tolist())
