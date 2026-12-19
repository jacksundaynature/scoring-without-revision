#!/usr/bin/env python3
"""M-1 グランプリ 2026 決勝の優勝確率(過去 21 大会の統計モデル)。

二段のモデル:
  段 1(ファーストラウンド): 上位 k 組(2001 は 2、ほかは 3)の順位を Plackett-Luce(上位 k のみ)で。
        特徴 = 経験・前年出場・過去の最終決戦進出・敗者復活(×抽選制)・出番 1〜3。
  段 2(最終決戦): 最終決戦の組の中での条件つきロジット(softmax)。
        特徴 = ファーストラウンド 1 位・経験(log(1+回数))。
係数には正規事前分布 N(0, sigma^2)(ridge)。sigma は事前に 1 と固定、ほかは感度分析。
予想は出番の一様な抽選を Monte Carlo で周辺化。区間は年単位のブートストラップ。

使い方: python3 predict.py [--boot 200] [--sims 20000] > out/predict_out.txt
"""
import csv, math, sys, argparse
from collections import defaultdict
import numpy as np

import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
# 公開リポジトリでは scripts/forecast/ から ../../data/、作業フォルダでは ../M1DATA/data/。環境変数 M1_DATA で上書き可。
DATA = _os.environ.get("M1_DATA") or next(
    (p for p in (_os.path.join(_HERE, "..", "..", "data", "m1_acts.csv"),
                 _os.path.join(_HERE, "..", "M1DATA", "data", "m1_acts.csv")) if _os.path.exists(p)),
    "m1_acts.csv")

ap = argparse.ArgumentParser()
ap.add_argument("--boot", type=int, default=200)
ap.add_argument("--sims", type=int, default=20000)
ap.add_argument("--sigma", type=float, default=1.0)
ap.add_argument("--seed", type=int, default=20261219)
ap.add_argument("--s2", default="full", choices=["full","fr1","none"], help="段 2 の特徴: full=FR1位+経験, fr1=FR1位のみ, none=最終決戦は一様")
args = ap.parse_args()
rng = np.random.default_rng(args.seed)
M2 = {"full": np.array([1.,1.]), "fr1": np.array([1.,0.]), "none": np.array([0.,0.])}[args.s2]

# ---------------- データと特徴 ----------------
rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
years = sorted({int(r["year"]) for r in rows})
by_year = defaultdict(list)
for r in rows:
    by_year[int(r["year"])].append(r)

def rank_num(p):
    return 1 if p == "優勝" else int(p.replace("位", ""))

history = defaultdict(list)  # act -> [(year, finalist, rank_num)]
events = []  # 1 大会 = dict
for y in years:
    acts = sorted(by_year[y], key=lambda r: int(r["order"]))
    n = len(acts)
    prev_year = max([yy for yy in years if yy < y], default=None)
    recs = []
    for r in acts:
        a = r["act"]
        h = history[a]
        nprev = len(h)
        recs.append(dict(
            act=a, order=int(r["order"]), total=float(r["total_published"]),
            rank=rank_num(r["placing"]), revival=int(r["revival"]),
            finalist=int(r["finalist"]), win=int(r["placing"] == "優勝"),
            fvotes=r["final_votes"],
            nprev=nprev,
            prev_top=int(any(f for (_, f, _) in h)),
            prev_year=int(any(yy == prev_year for (yy, _, _) in h)),
            drawn_era=int(y >= 2017),
        ))
    for rec in recs:
        history[rec["act"]].append((y, rec["finalist"], rec["rank"]))
    k = sum(x["finalist"] for x in recs)
    # 最終決戦の組を FR の合計点(同点は公式順位)で並べる
    fin = sorted([x for x in recs if x["finalist"]], key=lambda x: (-x["total"], x["rank"]))
    events.append(dict(year=y, n=n, k=k, recs=recs, fin=fin))

F1_NAMES = ["log1p(決勝回数)", "前年も決勝", "過去に最終決戦", "敗者復活", "敗者復活×抽選制(2017-)", "出番1〜3"]
F2_NAMES = ["FR1位", "log1p(決勝回数)"]

def x1(rec, early):
    return np.array([math.log1p(rec["nprev"]), rec["prev_year"], rec["prev_top"],
                     rec["revival"], rec["revival"] * rec["drawn_era"], early], float)

