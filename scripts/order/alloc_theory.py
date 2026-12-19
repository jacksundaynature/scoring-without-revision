"""Section 12.16: formulas for allocations with a fixed number of scorings, checked against the engine.

All checks use rule R0 (continuous), disclosure N, omega = 0 (equal slopes), the base calibration,
and the designs of alloc.py (same construction and seed).  Quantities are in quality units
(score differences multiplied by s0 / kappa).
  (1) pair-difference variances: complete raw, any design raw (depends on the concurrence lambda_ab),
      BIBD least squares / within-judge centring (efficiency factor E = v(k-1)/(k(v-1))).
  (2) own-first penalty profile under random relabeling: h_r(k) = P(Hyp(9, k-1, r-1) <= 2).
  (3) Theorem 12.13 check: exact top 3 and loss, complete design versus every other design and
      aggregation, no penalty.
  (4) phase diagram: exact top 3 for complete vs r <= 3 designs over the penalty eta (own first 3) and
      the judge-level SD beta, J0 = 9; and the closed-form pair boundary.
usage: python3 alloc_theory.py [N]
"""
import sys, json, time, itertools
from math import comb, sqrt
import numpy as np
import m1order as M
import alloc as A
from gap_theory import ncdf

N = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
SEED = 2851602
n = 10


def scores(p, design, seed, Nn, cpen=0.0):
    """Engine scores for one design (as alloc.run), returning everything needed."""
    bases, relabel, r = design[0], design[1], design[2]
    g = np.random.default_rng(seed + 5)
    R = M.draw(Nn, n, 1, seed)
    q, c, u = R["q"], R["c"], R["u"]
    Mn = len(bases[0])
    D_id = g.integers(len(bases), size=Nn)
    perm = np.argsort(g.random((Nn, n)), axis=1) if relabel else np.tile(np.arange(n), (Nn, 1))
    pts = np.stack([np.array(b) for b in bases])[D_id]
    pos = np.take_along_axis(perm[:, None, :].repeat(Mn, 1), pts, axis=2)
    o = np.argsort(pos, axis=2)
    pos = np.take_along_axis(pos, o, 2); pts = np.take_along_axis(pts, o, 2)
    e = g.standard_normal((Nn, Mn, r)); b = g.standard_normal((Nn, Mn)); nu = g.standard_normal((Nn, Mn))
    rows = np.arange(Nn)[:, None, None]
    X = q[rows, pos] + p["tau"] * c[rows, pos] + p["sigma"] * e
    pj = dict(p); pj.update(n=r, J=Mn)
    Rj = dict(q=np.zeros((Nn, r)), c=np.zeros((Nn, r)), e=e, b=b, nu=nu, zeta=R["zeta"],
              d=np.zeros(Nn), u=np.zeros((Nn, r)), v=np.zeros((Nn, Mn, r)), X=X)
    if cpen > 0:
        Rj["tadd"] = -cpen * (pos < 3)
    S = M.simulate(pj, Rj)["S"]
    S_base = np.empty_like(S); np.put_along_axis(S_base, o, S, axis=2)
    Ws = [A.ls_matrix(D) for D in bases] if r >= 2 else None
    out = {}
    for agg in ("raw", "centred", "LS"):
        if r == 1 and agg != "raw":
            continue
        est_pt = A.aggregate(S_base if agg == "LS" else S, pts, D_id, Ws, r, agg, None)
        est = np.zeros((Nn, n)); np.put_along_axis(est, perm, est_pt, axis=1)
        out[agg] = est
    return out, q, u, perm, D_id, bases


def exact_loss(est, q, u):
    key = est + 1e-7 * u
    order = np.argsort(-key, axis=1)
    adv = np.zeros(q.shape, bool); np.put_along_axis(adv, order[:, :3], True, axis=1)
    tr = np.argsort(np.argsort(-q, axis=1), axis=1) + 1
    top = tr <= 3
    return (adv == top).all(1).mean(), ((q * top).sum(1) - (q * adv).sum(1)).mean()


def h(r, k):
    """P(position k is among the judge's own first 3 | the judge sees k), block a uniform r-subset."""
    if r <= 3:
        return 1.0
    K = k - 1; tot = 0.0
    for x in range(0, 3):
        if x <= K and r - 1 - x <= n - 1 - K and r - 1 - x >= 0:
            tot += comb(K, x) * comb(n - 1 - K, r - 1 - x) / comb(n - 1, r - 1)
    return tot


