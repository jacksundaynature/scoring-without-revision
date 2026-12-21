#!/usr/bin/env python3
"""The 2026 contest among the 22 contests: score level and spread, the final vote against the judges'
own first-round order, the repechage act and early running positions.

usage: python3 -I year2026.py DATA_DIR OUT_DIR
  DATA_DIR : m1_scores.csv, m1_final.csv, m1_acts.csv, m1_judges.csv (2001-2010, 2015-2026)
  OUT_DIR  : receives y2026_*.csv and y2026_summary.md

Standard library only; exact rational arithmetic where a probability is printed.  No act or judge is
named in any output: years, first-round places, running positions and counts only.
All quantities were chosen after the 2026 result was known (see the paper, Section 2).
"""
import collections
import csv
import itertools
import math
import os
import statistics as st
import sys
from fractions import Fraction as Fr

D, O = sys.argv[1], sys.argv[2]
os.makedirs(O, exist_ok=True)


def rd(name):
    return list(csv.DictReader(open(os.path.join(D, name), encoding="utf-8")))


scores = collections.defaultdict(dict)          # year -> (act, judge) -> score
for r in rd("m1_scores.csv"):
    scores[int(r["year"])][(r["act"], r["judge"])] = int(r["score"])
votes = collections.defaultdict(dict)
for r in rd("m1_final.csv"):
    votes[int(r["year"])][(r["act"], r["judge"])] = int(r["vote"])
acts = collections.defaultdict(dict)            # year -> act -> row
for r in rd("m1_acts.csv"):
    acts[int(r["year"])][r["act"]] = r
person = {}                                     # (year, judge) -> identity across years
for r in rd("m1_judges.csv"):
    key = r["judge"]
    if key == "大竹":                           # two different people share this short label
        key = r["judge_full"]
    person[(int(r["year"]), r["judge"])] = key
YEARS = sorted(scores)
out_lines = []


def P(s=""):
    out_lines.append(s)
    print(s)