def x2(rec, fr_first):
    return np.array([fr_first, math.log1p(rec["nprev"])], float)

def stage1_data(ev):
    X = np.array([x1(r, int(r["order"] <= 3)) for r in ev["recs"]])
    idx = {id(r): i for i, r in enumerate(ev["recs"])}
    chosen = [idx[id(r)] for r in ev["fin"]]
    return X, chosen

def stage2_data(ev):
    X = np.array([x2(r, int(i == 0)) for i, r in enumerate(ev["fin"])]) * M2
    w = [i for i, r in enumerate(ev["fin"]) if r["win"]]
    assert len(w) == 1
    return X, w[0]

def pl_nll(beta, data, sigma):
    """data: list of (X, chosen_seq). 上位 k の Plackett-Luce。負の対数事後と勾配・ヘッセ。"""
    d = len(beta)
    nll, g, H = 0.0, np.zeros(d), np.zeros((d, d))
    for X, seq in data:
        alive = np.ones(len(X), bool)
        for c in seq:
            Xa = X[alive]
            u = Xa @ beta
            m = u.max()
            p = np.exp(u - m); p /= p.sum()
            nll -= X[c] @ beta - (m + math.log(np.exp(u - m).sum()))
            mu = p @ Xa
            g -= X[c] - mu
            H += (Xa * p[:, None]).T @ Xa - np.outer(mu, mu)
            alive[c] = False
    nll += beta @ beta / (2 * sigma ** 2)
    g += beta / sigma ** 2
    H += np.eye(d) / sigma ** 2
    return nll, g, H

def fit(data, d, sigma):
    b = np.zeros(d)
    for _ in range(100):
        f, g, H = pl_nll(b, data, sigma)
        step = np.linalg.solve(H, g)
        t = 1.0
        while pl_nll(b - t * step, data, sigma)[0] > f + 1e-12 and t > 1e-6:
            t /= 2
        b = b - t * step
        if np.abs(t * step).max() < 1e-10:
            break
    H = pl_nll(b, data, sigma)[2]
    return b, np.linalg.inv(H)

