"""Print the tables of paper_draft.md from frozen_prereg.json (numbers in the paper are copied from here).

usage: python3 tables.py frozen_prereg.json
"""
import json
import sys

import qty

F = json.load(open(sys.argv[1]))
CONT = F["continuous"]


def f(x, d=3):
    return f"{x:.{d}f}"


print("## Table 2: continuous quantities (median; 50% interval; 90% interval)\n")
print("| quantity | (M) base | (M) anchor | (E) 2017-2025 | 2024, 2025 (nine judges) |")
print("|---|---|---|---|---|")
for k in qty.FIRST_ROUND:
    if k not in CONT:
        continue
    cells = []
    for src in ("base", "anchor"):
        q = F["model"][src]["quantities"][k]
        cells.append(f"{f(q['median'])}; [{f(q['i50'][0])}, {f(q['i50'][1])}]; [{f(q['i90'][0])}, {f(q['i90'][1])}]")
    q = F["empirical"]["quantities"][k]
    cells.append(f"{f(q['median'])}; [{f(q['i50'][0])}, {f(q['i50'][1])}]; [{f(q['i90'][0])}, {f(q['i90'][1])}]")
    nj = F["empirical"]["nine_judges"]
    cells.append(", ".join(f(nj[y][k]) for y in ("2024", "2025")))
    print(f"| {k} | " + " | ".join(cells) + " |")

print("\n## Table 3: discrete quantities (probabilities of 0, 1, ...; last = that value or more; 90% set)\n")
print("| quantity | categories | (M) base | (M) anchor | (E) | 2024, 2025 |")
print("|---|---|---|---|---|---|")
for k in qty.FIRST_ROUND:
    if k in CONT:
        continue
    lo, hi = F["support"][k]
    cats = f"{lo}..{hi}" + ("+" if k not in ("condorcet", "early_finalists") else "")
    if k == "sets_delta1":
        cats = "0-1, 2..10+"
    cells = []
    for blk in (F["model"]["base"], F["model"]["anchor"], F["empirical"]):
        q = blk["quantities"][k]
        p = " ".join(f"{q['probs'][str(c)]:.3f}" for c in range(lo, hi + 1))
        s = "{" + ",".join(map(str, q["set90"])) + "}" if k == "condorcet" else f"[{q['set90'][0]}, {q['set90'][1]}]"
        cells.append(f"{p}; {s}")
    nj = F["empirical"]["nine_judges"]
    cells.append(", ".join(str(nj[y][k]) for y in ("2024", "2025")))
    print(f"| {k} | {cats} | " + " | ".join(cells) + " |")

print("\n## Table 4: final vote ((E) smoothed frequencies over 2017-2025; (U) uniform votes of 9 judges)\n")
print("| quantity | categories | (E) | (U) | 2017-2025 values |")
print("|---|---|---|---|---|")
for k in qty.FINAL:
    lo, hi = F["support"][k]
    cE = F["empirical"]["quantities"][k]; cU = F["uniform"]["quantities"][k]
    pE = " ".join(f"{cE['probs'][str(c)]:.3f}" for c in range(lo, hi + 1))
    pU = " ".join(f"{cU['probs'][str(c)]:.3f}" for c in range(lo, hi + 1))
    vals = ",".join(str(v) for v in F["empirical"]["values"][k])
    print(f"| {k} | {lo}..{hi}{'+' if k == 'winner_place' else ''} | {pE}; [{cE['set90'][0]}, {cE['set90'][1]}] | {pU}; [{cU['set90'][0]}, {cU['set90'][1]}] | {vals} |")

print("\n## Coverage reference (18 first-round quantities)\n")
for src in ("base", "anchor"):
    r = F["model"][src]["coverage_reference"]
    print(f"{src}: N = {F['model'][src]['N']}, expected hits {r['expected']:.2f}, 5% point: fewer than {r['k_min_5pct']} hits; "
          f"P(hits <= {r['k_min_5pct'] - 1}) = {sum(r['distribution'][:r['k_min_5pct']]):.4f}")
r = F["empirical"]["coverage_reference"]
print(f"E: expected hits {r['expected']:.3f}, 5% point: fewer than {r['k_min_5pct']} hits; "
      f"P(hits <= {r['k_min_5pct'] - 1}) = {sum(r['distribution'][:r['k_min_5pct']]):.4f}")
print("\ncoverage of each model 90% set (discrete sets are wider than 90%):")
for src in ("base", "anchor"):
    print(src, {k: round(F["model"][src]["quantities"][k]["coverage90"], 3) for k in qty.FIRST_ROUND})
print("E", {k: round(F["empirical"]["quantities"][k]["coverage90"], 3) for k in qty.FIRST_ROUND})
print("\nmodel means (base / anchor):")
for k in qty.FIRST_ROUND:
    print(k, round(F["model"]["base"]["quantities"][k].get("mean", float("nan")), 4) if k in CONT else "",
          round(F["model"]["anchor"]["quantities"][k].get("mean", float("nan")), 4) if k in CONT else "")
