"""Accuracy (A) and fairness (F) of the formats under honest scoring.

(A) random fields q ~ N(0,1): P(selected top 3 != true top 3), P(true best advances), trigger rate, scorings used.
(F) fixed field q_i = Phi^{-1}((i - 0.5)/10), i = 1..10 (act 1 best), uniformly random running order:
    p[i,k] = P(act i advances | act i at position k).  F_raw = max_i (max_k p[i,k] - min_k p[i,k]).
    Cross-validated: the act and position pair (i,k,k') are chosen on the first half of the replicates and the
    difference is re-estimated on the second half (unbiased for the chosen pair; SE binomial, independent cells).
Usage: python3 run_af.py N_A N_F seed tau mode [set]   (set "F6": only the theory construction F6)
"""
import sys, csv, os
import numpy as np
from statistics import NormalDist
import mech, m1order as E

N_A, N_F, SEED = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
TAU = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
MODE = sys.argv[5] if len(sys.argv) > 5 else "review"
H = 2
GAMMAS = (0.0, 0.25, 0.5)
CFG = [("F1", {}), ("F2", {}), ("F3", dict(h=H)), ("F4", dict(h=H, b=1.0)), ("F4", dict(h=H, b=2.0)),
       ("F4", dict(h=H, b=4.0)), ("F5", {})]
SET = sys.argv[6] if len(sys.argv) > 6 else "main"
if SET == "F6":
    CFG = [("F6", dict(delta=1.0)), ("F6", dict(delta=100.0)), ("F6", dict(delta=1e6)), ("F6", dict(delta=float("inf")))]
BATCH = 50000
n = 10
QF = np.array([NormalDist().inv_cdf((i - 0.5) / 10) for i in range(10, 0, -1)])   # act 0 best


def label(f, kw):
    return f + ("" if not kw else "(" + ",".join(f"{k}={v:g}" for k, v in kw.items()) + ")")


def batches(N, seed, fixed):
    done, bi = 0, 0
    while done < N:
        B = min(BATCH, N - done)
        R = E.draw(B, n, 7, seed + 1000 * bi)
        rng = np.random.default_rng(seed + 1000 * bi + 7)
        rr = mech.rr_draws(rng, B, 5, n, gseed=seed + 1000 * bi + 13)
        rr["view"] = mech.views(seed + 1000 * bi + 19, B, 7, n)
        perm = None
        if fixed:
            perm = np.argsort(rng.random((B, n)), 1)            # perm[:,k] = act at position k
            R["q"] = QF[perm]
        yield R, rr, perm
        done += B; bi += 1


def outcome(fmt, kw, R, rr, gamma):
    J = mech.FORMATS[fmt][1]
    FR = mech.first_round(R, J, gamma, TAU, view=rr["view"] if fmt == "F6" else None)
    return mech.run_format(fmt, FR["S"], FR, R["q"], R["c"], R["u"], rr, gamma, TAU, MODE, **kw)


rows = []
for gamma in GAMMAS:
    for fmt, kw in CFG:
        # (A)
        wrong = best = trig = 0.0
        for R, rr, _ in batches(N_A, SEED, False):
            adv, tg, _ = outcome(fmt, kw, R, rr, gamma)
            tr = np.argsort(np.argsort(-R["q"], 1), 1)
            wrong += (~(adv == (tr < 3)).all(1)).sum()
            best += adv[tr == 0].sum()
            trig += tg.sum()
        # (F)
        cnt = np.zeros((2, n, n)); hit = np.zeros((2, n, n))
        done = 0
        for R, rr, perm in batches(N_F, SEED + 500000, True):
            adv, _, _ = outcome(fmt, kw, R, rr, gamma)
            half = (np.arange(done, done + len(perm)) >= N_F // 2).astype(int)
            for hf in (0, 1):
                m = half == hf
                P, A = perm[m], adv[m]
                for k in range(n):
                    np.add.at(cnt[hf], (P[:, k], k), 1)
                    np.add.at(hit[hf], (P[:, k], k), A[:, k])
            done += len(perm)
        p = hit / cnt
        pall = hit.sum(0) / cnt.sum(0)
        F_raw = (pall.max(1) - pall.min(1)).max()
        i = (p[0].max(1) - p[0].min(1)).argmax(); k1, k2 = p[0][i].argmax(), p[0][i].argmin()
        F_cv = p[1][i, k1] - p[1][i, k2]
        se = np.sqrt(sum(p[1][i, k] * (1 - p[1][i, k]) / cnt[1][i, k] for k in (k1, k2)))
        used = 70 if fmt in ("F1", "F2", "F5", "F6") else 50 + 20 * trig / N_A
        rows.append(dict(gamma=gamma, format=label(fmt, kw), wrong_top3=f"{wrong / N_A:.4f}",
                         se_wrong=f"{np.sqrt(wrong / N_A * (1 - wrong / N_A) / N_A):.4f}",
                         best_adv=f"{best / N_A:.4f}", trigger=f"{trig / N_A:.4f}", scorings=f"{used:.2f}",
                         F_raw=f"{F_raw:.4f}", F_cv=f"{F_cv:.4f}", se_F_cv=f"{se:.4f}",
                         F_act=int(i) + 1, F_pos=f"{k1 + 1}-{k2 + 1}"))
        print(rows[-1], flush=True)
        np.save(os.path.join("out", f"pfair_{MODE}{'_norm' if mech.NORM else ''}_tau{TAU:g}_g{gamma:g}_{label(fmt, kw)}.npy"), pall)

fn = os.path.join("out", f"af{'_F6' if SET == 'F6' else ''}_tau{TAU:g}_{MODE}{'_norm' if mech.NORM else ''}.csv")
with open(fn, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("N_A", N_A, "N_F", N_F, "seed", SEED, "tau", TAU, "mode", MODE, "norm", mech.NORM, "h", H, "->", fn)
