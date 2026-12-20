"""Checks for the exact two-act results (Theorems E and E', Corollary E2 of section_bounds.md).

Part 1 [computed]: Bernoulli observations, each reviewer looks at each act m times.  For the two
  swap worlds at level t (success probabilities 1/2+t+g/2 and 1/2+t-g/2, swapped), the exact optimum
  over ALL direct ex-post delta-IC mechanisms f: (tables) -> [0,1] (Bayes error, prior 1/2) is computed
  by the exact simplex and compared with (1 - J delta TV_t)/2 (Lemma C + attainment by the vote ramp).
Part 2 [computed]: min over levels t of TV_t (exact rationals on a grid of t), for the Bernoulli model.
Part 3 [simulated]: Monte Carlo of the sealed vote-ramp mechanism under Gaussian noise with constant and
  history-dependent biases, against the exact value (1-J delta)/2 + J delta Phi(-g sqrt(m/2)/sigma).
Part 4: the second difference in the exact Gaussian two-act model (closed form, evaluated in floating point).
Part 5: total budget B (no per-reviewer cap): bracket of Corollary E2, floating point.
Usage: python3 two_act.py -> out_two_act.txt
"""
import itertools, math
from fractions import Fraction as Fr
from math import comb
import numpy as np
import xlp

out = []
def pr(s=""):
    print(s); out.append(s)

Phi = lambda x: 0.5 * math.erfc(-x / math.sqrt(2))


def bern_tables(m):
    return list(itertools.product((0, 1), repeat=2 * m))  # first m: act 1 looks, last m: act 2 looks


def table_prob(tab, m, p1, p2):
    pr_ = Fr(1)
    for k, x in enumerate(tab):
        p = p1 if k < m else p2
        pr_ *= p if x == 1 else 1 - p
    return pr_


def tv_level(m, t, g):
    p_hi, p_lo = Fr(1, 2) + t + g / 2, Fr(1, 2) + t - g / 2
    s = Fr(0)
    for tab in bern_tables(m):
        a = table_prob(tab, m, p_hi, p_lo); b = table_prob(tab, m, p_lo, p_hi)
        s += max(a - b, Fr(0))
    return s


def direct_lp(J, m, t, g, delta):
    """min Bayes error over f: tables^J -> [0,1], ex-post delta-IC (one reviewer's table changes => |df|<=delta)."""
    tabs = bern_tables(m)
    prof = list(itertools.product(range(len(tabs)), repeat=J)); pid = {p: i for i, p in enumerate(prof)}
    p_hi, p_lo = Fr(1, 2) + t + g / 2, Fr(1, 2) + t - g / 2
    q0 = [table_prob(tb, m, p_hi, p_lo) for tb in tabs]  # world 0: act 1 better
    q1 = [table_prob(tb, m, p_lo, p_hi) for tb in tabs]
    n = len(prof)
    P0 = [math.prod(q0[i] for i in p) for p in prof]
    P1 = [math.prod(q1[i] for i in p) for p in prof]
    # f = P(select act 2) ; error = 1/2 [E0 f + E1 (1-f)]
    c = [(P0[i] - P1[i]) / 2 for i in range(n)]
    A, b = [], []
    for i in range(n):
        row = [Fr(0)] * n; row[i] = Fr(1); A.append(row); b.append(Fr(1))
    for p in prof:
        for j in range(J):
            for tb in range(len(tabs)):
                p2 = p[:j] + (tb,) + p[j + 1:]
                if pid[p2] <= pid[p]: continue
                for sg in (1, -1):
                    row = [Fr(0)] * n; row[pid[p]] = Fr(sg); row[pid[p2]] = Fr(-sg)
                    A.append(row); b.append(delta)
    return xlp.solve(A, b, c, Fr(1, 2))[0]


def part1():
    pr("## Part 1 [computed]: exact LP over direct ex-post delta-IC mechanisms vs (1 - J delta TV)/2")
    pr("J m t g delta | LP optimum | (1-J delta TV)/2 | match")
    for (J, m) in ((1, 1), (2, 1), (3, 1), (1, 2)):
        for (t, g) in ((Fr(0), Fr(1, 2)), (Fr(1, 10), Fr(1, 2)), (Fr(0), Fr(1, 5))):
            tv = tv_level(m, t, g)
            for d in (Fr(1, 10), Fr(1, 4)):
                if J * d > 1: continue
                v = direct_lp(J, m, t, g, d)
                f = (1 - J * d * tv) / 2
                pr(f"{J} {m} {t} {g} {d} | {v} | {f} | {v == f}")


