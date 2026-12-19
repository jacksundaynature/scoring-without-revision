"""Read one contest from files in the format of m1_scores.csv (year,order,act,judge,score) and m1_final.csv
(year,final_order,act,judge,vote).  Names are used only to join the two files and are never written out.

Input checks (registered): running positions must be 1..n; every judge must score every act exactly once
(missing or duplicated cells stop the script); scores must be integers.  For the final file: the number of
finalists, and whether every voter gives exactly one vote, are reported in `final_check`; the scoring script
uses them to decide VOID cases (it does not stop).
"""
import csv
import collections

import numpy as np


class InputError(Exception):
    pass


def read_contest(scores_csv, year, final_csv=None):
    rows = [r for r in csv.DictReader(open(scores_csv, encoding="utf-8")) if int(r["year"]) == year]
    if not rows:
        raise InputError(f"no rows for {year} in the score file")
    judges, pos = [], {}
    for r in rows:
        if r["judge"] not in judges:
            judges.append(r["judge"])
        o = int(r["order"])
        if pos.setdefault(r["act"], o) != o:
            raise InputError("an act has two running positions")
    acts = sorted(pos, key=lambda a: pos[a])
    if [pos[a] for a in acts] != list(range(1, len(acts) + 1)):
        raise InputError("running positions must be 1..n, each once")
    s = np.full((len(judges), len(acts)), -1, int)
    seen = collections.Counter()
    for r in rows:
        key = (r["judge"], r["act"])
        seen[key] += 1
        if seen[key] > 1:
            raise InputError("duplicated score cell")
        s[judges.index(r["judge"]), acts.index(r["act"])] = int(r["score"])
    if (s < 0).any():
        raise InputError(f"missing score cells: {int((s < 0).sum())}")
    out = dict(s=s, n=len(acts), J=len(judges), finalists=None, final_votes=None, final_check=None)
    if final_csv:
        V = collections.defaultdict(int)
        per_voter = collections.defaultdict(int)
        fin = set()
        for r in csv.DictReader(open(final_csv, encoding="utf-8")):
            if int(r["year"]) != year:
                continue
            if r["act"] not in pos:
                raise InputError("a finalist is not in the score file")
            fin.add(r["act"])
            V[r["act"]] += int(r["vote"])
            per_voter[r["judge"]] += int(r["vote"])
        if fin:
            out["finalists"] = sorted(acts.index(a) for a in fin)
            out["final_votes"] = {acts.index(a): V[a] for a in fin}
            out["final_check"] = dict(n_finalists=len(fin), voters=len(per_voter),
                                      one_vote_each=all(v == 1 for v in per_voter.values()),
                                      total_votes=sum(V.values()))
    return out
