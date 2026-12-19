#!/usr/bin/env python3
"""Leave-one-year-out の交差検証を、実際の出番を使って厳密に(サンプリングなし)計算する。
各大会で: 段 1 の上位 k の順序 n(n-1)..(n-k+1) 通りを全て足し、段 2 の確率と掛ける。
出力: 優勝・上位 k の対数損失と Brier、的中、一様・規則との差と標準誤差、較正の表、
      出番の係数 gamma の符号を逆にした・0 にした場合の対照。
使い方: python3 cv_exact.py > out/cv_exact.txt"""
import math, itertools
import numpy as np
from exact import load, x1, fit, make_data

events, history = load()

def exact_probs(b1, b2, ev, M2):
    recs = ev["recs"]; n = len(recs); k = sum(r["finalist"] for r in recs)
    X = np.array([x1(r, int(r["order"] <= 3)) for r in recs])
    u = X @ b1; e = np.exp(u - u.max())
    lnp = np.array([math.log1p(r["nprev"]) for r in recs])
    W = np.zeros(n); T = np.zeros(n)
    for tup in itertools.permutations(range(n), k):
        p, rem = 1.0, e.sum()
        for c in tup:
            p *= e[c] / rem; rem -= e[c]
        v = np.array([(b2[0] * M2[0] if j == 0 else 0.0) + b2[1] * M2[1] * lnp[c] for j, c in enumerate(tup)])
        q = np.exp(v - v.max()); q /= q.sum()
        for j, c in enumerate(tup):
            W[c] += p * q[j]; T[c] += p
    return W, T

M2S = {"full": (1., 1.), "fr1": (1., 0.), "none": (0., 0.)}

def run_cv(s2, sigma=1.0):
    D1, D2 = make_data(events, s2)
    out = []
    for t, ev in enumerate(events):
        tr = [i for i in range(len(events)) if i != t]
        b1 = fit([D1[i] for i in tr], 6, sigma); b2 = fit([D2[i] for i in tr], 2, sigma)
        out.append((ev,) + exact_probs(b1, b2, ev, M2S[s2]))
    return out

def uniform():
    return [(ev, np.full(ev["n"], 1 / ev["n"]), np.full(ev["n"], sum(r["finalist"] for r in ev["recs"]) / ev["n"])) for ev in events]

def rule_pick(ev):
    c = [(r["nprev"], r["order"], i) for i, r in enumerate(ev["recs"]) if r["prev_top"]]
    return max(c)[2] if c else None

def rule():
    out = []
    for ev in events:
        tr = [e for e in events if e is not ev]
        hits = [int(e["recs"][rule_pick(e)]["win"]) for e in tr if rule_pick(e) is not None]
        q = (sum(hits) + 0.5) / (len(hits) + 1); n = ev["n"]; pk = rule_pick(ev)
        w = np.full(n, 1 / n) if pk is None else np.full(n, (1 - q) / (n - 1))
        if pk is not None:
            w[pk] = q
        out.append((ev, w, np.full(n, sum(r["finalist"] for r in ev["recs"]) / n)))
    return out

def per_year(res):
    """各大会の (優勝 -log p, 優勝 Brier(多クラス), 的中, 上位k 対数損失(組平均), 上位k Brier(組平均))"""
    rows = []
    for ev, w, t in res:
        y = np.array([r["win"] for r in ev["recs"]], float)
        f = np.array([r["finalist"] for r in ev["recs"]], float)
        wi = int(np.argmax(y))
        tt = np.clip(t, 1e-12, 1 - 1e-12)
        top = np.flatnonzero(np.isclose(w, w.max()))
        rows.append([-math.log(w[wi]), ((w - y) ** 2).sum(), (wi in top) / len(top),
                     -np.mean(f * np.log(tt) + (1 - f) * np.log(1 - tt)), np.mean((t - f) ** 2)])
    return np.array(rows)

res = {"uniform": uniform(), "rule": rule()}
for s2 in ["full", "fr1", "none"]:
    res[s2] = run_cv(s2)
for sg in [0.25, 0.5, 2.0]:
    res[f"full_s{sg}"] = run_cv("full", sg)

PY = {k: per_year(v) for k, v in res.items()}
cols = ["win log loss", "win Brier", "hit (expected)", "top-k log loss", "top-k Brier"]
print("# Exact leave-one-year-out CV (21 contests)")
print("| method | " + " | ".join(cols) + " |")
print("|---" * 6 + "|")
for k, A in PY.items():
    m = A.mean(0)
    print(f"| {k} | {m[0]:.4f} | {m[1]:.4f} | {A[:,2].sum():.2f}/21 | {m[3]:.4f} | {m[4]:.4f} |")
print("\n## Differences from uniform (mean over contests, SE = sd/sqrt(21), contests where method better)")
print("| method | " + " | ".join(c for c in cols if not c.startswith("hit")) + " |")
print("|---" * 5 + "|")
U = PY["uniform"]
for k, A in PY.items():
    if k == "uniform":
        continue
    cells = []
    for c in [0, 1, 3, 4]:
        d = A[:, c] - U[:, c]
        cells.append(f"{d.mean():+.4f} ± {d.std(ddof=1)/math.sqrt(len(d)):.4f} ({int((d < -1e-12).sum())}/21)")
    print(f"| {k} | " + " | ".join(cells) + " |")

print("\n## Calibration (main model, pooled over 199 act-years, out-of-sample)")
ev_w = np.concatenate([w for _, w, _ in res["full"]]); ev_t = np.concatenate([t for _, _, t in res["full"]])
yw = np.concatenate([[r["win"] for r in ev["recs"]] for ev, _, _ in res["full"]])
yt = np.concatenate([[r["finalist"] for r in ev["recs"]] for ev, _, _ in res["full"]])
for lab, p, y, edges in [("top-k", ev_t, yt, [0, .15, .25, .35, .5, 1.01]), ("win", ev_w, yw, [0, .06, .09, .12, .15, 1.01])]:
    print(f"\n### {lab}")
    print("| predicted bin | acts | mean predicted | observed rate | observed count |\n|---|---|---|---|---|")
    for a, b in zip(edges[:-1], edges[1:]):
        s = (p >= a) & (p < b)
        if s.sum():
            print(f"| [{a:.2f}, {min(b,1):.2f}) | {s.sum()} | {p[s].mean():.3f} | {y[s].mean():.3f} | {int(y[s].sum())} |")
    print(f"total: predicted {p.sum():.2f}, observed {int(y.sum())}")

print("\n## Per-contest probability given to the actual winner (main / uniform)")
print(", ".join(f"{ev['year']}:{w[[r['win'] for r in ev['recs']].index(1)]:.3f}/{1/ev['n']:.3f}" for ev, w, _ in res["full"]))
