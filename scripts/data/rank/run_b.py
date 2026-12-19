"""Part B: the dimension of the score table.  Descriptive / exploratory.

Usage: python3 -I rank/run_b.py data rank/out [B]
For each contest: the acts x judges table of scores (judges only; 2001: the 7 judges), each judge's column centred and
divided by its standard deviation (population SD).  Singular values s_1 >= s_2 >= ... of this n x J matrix Z.
Share of axis k: s_k^2 / sum_k s_k^2 (= s_k^2 / (nJ)).
References for s_1 and s_2:
 (a) Marchenko-Pastur edge: sqrt(n-1) + sqrt(J) for the largest singular value of a centred n x J matrix with
     independent unit-variance entries (asymptotic; a rough guide only for tables of 9-10 x 5-9);
 (b) permutation: each judge's scores are permuted over the acts independently (no common structure);
 (c) one-factor model fitted to Z: z_ij = l_j f_i + e_ij with f = sqrt(n) u_1, l_j = s_1 v_1j / sqrt(n), residual
     variance psi_j = 1 - l_j^2; simulated on the judge's own scale (mean and SD of the column), rounded to integers,
     then standardised again as the data were.  The decision on a second axis uses (c).
Multiple comparison over the 21 contests: Holm's adjustment, the number of contests with p < 0.05, and a pooled
statistic (sum of standardised s_2 over contests, referred to the sum over replicates).
Outputs (aggregates by year only): rank/out/b_year.csv, rank/out/b_summary.md.
"""
import collections
import csv
import math
import os
import site
import sys

sys.path.append(site.getusersitepackages())
import numpy as np  # noqa: E402

SEED = 20261220


def load(d):
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["judge"].startswith("一般:"):
                continue
            S[int(r["year"])][r["judge"]][r["act"]] = int(r["score"])
    return S


def standardise(X):
    m = X.mean(axis=0, keepdims=True)
    sd = X.std(axis=0, keepdims=True)
    sd[sd == 0] = 1.0
    return (X - m) / sd


def sv(Z):
    return np.linalg.svd(Z, compute_uv=False)


def sim_onefactor(f, lam, mj, sdj, E):
    """E: B x n x J standard normals.  Returns B x 2 (s1, s2) of the simulated, rounded, re-standardised tables."""
    psi = np.clip(1 - lam ** 2, 0, None)
    out = np.empty((E.shape[0], 3))
    for b in range(E.shape[0]):
        Zs = f[:, None] * lam[None, :] + E[b] * np.sqrt(psi)[None, :]
        Xs = np.rint(mj[None, :] + sdj[None, :] * Zs)
        sv_ = sv(standardise(Xs))
        out[b] = (sv_[0], sv_[1], sv_[1] ** 2 / (sv_[1:] ** 2).sum())
    return out


def onefactor_test(f, lam, mj, sdj, s1_obs, rng, B, ncal=200):
    """The fitted loadings are inflated by fitting the noise, so the loadings are shrunk by a factor kappa chosen
    (bisection, common random numbers) so that the mean simulated s_1 equals the observed s_1; then B fresh tables."""
    n, J = len(f), len(lam)
    E = rng.standard_normal((ncal, n, J))
    lo, hi = 0.3, 1.0
    if sim_onefactor(f, lam, mj, sdj, E)[:, 0].mean() <= s1_obs:
        kappa = 1.0
    else:
        for _ in range(20):
            mid = (lo + hi) / 2
            if sim_onefactor(f, mid * lam, mj, sdj, E)[:, 0].mean() < s1_obs:
                lo = mid
            else:
                hi = mid
        kappa = (lo + hi) / 2
    return sim_onefactor(f, kappa * lam, mj, sdj, rng.standard_normal((B, n, J))), kappa


def holm(ps):
    k = len(ps)
    order = sorted(range(k), key=lambda i: ps[i])
    adj = [0.0] * k
    run = 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (k - r) * ps[i]))
        adj[i] = run
    return adj


