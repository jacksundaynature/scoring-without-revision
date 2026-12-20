"""Numerical check of the pointwise optimality of the fixed policy in F1 (ANS-301; the proof is in section_sim2.md):
for random contests and, per contest, many random feasible report vectors of one judge (each score within D of
its honest score, clipped to 80..99, integer), T advances under the fixed policy whenever it advances under the
random report.  Usage: python3 check_f1_opt.py"""
import numpy as np
import mech, m1order as E
from policy import shifted

B, REP, D = 20000, 200, 3
R = E.draw(B, 10, 7, 9100001)
rng = np.random.default_rng(9100002)
T = rng.integers(0, 10, B)
ar = np.arange(B)
viol = checked = adv_any = 0
for gamma in (0.0, 0.5):
    FR = mech.first_round(R, 7, gamma, 0.0)
    S = FR["S"]
    run = lambda S1: mech.run_format("F1", S1, FR, R["q"], R["c"], R["u"], None, gamma, 0.0, "review")[0][ar, T]
    simple = run(shifted(S, FR, T, (D, D, 2, 3, 0, 0)))
    for _ in range(REP):
        S1 = S.copy()
        S1[:, 0, :] = np.clip(S[:, 0, :] + rng.integers(-D, D + 1, (B, 10)), mech.Lo, mech.Hi)
        a = run(S1)
        viol += int((a & ~simple).sum()); checked += B; adv_any += int(a.sum())
print("report vectors checked", checked, "T advanced under them", adv_any, "cases where the fixed policy did worse", viol)
