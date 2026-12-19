"""Size and power of the frozen Part B second-axis procedure (r_2 against the shrunk one-factor reference, with the
main-run settings B = 2000, ncal = 200 of run_b.py), per contest and pooled over the 21 contests.

Usage: python3 -I rank/check_size_b.py data rank/out R_NULL R_ALT
Needs rank/out/b_year.csv (the shrinkage kappa of each contest).
Truth for contest y: the one-factor model fitted to the observed table, loadings multiplied by the main run's kappa,
on each judge's own mean and SD, rounded to integers.  Alternative with strength delta:
  X_ij = round(m_j + sd_j (f_i kappa l_j + delta h_j g_i + sqrt(psi_j) e_ij)),
with g the centred square of f scaled to mean square 1 and h_j = +1 for the first round(4J/7) judges, -1 otherwise
(the shape of the referee's benchmark, transferred to each contest's fitted factor).  delta = 0 is the null.
Each simulated table is analysed by exactly run_b's procedure (refit, kappa by bisection, B fresh tables).
Output: rank/out/b_size.csv (one row per pool).
"""
import csv
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_b import load, standardise, onefactor_test  # noqa: E402
import numpy as np  # noqa: E402

B_MAIN = 2000
NCAL = 200
DELTAS = (0.0, 0.2, 0.5, 1.0)


def fit(X):
    n, J = X.shape
    Z = standardise(X)
    U, s, Vt = np.linalg.svd(Z, full_matrices=False)
    f = math.sqrt(n) * U[:, 0]
    lam = s[0] * Vt[0] / math.sqrt(n)
    if lam.sum() < 0:
        lam, f = -lam, -f
    return s, f, lam


def procedure(X, rng):
    s, f, lam = fit(X)
    mj, sdj = X.mean(axis=0), X.std(axis=0)
    one, kappa = onefactor_test(f, lam, mj, sdj, s[0], rng, B_MAIN, ncal=NCAL)
    r2 = s[1] ** 2 / (s[1:] ** 2).sum()
    v = one[:, 2]
    return (1 + (v >= r2 - 1e-12).sum()) / (B_MAIN + 1), (r2 - v.mean()) / v.std(), (v - v.mean()) / v.std()


def main():
    d, o = sys.argv[1], sys.argv[2]
    r_null, r_alt = int(sys.argv[3]), int(sys.argv[4])
    S = load(d)
    years = sorted(S)
    with open(os.path.join(o, "b_year.csv"), encoding="utf-8") as fh:
        kap = {int(r["year"]): float(r["onefactor_shrink"]) for r in csv.DictReader(fh)}
    truth = {}
    for y in years:
        judges = list(S[y])
        acts = list(S[y][judges[0]])
        X = np.array([[S[y][j][a] for j in judges] for a in acts], float)
        s, f, lam = fit(X)
        n, J = X.shape
        g = f ** 2 - (f ** 2).mean()
        g = g / math.sqrt((g ** 2).mean())
        h = np.where(np.arange(J) < round(4 * J / 7), 1.0, -1.0)
        L = kap[y] * lam
        truth[y] = (X.mean(axis=0), X.std(axis=0), f, L, np.sqrt(np.clip(1 - L ** 2, 0, None)), g, h)
    rng = np.random.default_rng(29620)
    rows = []
    for delta in DELTAS:
        for r in range(r_null if delta == 0 else r_alt):
            zs, rej, ps, zref = 0.0, 0, [], np.zeros(B_MAIN)
            for y in years:
                mj, sdj, f, L, sp, g, h = truth[y]
                n, J = len(f), len(L)
                while True:
                    Xs = np.rint(mj + sdj * (f[:, None] * L[None, :] + delta * g[:, None] * h[None, :]
                                             + rng.standard_normal((n, J)) * sp[None, :]))
                    if (Xs.std(axis=0) > 0).all():
                        break
                p, z, zr = procedure(Xs, rng)
                zs += z
                zref += zr
                rej += int(p < 0.05)
                ps.append(p)
            rows.append(dict(delta=delta, pool=r, z_sum=f"{zs:.5f}", p_pooled_replicate_sum=f"{(1 + (zref >= zs - 1e-12).sum()) / (B_MAIN + 1):.5f}", contests_p_lt_05=rej, min_p=f"{min(ps):.5f}",
                             p_values=";".join(f"{p:.4f}" for p in ps)))
            print(delta, r, flush=True, file=sys.stderr)
            with open(os.path.join(o, "b_size.csv"), "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)


if __name__ == "__main__":
    main()