def write(name, header, rows):
    with open(os.path.join(O, name), "w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def place_order(y):
    """Finalists in the order of official first-round place (total, then the judges' majority)."""
    d = scores[y]
    fin = [a for a, r in acts[y].items() if r["finalist"] == "1"]
    J = sorted({j for _, j in d})
    tot = {a: sum(d[a, j] for j in J) for a in fin}

    def better(a, b):
        if tot[a] != tot[b]:
            return tot[a] > tot[b]
        ma = sum(d[a, j] > d[b, j] for j in J)
        mb = sum(d[b, j] > d[a, j] for j in J)
        assert ma != mb, (y, "unresolved")
        return ma > mb
    order = sorted(fin, key=lambda a: -sum(better(a, b) for b in fin if b != a))
    assert all(better(order[i], order[i + 1]) for i in range(len(order) - 1))
    return order


def rank_of(value, values, high=True):
    """1 = most extreme in the stated direction; ties share the best rank."""
    return 1 + sum((v > value) if high else (v < value) for v in values)


# ------------------------------------------------------------------ A. level and spread, 2015-2026
P("# The 2026 contest among the others (year2026.py)")
P()
P("## A. Score level and spread by contest, 2015-2026 (all scores in 80..99 in these contests)")
P()
A = {}
rowsA = []
for y in YEARS:
    if y < 2015:
        continue
    d = scores[y]
    J = sorted({j for _, j in d})
    AC = sorted({a for a, _ in d})
    cells = list(d.values())
    per = [[d[a, j] for a in AC] for j in J]
    tot = [sum(d[a, j] for j in J) / len(J) for a in AC]
    stot = sorted(tot, reverse=True)
    A[y] = dict(
        J=len(J), n=len(AC), mean=st.mean(cells), sd=st.pstdev(cells), mn=min(cells), mx=max(cells),
        ge95=sum(c >= 95 for c in cells) / len(cells),
        jsd=st.mean(st.pstdev(p) for p in per),
        jrange=st.mean(max(p) - min(p) for p in per),
        distinct=st.mean(len(set(p)) for p in per),
        tiepairs=st.mean(sum(x == z for x, z in itertools.combinations(p, 2)) for p in per),
        jmean_sd=st.pstdev([st.mean(p) for p in per]),
        m_lt_n=sum(max(p) - min(p) + 1 < len(AC) for p in per), no_tie=sum(len(set(p)) == len(AC) for p in per),
        totsd=st.pstdev(tot), totrange=max(tot) - min(tot), gap34=stot[2] - stot[3])
    a = A[y]
    rowsA.append([y, a["J"], a["n"]] + [f"{a[k]:.4f}" if isinstance(a[k], float) else a[k] for k in
                 ("mean", "sd", "mn", "mx", "ge95", "jsd", "jrange", "distinct", "tiepairs", "m_lt_n", "no_tie", "jmean_sd",
                  "totsd", "totrange", "gap34")])
hdrA = ["year", "judges", "acts", "mean", "sd_cells", "min", "max", "share_ge95", "mean_judge_sd",
        "mean_judge_range", "mean_distinct_per_judge", "mean_tied_pairs_per_judge", "judges_range_below_acts", "judges_without_tie", "sd_of_judge_means",
        "sd_totals_per_judge", "range_totals_per_judge", "gap34_per_judge"]
write("y2026_level.csv", hdrA, rowsA)
P("| " + " | ".join(hdrA) + " |")
P("|" + "---|" * len(hdrA))
for r in rowsA:
    P("| " + " | ".join(str(x) for x in r) + " |")
P()
ys = sorted(A)
ten = [y for y in ys if A[y]["n"] == 10]
P("Rank of 2026 on every summary of the table (1 = highest, and 1 = lowest), among the 12 contests:")
for k in ("mean", "sd", "mn", "mx", "ge95", "jsd", "jrange", "distinct", "tiepairs", "m_lt_n", "no_tie", "jmean_sd",
          "totsd", "totrange", "gap34"):
    v = [A[y][k] for y in ys]
    P(f"- {k}: from the top {rank_of(A[2026][k], v, True)}, from the bottom {rank_of(A[2026][k], v, False)}; "
      f"contests with the same value as 2026: {sum(abs(x - A[2026][k]) < 1e-12 for x in v) - 1}")
P()
P("Ranks quoted in the paper (direction chosen after the data):")
for k, high, lab in [("mean", True, "mean score (highest)"), ("sd", False, "sd of cells (lowest)"),
                     ("jsd", False, "mean within-judge sd (lowest)"),
                     ("jrange", False, "mean judge range (lowest)"),
                     ("ge95", True, "share of scores >= 95 (highest)"),
                     ("mn", True, "minimum score (highest)"),
                     ("distinct", False, "distinct scores per judge (lowest)"),
                     ("tiepairs", True, "tied pairs per judge (highest)"),
                     ("totsd", False, "sd of totals per judge (lowest)")]:
    P(f"- rank of 2026, {lab}: {rank_of(A[2026][k], [A[y][k] for y in ys], high)} of {len(ys)} (2015-2026); "
      f"{rank_of(A[2026][k], [A[y][k] for y in ten], high)} of {len(ten)} (ten-act contests 2017-2026)")
P()


def spearman_exactish(xs, zs, nperm=200000, seed=20261221):
    import random

    def rk(v):
        s = sorted(v)
        return [(s.index(x) + 1 + (s.index(x) + s.count(x))) / 2 for x in v]

    def corr(a, b):
        ma, mb = st.mean(a), st.mean(b)
        den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((x - mb) ** 2 for x in b))
        return sum((x - ma) * (z - mb) for x, z in zip(a, b)) / den
    rx, rz = rk(xs), rk(zs)
    obs = corr(rx, rz)
    rng = random.Random(seed)
    cnt = 0
    z = rz[:]
    for _ in range(nperm):
        rng.shuffle(z)
        cnt += abs(corr(rx, z)) >= abs(obs) - 1e-12
    return obs, (cnt + 1) / (nperm + 1)


