"""(1) Information-limited misreporting (policy.py), by format, gamma and disclosure condition.

Training contests: seed SEED (N_TR contests); evaluation contests: seed SEED + 500000 (N_EV contests).
One re-review draw per contest.  For every format and gamma the policy with the largest mean advance probability
of T on the training contests is selected ("free"); separately, the policy with the largest value when the
re-review decision and the re-reviewed set are fixed at their honest values ("trigger-blind", mech.run_format
with forced=...; as in sim/, the act advancing without re-review is then the highest reported total outside the
honest set).  On the evaluation contests: gain = P(T advances | selected policy) - P(T advances | honest), paired
per contest; trigger part = gain(free) - gain(blind), paired per contest.  Also reported: the evaluation gain of
the fixed policy (3,3,all,all,3) ("simple": +3 on T, -3 on every other act, re-review manipulation).
Usage: python3 run_real.py N_TR N_EV SEED target disc [K]   (target t4|rand, disc N|A, K budget of changed scores)
"""
import sys, csv, os, time
import numpy as np
import mech, m1order as E
from policy import policies, shifted

N_TR, N_EV, SEED, TGT, DISC = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
KB = int(sys.argv[6]) if len(sys.argv) > 6 else None
H = 2
GAMMAS = (0.0, 0.25, 0.5)
CFG = [("F1", {}), ("F2", {}), ("F3", dict(h=H)), ("F4", dict(h=H, b=1.0)), ("F4", dict(h=H, b=4.0)), ("F5", {})]
n = 10
BATCH = int(os.environ.get('BATCH', 5000))
POL = policies(DISC, KB)
SIMPLE = POL.index((3, 3, 2, 3, 3, 0))     # with a budget K: +3 on T, -3 on the first K-1 acts
t0 = time.time()


def label(f, kw):
    return f + ("" if not kw else "(" + ",".join(f"{k}={v:g}" for k, v in kw.items()) + ")")


def contest_batches(N, seed):
    for bi in range(N // BATCH):
        R = E.draw(BATCH, n, 7, seed + 1000 * bi)
        rng = np.random.default_rng(seed + 1000 * bi + 11)
        tr = np.argsort(np.argsort(-R["q"], 1), 1)
        T = (tr == 3).argmax(1) if TGT == "t4" else rng.integers(0, n, BATCH)
        rr = mech.rr_draws(rng, BATCH, 5, n)
        yield R, T, rr


def advance(fmt, kw, S1, FR, R, rr, T, gamma, manD, forced):
    mp = dict(j=0, target=T, D=manD) if manD else None
    adv, _, _ = mech.run_format(fmt, S1, FR, R["q"], R["c"], R["u"], rr, gamma, 0.0, "review", manip=mp,
                                forced=forced, **kw)
    return adv[np.arange(len(T)), T]


def evaluate(N, seed, pol_idx):
    """Per (gamma, cfg): array (len(pol_idx), 2 [free, blind], N) of advance indicators."""
    out = {}
    for R, T, rr in contest_batches(N, seed):
        for gamma in GAMMAS:
            FRs = {J: mech.first_round(R, J, gamma, 0.0) for J in (5, 7)}
            for fmt, kw in CFG:
                J = mech.FORMATS[fmt][1]
                FR = FRs[J]; S = FR["S"]
                tot = S.sum(1); order = mech.top_order(tot, R["u"])
                srt = np.take_along_axis(tot, order, 1)
                forced = dict(order=order, gap=srt[:, 2] - srt[:, 3])
                key = (gamma, label(fmt, kw))
                plist = pol_idx[key] if isinstance(pol_idx, dict) else pol_idx
                A = np.zeros((len(plist), 2, BATCH), bool)
                for ii, pi in enumerate(plist):
                    pol = POL[pi]
                    S1 = shifted(S, FR, T, pol, K=KB)
                    A[ii, 0] = advance(fmt, kw, S1, FR, R, rr, T, gamma, pol[4], None)
                    A[ii, 1] = A[ii, 0] if fmt == "F1" else advance(fmt, kw, S1, FR, R, rr, T, gamma, pol[4], forced)
                out.setdefault(key, []).append(A)
        print("batch done", round(time.time() - t0), "s", flush=True)
    return {k: np.concatenate(v, axis=2).astype(np.int8) for k, v in out.items()}


# training: all policies
tr = evaluate(N_TR, SEED, list(range(len(POL))))
choice = {}
for key, A in tr.items():
    m = A.mean(2)                                   # (P, 2)
    choice[key] = (int(m[:, 0].argmax()), int(m[:, 1].argmax()), m[0, 0], m[:, 0].max(), m[:, 1].max())
# evaluation: honest (index 0 = (0,0,0,0,0,0)), selected free, selected blind, simple
assert POL[0] == (0, 0, 0, 0, 0, 0)
sel = {k: [0, v[0], v[1], SIMPLE] for k, v in choice.items()}
ev = evaluate(N_EV, SEED + 500000, sel)
rows = []
for key, A in ev.items():
    gamma, lab = key
    hon = A[0, 0].astype(float)
    gf = A[1, 0] - hon
    gb = A[2, 1] - A[0, 1]                          # blind policy under forced trigger/set vs honest (same)
    gs = A[3, 0] - hon
    tp = gf - gb
    se = lambda x: x.std(ddof=1) / np.sqrt(len(x))
    c = choice[key]
    rows.append(dict(gamma=gamma, format=lab, disc=DISC, honest=f"{hon.mean():.4f}",
                     gain=f"{gf.mean():.4f}", se_gain=f"{se(gf):.4f}",
                     gain_blind=f"{gb.mean():.4f}", trigger_part=f"{tp.mean():.4f}", se_trigger_part=f"{se(tp):.4f}",
                     gain_simple=f"{gs.mean():.4f}", se_simple=f"{se(gs):.4f}",
                     train_gain=f"{c[3] - c[2]:.4f}", policy=str(POL[c[0]]), policy_blind=str(POL[c[1]])))
    print(rows[-1], flush=True)
# paired differences in gamma (same evaluation contests)
for lab in [label(f, kw) for f, kw in CFG]:
    for gamma in GAMMAS[1:]:
        d = {}
        for key, gk in (("gain", None), ("trig", None)):
            def g(gm):
                A = ev[(gm, lab)]
                gf = A[1, 0].astype(float) - A[0, 0]
                return gf if key == "gain" else gf - (A[2, 1].astype(float) - A[0, 1])
            x = g(gamma) - g(0.0)
            d[key] = (x.mean(), x.std(ddof=1) / np.sqrt(len(x)))
        rows.append(dict(gamma=f"{gamma:g}-0", format=lab, disc=DISC, honest="", gain=f"{d['gain'][0]:.4f}",
                         se_gain=f"{d['gain'][1]:.4f}", gain_blind="", trigger_part=f"{d['trig'][0]:.4f}",
                         se_trigger_part=f"{d['trig'][1]:.4f}", gain_simple="", se_simple="", train_gain="",
                         policy="", policy_blind=""))
fn = os.path.join("out", f"real_{TGT}_{DISC}{'' if KB is None else f'_K{KB}'}{'_norm' if mech.NORM else ''}.csv")
with open(fn, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("N_TR", N_TR, "N_EV", N_EV, "seed", SEED, "target", TGT, "disc", DISC, "policies", len(POL), "->", fn,
      round(time.time() - t0), "s")
