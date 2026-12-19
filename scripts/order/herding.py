"""Effective panel size under disclosure before scoring (linear Gaussian model, no rounding).

Total T = sum_j r_j is a linear combination sum_i w_i x_i of the private perceptions
x_i = q + sigma e_i (common part q, independent noises).  The ranking of acts by T has the same
law as ranking by q + sigma * sqrt(sum w^2)/sum w * e, i.e. as an independent panel of size
J_eff = (sum w)^2 / sum w^2.

(1) BSEQ naive:  r_1 = x_1,  r_j = (1-lam) x_j + lam * mean(r_1..r_{j-1})       exact rationals
(2) BSIM:        r_j = (1-lam) x_j + lam * mean_{i != j} x_i  -> all weights equal, J_eff = J
(3) BBAYES:      r_j = standardised posterior mean S_j / sqrt(j^2 v + j sigma^2), S_j = sum_{i<=j} x_i
    (unstandardised posterior mean S_j/(j+sigma^2/v) printed too)
Also: closed form of (1) through Gamma functions and the large-J behaviour.
"""
from fractions import Fraction as F
import math


def w_naive(J, lam):
    lam = F(lam)
    coef = []          # coef[j] = vector of weights of r_j on x_1..x_J
    for j in range(J):
        v = [F(0)] * J
        if j == 0:
            v[0] = F(1)
        else:
            v[j] = 1 - lam
            for i in range(J):
                v[i] += lam * sum(coef[l][i] for l in range(j)) / j
        coef.append(v)
    return [sum(coef[j][i] for j in range(J)) for i in range(J)]


def w_naive_gamma(J, lam):
    """closed form: w_i proportional to (1-lam) G(i)/G(i+lam) for i >= 2, and 1/G(1+lam) for i = 1."""
    lg = math.lgamma
    w = [math.exp(-lg(1 + lam))] + [(1 - lam) * math.exp(lg(i) - lg(i + lam)) for i in range(2, J + 1)]
    return w


def jeff(w):
    s = sum(w); s2 = sum(a * a for a in w)
    return s * s / s2


def w_bayes(J, sigma2, v=1.0, standardised=True):
    rep = [(1 / math.sqrt(j * j * v + j * sigma2)) if standardised else 1 / (j + sigma2 / v) for j in range(1, J + 1)]
    return [sum(rep[j] for j in range(i, J)) for i in range(J)]


if __name__ == "__main__":
    sigma2 = 0.8329247978596848 ** 2   # sigma of the calibrated base model (calib_base.json)
    print("J_eff under naive sequential disclosure (exact rational, printed as decimal) and closed form check")
    print("| J | lam=0 | 0.1 | 0.3 | 0.5 | 0.6 | 0.8 | 1 |")
    print("|---|---|---|---|---|---|---|---|")
    for J in (7, 9):
        row = []
        for lam in (F(0), F(1, 10), F(3, 10), F(1, 2), F(3, 5), F(4, 5), F(1)):
            w = w_naive(J, lam)
            je = jeff(w)
            wg = w_naive_gamma(J, float(lam)) if lam < 1 else None
            if wg is not None:
                assert abs(jeff(wg) - float(je)) < 1e-9, (J, lam)
            row.append(f"{float(je):.3f}")
        print(f"| {J} | " + " | ".join(row) + " |")
    J, lam = 7, F(3, 5)
    print(f"\nexample J=7, lam=3/5: J_eff = {jeff(w_naive(J, lam))} (exact) ; weights x_1..x_7 =",
          ", ".join(str(a) for a in w_naive(J, lam)))
    print("\nlarge J (closed form), J_eff / J:")
    print("| J | lam=0.3 | 0.5 | 0.6 | 0.8 | limit for lam<1/2: (1-2lam)/(1-lam)^2 at 0.3 |")
    print("|---|---|---|---|---|---|")
    for J in (10, 100, 1000, 10000, 100000):
        print(f"| {J} | " + " | ".join(f"{jeff(w_naive_gamma(J, l))/J:.4f}" for l in (0.3, 0.5, 0.6, 0.8)) + f" | {(1-0.6)/(0.7**2):.4f} |")
    print("\nBayesian sequential reports (v = 1, sigma^2 = %.4f):" % sigma2)
    print("| J | J_eff standardised | J_eff / J | J_eff unstandardised | J_eff / J |")
    print("|---|---|---|---|---|")
    for J in (7, 9, 100, 1000, 10000):
        a = jeff(w_bayes(J, sigma2)); b = jeff(w_bayes(J, sigma2, standardised=False))
        print(f"| {J} | {a:.3f} | {a/J:.4f} | {b:.3f} | {b/J:.4f} |")
    print("\nPairwise ordering accuracy for two acts with quality gap D (tau = 0): Phi(D * sqrt(J_eff/(2 sigma^2))).")
    import random
    rng = random.Random(1)
    gaps = []
    for _ in range(200000):
        xs = sorted((rng.gauss(0, 1) for _ in range(10)), reverse=True); gaps.append(xs[2] - xs[3])
    D = sum(gaps) / len(gaps)
    print(f"Example D = mean gap between the true 3rd and 4th of 10 i.i.d. N(0,1) qualities = {D:.4f} (Monte Carlo, 200000 draws, seed 1):")
    Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
    for lab, je in [("N (J=7)", 7.0), ("BSEQ lam=0.6", float(jeff(w_naive(7, F(3, 5))))),
                    ("BBAYES", jeff(w_bayes(7, sigma2))), ("lam=1 (copy first judge)", 1.0)]:
        print(f"  {lab:26s} J_eff={je:.3f}  P(correct order) = {Phi(D*math.sqrt(je/(2*sigma2))):.4f}")
