#!/usr/bin/env python3
"""出番の並びを全列挙した厳密計算(サンプリングなし)。

モデルは predict.py と同じ(段 1: 上位 3 の Plackett-Luce、段 2: 最終決戦の softmax)。
段 1 の効用は u_i = a_i + gamma * [出番_i <= 3]。出番の項は自分の出番だけに依るが、
PL の分母 sum_j exp(u_j) は全組の出番に依るので、並びを平均するには一般には全列挙が要る。
ただし u は「1〜3 番目に入る 3 組の集合 S」だけで決まる(1〜3 番目の中の順、4〜10 番目の中の順は
効用を変えない)ので、10! = 3,628,800 通りは C(10,3) = 120 個の集合に縮約され、
各集合は 3!*7! = 30,240 通りに当たる。各 S について上位 3 の 720 通りの順序を全て足して厳密に計算する。
敗者復活枠の特徴は 2017-2025 の敗者復活 9 組から等確率(9 通りを厳密に平均)。

縮約が正しいことは --verify で 10! 通りを itertools で実際に列挙して確かめる。

使い方:
  python3 exact.py [--s2 full|fr1|none] [--boot 200] [--verify]   表を出力
  python3 exact.py --prefix "真空ジェシカ,敗者復活組"               先頭から決まった並びの条件つき確率
  (関数として: from exact import conditional; conditional(["ヤーレンズ"], b1, b2))
"""
import csv, math, sys, argparse, itertools
from collections import defaultdict
import numpy as np

import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
# 公開リポジトリでは scripts/forecast/ から ../../data/、作業フォルダでは ../M1DATA/data/。環境変数 M1_DATA で上書き可。
DATA = _os.environ.get("M1_DATA") or next(
    (p for p in (_os.path.join(_HERE, "..", "..", "data", "m1_acts.csv"),
                 _os.path.join(_HERE, "..", "M1DATA", "data", "m1_acts.csv")) if _os.path.exists(p)),
    "m1_acts.csv")
REV = "敗者復活組"
F2026 = ["ジョックロック", "ヤーレンズ", "豪快キャプテン", "空前メテオ", "しんみ",
         "ダンビラムーチョ", "ミキ", "アインシュタイン", "真空ジェシカ", REV]
N = 10

# ---------------- データ・特徴・推定(predict.py と同じ定義) ----------------
def rank_num(p):
    return 1 if p == "優勝" else int(p.replace("位", ""))

def load():
    rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
    years = sorted({int(r["year"]) for r in rows})
    by_year = defaultdict(list)
    for r in rows:
        by_year[int(r["year"])].append(r)
    history = defaultdict(list)
    events = []
    for y in years:
        acts = sorted(by_year[y], key=lambda r: int(r["order"]))
        prev_year = max([yy for yy in years if yy < y], default=None)
        recs = []
        for r in acts:
            h = history[r["act"]]
            recs.append(dict(act=r["act"], order=int(r["order"]), total=float(r["total_published"]),
                             rank=rank_num(r["placing"]), revival=int(r["revival"]),
                             finalist=int(r["finalist"]), win=int(r["placing"] == "優勝"),
                             nprev=len(h), prev_top=int(any(f for _, f, _ in h)),
                             prev_year=int(any(yy == prev_year for yy, _, _ in h)), drawn_era=int(y >= 2017)))
        for rec in recs:
            history[rec["act"]].append((y, rec["finalist"], rec["rank"]))
        fin = sorted([x for x in recs if x["finalist"]], key=lambda x: (-x["total"], x["rank"]))
        events.append(dict(year=y, n=len(recs), recs=recs, fin=fin))
    return events, history

def x1(rec, early):
    return np.array([math.log1p(rec["nprev"]), rec["prev_year"], rec["prev_top"],
                     rec["revival"], rec["revival"] * rec["drawn_era"], early], float)

def nll(beta, data, sigma):
    d = len(beta); f, g, H = 0.0, np.zeros(d), np.zeros((d, d))
    for X, seq in data:
        alive = np.ones(len(X), bool)
        for c in seq:
            Xa = X[alive]; u = Xa @ beta; m = u.max(); e = np.exp(u - m); p = e / e.sum()
            f -= X[c] @ beta - (m + math.log(e.sum())); mu = p @ Xa
            g -= X[c] - mu; H += (Xa * p[:, None]).T @ Xa - np.outer(mu, mu)
            alive[c] = False
    return f + beta @ beta / (2 * sigma ** 2), g + beta / sigma ** 2, H + np.eye(d) / sigma ** 2

