"""Descriptive statistics for comparison with the 'irrevocable scoring' model (../M1THEORY).

Usage: python3 -I scripts/descriptive.py data out [NPERM]
Voters = the judges (the three 2001 audience venues are excluded here and listed separately).
Outputs:
  out/desc_judge_year.csv   per judge-year: n, min, max, m=max-min+1, distinct, tie pairs, tie structure,
                            L(n,m) (upper bound for P(perfect order); = optimal value V in the range
                            verified by the theory side), universal bound, name-uncertain flag
  out/desc_position.csv     per running-order position: (a) normalised position (s-min)/(max-min),
                            (b) share tied with an earlier act of the same judge (+ exact expectation if
                            order were independent of scores), (c) share outside the running [min,max]
  out/desc_summary.md       distributions, eras, tests
All arithmetic is exact (Fraction); medians of rationals are exact.
"""
import collections
import csv
import os
import random
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from math import comb, factorial

NAME_UNCERTAIN = set()  # 2001 and 2006 column names confirmed from broadcast footage (2026-12-19)


def load(d):
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    order = collections.defaultdict(dict)
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            y = int(r["year"])
            S[y][r["judge"]][r["act"]] = int(r["score"])
            order[y][r["act"]] = int(r["order"])
    rev = {}
    with open(os.path.join(d, "m1_acts.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rev[(int(r["year"]), r["act"])] = int(r["revival"])
    return S, order, rev


@lru_cache(maxsize=None)
def L(n, m):
    """clairvoyant relaxation; >= optimal V(n,m) always; theory side verified V = L for n<=16,m<=260"""
    if n == 0:
        return Fr(1)
    if m < n:
        return Fr(0)
    best = Fr(0)
    for a in range(m):
        s = sum(L(j, a) * L(n - 1 - j, m - 1 - a) for j in range(n))
        if s > best:
            best = s
    return best / n


def universal(n, m):
    return max(Fr(0), 1 - Fr(max(0, 2 ** n - 1 - m), factorial(n)))


def median(xs):
    xs = sorted(xs)
    k = len(xs)
    return xs[k // 2] if k % 2 else (xs[k // 2 - 1] + xs[k // 2]) / 2


def quart(xs):
    xs = sorted(xs)
    k = len(xs)
    lo, hi = xs[:k // 2], xs[(k + 1) // 2:]
    return median(lo), median(xs), median(hi)


def era(y):
    return "2001-2010" if y <= 2010 else ("2015-2019" if y <= 2019 else "2020-2025")


def fmt(x):
    return f"{float(x):.4f}" if isinstance(x, Fr) else str(x)


def stats_by_position(S, order, years, ordmap=None):
    """returns dict pos -> lists for (a),(b),(c); ordmap overrides order (for permutations)"""
    A = collections.defaultdict(list)
    B = collections.defaultdict(lambda: [0, 0])
    C = collections.defaultdict(lambda: [0, 0])
    for y in years:
        om = ordmap[y] if ordmap else order[y]
        for j, sc in S[y].items():
            if j.startswith("一般:"):
                continue
            acts = sorted(sc, key=lambda a: om[a])
            lo, hi = min(sc.values()), max(sc.values())
            for k, a in enumerate(acts, 1):
                s = sc[a]
                A[k].append(Fr(s - lo, hi - lo))
                prev = [sc[b] for b in acts[:k - 1]]
                B[k][0] += int(s in prev)
                B[k][1] += 1
                if k >= 2:
                    C[k][0] += int(s > max(prev) or s < min(prev))
                    C[k][1] += 1
    return A, B, C


def expected_tie_with_earlier(S, order, rev, years):
    """exact E[#tied-with-earlier at position k] if the running order were a uniformly random
    permutation of the lottery-drawn acts (revival act fixed last in 2002-2016)."""
    E = collections.defaultdict(Fr)
    for y in years:
        acts = list(order[y])
        fixed_last = [a for a in acts if rev[(y, a)] and 2002 <= y <= 2016]
        free = [a for a in acts if a not in fixed_last]
        nfree = len(free)
        for j, sc in S[y].items():
            if j.startswith("一般:"):
                continue
            for k in range(1, len(acts) + 1):
                if fixed_last and k == len(acts):
                    a = fixed_last[0]
                    E[k] += int(any(sc[b] == sc[a] for b in free))
                    continue
                # act at position k is uniform among free acts; earlier k-1 acts uniform subset of the rest
                tot = Fr(0)
                for a in free:
                    t = sum(1 for b in free if b != a and sc[b] == sc[a])
                    # P(at least one of t tied acts among k-1 drawn from nfree-1)
                    p_none = Fr(comb(nfree - 1 - t, k - 1), comb(nfree - 1, k - 1))
                    tot += 1 - p_none
                E[k] += tot / nfree
    return E


def permute_orders(order, rev, years, rng):
    out = {}
    for y in years:
        acts = sorted(order[y], key=lambda a: order[y][a])
        fixed = [a for a in acts if rev[(y, a)] and 2002 <= y <= 2016]
        free = [a for a in acts if a not in fixed]
        perm = free[:]
        rng.shuffle(perm)
        seq = perm + fixed
        out[y] = {a: i + 1 for i, a in enumerate(seq)}
    return out


def main():
    d, o = sys.argv[1], sys.argv[2]
    NPERM = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    S, order, rev = load(d)
    years = sorted(S)
    rows = []
    for y in years:
        n = len(order[y])
        for j, sc in S[y].items():
            v = list(sc.values())
            lo, hi = min(v), max(v)
            m = hi - lo + 1
            cnt = collections.Counter(v)
            ties = sum(comb(c, 2) for c in cnt.values())
            struct = "-".join(str(c) for c in sorted((c for c in cnt.values() if c > 1), reverse=True)) or "なし"
            Lv = L(n, m)
            rows.append(dict(year=y, judge=j, n=n, min=lo, max=hi, m=m, distinct=len(cnt), tie_pairs=ties,
                             tie_structure=struct, L_exact=str(Lv), L=f"{float(Lv):.6f}",
                             universal_bound=f"{float(universal(n, m)):.6f}",
                             h_log2=(m + 1).bit_length() - 1,
                             audience=int(j.startswith("一般:")),
                             name_uncertain=int((y, j) in NAME_UNCERTAIN)))
    with open(os.path.join(o, "desc_judge_year.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    J = [r for r in rows if not r["audience"]]

    # ---- position statistics
    A, B, C = stats_by_position(S, order, years)
    E = expected_tie_with_earlier(S, order, rev, years)
    prow = []
    for k in sorted(A):
        prow.append(dict(position=k, cells=len(A[k]), norm_median=fmt(median(A[k])),
                         norm_mean=fmt(sum(A[k]) / len(A[k])),
                         norm_q1=fmt(quart(A[k])[0]), norm_q3=fmt(quart(A[k])[2]),
                         at_min=sum(1 for x in A[k] if x == 0), at_max=sum(1 for x in A[k] if x == 1),
                         tied_with_earlier=B[k][0], tied_share=fmt(Fr(B[k][0], B[k][1])),
                         tied_expected_count_if_random_order=fmt(E[k]), tied_expected_share=fmt(E[k] / B[k][1]),
                         new_extreme=C[k][0] if k >= 2 else "", new_extreme_share=fmt(Fr(C[k][0], C[k][1])) if k >= 2 else ""))
    with open(os.path.join(o, "desc_position.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(prow[0]))
        w.writeheader()
        w.writerows(prow)

    # ---- two pre-specified permutation tests (within-year shuffles of the lottery-drawn acts)
    # T1: mean normalised position of the position-1 acts (two-sided around permutation mean)
    # T2: sum over cells of position * [tied with earlier]  (one statistic for the 'later -> more ties' shape,
    #     relative to what the same scores would give in random order)
    # precompute: per (year, act) sum of normalised positions over judges; per year the judge score dicts
    njud = {y: sum(1 for j in S[y] if not j.startswith("一般:")) for y in years}
    normsum = {}
    for y in years:
        for j, scj in S[y].items():
            if j.startswith("一般:"):
                continue
            lo, hi = min(scj.values()), max(scj.values())
            for a, v in scj.items():
                normsum[(y, a)] = normsum.get((y, a), Fr(0)) + Fr(v - lo, hi - lo)
    judge_scores = {y: [scj for j, scj in S[y].items() if not j.startswith("一般:")] for y in years}

    def T(om):
        num, den = Fr(0), 0
        t2 = 0
        for y in years:
            seq = sorted(om[y], key=lambda a: om[y][a])
            num += normsum[(y, seq[0])]
            den += njud[y]
            for scj in judge_scores[y]:
                seen = set()
                for k, a in enumerate(seq, 1):
                    v = scj[a]
                    if v in seen:
                        t2 += k
                    seen.add(v)
        return num / den, t2
    t1o, t2o = T(order)
    assert t1o == sum(A[1]) / len(A[1])
    rng = random.Random(20261219)
    d1, d2 = [], []
    for _ in range(NPERM):
        om = permute_orders(order, rev, years, rng)
        a, b = T(om)
        d1.append(a)
        d2.append(b)
    m1 = sum(d1) / len(d1)
    m2 = Fr(sum(d2), len(d2))
    p1 = Fr(1 + sum(1 for x in d1 if abs(x - m1) >= abs(t1o - m1)), NPERM + 1)
    p2 = Fr(1 + sum(1 for x in d2 if abs(x - m2) >= abs(t2o - m2)), NPERM + 1)

    # ---- summary
    out = []
    P = out.append
    P("# 記述統計(descriptive.py の出力から自動生成)\n")
    P(f"審査員・年: {len(J)}(2001 年の一般審査員 3 会場は除外。2001 石井・鴻上と 2006 大竹・洋七の名前は放送映像で確認済み)\n")
    P("## 1. 使った点の幅\n")
    for key, lab in (("m", "幅 m = max−min+1"), ("distinct", "異なる点の数"), ("tie_pairs", "同点の対の数"),
                     ("min", "最低点"), ("max", "最高点")):
        q = quart([Fr(r[key]) for r in J])
        P(f"- {lab}: 最小 {min(r[key] for r in J)}, 第1四分位 {fmt(q[0])}, 中央値 {fmt(q[1])}, 第3四分位 {fmt(q[2])}, 最大 {max(r[key] for r in J)}")
    P("\n| 期間 | 審査員・年 | 幅 m の中央値 | 異なる点の数の中央値 | 同点の対の中央値 | 同点 0 の審査員・年 |")
    P("|---|---|---|---|---|---|")
    for e in ("2001-2010", "2015-2019", "2020-2025"):
        R = [r for r in J if era(r["year"]) == e]
        P(f"| {e} | {len(R)} | {fmt(median([Fr(r['m']) for r in R]))} | {fmt(median([Fr(r['distinct']) for r in R]))} | "
          f"{fmt(median([Fr(r['tie_pairs']) for r in R]))} | {sum(1 for r in R if r['tie_pairs'] == 0)} |")
    P("\n| 年 | 組数 | 審査員 | 幅 m の中央値 | 幅の範囲 | 同点の対の合計 | 同点 0 の審査員 |")
    P("|---|---|---|---|---|---|---|")
    for y in years:
        R = [r for r in J if r["year"] == y]
        P(f"| {y} | {R[0]['n']} | {len(R)} | {fmt(median([Fr(r['m']) for r in R]))} | {min(r['m'] for r in R)}–{max(r['m'] for r in R)} | "
          f"{sum(r['tie_pairs'] for r in R)} | {sum(1 for r in R if r['tie_pairs'] == 0)} |")
    sc = collections.Counter(r["tie_structure"] for r in J)
    P("\n同点の組の構造(大きさの列、多い順): " + ", ".join(f"{k}: {v}" for k, v in sc.most_common()))
    P("\n## 2. 出番ごと(全審査員・年のセル。2002–2016 は敗者復活組が常に最後)\n")
    P("| 出番 | セル | (a) 正規化位置 中央値 | 平均 | 最低点 | 最高点 | (b) 前の組と同点 | 割合 | 出番が点と無関係なら(期待件数) | (期待割合) | (c) それまでの幅の外 | 割合 |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in prow:
        P(f"| {r['position']} | {r['cells']} | {r['norm_median']} | {r['norm_mean']} | {r['at_min']} | {r['at_max']} | {r['tied_with_earlier']} | "
          f"{r['tied_share']} | {r['tied_expected_count_if_random_order']} | {r['tied_expected_share']} | {r['new_extreme']} | {r['new_extreme_share']} |")
    P("\n## 3. 完全に順序を保てる確率の上限 L(n, m) と実際の同点\n")
    ok = [r for r in J if r["tie_pairs"] == 0]
    P(f"- 同点 0(全組に異なる点)の審査員・年: {len(ok)}/{len(J)}。L の和(各審査員・年が独立で、かつ最適に振る舞うとしたときの「同点 0」の件数の期待値の上限): "
      f"{float(sum(Fr(r['L_exact']) for r in J)):.3f}")
    for e in ("2001-2010", "2015-2019", "2020-2025"):
        R = [r for r in J if era(r["year"]) == e]
        P(f"  - {e}: 同点 0 = {sum(1 for r in R if r['tie_pairs'] == 0)}/{len(R)}, L の和 = {float(sum(Fr(r['L_exact']) for r in R)):.3f}")
    qL = quart([Fr(r["L_exact"]) for r in J])
    P(f"- L(n,m) の分布: 最小 {fmt(min(Fr(r['L_exact']) for r in J))}, 第1四分位 {fmt(qL[0])}, 中央値 {fmt(qL[1])}, 第3四分位 {fmt(qL[2])}, 最大 {fmt(max(Fr(r['L_exact']) for r in J))}")
    for e in ("2001-2010", "2015-2019", "2020-2025"):
        R = [r for r in J if era(r["year"]) == e]
        qe = quart([Fr(r["L_exact"]) for r in R])
        qm = quart([Fr(r["m"]) for r in R])
        P(f"  - {e}: L 中央値 {fmt(qe[1])}, 最大 {fmt(max(Fr(r['L_exact']) for r in R))}; 幅 m 四分位 {fmt(qm[0])}/{fmt(qm[1])}/{fmt(qm[2])}, 範囲 {min(r['m'] for r in R)}–{max(r['m'] for r in R)}")
    P(f"- m < n(鳩の巣原理で同点が必ず生じ、L=0)の審査員・年: {sum(1 for r in J if r['m'] < r['n'])}/{len(J)}")
    hc = collections.Counter(r["h_log2"] for r in J)
    P("- 定理 1 の閾値 h(m)=⌊log2(m+1)⌋ の分布: " + ", ".join(f"h={k}: {hc[k]}" for k in sorted(hc)))
    P("- 注: L は千里眼緩和で、どの戦略の成功確率よりも大きいか等しい(理論側の検証では n≤16, m≤260 で最適値と一致)。"
      "審査員ごとの m は「実際に使った幅」で、事前に決めた幅ではない。L の和は独立性を仮定した比較の目安にすぎない。")
    P("\n## 4. 検定(2 件を事前に決めて実施。Bonferroni で α=0.05/2)\n")
    P(f"並べ替え: 各年の中で、くじで決まった組の出番を一様に並べ替える(2002–2016 は敗者復活組を最後に固定)。各年の全審査員に同じ並べ替え。{NPERM} 回、乱数の種 20261219。p = (1+#{{|T−平均|≥|T_obs−平均|}})/(N+1)。")
    P(f"- T1(出番 1 の組の正規化位置の平均): 観測 {float(t1o):.4f}、並べ替えの平均 {float(m1):.4f}、両側 p = {float(p1):.4f}")
    P(f"- T2(Σ 出番 × [前の組と同点]): 観測 {t2o}、並べ替えの平均 {float(m2):.1f}、両側 p = {float(p2):.4f}")
    with open(os.path.join(o, "desc_summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
