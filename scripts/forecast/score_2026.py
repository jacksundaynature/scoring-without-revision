#!/usr/bin/env python3
"""Pre-registered scoring of the 2026 forecast (written 2026-12-19, before the final; revised the same
day after referee report ANS-287, still before the final).

1) Freeze (done once, before the final; the output is committed with version 1):
     python3 score_2026.py --freeze            -> out/frozen_f1.json
   Full-precision F1 = main model (sigma=1, stage 2 = leader + log(1+earlier finals), posterior mode),
   pre-draw probabilities averaged uniformly over the 120 early-slot sets, nine-case repechage mixture;
   plus the conditional probability vectors for all 120 early-slot sets. Rounded tables and bootstrap
   means are not scoring inputs.

2) Score (after the final), from the organiser's first complete official results:
     python3 score_2026.py --order "A1,...,A10" --final3 "X,Y,Z" --winner "X" --source "URL"
   Names as in exact.F2026; the repechage winner is entered as 敗者復活組 (its features are not replaced).
   If an exception of the registered rule applies (cancellation, withdrawal, substitution outside the
   repechage slot, a change of the field / stage / draw rules, an official tie left unresolved):
     python3 score_2026.py --not-evaluable "reason"
   No renormalised or substituted forecast is scored; any adapted analysis is exploratory.

Primary: success iff the unrounded F1 final-three log loss (natural log, mean over the ten slots) is
strictly below -(0.3 ln 0.3 + 0.7 ln 0.7). Equality is failure. Everything else is secondary.
"""
import argparse, json, math, os, sys
import numpy as np
import exact as E

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join(HERE, "out", "frozen_f1.json")

ap = argparse.ArgumentParser()
ap.add_argument("--freeze", action="store_true")
ap.add_argument("--order"); ap.add_argument("--final3"); ap.add_argument("--winner")
ap.add_argument("--source", default="(not given)")
ap.add_argument("--not-evaluable", dest="ne", default=None)
a = ap.parse_args()

events, history = E.load()
feats, pool = E.features_2026(events, history)

def model(s2):
    D1, D2 = E.make_data(events, s2)
    return E.Model(E.fit(D1, 6), E.fit(D2, 2), feats, pool)

if a.freeze:
    m = model("full"); WS, TS = m.all_sets()
    out = dict(acts=E.F2026, win=WS.mean(0).tolist(), final3=TS.mean(0).tolist(),
               by_early_set={",".join(E.F2026[i] for i in S): dict(win=WS[j].tolist(), final3=TS[j].tolist())
                             for j, S in enumerate(E.SETS)},
               b1=m.b1.tolist(), b2=m.b2.tolist())
    json.dump(out, open(FROZEN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"frozen: {FROZEN}  win={np.round(out['win'], 6).tolist()}")
    sys.exit()

if a.ne is not None:
    print(f"NOT EVALUABLE (registered exception): {a.ne}\nNo primary verdict. Any adapted analysis is exploratory.")
    sys.exit()

def fail(msg):
    sys.exit(f"INPUT ERROR: {msg}")
if not (a.order and a.final3 and a.winner):
    fail("--order, --final3 and --winner are required (or --freeze / --not-evaluable)")
order = a.order.split(","); f3 = a.final3.split(","); win = a.winner
if len(order) != 10 or len(set(order)) != 10 or set(order) != set(E.F2026):
    fail("the order must list the ten registered slots, each exactly once")
if len(f3) != 3 or len(set(f3)) != 3 or not set(f3) <= set(E.F2026):
    fail("exactly three distinct registered slots must qualify")
if win not in f3:
    fail("the winner must be one of the three qualifiers")

fz = json.load(open(FROZEN, encoding="utf-8"))
assert fz["acts"] == E.F2026
y3 = np.array([n in f3 for n in E.F2026], float)
yw = np.array([n == win for n in E.F2026], float)

def metrics(W, T):
    W = np.asarray(W); T = np.asarray(T)
    return dict(M1=-np.mean(y3 * np.log(T) + (1 - y3) * np.log(1 - T)),
                M2=np.mean((T - y3) ** 2),
                M3=-math.log(W[E.F2026.index(win)]),
                M4=float(((W - yw) ** 2).sum()))

THRESH = -(0.3 * math.log(0.3) + 0.7 * math.log(0.7))
F1 = metrics(fz["win"], fz["final3"])
early = ",".join(E.F2026[i] for i in sorted(E.F2026.index(x) for x in order[:3]))
F2 = metrics(fz["by_early_set"][early]["win"], fz["by_early_set"][early]["final3"])
U = metrics(np.full(10, 0.1), np.full(10, 0.3))

print(f"source of results: {a.source}")
print("| forecast | M1 final-three log loss | M2 final-three Brier | M3 winner log loss | M4 winner Brier |")
print("|---|---|---|---|---|")
for lab, r in [("uniform", U), ("F1 main, pre-draw (frozen)", F1), ("F2 main, given drawn order (frozen)", F2)]:
    print(f"| {lab} | {r['M1']:.10f} | {r['M2']:.6f} | {r['M3']:.6f} | {r['M4']:.6f} |")
for s2 in ["fr1", "none"]:
    m = model(s2); WS, TS = m.all_sets()
    W2, T2, _ = E.conditional(order, m)
    for lab, r in [(f"{s2} pre-draw", metrics(WS.mean(0), TS.mean(0))), (f"{s2} given drawn order", metrics(W2, T2))]:
        print(f"| {lab} (secondary) | {r['M1']:.10f} | {r['M2']:.6f} | {r['M3']:.6f} | {r['M4']:.6f} |")

ok = F1["M1"] < THRESH
print(f"\nPRIMARY: F1 M1 = {F1['M1']:.12f} vs threshold {THRESH:.12f} -> {'SUCCESS' if ok else 'FAILURE'}")
w = np.array(fz["win"]); second = np.sort(np.unique(w))[::-1][1]
top2 = [E.F2026[i] for i in range(10) if w[i] >= second - 1e-15]
print(f"diagnostic (secondary): winner among acts with the two highest pre-draw winning probabilities "
      f"(ties included: {', '.join(top2)}): {win in top2}")
# consistency check against a fresh computation (does not change the verdict)
m = model("full"); WS, TS = m.all_sets()
print(f"check: max |recomputed - frozen| = {max(np.abs(WS.mean(0) - fz['win']).max(), np.abs(TS.mean(0) - fz['final3']).max()):.2e}")