def fit(data, d, sigma=1.0):
    b = np.zeros(d)
    for _ in range(100):
        f, g, H = nll(b, data, sigma); s = np.linalg.solve(H, g); t = 1.0
        while nll(b - t * s, data, sigma)[0] > f + 1e-12 and t > 1e-6:
            t /= 2
        b = b - t * s
        if np.abs(t * s).max() < 1e-10:
            break
    return b

def make_data(events, s2):
    M2 = {"full": np.array([1., 1.]), "fr1": np.array([1., 0.]), "none": np.array([0., 0.])}[s2]
    D1, D2 = [], []
    for ev in events:
        X = np.array([x1(r, int(r["order"] <= 3)) for r in ev["recs"]])
        idx = {id(r): i for i, r in enumerate(ev["recs"])}
        D1.append((X, [idx[id(r)] for r in ev["fin"]]))
        X2 = np.array([[int(i == 0), math.log1p(r["nprev"])] for i, r in enumerate(ev["fin"])]) * M2
        D2.append((X2, [[i for i, r in enumerate(ev["fin"]) if r["win"]][0]]))
    return D1, D2

def features_2026(events, history):
    feats = []
    for a in F2026[:-1]:
        h = history[a]
        feats.append(dict(act=a, nprev=len(h), prev_top=int(any(f for _, f, _ in h)),
                          prev_year=int(any(y == 2025 for y, _, _ in h)), revival=0, drawn_era=1))
    pool = [dict(act=r["act"], nprev=r["nprev"], prev_year=r["prev_year"], prev_top=r["prev_top"],
                 revival=1, drawn_era=1)
            for e in events for r in e["recs"] if r["revival"] and r["drawn_era"]]
    return feats, pool

# ---------------- 厳密計算 ----------------
TRIPLES = np.array(list(itertools.permutations(range(N), 3)))  # 720 x 3
SETS = list(itertools.combinations(range(N), 3))               # 120 個の「1〜3 番目の集合」

class Model:
    def __init__(self, b1, b2, feats, pool, gamma=None):
        self.b1 = b1.copy(); self.b2 = b2.copy()
        if gamma is not None:
            self.b1[5] = gamma
        # 敗者復活枠の 9 通りの (a_i ベクトル, log1p(nprev) ベクトル)
        self.variants = []
        for p in pool:
            fs = feats + [p]
            a = np.array([x1(f, 0) @ self.b1 for f in fs])
            lnp = np.array([math.log1p(f["nprev"]) for f in fs])
            self.variants.append((a, lnp))
        self.cache = {}

    def probs_given_set(self, S):
        """1〜3 番目の集合 S のときの (優勝確率, 上位3確率) を厳密に。敗者復活 9 通りの平均。"""
        S = tuple(sorted(S))
        if S in self.cache:
            return self.cache[S]
        early = np.zeros(N); early[list(S)] = 1
        W = np.zeros(N); T = np.zeros(N)
        for a, lnp in self.variants:
            u = a + self.b1[5] * early
            e = np.exp(u - u.max()); Z = e.sum()
            i, j, k = TRIPLES[:, 0], TRIPLES[:, 1], TRIPLES[:, 2]
            p = e[i] / Z * e[j] / (Z - e[i]) * e[k] / (Z - e[i] - e[j])   # PL の上位 3 の順序
            # 段 2: i が FR1 位
            v = np.stack([self.b2[0] + self.b2[1] * lnp[i], self.b2[1] * lnp[j], self.b2[1] * lnp[k]], 1)
            q = np.exp(v - v.max(1, keepdims=True)); q /= q.sum(1, keepdims=True)
            for c in range(3):
                np.add.at(W, TRIPLES[:, c], p * q[:, c])
                np.add.at(T, TRIPLES[:, c], p)
        W /= len(self.variants); T /= len(self.variants)
        self.cache[S] = (W, T)
        return W, T

    def all_sets(self):
        return np.array([self.probs_given_set(S)[0] for S in SETS]), np.array([self.probs_given_set(S)[1] for S in SETS])

