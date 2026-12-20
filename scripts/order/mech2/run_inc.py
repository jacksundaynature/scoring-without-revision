"""Incentive (I): the gain of one judge's best misreport in a grid, by format and gamma.

The manipulating judge (judge 1 of the panel) wants one act T to advance: T = the act of true rank 4 ("t4"),
or an act drawn uniformly ("rand").  It knows the other judges' first-round scores and its own honest scores
(an upper bound on its information), but not the re-review noise or the trigger noise.
Each of its first-round scores may move by at most D points (clipped to 80..99).

Grid: with L = the other acts in the honest provisional order, shifts in {-D, 0, +D} on  T,  G1 = L[0:2],
G2 = L[2],  G3 = L[3:5]: 80 nonzero first-round shift vectors.  Whenever the judge deviates, in re-review it adds
D to T and subtracts D from the other re-reviewed acts; one more strategy keeps the first round honest and
manipulates only the re-review.  82 strategies with honesty (clipping can make some of them coincide).
Information used to choose the strategy (oracle-style): the inner simulations condition on the contest's actual
qualities, common performance effects, judge levels and slopes and raw first-round perceptions, not only on the
other judges' scores.

Per contest, the advance probability of T under each strategy is estimated from M re-review draws (common random
numbers across strategies), split into halves A and B: the strategy is selected on A and its gain over honesty is
estimated on B (so the reported gain is not inflated by the selection).
"trigger-blind": the same grid, evaluated with the trigger and the re-review set fixed at their honest values
(mech.run_format, forced=...).  trigger part = gain - trigger-blind gain.
Same contests and draws for every gamma and format (paired differences, SE over contests).
F6 with finite delta: the probabilities are exact (softmax over the 120 sets), so the selection and the
evaluation use the same exact values.
Seeds: batch b uses SEED + 1000 b (+11, +13, +19 for its other streams), b = 0 .. N/250 - 1; runs meant to be
independent must use seeds whose ranges [SEED, SEED + 1000 N/250) do not overlap (check_seeds.py).
Per-contest gains (free, blind) are saved in *_pc.npz for pooling across runs.
Usage: python3 run_inc.py N M D seed target [tau mode set]   (set "F6": only the theory construction F6)

sim2 additions (this copy):
  set "K2": budget grid -- at most 2 first-round scores change: shifts in {-D,0,+D} on T and on at most one other
           act (any of the 9 others, chosen by the oracle), with re-review manipulation whenever the judge deviates;
           plus honesty and re-review-only (58 strategies).  Formats F1-F5 as in "main".
  environment MECH_CTX = both (default) | first | rr: the contrast acts in both rounds, only in the first round
           (re-review perceptions without contrast), or only in re-review (first round without contrast).
"""
import sys, csv, os, itertools
import numpy as np
import mech, m1order as E

N, M, D, SEED, TGT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
TAU = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
MODE = sys.argv[7] if len(sys.argv) > 7 else "review"
H = 2
GAMMAS = (0.0, 0.25, 0.5)
CFG = [("F1", {}), ("F2", {}), ("F3", dict(h=H)), ("F4", dict(h=H, b=1.0)), ("F4", dict(h=H, b=4.0)), ("F5", {})]
SET = sys.argv[8] if len(sys.argv) > 8 else "main"
CTX = os.environ.get("MECH_CTX", "both")
G1 = (lambda g: g) if CTX in ("both", "first") else (lambda g: 0.0)
G2 = (lambda g: g) if CTX in ("both", "rr") else (lambda g: 0.0)
if SET == "F6":
    CFG = [("F6", dict(delta=1.0)), ("F6", dict(delta=100.0)), ("F6", dict(delta=1e6)), ("F6", dict(delta=float("inf")))]
n, BATCH = 10, 250
STRATS = [(v, True) for v in itertools.product((-1, 0, 1), repeat=4)]
STRATS = [((0, 0, 0, 0), False), ((0, 0, 0, 0), True)] + [s for s in STRATS if s[0] != (0, 0, 0, 0)]
if SET == "K2":                     # (vT, other index in L or None, sign)
    STRATS = [((0, None, 0), False), ((0, None, 0), True)] + [((vT, i, sg), True) for vT in (-1, 0, 1)
              for i, sg in [(None, 0)] + [(i, sg) for i in range(9) for sg in (-1, 1)] if (vT, i) != (0, None)]


def fse(x):
    """SE with 4 decimals; values below 0.0005 (but not 0) with two significant digits."""
    return f"{x:.4f}" if (x == 0 or x >= 0.0005) else f"{x:.2g}"


def label(f, kw):
    return f + ("" if not kw else "(" + ",".join(f"{k}={v:g}" for k, v in kw.items()) + ")")


def rep(a):
    return np.repeat(a, M, axis=0)