def main():
    d, o = sys.argv[1], sys.argv[2]
    B = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    S = load(d)
    rng = np.random.default_rng(SEED)
    rows = []
    z2_obs = 0.0
    z2_sim = np.zeros(B)
    z2p_obs = [0.0]
    r2_p = {"cal": [], "plug": []}
    r2_zobs = {"cal": 0.0, "plug": 0.0}
    r2_zsim = {"cal": np.zeros(B), "plug": np.zeros(B)}
    z2p_sim = np.zeros(B)
    for y in sorted(S):
        judges = list(S[y])
        acts = list(S[y][judges[0]])
        X = np.array([[S[y][j][a] for j in judges] for a in acts], dtype=float)  # n x J
        n, J = X.shape
        Z = standardise(X)
        U, s, Vt = np.linalg.svd(Z, full_matrices=False)
        tot = (s ** 2).sum()
        mp = math.sqrt(n - 1) + math.sqrt(J)
        # (b) permutation
        perm = np.empty((B, 2))
        for b in range(B):
            Zp = np.column_stack([Z[rng.permutation(n), j] for j in range(J)])
            perm[b] = sv(Zp)[:2]
        # (c) one-factor model on the judges' own scales, rounded
        f = math.sqrt(n) * U[:, 0]
        lam = s[0] * Vt[0] / math.sqrt(n)
        if lam.sum() < 0:  # orient the first axis so that the loadings sum to a positive number
            lam, f = -lam, -f
        psi = np.clip(1 - lam ** 2, 0, None)
        mj, sdj = X.mean(axis=0), X.std(axis=0)
        one, kappa = onefactor_test(f, lam, mj, sdj, s[0], rng, B)
        plug = sim_onefactor(f, lam, mj, sdj, rng.standard_normal((B, n, J)))  # uncalibrated loadings (for comparison)
        r2 = s[1] ** 2 / (s[1:] ** 2).sum()
        for tag, ref in (("cal", one), ("plug", plug)):
            pr = (1 + (ref[:, 2] >= r2 - 1e-12).sum()) / (B + 1)
            zr = (r2 - ref[:, 2].mean()) / ref[:, 2].std()
            r2_p[tag].append(pr)
            r2_zobs[tag] += zr
            r2_zsim[tag] += (ref[:, 2] - ref[:, 2].mean()) / ref[:, 2].std()
        p2_plug = (1 + (plug[:, 1] >= s[1]).sum()) / (B + 1)
        zp = (s[1] - plug[:, 1].mean()) / plug[:, 1].std()
        z2p_obs[0] += zp
        z2p_sim[:] += (plug[:, 1] - plug[:, 1].mean()) / plug[:, 1].std()
        p1_perm = (1 + (perm[:, 0] >= s[0]).sum()) / (B + 1)
        p2_perm = (1 + (perm[:, 1] >= s[1]).sum()) / (B + 1)
        p1_one = (1 + (one[:, 0] >= s[0]).sum()) / (B + 1)
        p2_one = (1 + (one[:, 1] >= s[1]).sum()) / (B + 1)
        sd2 = one[:, 1].std()
        z2 = (s[1] - one[:, 1].mean()) / sd2
        z2_obs += z2
        z2_sim += (one[:, 1] - one[:, 1].mean()) / sd2
        rows.append(dict(year=y, acts=n, judges=J, s1=f"{s[0]:.4f}", s2=f"{s[1]:.4f}", s3=f"{s[2]:.4f}",
                         share1=f"{s[0] ** 2 / tot:.4f}", share2=f"{s[1] ** 2 / tot:.4f}", mp_edge=f"{mp:.4f}",
                         s1_above_mp=int(s[0] > mp), s2_above_mp=int(s[1] > mp),
                         perm_s1_q95=f"{np.quantile(perm[:, 0], 0.95):.4f}", perm_s2_q95=f"{np.quantile(perm[:, 1], 0.95):.4f}",
                         one_s1_mean=f"{one[:, 0].mean():.4f}", one_s2_mean=f"{one[:, 1].mean():.4f}", one_s2_q95=f"{np.quantile(one[:, 1], 0.95):.4f}",
                         p_s1_perm=f"{p1_perm:.5f}", p_s2_perm=f"{p2_perm:.5f}", p_s1_onefactor=f"{p1_one:.5f}", p_s2_onefactor=f"{p2_one:.5f}",
                         z_s2_onefactor=f"{z2:.3f}", onefactor_shrink=f"{kappa:.4f}", p_s2_onefactor_uncalibrated=f"{p2_plug:.5f}",
                         r2=f"{r2:.4f}", p_r2_cal=f"{r2_p['cal'][-1]:.5f}", p_r2_plug=f"{r2_p['plug'][-1]:.5f}", min_loading=f"{lam.min():.3f}", negative_loadings=int((lam < 0).sum())))
        print(y, "done", file=sys.stderr)
    adj = holm([float(r["p_s2_onefactor"]) for r in rows])
    for r, a in zip(rows, adj):
        r["p_s2_onefactor_holm"] = f"{a:.5f}"
    with open(os.path.join(o, "b_year.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    pooled = (1 + (z2_sim >= z2_obs - 1e-12).sum()) / (B + 1)
    out = []
    P = out.append
    P("# Part B: 採点表の次元(run_b.py の出力から自動生成)\n")
    P(f"審査員のみ、審査員ごとに中心化・標準化(母標準偏差)。B = {B}、乱数の種 {SEED}。MP の端は √(n−1)+√J(漸近の目安)。\n")
    P("| 年 | 組×審査員 | s1 | s2 | 1 本目の割合 | 2 本目の割合 | MP の端 | 並べ替え 95% (s1 / s2) | 1 因子 s2 平均 / 95% | p(s1, 並べ替え) | p(s2, 並べ替え) | p(s2, 1 因子) | Holm | 負の負荷量 |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        P(f"| {r['year']} | {r['acts']}×{r['judges']} | {r['s1']} | {r['s2']} | {r['share1']} | {r['share2']} | {r['mp_edge']} | "
          f"{r['perm_s1_q95']} / {r['perm_s2_q95']} | {r['one_s2_mean']} / {r['one_s2_q95']} | {r['p_s1_perm']} | {r['p_s2_perm']} | "
          f"{r['p_s2_onefactor']} | {r['p_s2_onefactor_holm']} | {r['negative_loadings']} |")
    sh1 = [float(r["share1"]) for r in rows]
    P(f"\n1 本目の割合: 平均 {np.mean(sh1):.4f}、範囲 {min(sh1):.4f}〜{max(sh1):.4f}")
    for name, L in (("2001–2010", [r for r in rows if r["year"] <= 2010]), ("2015–2025", [r for r in rows if r["year"] >= 2015])):
        P(f"- {name}: {len(L)} 大会、1 本目の割合の平均 {np.mean([float(r['share1']) for r in L]):.4f}、2 本目 {np.mean([float(r['share2']) for r in L]):.4f}")
    P(f"s1 が MP の端を超える大会 {sum(r['s1_above_mp'] for r in rows)}/21、s2 が超える大会 {sum(r['s2_above_mp'] for r in rows)}/21")
    P(f"s1 が並べ替えの基準で p < 0.05: {sum(float(r['p_s1_perm']) < 0.05 for r in rows)}/21")
    P(f"s2 が 1 因子モデルの基準で p < 0.05: {sum(float(r['p_s2_onefactor']) < 0.05 for r in rows)}/21(偶然の期待値 1.05)、Holm 調整後 < 0.05: {sum(float(r['p_s2_onefactor_holm']) < 0.05 for r in rows)}/21、"
      f"最小の p {min(float(r['p_s2_onefactor']) for r in rows):.5f}")
    P(f"1 因子モデルの負荷量の縮小係数 κ(シミュレーションの s1 の平均を実測に合わせる): 中央値 {np.median([float(r['onefactor_shrink']) for r in rows]):.4f}、"
      f"範囲 {min(float(r['onefactor_shrink']) for r in rows):.4f}〜{max(float(r['onefactor_shrink']) for r in rows):.4f}")
    P(f"s2 の標準化した値の和(21 大会): {z2_obs:.3f}、基準での片側 p = {pooled:.4f}")
    pp = (1 + (z2p_sim >= z2p_obs[0] - 1e-12).sum()) / (B + 1)
    P(f"(比較)負荷量を縮めない 1 因子モデル: s2 が p < 0.05 の大会 {sum(float(r['p_s2_onefactor_uncalibrated']) < 0.05 for r in rows)}/21、"
      f"標準化した値の和 {z2p_obs[0]:.3f}、片側 p = {pp:.4f}。当てはめた負荷量は雑音の分だけ大きく、残差の分散が小さく出るため、この基準は s2 を小さく見積もる。")
    for tag in ("cal", "plug"):
        pr = (1 + (r2_zsim[tag] >= r2_zobs[tag] - 1e-12).sum()) / (B + 1)
        P(f"r2 = s2²/Σ_(k≥2) s_k²(残りの分散のうち 2 本目の割合)、1 因子モデル({'縮小あり' if tag == 'cal' else '縮小なし'}): "
          f"p < 0.05 の大会 {sum(p < 0.05 for p in r2_p[tag])}/21、Holm 後 {sum(a < 0.05 for a in holm(r2_p[tag]))}/21、最小の p {min(r2_p[tag]):.5f}、"
          f"z の和 {r2_zobs[tag]:.3f}、片側 p = {pr:.4f}")
    P(f"s2 が並べ替えの基準で p < 0.05: {sum(float(r['p_s2_perm']) < 0.05 for r in rows)}/21(参考: 並べ替えは共通の軸も壊すので、s2 の判定には使わない)")
    with open(os.path.join(o, "b_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