def conditional(prefix, model):
    """笑神籤で先頭から j 組が決まった時点の条件つき確率(残りの並びを全て等確率で列挙)。
    prefix: 組名のリスト(F2026 の名前、敗者復活枠は '敗者復活組')。
    出番の項は 1〜3 番目かどうかだけなので、残りの並びは『1〜3 番目の残りの席に誰が入るか』に縮約される。
    戻り値: (優勝確率, 上位3確率, 残りの並びの数)"""
    idx = [F2026.index(a) for a in prefix]
    assert len(set(idx)) == len(idx)
    rest = [i for i in range(N) if i not in idx]
    fixed_early = idx[:3]
    m = 3 - len(fixed_early)
    W = np.zeros(N); T = np.zeros(N)
    combos = list(itertools.combinations(rest, m))
    for c in combos:  # 各組み合わせは m! * (残り - m)! 通りの並びで等しい重み
        w, t = model.probs_given_set(tuple(fixed_early) + c)
        W += w; T += t
    n_perm = math.factorial(N - len(idx))
    return W / len(combos), T / len(combos), n_perm

def verify_bruteforce(model):
    """10! 通りを実際に列挙し、各並びの確率(集合 S で引く)を平均。縮約の値と一致するか。"""
    count = defaultdict(int)
    for perm in itertools.permutations(range(N)):
        count[tuple(sorted(perm[:3]))] += 1
    tot = sum(count.values())
    W = np.zeros(N); T = np.zeros(N)
    for S, c in count.items():
        w, t = model.probs_given_set(S); W += c * w; T += c * t
    return tot, set(count.values()), W / tot, T / tot

