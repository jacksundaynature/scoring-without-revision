"""Majority cycles and winner disagreements among three acts: simulations.

Conventions (all rules):
  * perception x_{ij}: judge j's private value of act i (continuous; no ties);
  * integer score s_{ij} = clip(rnd(L_j + f*kappa_j*x_{ij}/s0), 80, 99) (rule R1 of the order section,
    calibrated base set) with a width factor f (f=1 calibrated; 0.5 coarser; 2 finer, more clipping);
    "cont" = no rounding or clipping;
  * pairwise majority from perceptions: a beats b if more judges have x_a > x_b (J odd: no ties);
  * pairwise majority from scores: judges with s_a = s_b abstain; a beats b iff strictly more of the
    remaining judges score a higher; equal counts = no majority;
  * cycle = three strict majorities forming a cycle;  CW = Condorcet winner (strict majorities over both);
  * total-score winner: largest sum of integer scores, ties broken uniformly at random;
  * plurality winner: each judge votes for its highest-perceived act; most votes wins, ties broken
    uniformly at random.
Designs:
  P  perception model of the order section: finalists = the top 3 by q of 10 i.i.d. N(0,1) qualities;
     x = q + tau*c + sigma*e;
  H1 type bonuses (Latin square), H2 one dimension with mixed-sign weights and noise,
  H3 two dimensions with Gaussian (centrally symmetric) weights, H4 intense minority.
usage: python3 cycles_sim.py [N] [seed]
"""
import sys, json, math
import numpy as np
from scipy.stats import norm

N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 200000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 20261219
BASE = json.load(open("calib_base.json"))
JS = [5, 7, 9, 15, 51]


def beats(A, B):
    """A,B: (N,J) arrays of values (or scores). returns +1 if A wins strict majority, -1 if B, 0 if equal counts."""
    d = np.sign(A - B).sum(1)
    return np.sign(d)


def analyse(V, rng, S=None):
    """V: perceptions (N,J,3); S: integer scores (N,J,3) or None."""
    n = V.shape[0]
    out = {}
    for tag, X in (("perc", V), ("score", S)):
        if X is None: continue
        m1, m2, m3 = beats(X[..., 0], X[..., 1]), beats(X[..., 1], X[..., 2]), beats(X[..., 2], X[..., 0])
        out[f"cycle_{tag}"] = (((m1 > 0) & (m2 > 0) & (m3 > 0)) | ((m1 < 0) & (m2 < 0) & (m3 < 0))).mean()
        cw = np.full(n, -1)
        cw[(m1 > 0) & (m3 < 0)] = 0; cw[(m2 > 0) & (m1 < 0)] = 1; cw[(m3 > 0) & (m2 < 0)] = 2
        out[f"noCW_{tag}"] = (cw < 0).mean()
        if tag == "perc": CW = cw
    votes = np.stack([(V.argmax(2) == i).sum(1) for i in range(3)], 1) + 0.5 * rng.random((n, 3))
    PLU = votes.argmax(1)
    T = (S if S is not None else V).sum(1) + 0.5 * rng.random((n, 3)) * (S is not None)
    SUM = T.argmax(1)
    has = CW >= 0
    out["sum!=plu"] = (SUM != PLU).mean()
    out["sum!=CW|CW"] = (SUM[has] != CW[has]).mean()
    out["plu!=CW|CW"] = (PLU[has] != CW[has]).mean()
    out["allagree|CW"] = ((SUM[has] == CW[has]) & (PLU[has] == CW[has])).mean()
    return out, SUM, PLU, CW


def perception_design(J, f, tau, rng, cont=False):
    q = np.sort(rng.standard_normal((N, 10)), 1)[:, -3:][:, ::-1]          # finalists, best first
    p = BASE; s0 = math.sqrt(1 + tau ** 2 + p["sigma"] ** 2)
    x = (q + tau * rng.standard_normal((N, 3)))[:, None, :] + p["sigma"] * rng.standard_normal((N, J, 3))
    L = p["mu"] + p["zeta_sd"] * rng.standard_normal((N, 1, 1)) + p["beta"] * rng.standard_normal((N, J, 1))
    kap = p["kappa"] * np.exp(p["omega"] * rng.standard_normal((N, J, 1)))
    t = L + f * kap * x / s0
    S = t if cont else np.clip(np.rint(t), 80, 99)
    return x, S, q