res = {}          # (gamma, cfg) -> list of per-contest arrays
for bi in range(N // BATCH):
    R = E.draw(BATCH, n, 7, SEED + 1000 * bi)
    rng = np.random.default_rng(SEED + 1000 * bi + 11)
    tr = np.argsort(np.argsort(-R["q"], 1), 1)
    T = (tr == 3).argmax(1) if TGT == "t4" else rng.integers(0, n, BATCH)
    rr = mech.rr_draws(rng, BATCH * M, 5, n, gseed=SEED + 1000 * bi + 13)
    view = mech.views(SEED + 1000 * bi + 19, BATCH, 7, n)
    half = np.tile(np.arange(M) < M // 2, BATCH)                 # row r = contest r // M, draw r % M
    for gamma in GAMMAS:
        for fmt, kw in CFG:
            J = mech.FORMATS[fmt][1]
            FR = mech.first_round(R, J, G1(gamma), TAU, view=view if fmt == "F6" else None)
            S = FR["S"]
            tot = S.sum(1)
            order = mech.top_order(tot, R["u"])
            srt = np.take_along_axis(tot, order, 1)
            gap = srt[:, 2] - srt[:, 3]
            others = np.array([[a for a in o if a != t] for o, t in zip(order, T)])   # (B,9)
            FRr = {k: (rep(v) if isinstance(v, np.ndarray) else v) for k, v in FR.items()}
            qr, cr, ur, Tr = rep(R["q"]), rep(R["c"]), rep(R["u"]), rep(T)
            forced = dict(order=rep(order), gap=rep(gap))
            P = np.zeros((2, len(STRATS), BATCH, 2))              # (free/forced, strategy, contest, half)
            for si, (v, man) in enumerate(STRATS):
                sh = np.zeros((BATCH, n))
                sh[np.arange(BATCH), T] = v[0] * D
                if SET == "K2":
                    if v[1] is not None:
                        sh[np.arange(BATCH), others[:, v[1]]] = v[2] * D
                else:
                    for g, sl in ((1, slice(0, 2)), (2, slice(2, 3)), (3, slice(3, 5))):
                        np.put_along_axis(sh, others[:, sl], v[g] * D, 1)
                S1 = S.copy()
                S1[:, 0, :] = np.clip(S[:, 0, :] + sh, mech.Lo, mech.Hi)
                S1r = rep(S1)
                mp = dict(j=0, target=Tr, D=D) if man else None
                if fmt == "F6" and np.isfinite(kw["delta"]):        # exact probability, no inner draws
                    pe = mech.f6_prob(S1.sum(1), T, kw["delta"])
                    P[0, si, :, 0] = pe; P[0, si, :, 1] = pe; P[1, si] = P[0, si]
                    continue
                for fi, fo in enumerate((None, forced)):
                    if fmt in ("F1", "F6") and fi == 1:
                        P[1, si] = P[0, si]; continue
                    adv, _, _ = mech.run_format(fmt, S1r, FRr, qr, cr, ur, rr, G2(gamma), TAU, MODE, manip=mp, forced=fo, **kw)
                    a = adv[np.arange(BATCH * M), Tr].reshape(BATCH, M)
                    P[fi, si, :, 0] = a[:, :M // 2].mean(1); P[fi, si, :, 1] = a[:, M // 2:].mean(1)
            out = {}
            for fi, nm in ((0, "free"), (1, "blind")):
                sel = P[fi, :, :, 0].argmax(0)                    # chosen on half A (first maximiser; honest first)
                gB = P[fi, sel, np.arange(BATCH), 1] - P[fi, 0, :, 1]
                gin = P[fi].mean(-1).max(0) - P[fi, 0].mean(-1)   # in-sample maximum (upward biased)
                out[nm] = gB; out[nm + "_in"] = gin
                out[nm + "_sel"] = sel
            out["honest"] = P[0, 0].mean(-1)
            res.setdefault((gamma, label(fmt, kw)), []).append(out)
    print("batch", bi, flush=True)

rows = []
pc = {}
for (gamma, lab), L in res.items():
    cat = {k: np.concatenate([o[k] for o in L]) for k in L[0]}
    pc[(gamma, lab)] = cat
    trig = cat["free"] - cat["blind"]
    rows.append(dict(gamma=gamma, format=lab, honest=f"{cat['honest'].mean():.4f}",
                     gain=f"{cat['free'].mean():.4f}", se_gain=fse(cat['free'].std(ddof=1) / np.sqrt(len(trig))),
                     gain_blind=f"{cat['blind'].mean():.4f}",
                     trigger_part=f"{trig.mean():.4f}", se_trigger_part=f"{trig.std(ddof=1) / np.sqrt(len(trig)):.4f}",
                     gain_insample=f"{cat['free_in'].mean():.4f}",
                     share_honest_chosen=f"{(cat['free_sel'] == 0).mean():.3f}"))
    print(rows[-1])
# paired differences in gamma (same contests and draws)
for lab in sorted({l for _, l in res}):
    for gamma in GAMMAS[1:]:
        for key in ("free", "trig"):
            f = lambda g: pc[(g, lab)]["free"] - (pc[(g, lab)]["blind"] if key == "trig" else 0)
            d = f(gamma) - f(0.0)
            rows.append(dict(gamma=f"{gamma:g}-0", format=lab, honest="", gain=f"{d.mean():.4f}" if key == "free" else "",
                             se_gain=f"{d.std(ddof=1) / np.sqrt(len(d)):.4f}" if key == "free" else "",
                             gain_blind="", trigger_part=f"{d.mean():.4f}" if key == "trig" else "",
                             se_trigger_part=f"{d.std(ddof=1) / np.sqrt(len(d)):.4f}" if key == "trig" else "",
                             gain_insample="", share_honest_chosen=""))
fn = os.path.join("out", f"inc{'' if SET == 'main' else '_' + SET}_{TGT}_D{D}_tau{TAU:g}_{MODE}{'_norm' if mech.NORM else ''}"
                        f"{'' if CTX == 'both' else '_ctx' + CTX}_s{SEED}.csv")
np.savez_compressed(fn.replace(".csv", "_pc.npz"),               # per-contest values, for pooling across runs
                    **{f"{g}|{lab}|{k}": pc[(g, lab)][k] for (g, lab) in pc for k in ("free", "blind")})
with open(fn, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("set", SET, "ctx", CTX, "N", N, "M", M, "D", D, "seed", SEED, "target", TGT, "tau", TAU, "mode", MODE, "norm", mech.NORM, "h", H, "->", fn)
