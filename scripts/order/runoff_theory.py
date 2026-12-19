"""Section 12.15, propositions 12.9-12.10: total score versus judges' majority for one pair of acts.

Setting (R0: continuous targets, no rounding or clipping; disclosure N; tau = delta = 0; no learning):
act a (quality q_a) at position 3 and act b (q_b = q_a - Delta) at position 4; step penalty eta on
positions 1-3, so a carries the penalty and b does not.  Judge j's score difference is
  s_ja - s_jb = kappa_j (Delta + sigma (e_ja - e_jb)) / s0 - eta.
Reversal = b ahead of a.
  sum   (T):      Phi((s0 J eta - K Delta) / (sigma sqrt(2 Q))),  K = sum kappa_j, Q = sum kappa_j^2
  vote (a):       P(more than J/2 of J independent judges prefer b),  p_j = Phi((s0 eta / kappa_j - Delta)/(sigma sqrt 2))
  vote (b):       as (a) with eta = 0 (perceptions carry no penalty).
Expectations over kappa_j = kappa exp(omega nu_j) by Monte Carlo (seeded); omega = 0 is exact.
Simulation: the engine with rule R0, the pair placed at positions 3 and 4 (gap_swap.place), seed 2851502.
Also: the local (Delta -> 0) slopes of P(correct) and the equivalent number of judges of the majority.
usage: python3 runoff_theory.py [N]
"""
import sys, json, time
from math import comb, sqrt
import numpy as np
import m1order as M
from gap_swap import place
from gap_theory import ncdf

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
SEED = 2851502


def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p


def maj_gt_half(pj):
    """P(sum of independent Bernoulli(pj) > J/2); pj shape (..., J)."""
    J = pj.shape[-1]
    dist = np.zeros(pj.shape[:-1] + (J + 1,)); dist[..., 0] = 1.0
    for j in range(J):
        pjj = pj[..., j:j + 1]
        new = dist * (1 - pjj)
        new[..., 1:] += dist[..., :-1] * pjj
        dist = new
    return dist[..., J // 2 + 1:].sum(-1)


def formulas(p, J, Delta, eta, nu):
    s0 = sqrt(1 + p["tau"] ** 2 + p["sigma"] ** 2 + p["delta"] ** 2)
    kap = p["kappa"] * np.exp(p["omega"] * nu)           # (B, J)
    K, Q = kap.sum(1), (kap ** 2).sum(1)
    sg = p["sigma"]
    revT = ncdf((s0 * J * eta - K * Delta) / (sg * np.sqrt(2 * Q))).mean()
    pj = ncdf((s0 * eta / kap - Delta) / (sg * sqrt(2)))
    reva = maj_gt_half(pj).mean()
    pb = np.full((1, J), float(ncdf(np.array(-Delta / (sg * sqrt(2))))))
    revb = float(maj_gt_half(pb)[0])
    return revT, reva, revb


def simulate_pair(p, J, Delta, seed):
    R = M.draw(N, 10, J, seed)
    R2 = place(R, Delta, 3, 4)
    o = M.simulate(p, R2)
    S, X = o["S"], o["X"]
    T = S.sum(1)
    revT = (T[:, 3] > T[:, 2]).mean()
    reva = ((S[:, :, 3] > S[:, :, 2]).sum(1) * 2 > J).mean()
    revb = ((X[:, :, 3] > X[:, :, 2]).sum(1) * 2 > J).mean()
    return revT, reva, revb


if __name__ == "__main__":
    t0 = time.time()
    print("## Local efficiency of the majority (Delta -> 0, no penalty)")
    print("| J | slope factor of majority J C(J-1,(J-1)/2)/2^(J-1) | equivalent judges (factor^2) | ratio to J |")
    print("|---|---|---|---|")
    for J in (3, 5, 7, 9, 11, 101):
        f = J * comb(J - 1, (J - 1) // 2) / 2 ** (J - 1)
        print(f"| {J} | {f:.4f} | {f*f:.3f} | {f*f/J:.4f} |")
    print(f"(limit 2/pi = {2/np.pi:.4f})\n")
    g = np.random.default_rng(SEED + 1)
    base = load("base")
    for J in (7, 9):
        nu = g.standard_normal((200000, J))
        kap = base["kappa"] * np.exp(base["omega"] * nu)
        Jeff = (kap.sum(1) ** 2 / (kap ** 2).sum(1))
        print(f"J={J}, omega={base['omega']:.3f}: E[J_eff] = {Jeff.mean():.3f}, P(J_eff < majority-equivalent) = "
              f"{(Jeff < (J * comb(J-1,(J-1)//2) / 2**(J-1))**2).mean():.4f}")
    print()
    print(f"## Pair reversal: formula vs engine (R0, N, base calibration, pair at positions 3 and 4; N = {N}, seed {SEED})")
    print("| J | omega | eta | Delta | sum: formula / sim | vote (a): formula / sim | vote (b): formula / sim |")
    print("|---|---|---|---|---|---|---|")
    worst = 0.0
    for J in (7, 9):
        nu = g.standard_normal((100000, J))
        for om in (0.0, base["omega"]):
            for eta in (0.0, 1.5):
                for Delta in (0.0, 0.25, 0.5, 1.0):
                    p = dict(base); p.update(rule="R0", omega=om, J=J, eta=eta, eta_shape="step", eta_len=3)
                    fT, fa, fb = formulas(p, J, Delta, eta, nu)
                    sT, sa, sb = simulate_pair(p, J, Delta, SEED + J)
                    for f, s in ((fT, sT), (fa, sa), (fb, sb)):
                        se = sqrt(max(f * (1 - f), 1e-9) / N)
                        worst = max(worst, abs(f - s) / se)
                    print(f"| {J} | {om:.3f} | {eta} | {Delta} | {fT:.4f} / {sT:.4f} | {fa:.4f} / {sa:.4f} | {fb:.4f} / {sb:.4f} |", flush=True)
    print(f"largest |formula - sim| / SE = {worst:.2f} (kappa expectations by Monte Carlo with 100000 draws)\n")
    print("## P(correct) of the pair decision, formulas (base kappa, sigma; omega as calibrated and 0)")
    print("| J | omega | eta | Delta | sum | vote (a) | vote (b) |")
    print("|---|---|---|---|---|---|---|")
    for J in (7, 9):
        nu = g.standard_normal((100000, J))
        for om in (0.0, base["omega"]):
            for eta in (0.0, 1.5):
                for Delta in (0.1, 0.25, 0.5, 1.0, 1.5, 2.0):
                    p = dict(base); p.update(omega=om)
                    fT, fa, fb = formulas(p, J, Delta, eta, nu)
                    print(f"| {J} | {om:.3f} | {eta} | {Delta} | {1-fT:.4f} | {1-fa:.4f} | {1-fb:.4f} |")
    print(f"\nelapsed {time.time()-t0:.0f}s")