# ---------------- 主処理 ----------------
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--s2", default="full", choices=["full", "fr1", "none"])
    ap.add_argument("--boot", type=int, default=200)
    ap.add_argument("--seed", type=int, default=20261219)
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--prefix", default=None)
    args = ap.parse_args()
    events, history = load()
    feats, pool = features_2026(events, history)
    D1, D2 = make_data(events, args.s2)
    b1 = fit(D1, 6); b2 = fit(D2, 2)
    model = Model(b1, b2, feats, pool)
    names = F2026

    if args.prefix is not None:
        pre = [s for s in args.prefix.split(",") if s]
        W, T, n = conditional(pre, model)
        print(f"先頭 {len(pre)} 組: {' → '.join(pre)}  残りの並び {n} 通り(全列挙、s2={args.s2})")
        print("| 組 | 出番 | 優勝確率 | 上位3確率 |\n|---|---|---|---|")
        for i in np.argsort(-W):
            pos = str(pre.index(names[i]) + 1) if names[i] in pre else "未定"
            print(f"| {names[i]} | {pos} | {W[i]:.4f} | {T[i]:.4f} |")
        sys.exit()

    print(f"# 出番の並びの全列挙(s2={args.s2}、seed={args.seed}、boot={args.boot})")
    print("係数 b1 =", np.round(b1, 4).tolist(), " b2 =", np.round(b2, 4).tolist())
    WS, TS = model.all_sets()  # 120 x 10
    Wm, Tm = WS.mean(0), TS.mean(0)  # 各 S は同じ 30,240 通り → 単純平均 = 10! 通りの平均
    if args.verify:
        tot, cnts, Wv, Tv = verify_bruteforce(model)
        print(f"\n検証: 並び {tot} 通りを列挙、集合ごとの数 {sorted(cnts)}、"
              f"縮約との差 max|ΔW|={np.abs(Wv - Wm).max():.2e} max|ΔT|={np.abs(Tv - Tm).max():.2e}")

    # 係数 0(出番の効果なし)、ブートストラップ平均
    m0 = Model(b1, b2, feats, pool, gamma=0.0)
    W0, T0 = m0.probs_given_set((0, 1, 2))
    rng = np.random.default_rng(args.seed + 1)  # predict.py と同じ再標本の列
    WB, TB, GB = [], [], []
    for _ in range(args.boot):
        ys = rng.integers(len(events), size=len(events))
        bb1 = fit([D1[i] for i in ys], 6); bb2 = fit([D2[i] for i in ys], 2)
        mb = Model(bb1, bb2, feats, pool)
        w, t = mb.all_sets(); WB.append(w.mean(0)); TB.append(t.mean(0)); GB.append(bb1[5])
    WB, TB = np.array(WB), np.array(TB)
    print(f"出番 1〜3 の係数: 点推定 {b1[5]:+.3f}、ブートストラップ 中央 {np.median(GB):+.3f} 5-95% [{np.percentile(GB,5):+.3f}, {np.percentile(GB,95):+.3f}]")

    print("\n## (1) 抽選前の確率(10! 通りの平均)と、並びによる優勝確率の幅")
    print("| 組 | 優勝(点推定) | 優勝(ブートストラップ平均) | 優勝(出番係数=0) | 上位3(点推定) | 上位3(ブート平均) | 上位3(係数=0) | 並びによる優勝確率 最小 / 5% / 中央 / 95% / 最大 |")
    print("|---|---|---|---|---|---|---|---|")
    order = np.argsort(-Wm)
    for i in order:
        q = np.percentile(WS[:, i], [5, 50, 95], method="inverted_cdf")  # 120 値は等重み = 10! 通りの分布
        print(f"| {names[i]} | {Wm[i]:.4f} | {WB[:, i].mean():.4f} | {W0[i]:.4f} | {Tm[i]:.4f} | {TB[:, i].mean():.4f} | {T0[i]:.4f} | "
              f"{WS[:, i].min():.4f} / {q[0]:.4f} / {q[1]:.4f} / {q[2]:.4f} / {WS[:, i].max():.4f} |")
    print(f"合計: 優勝 {Wm.sum():.6f}、上位3 {Tm.sum():.6f}")

    print("\n## (2) 組 × 出番 k(その組が k 番目、他の並びは全列挙で平均)")
    inS = np.array([[i in S for i in range(N)] for S in SETS])
    for lab, A in [("優勝確率", WS), ("上位3確率", TS)]:
        print(f"\n### {lab}(点推定。k=1,2,3 は同じ値、k=4..10 は同じ値)")
        print("| 組 | 出番 1〜3 | 出番 4〜10 | 比 |\n|---|---|---|---|")
        for i in order:
            e = A[inS[:, i], i].mean(); l = A[~inS[:, i], i].mean()
            print(f"| {names[i]} | {e:.4f} | {l:.4f} | {l/e:.2f} |")
    print("\n### ブートストラップ平均(優勝確率 / 上位3確率、出番 1〜3 → 4〜10)")
    print("| 組 | 優勝 1〜3 | 優勝 4〜10 | 上位3 1〜3 | 上位3 4〜10 |\n|---|---|---|---|---|")
    # ブートストラップでの出番別(同じ再標本の列で再計算)
    rng = np.random.default_rng(args.seed + 1)
    acc = np.zeros((4, N))
    for _ in range(args.boot):
        ys = rng.integers(len(events), size=len(events))
        mb = Model(fit([D1[i] for i in ys], 6), fit([D2[i] for i in ys], 2), feats, pool)
        w, t = mb.all_sets()
        for i in range(N):
            acc[:, i] += [w[inS[:, i], i].mean(), w[~inS[:, i], i].mean(), t[inS[:, i], i].mean(), t[~inS[:, i], i].mean()]
    acc /= args.boot
    for i in order:
        print(f"| {names[i]} | {acc[0,i]:.4f} | {acc[1,i]:.4f} | {acc[2,i]:.4f} | {acc[3,i]:.4f} |")

    print("\n## (3) 各組にとって最も有利 / 不利な並び(1〜3 番目に入る 3 組の集合で決まる。各集合 30,240 通り)")
    print("| 組 | 最も有利: 1〜3 番目の 3 組 | 優勝確率 | 最も不利: 1〜3 番目の 3 組 | 優勝確率 |\n|---|---|---|---|---|")
    for i in order:
        a, b = np.argmax(WS[:, i]), np.argmin(WS[:, i])
        f = lambda s: "・".join(names[j] for j in SETS[s])
        print(f"| {names[i]} | {f(a)} | {WS[a, i]:.4f} | {f(b)} | {WS[b, i]:.4f} |")
    # 自分が 1〜3 番目のとき、ほかの 2 枠に誰が来ると有利か(他組の効果)
    print("\n### 他の組が 1〜3 番目に入ったときの、各組の優勝確率の変化(自分の出番は 4〜10 に固定、点推定)")
    print("| 組 \\ 1〜3 番目に入る組 | " + " | ".join(names) + " |")
    print("|---" * (N + 1) + "|")
    for i in order:
        base = WS[~inS[:, i], i].mean()
        cells = []
        for j in range(N):
            if j == i:
                cells.append("—"); continue
            sel = (~inS[:, i]) & inS[:, j]
            cells.append(f"{WS[sel, i].mean() - base:+.4f}")
        print(f"| {names[i]} | " + " | ".join(cells) + " |")

    # 既存の Monte Carlo(predict.py)との突き合わせ用
    print("\n## 参考: 点推定の抽選前確率(順位順)")
    print(", ".join(f"{names[i]} {Wm[i]:.4f}/{Tm[i]:.4f}" for i in order))