for k, lab in [("mean", "mean score"), ("sd", "sd of cells"), ("jsd", "mean within-judge sd")]:
    for name, yy in [("2015-2026", ys), ("2017-2026", ten)]:
        r, p = spearman_exactish(yy, [A[y][k] for y in yy])
        P(f"- Spearman correlation of year and {lab}, {name} ({len(yy)} contests): {r:+.3f}; "
          f"two-sided permutation p = {p:.4f} (200,000 permutations of the years; exploratory, chosen after the data)")
P()

# ------------------------------------------------------------------ B. same judges in consecutive contests
P("## B. Judges who scored two consecutive contests (2015-2026)")
P()
P("For contests t-1 and t: 'stayers' scored both.  d_mean = mean over stayers of (own mean score in t minus "
  "own mean score in t-1); d_sd likewise for the judge's own sd over the acts.  'panel change' is the change of "
  "the mean of all cells.  No judge is identified; pairs with fewer than 3 stayers are printed without d values.")
P()
hdrB = ["pair", "judges_prev", "judges_now", "stayers", "panel_change_mean", "stayers_d_mean",
        "stayers_up", "stayers_down", "stayers_d_sd", "leavers", "entrants",
        "mean_leavers_prev_minus_stayers_prev", "mean_entrants_now_minus_stayers_now"]
rowsB = []
allpairs = []
for y0, y1 in zip(ys, ys[1:]):
    jm = {}
    for y in (y0, y1):
        d = scores[y]
        for j in sorted({j for _, j in d}):
            v = [s for (a, jj), s in d.items() if jj == j]
            jm[(y, person[(y, j)])] = (st.mean(v), st.pstdev(v))
    p0 = {p for (y, p) in jm if y == y0}
    p1 = {p for (y, p) in jm if y == y1}
    stay = sorted(p0 & p1)
    leave, enter = sorted(p0 - p1), sorted(p1 - p0)
    dm = [jm[(y1, p)][0] - jm[(y0, p)][0] for p in stay]
    ds = [jm[(y1, p)][1] - jm[(y0, p)][1] for p in stay]
    allpairs += [(y1, a, b) for a, b in zip(dm, ds)]
    show = len(stay) >= 3

    def f(x):
        return f"{x:+.3f}"
    lv = (st.mean(jm[(y0, p)][0] for p in leave) - st.mean(jm[(y0, p)][0] for p in stay)) if len(leave) >= 3 and show else None
    en = (st.mean(jm[(y1, p)][0] for p in enter) - st.mean(jm[(y1, p)][0] for p in stay)) if len(enter) >= 3 and show else None
    rowsB.append([f"{y0}-{y1}", len(p0), len(p1), len(stay), f(A[y1]["mean"] - A[y0]["mean"]),
                  f(st.mean(dm)) if show else "", sum(x > 0 for x in dm) if show else "",
                  sum(x < 0 for x in dm) if show else "", f(st.mean(ds)) if show else "",
                  len(leave), len(enter), f(lv) if lv is not None else "", f(en) if en is not None else ""])
write("y2026_stayers.csv", hdrB, rowsB)
P("| " + " | ".join(hdrB) + " |")
P("|" + "---|" * len(hdrB))
for r in rowsB:
    P("| " + " | ".join(str(x) for x in r) + " |")
P()
for name, lo in [("2015-2026", 2016), ("2021-2026 (pairs ending 2022..2026)", 2022), ("2023-2026 (pairs ending 2024..2026)", 2024)]:
    sel = [(a, b) for (y, a, b) in allpairs if y >= lo]
    P(f"- stayer pairs, {name}: {len(sel)} judge-pairs; mean change of own mean {st.mean(a for a, _ in sel):+.3f} "
      f"(up {sum(a > 0 for a, _ in sel)}, down {sum(a < 0 for a, _ in sel)}, equal {sum(a == 0 for a, _ in sel)}); "
      f"mean change of own sd {st.mean(b for _, b in sel):+.3f} "
      f"(up {sum(b > 0 for _, b in sel)}, down {sum(b < 0 for _, b in sel)})")
