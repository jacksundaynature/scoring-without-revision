"""Calibrate the scoring model to the 2017-2025 calibration quantities, then compare the
validation quantities (not used in fitting) with the data, with model sampling intervals for a
data set of the same size (9 contests x 7 judges).

usage: python3 calibrate.py VARIANT [seed]
VARIANT: base | anchor | learn | full | r1   (see VARIANTS below)
Writes calib_VARIANT.json (fitted parameters) and prints the comparison tables.
"""
import sys, json, time
import numpy as np
import m1order as M

# calibration targets copied from out_data_targets.txt (2017-2025)
T = dict(mean=91.764, sd=2.573, lev=1.049, corr=0.554, ties=3.478, ysd=0.968, logsd=0.321)
# validation quantities copied from out_data_targets.txt (by position 1..10)
V = dict(head=[8.179, 6.866, 5.687, 4.642, 4.299, 3.970, 3.418, 3.313, 3.134, 3.075],
         exc=[None, .284, .493, .373, .224, .179, .254, .075, .075, .060],
         tie_e=[None, .060, .104, .149, .373, .328, .313, .448, .493, .582],
         ap=[.422, .321, .574, .566, .537, .462, .618, .447, .529, .476],
         pmean=[90.82, 90.43, 92.39, 92.45, 92.01, 91.27, 92.82, 91.54, 92.12, 91.79])

VARIANTS = dict(
    base=dict(rule="R3"),
    anchor=dict(rule="R3", alpha=0.0, eta=1.5),
    learn=dict(rule="R3", learn=True, lam0=2.0, delta=0.5),
    full=dict(rule="R3", alpha=0.0, eta=1.5, learn=True, lam0=2.0, delta=0.5),
    r1=dict(rule="R1"),
)


def stats(p, R):
    o = M.simulate(p, R)
    st = M.scoring_stats(o["S"])
    return dict(mean=st["mean"].mean(), sd=st["sd"].mean(), lev=st["lev"].mean(),
                corr=np.nanmean(st["corr"]), ties=st["ties"].mean(), ysd=st["mean"].std(),
                logsd=st["logsd"].std()), st, o


def fit(p, N=20000, seed=11, iters=12, fit_theta=True):
    R = M.draw(N, p["n"], p["J"], seed)
    for it in range(iters):
        s, _, _ = stats(p, R)
        p["mu"] += T["mean"] - s["mean"]
        p["kappa"] *= T["sd"] / s["sd"]
        r = (1 / T["corr"] - 1) / (1 / s["corr"] - 1)
        p["sigma"] = float(np.sqrt(max(p["sigma"] ** 2 * r, 0.01)))
        p["beta"] = float(np.sqrt(max(p["beta"] ** 2 + T["lev"] ** 2 - s["lev"] ** 2, 0.0)))
        p["zeta_sd"] = float(np.sqrt(max(p["zeta_sd"] ** 2 + T["ysd"] ** 2 - s["ysd"] ** 2, 0.0)))
        p["omega"] = float(np.sqrt(max(p["omega"] ** 2 + T["logsd"] ** 2 - s["logsd"] ** 2, 0.0)))
        if fit_theta and p["rule"] == "R3":
            p["theta"] = float(max(p["theta"] + 0.25 * (T["ties"] - s["ties"]), 0.0))
    s, _, _ = stats(p, R)
    return p, s


if __name__ == "__main__":
    var = sys.argv[1]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    t0 = time.time()
    p = dict(M.DEFAULT); p.update(VARIANTS[var]); p["theta"] = 0.3 if p["rule"] == "R3" else 0.0
    p, s = fit(p, seed=seed)
    print(f"variant {var}: fitted parameters (fit seed {seed}, N=20000 contests, J=7, n=10)")
    for k in ["mu", "kappa", "sigma", "beta", "omega", "zeta_sd", "theta", "alpha", "eta", "learn", "lam0", "delta"]:
        print(f"  {k:8s} {p[k]}")
    # fresh seed for the reported fit and the validation
    N2 = 45000
    R = M.draw(N2, p["n"], p["J"], seed + 1000)
    s2, st, o = stats(p, R)
    print(f"\nCalibration quantities (target vs model, fresh seed {seed+1000}, N={N2})")
    print("| quantity | data 2017-2025 | model |")
    print("|---|---|---|")
    for k in T:
        print(f"| {k} | {T[k]:.3f} | {s2[k]:.3f} |")
    # validation: model mean and 95% interval for blocks of 9 contests (as in the data)
    B = N2 // 9
    print("\nValidation quantities by position (data; model mean [2.5%, 97.5%] over blocks of 9 contests x 7 judges)")
    print("| k | headroom data | model | exceed prev max data | model | tied w/ earlier data | model | a' data | model | mean score data | model |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    pm = o["S"].mean(1)                                          # (N,n) mean score by position
    rows = []
    for k in range(10):
        cells = []
        for key, arr in [("head", st["head"]), ("exc", st["exc"]), ("tie_e", st["tie_e"]), ("ap", st["ap"]), ("pmean", pm)]:
            a = arr[: B * 9, k].reshape(B, 9).mean(1)
            d = V[key][k]
            ds = "-" if d is None else (f"{d:.2f}" if key in ("head", "pmean") else f"{d:.3f}")
            if key in ("exc", "tie_e") and k == 0:
                cells += [ds, "-"]
            else:
                lo, hi = np.percentile(a, [2.5, 97.5])
                fmt = "{:.2f}" if key in ("head", "pmean") else "{:.3f}"
                flag = "" if d is None or lo <= d <= hi else " *"
                cells += [ds, (fmt + " [" + fmt + ", " + fmt + "]").format(a.mean(), lo, hi) + flag]
        print(f"| {k+1} | " + " | ".join(cells) + " |")
    print("(* = data value outside the model's 95% interval for a data set of this size)")
    json.dump(p, open(f"calib_{var}.json", "w"), indent=1)
    print(f"\nelapsed {time.time()-t0:.1f}s")
