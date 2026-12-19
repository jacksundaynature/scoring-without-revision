"""Size and power of the frozen Part A procedure (run_a.procedure with run_a.SETTINGS), per contest and pooled.

Usage: python3 -I rank/check_size_a.py data rank/out MODEL R_NULL R_ALT      (MODEL = mallows | pl | thurstone)
Needs rank/out/a_year.csv from run_a.py (the calibrated scale c* of each contest).

Null truth for contest y: the model fitted to the observed contest (MAP for PL/Thurstone, MLE for Mallows) with the
dispersion scaled by the main run's c*; every judge has the observed number of judges and the observed tie pattern.
Each simulated 21-contest pool is analysed by exactly the main-run procedure (refit, calibration, B references).
Alternative (two opposed groups of judges): the first round(4J/7) judges and the remaining judges differ as follows.
  PL / Thurstone: latent values c* x fit + h_j g with h_j = +1 / -1 and g the alternating vector (+1, -1, +1, ...) over
  the fitted order, centred and scaled to root mean square 1 (the groups differ by RMS 2 in noise units);
  Mallows: the second group's centre is the fitted centre with consecutive blocks of four positions reversed.
Records per contest the p-values and z of cycles, tau_het, topbot (and tau_mean), and per pool the sums of z; the
null pool sums give a full-procedure reference for the observed pooled sums (summarize.py).
p_pooled_replicate_sum: the main run's pooled p (reference = sum of standardised replicates) for the pool.
Output: rank/out/a_size_<MODEL>.csv (one row per pool and statistic).
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_a as A  # noqa: E402
import models as M  # noqa: E402
import numpy as np  # noqa: E402

STATS = ("cycles", "tau_het", "topbot", "tau_mean")


def alt_centre(order):
    o = list(order)
    out = []
    for k in range(0, len(o) - len(o) % 4, 4):
        out += o[k:k + 4][::-1]
    return out + o[len(o) - len(o) % 4:]


def alt_g(order, n):
    g = np.zeros(n)
    for pos, a in enumerate(order):
        g[a] = 1.0 if pos % 2 == 0 else -1.0
    g -= g.mean()
    return g / np.sqrt((g ** 2).mean())


def simulate(name, fit, c, patterns, rng, alt):
    J, n = patterns.shape
    if name == "mallows":
        R = A.draw_inputs(name, J, n, rng)
        rows = M.sample_mallows_u(fit["order"], c * fit["theta"], R)
        if alt:
            k = round(4 * J / 7)
            rows[k:] = M.sample_mallows_u(alt_centre(fit["order"]), c * fit["theta"], R[k:])
        return A.impose_batch(rows[None], patterns)[0]
    base = c * (fit["lw"] if name == "pl" else fit["mu"])
    noise = A.draw_inputs(name, J, n, rng)
    lat = base[None, :] + noise
    if alt:
        order = list(np.argsort(-base, kind="stable"))
        h = np.where(np.arange(J) < round(4 * J / 7), 1.0, -1.0)
        lat = lat + h[:, None] * alt_g(order, n)[None, :]
    return A.impose_batch(np.argsort(-lat, axis=1)[None], patterns)[0]


def main():
    d, o, name = sys.argv[1], sys.argv[2], sys.argv[3]
    r_null, r_alt = int(sys.argv[4]), int(sys.argv[5])
    S = A.load(d)
    years = sorted(S)
    with open(os.path.join(o, "a_year.csv"), encoding="utf-8") as fh:
        cstar = {int(r["year"]): float(r[f"{name}_cal_scale"]) for r in csv.DictReader(fh)}
    truth = {}
    for y in years:
        prof, _ = A.contest_profiles(S, y)
        truth[y] = (A.fit_all(prof, len(prof[0]), (name,))[name], A.tie_patterns(prof))
    rng = np.random.default_rng({"mallows": 29601, "pl": 29602, "thurstone": 29603}[name])
    rows = []
    for kind, R in (("null", r_null), ("alt", r_alt)):
        for r in range(R):
            zs = {st: 0.0 for st in STATS}
            zref = {st: np.zeros(A.SETTINGS["B"]) for st in STATS}
            rej = {st: 0 for st in STATS}
            ps = {st: [] for st in STATS}
            for y in years:
                fit, pat = truth[y]
                P = simulate(name, fit, cstar[y], pat, rng, kind == "alt")
                prof = [list(map(float, row)) for row in P]
                _, _, res = A.procedure(prof, rng, A.SETTINGS, variants=("cal",), models=(name,))
                out = res[(name, "cal")]
                for st in STATS:
                    zs[st] += out[st]["z"]
                    zref[st] += out[st]["zs"]
                    rej[st] += int(out[st]["p"] < 0.05)
                    ps[st].append(out[st]["p"])
            for st in STATS:
                rows.append(dict(model=name, kind=kind, pool=r, statistic=st, z_sum=f"{zs[st]:.5f}",
                                 p_pooled_replicate_sum=f"{A.pvalue(zs[st], zref[st], dict(A.STATS)[st]):.5f}", contests_p_lt_05=rej[st],
                                 min_p=f"{min(ps[st]):.5f}", p_values=";".join(f"{p:.4f}" for p in ps[st])))
            print(kind, r, flush=True, file=sys.stderr)
            with open(os.path.join(o, f"a_size_{name}.csv"), "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)


if __name__ == "__main__":
    main()
