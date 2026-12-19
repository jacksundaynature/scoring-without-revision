"""Empirical targets for calibrating / validating the order models.

Reads the first-round score table (read-only, path given as argument or default
relative path) and prints aggregate statistics for 2017-2025 (n = 10 acts,
running order drawn live by lot, J = 7 or 9).  No names are printed.

Calibration quantities (used to fit parameters):
  C1 mean score, C2 within-judge-year sd, C3 sd of judge means within a year,
  C4 mean pairwise inter-judge correlation (across the 10 acts of a year),
  C5 tied pairs per judge-year, C6 sd of year means, C7 sd of log within-judge sd.
Validation quantities (NOT used to fit):
  V1 headroom 99 - running max after position k, V2 share exceeding previous max,
  V3 share tied with an earlier act, V4 relative position in final range (a'),
  V5 mean score by position.

usage: python3 data_targets.py [scores.csv] [first_year] [last_year]
"""
import csv, sys, math, statistics as st
from collections import defaultdict
from itertools import combinations

path = sys.argv[1] if len(sys.argv) > 1 else "../M1DATA/data/m1_scores.csv"
Y0 = int(sys.argv[2]) if len(sys.argv) > 2 else 2017
Y1 = int(sys.argv[3]) if len(sys.argv) > 3 else 2025

S = defaultdict(dict)  # (year, judge) -> {order: score}
for r in csv.DictReader(open(path, encoding="utf-8")):
    y = int(r["year"])
    if y < Y0 or y > Y1 or r["judge"].startswith("一般"):
        continue
    S[(y, r["judge"])][int(r["order"])] = int(r["score"])

years = sorted({y for y, _ in S})
print(f"years {years[0]}-{years[-1]}: {len(years)} years, {len(S)} judge-years")


def pstd(v):
    m = sum(v) / len(v)
    return math.sqrt(sum((a - m) ** 2 for a in v) / len(v))


def pearson(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    sa = math.sqrt(sum((x - ma) ** 2 for x in a)); sb = math.sqrt(sum((x - mb) ** 2 for x in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sa * sb)


allsc, sds, ties, distinct, levsd, corrs, ymeans, logsd = [], [], [], [], [], [], [], []
n_by = defaultdict(int)
H = defaultdict(list); EXC = defaultdict(list); TIE = defaultdict(list); AP = defaultdict(list); MS = defaultdict(list)
for y in years:
    js = [j for (yy, j) in S if yy == y]
    n = len(S[(y, js[0])]); n_by[n] += 1
    yv = []
    jmeans = []
    for j in js:
        d = S[(y, j)]; v = [d[k] for k in sorted(d)]
        allsc += v; yv += v
        sds.append(pstd(v)); logsd.append(math.log(pstd(v)))
        ties.append(sum(1 for a, b in combinations(v, 2) if a == b))
        distinct.append(len(set(v)))
        jmeans.append(sum(v) / len(v))
        lo, hi = min(v), max(v)
        for k in range(1, n + 1):
            s = v[k - 1]
            H[k].append(99 - max(v[:k]))
            MS[k].append(s)
            if k > 1:
                EXC[k].append(1 if s > max(v[:k - 1]) else 0)
                TIE[k].append(1 if s in v[:k - 1] else 0)
            AP[k].append((s - lo) / (hi - lo) if hi > lo else 0.5)
    ymeans.append(sum(yv) / len(yv))
    levsd.append(pstd(jmeans))
    cs = []
    for a, b in combinations(js, 2):
        va = [S[(y, a)][k] for k in sorted(S[(y, a)])]; vb = [S[(y, b)][k] for k in sorted(S[(y, b)])]
        cs.append(pearson(va, vb))
    corrs.append(sum(cs) / len(cs))

print("n per year:", dict(n_by))
print("\n# Calibration quantities")
print(f"C1 mean score                      {sum(allsc)/len(allsc):.3f}  (cells {len(allsc)})")
print(f"C2 within judge-year sd (mean)     {st.mean(sds):.3f}  median {st.median(sds):.3f}")
print(f"C3 sd of judge means within year   {st.mean(levsd):.3f}  (mean over years; range {min(levsd):.2f}-{max(levsd):.2f})")
print(f"C4 mean pairwise inter-judge corr  {st.mean(corrs):.3f}  (mean over years; range {min(corrs):.3f}-{max(corrs):.3f})")
print(f"C5 tied pairs per judge-year       {st.mean(ties):.3f}  median {st.median(ties)}")
print(f"C6 sd of year means                {pstd(ymeans):.3f}")
print(f"C7 sd of log within-judge sd       {pstd(logsd):.3f}")
print(f"   distinct scores per judge-year  {st.mean(distinct):.3f}")
print("\n# Validation quantities by position k (judge-year cells)")
print("k  cells  mean   headroom(99-max so far) mean/median  exceed_prev_max  tied_with_earlier  a'(final range) mean/median")
for k in sorted(H):
    e = f"{st.mean(EXC[k]):.3f}" if EXC[k] else "  -  "
    t = f"{st.mean(TIE[k]):.3f}" if TIE[k] else "  -  "
    print(f"{k:2d} {len(H[k]):5d}  {st.mean(MS[k]):.2f}   {st.mean(H[k]):.3f} / {st.median(H[k]):.1f}            {e}            {t}            {st.mean(AP[k]):.3f} / {st.median(AP[k]):.3f}")