def part2():
    pr("## Part 2 [computed]: TV_t over admissible levels t (Bernoulli, gap g, m looks per act)")
    for g in (Fr(1, 5), Fr(1, 2)):
        for m in (1, 2, 3, 5):
            tmax = Fr(1, 2) - g / 2
            grid = [tmax * Fr(k, 10) for k in range(-10, 11)]
            vals = [(t, tv_level(m, t, g)) for t in grid]
            tmin, vmin = min(vals, key=lambda z: z[1])
            pr(f"g={g} m={m}: TV at t=0 = {tv_level(m, Fr(0), g)} ({float(tv_level(m, Fr(0), g)):.6f}); "
               f"min over grid at t={tmin} value {float(vmin):.6f}; max over grid {float(max(v for _, v in vals)):.6f}")


def part3(rng):
    pr("## Part 3 [simulated]: sealed vote ramp, Gaussian noise, sigma=1, Delta=1, kappa=0.25 (g=0.5)")
    pr("J m delta bias-model | MC error +- SE | exact value (1-J delta)/2 + J delta Phi(-g sqrt(m/2)/sigma)")
    sigma, Delta, kappa = 1.0, 1.0, 0.25; g = Delta - 2 * kappa
    R = 400000
    for (J, m, d) in ((3, 1, 0.25), (7, 2, 1 / 7), (5, 4, 0.1)):
        exact = (1 - J * d) / 2 + J * d * Phi(-g * math.sqrt(m / 2) / sigma)
        for model in ("constant worst", "history"):
            th1, th2 = Delta / 2, -Delta / 2
            votes = np.zeros((R, J))
            for j in range(J):
                S1 = np.zeros(R); S2 = np.zeros(R); prev = np.zeros(R)
                for k in range(m):  # alternate looks: act 1 then act 2
                    for act in (1, 2):
                        xi = rng.standard_normal(R)
                        if model == "constant worst":
                            c = -kappa if act == 1 else kappa
                        else:  # contrast-like, depends on the previous observation of this reviewer
                            c = np.where(prev > 0, -kappa, kappa) if act == 1 else np.where(prev > 0, kappa, -kappa * 0.5)
                        x = (th1 if act == 1 else th2) + c + sigma * xi
                        if act == 1: S1 += x
                        else: S2 += x
                        prev = x
                votes[:, j] = (S1 > S2).astype(float)
            psel1 = 0.5 + d * (votes.sum(axis=1) - J / 2)
            err = 1 - psel1
            pr(f"{J} {m} {d:.4f} {model} | {err.mean():.5f} +- {err.std() / math.sqrt(R):.5f} | {exact:.5f}")


def second_difference():
    pr("## Part 4: second difference in the exact Gaussian two-act model (sigma=1, Delta=1), J delta <= 1")
    pr("e11=(1-J d)/2+J d Phi(-g s), e01 same with g=Delta, e10=Phi(-g s sqrt J), e00=Phi(-Delta s sqrt J), s=sqrt(m/2)")
    pr("J m d kappa | e00 e10 e01 e11 | robustness term = e11-e01 | e10-e00 | second difference")
    for J in (1, 3, 7, 15):
        for m in (1, 4):
            for d in sorted({min(0.1, 1 / J), 1 / J}):
                for kappa in (0.1, 0.25):
                    s = math.sqrt(m / 2); D = 1.0; g = D - 2 * kappa
                    e00 = Phi(-D * s * math.sqrt(J)); e10 = Phi(-g * s * math.sqrt(J))
                    e01 = (1 - J * d) / 2 + J * d * Phi(-D * s); e11 = (1 - J * d) / 2 + J * d * Phi(-g * s)
                    pr(f"{J} {m} {d:.4f} {kappa} | {e00:.5f} {e10:.5f} {e01:.5f} {e11:.5f} | {e11 - e01:.5f} | {e10 - e00:.5f} | {e11 - e10 - e01 + e00:+.5f}")


def total_budget():
    pr("## Part 5: total budget B, no per-reviewer cap (Corollary E2), sigma=1, g=0.5")
    pr("J delta B | lower (1-Jd)/2+Jd Phi(-g sqrt(B/2)/sigma) | random dictator (1-Jd)/2+Jd Phi(-g sqrt(B)/(2 sigma)) | spread: integer balanced caps m_j (sum_j 2 m_j = B), (1-Jd)/2+d sum_j Phi(-g sqrt(m_j/2)/sigma)")
    g = 0.5
    for J, d in ((3, 0.25), (7, 1 / 7)):
        for B in (14, 70, 280):
            assert B % 2 == 0
            lo = (1 - J * d) / 2 + J * d * Phi(-g * math.sqrt(B / 2))
            rd = (1 - J * d) / 2 + J * d * Phi(-g * math.sqrt(B) / 2)
            q, r = divmod(B // 2, J)
            ms = [q + 1] * r + [q] * (J - r)
            sp = (1 - J * d) / 2 + d * sum(Phi(-g * math.sqrt(mj / 2)) for mj in ms)
            pr(f"{J} {d:.4f} {B} | {lo:.5f} | {rd:.5f} | {sp:.8f} caps {tuple(ms)}")


if __name__ == "__main__":
    part1(); part2(); part3(np.random.default_rng(20261220)); second_difference(); total_budget()
    with open("out_two_act.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")