P()

# ------------------------------------------------------------------ C. the final vote and the judge's own first-round order
P("## C. The final vote and each judge's own first-round scores for the finalists (three-finalist contests)")
P()
hdrC = ["year", "voters", "W_finalists", "g12_per_judge", "g13_per_judge", "votes_by_place", "winner_place",
        "first_place_votes", "strict_top", "voted_strict_top", "strict_bottom", "voted_strict_bottom",
        "all_three_distinct", "vote_top", "vote_middle", "vote_bottom"]
rowsC = []
C = {}
fy = {int(r["year"]): r for r in csv.DictReader(open(os.path.join(O, "final_year.csv"), encoding="utf-8"))}
for y in YEARS:
    fin = place_order(y)
    if len(fin) != 3:
        continue
    d, v = scores[y], votes[y]
    VJ = sorted({j for _, j in v})
    vb = [sum(v[a, j] for j in VJ) for a in fin]
    assert all(sum(v[a, j] for a in fin) == 1 for j in VJ)
    st_top = vt = st_bot = vbm = distinct = 0
    pos = [0, 0, 0]
    for j in VJ:
        s = {a: d[a, j] for a in fin}
        c = [a for a in fin if v[a, j] == 1][0]
        hi, lo = max(s.values()), min(s.values())
        if list(s.values()).count(hi) == 1:
            st_top += 1
            vt += s[c] == hi
        if list(s.values()).count(lo) == 1:
            st_bot += 1
            vbm += s[c] == lo
        if len(set(s.values())) == 3:
            distinct += 1
            pos[sorted(s.values(), reverse=True).index(s[c])] += 1
    wp = [i + 1 for i, a in enumerate(fin) if acts[y][a]["placing"] == "優勝"][0]
    C[y] = dict(voters=len(VJ), W=float(fy[y]["kendall_W"]), vb=vb, wp=wp, st_top=st_top, vt=vt, st_bot=st_bot,
                vbm=vbm, distinct=distinct, pos=pos, g12=float(fy[y]["g12_per_column"]), g13=float(fy[y]["g13_per_column"]))
    # consistency with finalround.py
    a_, b_ = fy[y]["vote_for_own_strict_top"].split("/")
    assert (int(a_), int(b_)) == (vt, st_top), (y, a_, b_, vt, st_top)
    assert fy[y]["votes_by_place"] == ";".join(map(str, vb)) and int(fy[y]["winner_first_round_place"]) == wp
    rowsC.append([y, len(VJ), f"{C[y]['W']:.4f}", fy[y]["g12_per_column"], fy[y]["g13_per_column"],
                  ";".join(map(str, vb)), wp, vb[0], st_top, vt, st_bot, vbm, distinct] + pos)
write("y2026_vote.csv", hdrC, rowsC)
P("| " + " | ".join(hdrC) + " |")
P("|" + "---|" * len(hdrC))
for r in rowsC:
    P("| " + " | ".join(str(x) for x in r) + " |")
P()
yc = sorted(C)
prev = [y for y in yc if y < 2026]
P(f"- three-finalist contests: {len(yc)} ({yc[0]}-{yc[-1]}); before 2026: {len(prev)}")
for lab, sel in [("2002-2025", prev), ("2002-2026", yc), ("2017-2025", [y for y in prev if y >= 2017]),
                 ("2017-2026", [y for y in yc if y >= 2017])]:
    t, n = sum(C[y]["vt"] for y in sel), sum(C[y]["st_top"] for y in sel)
    b, m = sum(C[y]["vbm"] for y in sel), sum(C[y]["st_bot"] for y in sel)
    k = [sum(C[y]["pos"][i] for y in sel) for i in range(3)]
    P(f"- {lab}: voted for the own strict first-round top among the finalists {t}/{n} = {t / n:.3f}; "
      f"voted for the own strict bottom {b}/{m} = {b / m:.3f}; judge-years with three distinct scores "
      f"{sum(k)}: vote to own top / middle / bottom = {k[0]} / {k[1]} / {k[2]}")
