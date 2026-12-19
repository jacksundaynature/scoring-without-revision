"""Check of the referee's exact top-3 formula (ANS-288, section 6) for continuous scores (R0, regime N):
given qualities and slopes, Y_i ~ N(mu_i, v) independent, mu_i = q_i - s0 J p_i / K, v = tau^2 + sigma^2 Q / K^2,
P(i in top 3) = int f_i(t) sum_{r<=2} [z^r] prod_{l != i} (F_l(t) + (1 - F_l(t)) z) dt.
Compared with a direct simulation of the engine (rule R0) for one fixed quality vector and fixed slopes.
usage: python3 top3_exact.py
"""
import json
from math import erf, sqrt, exp, pi
import numpy as np
import m1order as M

p = dict(M.DEFAULT); p.update(json.load(open("calib_anchor.json"))); p.update(rule="R0", eta=1.5, eta_shape="step", eta_len=3)
p["omega"] = 0.0                                   # fixed common slope kappa_j = kappa
n, J = 10, 7
q = np.array([0.9, -0.3, 0.52, 1.4, 0.1, 0.52, -1.0, 0.7, 0.3, 0.6])
s0 = sqrt(1 + p["tau"] ** 2 + p["sigma"] ** 2 + p["delta"] ** 2)
K, Q = J * p["kappa"], J * p["kappa"] ** 2
pen = np.array([p["eta"] if k < 3 else 0.0 for k in range(n)])
mu = q - s0 * J * pen / K
v = p["tau"] ** 2 + p["sigma"] ** 2 * Q / K ** 2
F = lambda t, m: 0.5 * (1 + np.vectorize(erf)((t - m) / sqrt(2 * v)))
t = np.linspace(-8, 8, 16001); dt = t[1] - t[0]
exact = []
for i in range(n):
    f = np.exp(-(t - mu[i]) ** 2 / (2 * v)) / sqrt(2 * pi * v)
    poly = [np.ones_like(t), np.zeros_like(t), np.zeros_like(t)]          # coefficients of z^0..z^2
    for l in range(n):
        if l == i: continue
        Fl = F(t, mu[l]); a, b = Fl, 1 - Fl
        poly = [poly[0] * a, poly[1] * a + poly[0] * b, poly[2] * a + poly[1] * b]
    exact.append(float((f * (poly[0] + poly[1] + poly[2])).sum() * dt))
N = 400000
R = M.draw(N, n, J, 2884)
R["q"] = np.tile(q, (N, 1))
S = M.simulate(p, R)["S"]
T = S.sum(1)
adv = np.argsort(np.argsort(-T, 1), 1) < 3
sim = adv.mean(0)
print(f"fixed slopes kappa_j = {p['kappa']:.4f}, step low start 1.5 on positions 1-3, anchor set, R0; simulation N={N}, seed 2884")
print("| position | quality | exact (formula) | simulated (SE) |")
print("|---|---|---|---|")
for i in range(n):
    print(f"| {i+1} | {q[i]:+.2f} | {exact[i]:.4f} | {sim[i]:.4f} ({sqrt(sim[i]*(1-sim[i])/N):.4f}) |")
print(f"sum of exact probabilities = {sum(exact):.4f} (should be 3)")