if __name__ == "__main__":
    t0 = time.time()
    rng = np.random.default_rng(2851601 + 99)       # same design construction as alloc.py
    designs = {J0: A.make_designs(J0, rng) for J0 in (7, 9)}
    base = A.load("base"); base.update(rule="R0", omega=0.0)
    s0 = sqrt(1 + base["tau"] ** 2 + base["sigma"] ** 2)
    kap, sig, bet, tau = base["kappa"], base["sigma"], base["beta"], base["tau"]
    bq = s0 * bet / kap
    print(f"base: s0 = {s0:.4f}, kappa = {kap:.4f}, sigma = {sig:.4f}, tau = {tau}, beta = {bet:.4f} points = {bq:.4f} quality units\n")

    print(f"## (1) Mean over pairs of Var(error_a - error_b), quality units: formula / engine (R0, N, omega = 0; N = {N}, seed {SEED})")
    print("| J0 | design | E (LS) | raw: formula / engine | LS: formula / engine | centred: engine |")
    print("|---|---|---|---|---|---|")
    worst = 0.0
    for J0 in (7, 9):
        for name, dsg in designs[J0].items():
            r = dsg[2]
            out, q, u, perm, D_id, bases = scores(base, dsg, SEED, N)
            # formula, raw: 2 tau^2 + 2 sigma^2/J0 + 2 bq^2 (J0 - lambda_ab)/J0^2, averaged over pairs and pool designs
            fr = []
            for D in bases:
                L = A.concurrence(D) if r >= 2 else np.zeros((n, n))
                iu = np.triu_indices(n, 1)
                fr.append((2 * tau ** 2 + 2 * sig ** 2 / J0 + 2 * bq ** 2 * (J0 - L[iu]) / J0 ** 2).mean())
            f_raw = float(np.mean(fr))
            def empvar(est):
                err = est * s0 / kap - q
                iu = np.triu_indices(n, 1)
                dif = err[:, iu[0]] - err[:, iu[1]]
                v = dif.var(0)
                return v.mean(), v.std() / sqrt(len(v)), dif
            vr, _, dif = empvar(out["raw"])
            se = sqrt(2 / (N * (n - 1))) * vr     # SE of a mean over pairs of isotropic contrasts (ANS-290)
            worst = max(worst, abs(vr - f_raw) / se)
            s_ls = s_c = "–"; E = "–"
            if r >= 2 and "BIBD" in dsg[3]["type"] if len(dsg) > 3 else False:
                E = n * (r - 1) / (r * (n - 1))
                f_ls = 2 * tau ** 2 + 2 * sig ** 2 / (J0 * E)
                vl = empvar(out["LS"])[0]; vc = empvar(out["centred"])[0]
                worst = max(worst, abs(vl - f_ls) / (sqrt(2 / (N * (n - 1))) * vl))
                s_ls = f"{f_ls:.4f} / {vl:.4f}"; s_c = f"{vc:.4f}"; E = f"{E:.3f}"
            elif r >= 2:
                vl = empvar(out["LS"])[0]; vc = empvar(out["centred"])[0]
                s_ls = f"– / {vl:.4f}"; s_c = f"{vc:.4f}"
            if name.startswith("complete"):
                vl = empvar(out["LS"])[0]; s_ls = f"{2*tau**2+2*sig**2/J0:.4f} / {vl:.4f}"; E = "1"
            print(f"| {J0} | {name} | {E} | {f_raw:.4f} / {vr:.4f} | {s_ls} | {s_c} |", flush=True)
    print(f"largest |formula - engine| / SE = {worst:.2f} (SE = V sqrt(2/[N(n-1)]), the SE of the mean over pairs)\n")

    print("## (2) Own-first-3 penalty under random relabeling: h_r(k) = P(position k is in the judge's own first 3)")
    print("| r | " + " | ".join(f"k={k}" for k in range(1, 11)) + " | mean |")
    print("|---|" + "---|" * 11)
    for r in (1, 2, 3, 4, 5, 6, 7, 9, 10):
        hs = [h(r, k) for k in range(1, 11)]
        print(f"| {r} | " + " | ".join(f"{x:.3f}" for x in hs) + f" | {np.mean(hs):.3f} |")
    # engine check: fraction of scorings in own first 3, by running position, balanced r=5, J0=9
    dsg = designs[9]["balanced r=5"]
    g = np.random.default_rng(SEED + 1)
    pts = np.array(dsg[0][0])
    cnt = np.zeros(n); tot = np.zeros(n)
    for _ in range(4000):
        perm = g.permutation(n); pos = np.sort(perm[pts], axis=1)
        for k in range(n):
            m = pos == k
            tot[k] += m.sum(); cnt[k] += (m & (np.arange(5)[None, :] < 3)).sum()
    print("check, BIBD r=5 J0=9 relabeled 4000 times: " + " ".join(f"{x:.3f}" for x in cnt / tot) + "\n")

    print(f"## (3) Theorem 12.13: exact top 3 / loss, R0, N, omega = 0, no penalty (N = {N})")
    print("| J0 | design | raw | centred | LS |")
    print("|---|---|---|---|---|")
    for J0 in (7, 9):
        for name, dsg in designs[J0].items():
            out, q, u, *_ = scores(base, dsg, SEED + 2, N)
            cells = []
            for agg in ("raw", "centred", "LS"):
                if agg in out:
                    ex, lo = exact_loss(out[agg], q, u); cells.append(f"{ex:.4f} / {lo:.4f}")
                else:
                    cells.append("–")
            print(f"| {J0} | {name} | " + " | ".join(cells) + " |", flush=True)
    print(f"(SE of exact top 3 about {sqrt(.25/N):.4f}; designs share the quality draws)\n")

    print(f"## (4) Phase diagram, J0 = 9, R0, omega = 0, own-first-3 step penalty eta (points); exact top 3 (N = {N//2})")
    names = ["complete r=10", "balanced r=3", "balanced r=2", "single r=1"]
    print("| beta x | eta | complete raw | BIBD r=3 raw | BIBD r=3 LS | BIBD r=2 raw | r=1 raw | best |")
    print("|---|---|---|---|---|---|---|---|")
    for bm in (0.0, 1.0, 2.0, 3.0):
        for eta in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0):
            p = dict(base); p.update(beta=bet * bm, eta=eta, eta_shape="step", eta_len=3)
            row = {}
            for name in names:
                out, q, u, *_ = scores(p, designs[9][name], SEED + 3, N // 2)
                row[f"{name} raw"] = exact_loss(out["raw"], q, u)[0]
                if name == "balanced r=3":
                    row[f"{name} LS"] = exact_loss(out["LS"], q, u)[0]
            best = max(row, key=row.get)
            print(f"| {bm} | {eta} | {row['complete r=10 raw']:.4f} | {row['balanced r=3 raw']:.4f} | {row['balanced r=3 LS']:.4f} | "
                  f"{row['balanced r=2 raw']:.4f} | {row['single r=1 raw']:.4f} | {best} |", flush=True)
    print()
    print("## Pair boundary (closed form): early act a (positions 1-3) vs late act b, Delta = q_a - q_b > 0, J0 = 9")
    print("complete: Phi((Delta - eps)/sqrt(2 tau^2 + 2 sigma^2/J0)), eps = s0 eta / kappa;  BIBD r=3 LS: Phi(Delta/sqrt(2 tau^2 + 2 sigma^2/(J0 E)));")
    print("BIBD r=3 raw: Phi(Delta/sqrt(2 tau^2 + 2 sigma^2/J0 + 2 bq^2 (J0 - lambda)/J0^2)).  eta* = smallest eta at which r=3 is at least as accurate for this pair:")
    print("| beta x | Delta | eta* vs BIBD r=3 raw | eta* vs BIBD r=3 LS |")
    print("|---|---|---|---|")
    J0 = 9; E3 = n * 2 / (3 * 9); lam3 = 2
    for bm in (0.0, 1.0, 2.0, 3.0):
        for Delta in (0.25, 0.5, 1.0):
            vc = 2 * tau ** 2 + 2 * sig ** 2 / J0
            vr = vc + 2 * (bq * bm) ** 2 * (J0 - lam3) / J0 ** 2
            vl = 2 * tau ** 2 + 2 * sig ** 2 / (J0 * E3)
            # (Delta - eps)/sqrt(vc) = Delta/sqrt(v)  =>  eps = Delta (1 - sqrt(vc/v)), eta = eps kappa / s0
            er = Delta * (1 - sqrt(vc / vr)) * kap / s0; el = Delta * (1 - sqrt(vc / vl)) * kap / s0
            print(f"| {bm} | {Delta} | {er:.3f} | {el:.3f} |")
    print(f"\nelapsed {time.time()-t0:.0f}s")