P(f"- winner's first-round place, {prev[0]}-2025: " + ", ".join(f"place {p}: {sum(C[y]['wp'] == p for y in prev)}" for p in (1, 2, 3))
  + "; years with a third-placed winner: " + ", ".join(str(y) for y in yc if C[y]["wp"] == 3))
P("- years in which the first-placed act received no vote: " + ", ".join(str(y) for y in yc if C[y]["vb"][0] == 0))
P(f"- rank of 2026 by Kendall's W over the finalists (lowest first): {rank_of(C[2026]['W'], [C[y]['W'] for y in yc], False)} of {len(yc)}; "
  f"lowest values: " + ", ".join(f"{C[y]['W']:.4f}" for y in sorted(yc, key=lambda y: C[y]["W"])[:4]))
P(f"- rank of 2026 by the first-third gap per judge (smallest first): {rank_of(C[2026]['g13'], [C[y]['g13'] for y in yc], False)} of {len(yc)}; "
  f"smallest values: " + ", ".join(f"{C[y]['g13']:.3f}" for y in sorted(yc, key=lambda y: C[y]["g13"])[:4]))
sh = {y: Fr(C[y]["vt"], C[y]["st_top"]) for y in yc if C[y]["st_top"]}
P(f"- share voting for the own strict top, 2026: {C[2026]['vt']}/{C[2026]['st_top']}; contests with a share at most this: "
  + ", ".join(f"{y} ({C[y]['vt']}/{C[y]['st_top']})" for y in yc if sh[y] <= sh[2026]))
P(f"- judges voting for their own strict bottom, by contest (count/strict-bottom judges), contests with 2 or more: "
  + ", ".join(f"{y} ({C[y]['vbm']}/{C[y]['st_bot']})" for y in yc if C[y]["vbm"] >= 2))
# reference: binomial with the pooled earlier rate (judges are not independent; a rough reference only)
t, n = sum(C[y]["vt"] for y in prev), sum(C[y]["st_top"] for y in prev)
p0 = Fr(t, n)
k, m = C[2026]["vt"], C[2026]["st_top"]
tail = sum(Fr(math.comb(m, i)) * p0 ** i * (1 - p0) ** (m - i) for i in range(k + 1))
P(f"- rough reference (not a test): if the {m} judges of 2026 with a strict top had followed it independently with the pooled "
  f"2002-2025 rate {t}/{n} = {float(p0):.4f}, P(at most {k}) = {float(tail):.4f}; with rate 1/3, "
  f"P(at most {k}) = {float(sum(Fr(math.comb(m, i)) * Fr(1, 3) ** i * Fr(2, 3) ** (m - i) for i in range(k + 1))):.4f}")
t2, n2 = sum(C[y]["vbm"] for y in prev), sum(C[y]["st_bot"] for y in prev)
q0 = Fr(t2, n2)
k2, m2 = C[2026]["vbm"], C[2026]["st_bot"]
for lab, q in [(f"the pooled 2002-2025 rate {t2}/{n2} = {float(q0):.4f}", q0), ("rate 1/3", Fr(1, 3))]:
    up = sum(Fr(math.comb(m2, i)) * q ** i * (1 - q) ** (m2 - i) for i in range(k2, m2 + 1))
    P(f"- rough reference (not a test), strict bottom: {m2} judges, each voting for it independently with {lab}: "
      f"P(at least {k2}) = {float(up):.4f}")
