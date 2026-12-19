#!/usr/bin/env python3
"""Validation added after referee report ANS-287.
(a) Rolling-origin (expanding-window) validation: for each test edition, fit only on editions strictly
    earlier. Features of every training row already use only editions before that row, so no outcome
    of the test edition (or later) enters the fit.
(b) Pre-draw historical forecasts: instead of the actual running order, average exactly over the
    random draw that the rules allowed (2001 and 2017-: all acts drawn; 2002-2016: the repechage act
    fixed last, the others drawn), as in the registered 2026 criterion.
Both are computed for leave-one-edition-out (retrospective) and rolling-origin fits.
Usage: python3 rolling.py > out/rolling.txt"""
import math, itertools
import numpy as np
from exact import load, x1, fit, make_data

events, history = load()
D1, D2 = make_data(events, "full")
YEARS = [e["year"] for e in events]

def probs(b1, b2, ev, early):
    recs = ev["recs"]; n = len(recs); k = sum(r["finalist"] for r in recs)
    X = np.array([x1(r, int(i in early)) for i, r in enumerate(recs)])
    u = X @ b1; e = np.exp(u - u.max())
    lnp = np.array([math.log1p(r["nprev"]) for r in recs])
    W = np.zeros(n); T = np.zeros(n)
    for tup in itertools.permutations(range(n), k):
        p, rem = 1.0, e.sum()
        for c in tup:
            p *= e[c] / rem; rem -= e[c]
        v = np.array([(b2[0] if j == 0 else 0.0) + b2[1] * lnp[c] for j, c in enumerate(tup)])
        q = np.exp(v - v.max()); q /= q.sum()
        for j, c in enumerate(tup):
            W[c] += p * q[j]; T[c] += p
    return W, T

def forecast(b1, b2, ev, predraw):
    recs = ev["recs"]
    if not predraw:
        return probs(b1, b2, ev, {i for i, r in enumerate(recs) if r["order"] <= 3})
    fixed_last = 2002 <= ev["year"] <= 2016
    drawable = [i for i, r in enumerate(recs) if not (fixed_last and r["revival"])]
    sets = list(itertools.combinations(drawable, 3))
    W = 0; T = 0
    for S in sets:
        w, t = probs(b1, b2, ev, set(S)); W = W + w; T = T + t
    return W / len(sets), T / len(sets)

def metrics(ev, w, t):
    y = np.array([r["win"] for r in ev["recs"]], float)
    f = np.array([r["finalist"] for r in ev["recs"]], float)
    tt = np.clip(t, 1e-12, 1 - 1e-12); wi = int(np.argmax(y))
    return np.array([-math.log(w[wi]), -np.mean(f * np.log(tt) + (1 - f) * np.log(1 - tt)), np.mean((t - f) ** 2)])

def uniform_metrics(ev):
    n = ev["n"]; k = sum(r["finalist"] for r in ev["recs"])
    return metrics(ev, np.full(n, 1 / n), np.full(n, k / n))

rows = {}
for t, ev in enumerate(events):
    loo = [i for i in range(len(events)) if i != t]
    past = [i for i in range(t)]
    fits = {"LOO": (fit([D1[i] for i in loo], 6), fit([D2[i] for i in loo], 2))}
    if len(past) >= 1:
        fits["rolling"] = (fit([D1[i] for i in past], 6), fit([D2[i] for i in past], 2))
    for scheme, (b1, b2) in fits.items():
        for pd in (False, True):
            rows[(scheme, pd, ev["year"])] = metrics(ev, *forecast(b1, b2, ev, pd)) - uniform_metrics(ev)

def summary(scheme, pd, yrs):
    A = np.array([rows[(scheme, pd, y)] for y in yrs])
    se = A.std(0, ddof=1) / math.sqrt(len(yrs))
    return A, se

print("# Differences from uniform (method minus uniform; negative = better). mean ± SD/sqrt(N) [editions better]")
print("| fit | running order | test editions | N | winner log loss | final-round log loss | final-round Brier |")
print("|---|---|---|---|---|---|---|")
sets_ = {"all 21": YEARS, "2008-": [y for y in YEARS if y >= 2008], "2015-": [y for y in YEARS if y >= 2015]}
for scheme in ["LOO", "rolling"]:
    for pd in (False, True):
        for lab, yrs in sets_.items():
            yrs = [y for y in yrs if (scheme, pd, y) in rows]
            A, se = summary(scheme, pd, yrs)
            cells = [f"{A[:, c].mean():+.4f} ± {se[c]:.4f} [{int((A[:, c] < 0).sum())}]" for c in range(3)]
            print(f"| {scheme} | {'pre-draw (averaged)' if pd else 'actual'} | {lab} | {len(yrs)} | " + " | ".join(cells) + " |")
print("\n(rolling 'all 21' starts at 2002: 2001 has no earlier edition.)")
print("\n# Per edition, final-round log loss minus uniform (pre-draw): LOO / rolling")
print(", ".join(f"{y}: {rows[('LOO', True, y)][1]:+.4f} / " + (f"{rows[('rolling', True, y)][1]:+.4f}" if ('rolling', True, y) in rows else "—") for y in YEARS))
for scheme in ["LOO", "rolling"]:
    for lab, yrs in sets_.items():
        yrs = [y for y in yrs if (scheme, True, y) in rows]
        s = sum(rows[(scheme, True, y)][1] < 0 for y in yrs)
        print(f"pre-draw primary criterion met ({scheme}, {lab}): {s}/{len(yrs)}")