# ------------- 予想(出番を周辺化した Monte Carlo) -------------
def simulate(b1, b2, feats, order_fixed=None, sims=20000, k=3, rng=rng):
    """feats: list of rec-like dicts (revival 枠は rec の feature を毎回ランダムに選ぶ場合 'pool')。
    戻り値: 優勝確率, 上位3確率(各組)。order_fixed: 組 i の出番 (1-indexed) を固定する dict。"""
    n = len(feats)
    win = np.zeros(n); top = np.zeros(n)
    # 出番: 一様ランダムな置換(固定したものを除く)
    for s in range(sims // 1000):
        B = 1000
        pos = np.empty((B, n), int)
        for j in range(B):
            free_pos = [p for p in range(1, n + 1) if not order_fixed or p not in order_fixed.values()]
            perm = rng.permutation(free_pos)
            it = iter(perm)
            for i in range(n):
                pos[j, i] = order_fixed[i] if order_fixed and i in order_fixed else next(it)
        U = np.empty((B, n))
        X2base = np.empty((B, n, len(b2)))
        for i, f in enumerate(feats):
            if f.get("pool") is not None:
                pick = f["pool"][rng.integers(len(f["pool"]), size=B)]
            else:
                pick = None
            for early in (0, 1):
                pass
            if pick is None:
                base = np.array([x1(f, 0)] * B)
                nprev = np.full(B, f["nprev"])
            else:
                base = np.array([x1(f["pool_recs"][q], 0) for q in pick])
                nprev = np.array([f["pool_recs"][q]["nprev"] for q in pick])
            base[:, 5] = (pos[:, i] <= 3).astype(float)
            U[:, i] = (base * b1).sum(1)
            X2base[:, i, 1] = np.log1p(nprev)
        G = U + rng.gumbel(size=U.shape)
        ordr = np.argsort(-G, axis=1)[:, :k]  # PL の上位 k(Gumbel trick)
        for j in range(B):
            fin = ordr[j]
            top[fin] += 1
            X2 = X2base[j, fin].copy()
            X2[:, 0] = 0; X2[0, 0] = 1
            u = (X2 * b2).sum(1)
            p = np.exp(u - u.max()); p /= p.sum()
            win[fin] += p
    tot = (sims // 1000) * 1000
    return win / tot, top / tot

# ---------------- 交差検証(leave-one-year-out) ----------------
def year_probs(b1, b2, ev, sims=4000, rng=None):
    """その年の実際の出番を使った各組の優勝・上位 k 確率。"""
    feats = ev["recs"]
    fixed = {i: r["order"] for i, r in enumerate(feats)}
    return simulate(b1, b2, feats, order_fixed=fixed, sims=sims, k=ev["k"], rng=rng)

def cv(sigma, sims=4000):
    res = []
    for ev in events:
        tr = [e for e in events if e["year"] != ev["year"]]
        b1, _ = fit([stage1_data(e) for e in tr], 6, sigma)
        b2, _ = fit([(stage2_data(e)[0], [stage2_data(e)[1]]) for e in tr], 2, sigma)
        w, t = year_probs(b1, b2, ev, sims=sims, rng=np.random.default_rng(ev["year"]))
        res.append((ev, w, t))
    return res

def score(res_list, kind):
    """kind: 'model' / 'uniform' / 'rule' 。優勝の対数損失(-log p)、的中率、上位 k の対数損失(組ごと二値)。"""
    ll, hit, llt, brier = [], [], [], []
    for ev, w, t in res_list:
        n = ev["n"]
        wi = [i for i, r in enumerate(ev["recs"]) if r["win"]][0]
        ll.append(-math.log(max(w[wi], 1e-9)))
        hit.append(int(np.argmax(w) == wi))
        y = np.array([r["finalist"] for r in ev["recs"]], float)
        tt = np.clip(t, 1e-6, 1 - 1e-6)
        llt.append(-np.mean(y * np.log(tt) + (1 - y) * np.log(1 - tt)))
        brier.append(np.mean((t - y) ** 2))
    return np.mean(ll), np.mean(hit), np.mean(llt), np.mean(brier), len(hit), sum(hit)

def uniform_res():
    out = []
    for ev in events:
        n = ev["n"]
        out.append((ev, np.full(n, 1 / n), np.full(n, ev["k"] / n)))
    return out

def rule_pick(ev):
    """規則: 過去に最終決戦に進んだ組のうち、決勝回数の最多(同数は出番の遅い組)。なければ None。"""
    c = [(r["nprev"], r["order"], i) for i, r in enumerate(ev["recs"]) if r["prev_top"]]
    if not c:
        return None
    return max(c)[2]

def rule_res():
    """規則の組に確率 q、残りに一様。q は他の年での的中率(LOYO、+1/2 の平滑化)。"""
    out = []
    for ev in events:
        tr = [e for e in events if e["year"] != ev["year"]]
        hits = [int(e["recs"][rule_pick(e)]["win"]) for e in tr if rule_pick(e) is not None]
        q = (sum(hits) + 0.5) / (len(hits) + 1)
        n = ev["n"]
        pk = rule_pick(ev)
        if pk is None:
            w = np.full(n, 1 / n)
        else:
            w = np.full(n, (1 - q) / (n - 1)); w[pk] = q
        out.append((ev, w, np.full(n, ev["k"] / n)))
    return out

print("# M-1 2026 予想モデルの出力")
print(f"s2={args.s2} seed={args.seed} sigma={args.sigma} boot={args.boot} sims={args.sims}")
print(f"大会数={len(events)} 組数={sum(e['n'] for e in events)}")

# 規則の素の成績
rp = [(e["year"], rule_pick(e)) for e in events]
nr = sum(1 for y, p in rp if p is not None)
hr = sum(1 for e in events if rule_pick(e) is not None and e["recs"][rule_pick(e)]["win"])
print(f"\n規則(過去に最終決戦進出の組のうち決勝回数最多)が適用できた大会 {nr}、的中 {hr}")
# 記述統計
for key, lab in [("prev_top", "過去に最終決戦"), ("prev_year", "前年も決勝"), ("revival", "敗者復活")]:
    a = [r for e in events for r in e["recs"] if r[key]]
    print(f"{lab}: 組 {len(a)}, 優勝 {sum(r['win'] for r in a)}, 最終決戦 {sum(r['finalist'] for r in a)}")
a = [r for e in events for r in e["recs"] if r["nprev"] == 0]
print(f"初出場: 組 {len(a)}, 優勝 {sum(r['win'] for r in a)}, 最終決戦 {sum(r['finalist'] for r in a)}")
a = [r for e in events for r in e["recs"] if r["revival"] and r["drawn_era"]]
print(f"敗者復活(2017-): 組 {len(a)}, 優勝 {sum(r['win'] for r in a)}, 最終決戦 {sum(r['finalist'] for r in a)}")
a = [e for e in events if e["fin"][0]["win"]]
print(f"FR1位が優勝: {len(a)}/{len(events)}")

print("\n## 交差検証(leave-one-year-out、21 大会)")
print("| 方法 | 優勝の対数損失(平均 -log p) | 的中(最有力が優勝) | 上位k の対数損失(組ごと) | 上位k の Brier |")
print("|---|---|---|---|---|")
for lab, rs in [("一様 (1/n)", uniform_res()), ("規則(過去最終決戦×回数最多、q は他年の的中率)", rule_res())]:
    l, h, lt, br, N, H = score(rs, lab)
    print(f"| {lab} | {l:.3f} | {H}/{N} | {lt:.3f} | {br:.4f} |")
cv_store = {}
for sg in [0.25, 0.5, 1.0, 2.0]:
    rs = cv(sg)
    cv_store[sg] = rs
    l, h, lt, br, N, H = score(rs, "model")
    tag = "(主)" if sg == args.sigma else ""
    print(f"| モデル sigma={sg}{tag} | {l:.3f} | {H}/{N} | {lt:.3f} | {br:.4f} |")

# 年ごとの差(モデル主 − 一様)
rs = cv_store[args.sigma]
diffs = []
for (ev, w, t) in rs:
    wi = [i for i, r in enumerate(ev["recs"]) if r["win"]][0]
    diffs.append(-math.log(w[wi]) + math.log(1 / ev["n"]))
diffs = np.array(diffs)
print(f"\n優勝の対数損失 モデル−一様: 平均 {diffs.mean():.3f}、標準誤差 {diffs.std(ddof=1)/math.sqrt(len(diffs)):.3f}、モデルが良い年 {int((diffs<0).sum())}/{len(diffs)}")
print("年ごと(モデルの優勝者確率):", ", ".join(f"{ev['year']}:{w[[i for i,r in enumerate(ev['recs']) if r['win']][0]]:.3f}" for ev, w, t in rs))
# 上位 k も
dt = []
for (ev, w, t) in rs:
    y = np.array([r["finalist"] for r in ev["recs"]], float)
    tt = np.clip(t, 1e-6, 1 - 1e-6); u = ev["k"] / ev["n"]
    dt.append(-np.mean(y*np.log(tt)+(1-y)*np.log(1-tt)) + np.mean(y*math.log(u)+(1-y)*math.log(1-u)))
dt = np.array(dt)
print(f"上位k の対数損失 モデル−一様: 平均 {dt.mean():.4f}、標準誤差 {dt.std(ddof=1)/math.sqrt(len(dt)):.4f}、モデルが良い年 {int((dt<0).sum())}/{len(dt)}")

# ---------------- 全データで推定 ----------------
D1 = [stage1_data(e) for e in events]
D2 = [(stage2_data(e)[0], [stage2_data(e)[1]]) for e in events]
b1, C1 = fit(D1, 6, args.sigma)
b2, C2 = fit(D2, 2, args.sigma)
print("\n## 係数(事後最頻値 ± 1.96 SD、ラプラス近似)")
print("| 段 | 特徴 | 係数 | 95% 区間 |")
print("|---|---|---|---|")
for nm, b, s in zip(F1_NAMES, b1, np.sqrt(np.diag(C1))):
    print(f"| 1 FR上位 | {nm} | {b:+.3f} | [{b-1.96*s:+.3f}, {b+1.96*s:+.3f}] |")
for nm, b, s in zip(F2_NAMES, b2, np.sqrt(np.diag(C2))):
    print(f"| 2 最終決戦 | {nm} | {b:+.3f} | [{b-1.96*s:+.3f}, {b+1.96*s:+.3f}] |")

# ---------------- 2026 ----------------
# 出典で確認した過去の決勝出場(本データ 2001-2025 内)から特徴を作る。2025 = 前年。
F2026 = ["ジョックロック", "ヤーレンズ", "豪快キャプテン", "空前メテオ", "しんみ",
         "ダンビラムーチョ", "ミキ", "アインシュタイン", "真空ジェシカ"]
feats = []
for a in F2026:
    h = history[a]
    feats.append(dict(act=a, nprev=len(h), prev_top=int(any(f for _, f, _ in h)),
                      prev_year=int(any(y == 2025 for y, _, _ in h)), revival=0, drawn_era=1))
# 敗者復活枠: 2017-2025 の敗者復活組の (回数・前年・過去最終決戦) を等確率で引く(revival=1, drawn_era=1)
pool_recs = []
for e in events:
    for r in e["recs"]:
        if r["revival"] and r["drawn_era"]:
            pool_recs.append(dict(nprev=r["nprev"], prev_year=r["prev_year"], prev_top=r["prev_top"],
                                  revival=1, drawn_era=1, act=r["act"]))
feats.append(dict(act="敗者復活組(当日決定)", nprev=0, prev_top=0, prev_year=0, revival=1, drawn_era=1,
                  pool=np.arange(len(pool_recs)), pool_recs=pool_recs))
print("\n## 2026 の特徴")
print("| 組 | 決勝回数(2025 まで) | 前年も決勝 | 過去に最終決戦 |")
print("|---|---|---|---|")
for f in feats[:-1]:
    print(f"| {f['act']} | {f['nprev']} | {f['prev_year']} | {f['prev_top']} |")
print("| 敗者復活組 | 2017-2025 の敗者復活 9 組の特徴から等確率 | | |")
print("敗者復活プール:", ", ".join(f"{p['act']}({p['nprev']},{p['prev_year']},{p['prev_top']})" for p in pool_recs))

w, t = simulate(b1, b2, feats, sims=args.sims, rng=np.random.default_rng(args.seed))

# ブートストラップ(大会を復元抽出して再推定)
W, T = [], []
brng = np.random.default_rng(args.seed + 1)
for bi in range(args.boot):
    ys = brng.integers(len(events), size=len(events))
    d1 = [D1[i] for i in ys]; d2 = [D2[i] for i in ys]
    bb1, _ = fit(d1, 6, args.sigma); bb2, _ = fit(d2, 2, args.sigma)
    ww, tt = simulate(bb1, bb2, feats, sims=4000, rng=np.random.default_rng(bi))
    W.append(ww); T.append(tt)
W = np.array(W); T = np.array(T)

print("\n## 2026 予想(出番の抽選を周辺化)")
print("| 組 | 優勝確率 | 90% 区間(ブートストラップ) | 上位3確率 | 90% 区間 |")
print("|---|---|---|---|---|")
for i in np.argsort(-w):
    lo, hi = np.percentile(W[:, i], [5, 95]); tlo, thi = np.percentile(T[:, i], [5, 95])
    print(f"| {feats[i]['act']} | {w[i]:.3f} | [{lo:.3f}, {hi:.3f}] | {t[i]:.3f} | [{tlo:.3f}, {thi:.3f}] |")
print(f"合計 優勝 {w.sum():.3f}、上位3 {t.sum():.3f}")
print(f"最有力の組がブートストラップで最有力になった割合: {np.mean(np.argmax(W,1)==np.argmax(w)):.3f}")

# 出番別の表(組 i の出番を k に固定、他は一様)
print("\n## 出番 k に決まったときの優勝確率(他の組の出番は一様)")
hdr = "| 組 | " + " | ".join(str(k) for k in range(1, 11)) + " |"
print(hdr); print("|---" * 11 + "|")
tabW, tabT = {}, {}
for i in range(len(feats)):
    rowW, rowT = [], []
    for k in range(1, 11):
        ww, tt = simulate(b1, b2, feats, order_fixed={i: k}, sims=10000,
                          rng=np.random.default_rng(1000 * i + k))
        rowW.append(ww[i]); rowT.append(tt[i])
    tabW[i], tabT[i] = rowW, rowT
for i in np.argsort(-w):
    print(f"| {feats[i]['act']} | " + " | ".join(f"{v:.3f}" for v in tabW[i]) + " |")
print("\n## 出番 k に決まったときの上位3確率")
print(hdr); print("|---" * 11 + "|")
for i in np.argsort(-w):
    print(f"| {feats[i]['act']} | " + " | ".join(f"{v:.3f}" for v in tabT[i]) + " |")