def part_P():
    print("== P: perception model (finalists = top 3 of 10; base set sigma=%.3f)" % BASE["sigma"])
    for tau in (0.0, 0.5):
        for f, cont in ((1.0, False), (0.5, False), (2.0, False), (1.0, True)):
            lab = "cont" if cont else f"f={f}"
            for J in JS:
                rng = np.random.default_rng(SEED + J + int(10 * f) + int(100 * tau) + 1000 * cont)
                x, S, q = perception_design(J, f, tau, rng, cont)
                o, SUM, PLU, CW = analyse(x, rng, S)
                best = 0                                                    # act 0 has the highest q
                o["sum=best"] = (SUM == best).mean(); o["plu=best"] = (PLU == best).mean()
                o["CW=best"] = (CW == best).mean()
                print(f"tau={tau} {lab:5s} J={J:2d} " + " ".join(f"{k}={v:.4f}" for k, v in o.items()))
                sys.stdout.flush()


def pop_check(sample_x, name, Mpop=2000000):
    """population pairwise probabilities from a large sample of single judges."""
    rng = np.random.default_rng(SEED + 7)
    x = sample_x(rng, Mpop, 1)[:, 0, :]
    pab = (x[:, 0] > x[:, 1]).mean(); pbc = (x[:, 1] > x[:, 2]).mean(); pca = (x[:, 2] > x[:, 0]).mean()
    top = [(x.argmax(1) == i).mean() for i in range(3)]
    mean = x.mean(0)
    print(f"  {name}: population P(a>b)={pab:.4f} P(b>c)={pbc:.4f} P(c>a)={pca:.4f}; "
          f"P(top)={np.round(top,4).tolist()}; mean value={np.round(mean,4).tolist()}")


def run_hetero(name, sample_x):
    pop_check(sample_x, name)
    for J in JS + [151, 501]:
        rng = np.random.default_rng(SEED + 31 * J)
        n = N if J <= 51 else N // 10
        x = sample_x(rng, n, J)
        o, SUM, PLU, CW = analyse(x, rng, None)
        print(f"  {name} J={J:3d} cycle={o['cycle_perc']:.4f} noCW={o['noCW_perc']:.4f} "
              f"sum!=plu={o['sum!=plu']:.4f} sum!=CW|CW={o['sum!=CW|CW']:.4f} plu!=CW|CW={o['plu!=CW|CW']:.4f}")
        sys.stdout.flush()


SIG = BASE["sigma"]
LATIN = np.array([[2, 1, 0], [0, 2, 1], [1, 0, 2]], float)


def h1(rng, n, J, beta=1.5):
    g = rng.integers(0, 3, (n, J))
    return beta * LATIN[g] + SIG * rng.standard_normal((n, J, 3))


def h2_delta():
    s = SIG * math.sqrt(2)
    f = lambda d: 0.6 * norm.cdf(d / s) + 0.4 * norm.cdf(-3 * d / s) - 0.5
    lo, hi = 1e-3, 10.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return 0.5 * (lo + hi)


DSTAR = h2_delta()
D2 = 0.7 * DSTAR          # gaps D2 (a<b) and D2 (b<c); 2*D2 > DSTAR


def h2(rng, n, J):
    q = np.array([0.0, D2, 2 * D2])
    w = np.where(rng.random((n, J, 1)) < 0.6, 1.0, -3.0)
    return w * q + SIG * rng.standard_normal((n, J, 3))


def h3(rng, n, J):
    qa = np.array([[1.0, 0.0], [0.0, 1.0], [0.6, 0.6]])               # three acts in R^2
    w = np.array([1.0, 0.8]) + 0.7 * rng.standard_normal((n, J, 2))  # Gaussian weights, centre (1, 0.8)
    return w @ qa.T + SIG * rng.standard_normal((n, J, 3))


def h4(rng, n, J):
    typ = rng.random((n, J, 1)) < 0.75
    bonus = np.where(typ, np.array([1.0, 0.0, 0.0]), np.array([0.0, 4.0, 0.0]))
    q = np.array([0.0, 0.0, 0.2])
    return q + bonus + SIG * rng.standard_normal((n, J, 3))


if __name__ == "__main__":
    if "--hetero-only" not in sys.argv:
        part_P()
    print("\n== H1 Latin-square type bonuses (beta=1.5 quality SD per step), equal common quality")
    run_hetero("H1", h1)
    print(f"\n== H2 one dimension, w=+1 (60%) or -3 (40%), noise sigma; sign change of population preference at gap {DSTAR:.4f}; gaps {D2:.4f}")
    run_hetero("H2", h2)
    print("\n== H3 two dimensions, Gaussian weights (centrally symmetric about (1,0.8)); acts (1,0),(0,1),(0.6,0.6)")
    run_hetero("H3", h3)
    print("\n== H4 intense minority: 75% judges +1.0 to a, 25% +4.0 to b; c has +0.2 common quality")
    run_hetero("H4", h4)
