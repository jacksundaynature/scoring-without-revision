"""Mechanical consistency checks on data/.

Usage: python3 -I scripts/check_totals.py data
 1. For every (year, act): sum of judge scores == published total (m1_acts.csv).
 2. Every (year, act) has the same number of judge cells; scores are integers in [0,100].
 3. Final votes: each judge votes exactly once per year; per-act vote counts == final_votes.
 4. The finalists == the top-K acts under the official rule (sum, ties broken by the number
    of judges who scored one act above the other), K = number of finalists.
Exit code 1 on any failure.
"""
import collections
import csv
import os
import sys


def load(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    d = sys.argv[1]
    S = load(os.path.join(d, "m1_scores.csv"))
    A = load(os.path.join(d, "m1_acts.csv"))
    F = load(os.path.join(d, "m1_final.csv"))
    bad = 0
    tot = collections.Counter()
    cnt = collections.Counter()
    sc = collections.defaultdict(dict)
    for r in S:
        k = (r["year"], r["act"])
        v = int(r["score"])
        if not 0 <= v <= 100:
            print("out of range", r)
            bad += 1
        tot[k] += v
        cnt[k] += 1
        sc[k][r["judge"]] = v
    for r in A:
        k = (r["year"], r["act"])
        if tot[k] != int(r["total_published"]):
            print("TOTAL MISMATCH", k, tot[k], r["total_published"])
            bad += 1
    per_year = collections.defaultdict(set)
    for (y, a), c in cnt.items():
        per_year[y].add(c)
    for y, s in per_year.items():
        if len(s) != 1:
            print("unequal judge counts", y, s)
            bad += 1
    fv = collections.Counter()
    jv = collections.Counter()
    for r in F:
        if r["vote"] == "1":
            fv[(r["year"], r["act"])] += 1
            jv[(r["year"], r["judge"])] += 1
    for (y, j), c in jv.items():
        if c != 1:
            print("judge voted", c, "times", y, j)
            bad += 1
    for r in A:
        if r["finalist"] == "1" and fv[(r["year"], r["act"])] != int(r["final_votes"]):
            print("FINAL VOTE COUNT MISMATCH", r)
            bad += 1
    # official rule reproduces finalists
    years = sorted({r["year"] for r in A})
    for y in years:
        acts = [r for r in A if r["year"] == y]
        K = sum(int(r["finalist"]) for r in acts)

        def better(a, b):
            ta, tb = tot[(y, a)], tot[(y, b)]
            if ta != tb:
                return ta > tb
            na = sum(1 for j in sc[(y, a)] if sc[(y, a)][j] > sc[(y, b)][j])
            nb = sum(1 for j in sc[(y, a)] if sc[(y, a)][j] < sc[(y, b)][j])
            return na > nb

        names = [r["act"] for r in acts]
        top = [a for a in names if sum(1 for b in names if b != a and better(b, a)) < K]
        fin = [r["act"] for r in acts if r["finalist"] == "1"]
        if sorted(top) != sorted(fin):
            print("FINALISTS != official-rule top-K", y, top, fin)
            bad += 1
    print(f"checked {len(A)} acts, {len(S)} score cells, {len(F)} final-vote cells; failures: {bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