# W against the share following (contest level)
r, p = spearman_exactish([C[y]["W"] for y in yc], [float(sh[y]) for y in yc])
P(f"- Spearman correlation across the {len(yc)} contests between W over the finalists and the share voting for the own strict top: "
  f"{r:+.3f}; two-sided permutation p = {p:.4f} (exploratory)")
r, p = spearman_exactish([C[y]["W"] for y in prev], [float(sh[y]) for y in prev])
P(f"- the same without 2026 ({len(prev)} contests): {r:+.3f}; p = {p:.4f}")
P()

# ------------------------------------------------------------------ D. repechage act and early positions
P("## D. The repechage act and running positions")
P()
hdrD = ["year", "acts", "position_of_repechage_act", "position_fixed_last", "first_round_place_of_repechage_act",
        "repechage_act_in_final_three", "finalists_from_positions_1_3", "positions_of_finalists_by_place"]
rowsD = []
Dd = {}
for y in YEARS:
    d = scores[y]
    J = sorted({j for _, j in d})
    AC = sorted(acts[y], key=lambda a: int(acts[y][a]["order"]))
    fin = place_order(y)
    rev = [a for a in AC if acts[y][a]["revival"] == "1"]
    pl = None
    if rev:
        r = acts[y][rev[0]]["placing"]
        pl = 1 if r == "優勝" else int(r.replace("位", ""))
        # 'placing' is the final placing; the first-round place of a finalist is its index in place order
        if rev[0] in fin:
            pl = fin.index(rev[0]) + 1
    early = sum(int(acts[y][a]["order"]) <= 3 for a in fin)
    Dd[y] = dict(rev=bool(rev), pos=int(acts[y][rev[0]]["order"]) if rev else None, pl=pl,
                 infin=bool(rev) and rev[0] in fin, early=early, nfin=len(fin), fixed=2002 <= y <= 2016)
    rowsD.append([y, len(AC), Dd[y]["pos"] if rev else "", int(Dd[y]["fixed"]) if rev else "", pl if rev else "",
                  int(Dd[y]["infin"]) if rev else "", early, ";".join(acts[y][a]["order"] for a in fin)])
write("y2026_repechage_positions.csv", hdrD, rowsD)
P("| " + " | ".join(hdrD) + " |")
P("|" + "---|" * len(hdrD))
for r in rowsD:
    P("| " + " | ".join(str(x) for x in r) + " |")
P()
for lab, sel in [("2002-2016 (repechage act fixed in the last position)", [y for y in YEARS if 2002 <= y <= 2016]),
                 ("2017-2025 (position drawn)", [y for y in YEARS if 2017 <= y <= 2025]),
                 ("2017-2026", [y for y in YEARS if y >= 2017])]:
    P(f"- {lab}: {len(sel)} contests; repechage act in the final three {sum(Dd[y]['infin'] for y in sel)}; "
      f"first-round places of the repechage act: " + ", ".join(str(Dd[y]["pl"]) for y in sel))
for lab, sel in [("2002-2025", [y for y in YEARS if 2002 <= y <= 2025]), ("2002-2026", [y for y in YEARS if y >= 2002]),
                 ("2017-2025", [y for y in YEARS if 2017 <= y <= 2025]), ("2017-2026", [y for y in YEARS if y >= 2017])]:
    e = sum(Dd[y]["early"] for y in sel)
    P(f"- {lab}: finalists from running positions 1-3: {e} of {3 * len(sel)} position slots "
      f"({len(sel)} contests; share {e / (3 * len(sel)):.3f}; all positions: {sum(Dd[y]['nfin'] for y in sel)} finalists of "
      f"{sum(len(acts[y]) for y in sel)} acts = {sum(Dd[y]['nfin'] for y in sel) / sum(len(acts[y]) for y in sel):.3f})")
P()
open(os.path.join(O, "y2026_summary.md"), "w", encoding="utf-8").write("\n".join(out_lines) + "\n")
