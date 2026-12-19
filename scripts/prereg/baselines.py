"""Empirical reference (E) and the uniform-vote reference (U) for the pre-registered quantities.

usage: python3 baselines.py SCORES_CSV FINAL_CSV OUT.json
(E)  the same quantities computed from the published scores of 2017-2025 (9 contests, n = 10, 7 or 9 judges),
     with the finalists of the data; listed also for the contests with nine judges (2015: n = 9; 2024, 2025).
(U)  for the final vote only: each of 9 judges votes independently and uniformly for one of the three
     finalists; ties on votes go to the better first-round place.  Exact by enumeration of 3^9 profiles.
The output holds values per contest (no names).
"""
import collections
import itertools
import json
import sys

import load_data
import qty


def final_from_contest(c, places):
    pl = {a: places[a] for a in c["finalists"]}
    fin_by_place = sorted(c["finalists"], key=lambda a: pl[a])
    return qty.final_vote([c["final_votes"][a] for a in fin_by_place], [pl[a] for a in fin_by_place])


def main():
    sc, fc, out = sys.argv[1:4]
    E = {}
    for y in list(range(2017, 2026)) + [2015]:
        c = load_data.read_contest(sc, y, fc)
        q, places, notes = qty.observed(c["s"], c["finalists"])
        assert not notes, notes
        q.update(final_from_contest(c, places))
        q.update(J=c["J"], n=c["n"])
        E[str(y)] = q
        print(y, {k: q[k] for k in qty.FIRST_ROUND + qty.FINAL})
    U = collections.Counter()
    J = 9
    for prof in itertools.product(range(3), repeat=J):
        v = [prof.count(i) for i in range(3)]
        f = qty.final_vote(v)
        for k in qty.FINAL:
            U[(k, f[k])] += 1
    tot = 3 ** J
    Ud = {k: {str(val): cnt / tot for (kk, val), cnt in sorted(U.items()) if kk == k} for k in qty.FINAL}
    print("uniform:", Ud)
    json.dump(dict(empirical=E, uniform=Ud), open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
