"""Empirical summaries from the score table (read only), 2015-2025, anonymised.
Score s in 80..99 <-> label s-79.  Writes hist_2015.json (pooled label frequencies,
first-act frequencies) and prints:
  - pooled distribution p, effective number of labels m_eff = 1/sum p^2,
  - per judge-year: n, tied pairs, distinct scores; observed means/medians,
  - cardinal-model predictions C(n,2) sum p^2 and n! e_n(p) with three choices of p:
      (i) pooled over all judge-years, (ii) same year, other judges,
      (iii) same judge, other years (judges anonymised; only judges with >= 2 years),
  - per appearance position k: observed share of acts tied with another act of the
    same judge-year.
Usage: python3 data_summary.py
"""
import csv, os, json, statistics
from math import comb
from collections import defaultdict
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "M1DATA", "data", "m1_scores.csv")
rows = [r for r in csv.DictReader(open(SRC, encoding="utf-8")) if int(r["year"]) >= 2015]
jy = defaultdict(list)                      # (year, judge) -> [(order, label)]
for r in rows:
    s = int(r["score"]); assert 80 <= s <= 99
    jy[(int(r["year"]), r["judge"])].append((int(r["order"]), s - 79))
m = 20


def dist(labels):
    c = [0] * (m + 1)
    for x in labels: c[x] += 1
    t = sum(c); return [ci / t for ci in c[1:]]


def esym(p, n):
    e = [1.0] + [0.0] * n
    for x in p:
        for k in range(n, 0, -1): e[k] += e[k - 1] * x
    return e[n]


def fact(n):
    f = 1
    for i in range(2, n + 1): f *= i
    return f


allp = dist([x for v in jy.values() for _, x in v])
first = dist([min(v)[1] for v in jy.values()])
s2 = sum(x * x for x in allp)
print("cells", sum(len(v) for v in jy.values()), "judge-years", len(jy))
print("pooled p (labels 1..20 = scores 80..99):", " ".join("%.4f" % x for x in allp))
print("sum p^2 = %.5f  m_eff = %.3f" % (s2, 1 / s2))
json.dump({"p_all": allp, "p_first": first}, open(os.path.join(HERE, "hist_2015.json"), "w"))
judges = sorted({j for _, j in jy}); anon = {j: "J%02d" % (i + 1) for i, j in enumerate(judges)}
byj = defaultdict(list); byy = defaultdict(list)
for (y, j), v in jy.items():
    byj[j].append((y, v)); byy[y].append((j, v))
obs_t = []; obs_d = []; pr = {"pooled": [], "year": [], "judge": []}; prd = {"pooled": [], "year": [], "judge": []}
pos_tie = defaultdict(lambda: [0, 0])
for (y, j), v in sorted(jy.items()):
    n = len(v); labs = [x for _, x in sorted(v)]
    t = sum(1 for a, b in combinations(labs, 2) if a == b); obs_t.append(t); obs_d.append(len(set(labs)))
    for k, x in enumerate(labs):
        pos_tie[k + 1][1] += 1
        if labs.count(x) > 1: pos_tie[k + 1][0] += 1
    choices = {"pooled": allp,
               "year": dist([x for jj, vv in byy[y] if jj != j for _, x in vv]),
               "judge": dist([x for yy, vv in byj[j] if yy != y for _, x in vv]) if len(byj[j]) >= 2 else None}
    for key, p in choices.items():
        if p is None: continue
        pr[key].append((t, comb(n, 2) * sum(x * x for x in p), len(set(labs)) == n, fact(n) * esym(p, n)))
print("observed: mean tied pairs %.3f  median %s  mean distinct %.3f  median %s  P(all distinct) %.3f"
      % (statistics.mean(obs_t), statistics.median(obs_t), statistics.mean(obs_d), statistics.median(obs_d),
         sum(1 for (y, j), v in jy.items() if len({x for _, x in v}) == len(v)) / len(jy)))
for key, L in pr.items():
    print("cardinal prediction with p = %-6s (%2d judge-years): mean predicted tied pairs %.3f vs observed %.3f;"
          " predicted P(all distinct) %.3f vs observed %.3f"
          % (key, len(L), statistics.mean(a[1] for a in L), statistics.mean(a[0] for a in L),
             statistics.mean(a[3] for a in L), statistics.mean(1.0 if a[2] else 0.0 for a in L)))
print("per position: share of acts tied with another act (same judge-year):",
      " ".join("%d:%.3f(%d)" % (k, a / b, b) for k, (a, b) in sorted(pos_tie.items())))
print("first-act label distribution:", " ".join("%.3f" % x for x in first))
print("mean label all %.3f, first act %.3f" % (sum((i + 1) * x for i, x in enumerate(allp)), sum((i + 1) * x for i, x in enumerate(first))))
