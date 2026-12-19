"""Brute-force check of pair_cost (margin of victory building block) for all pairs with gap <= 3:
enumerate every multiset of unit moves (cell of x or y, +1 or -1) of total size <= gap+1.
Usage: python3 -I scripts/verify_mov.py data"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze as A

S_all, order, judges, _, _ = A.load(sys.argv[1])
checked = bad = 0
for y in sorted(S_all):
    S, J = S_all[y], judges[y]
    acts = list(S)
    for x in acts:
        for yy in acts:
            if x == yy:
                continue
            g = sum(S[yy][j] for j in J) - sum(S[x][j] for j in J)
            if not 0 <= g <= 3:
                continue
            moves = [(a, j, s) for a in (x, yy) for j in J for s in (1, -1)]
            best = None
            for c in range(0, g + 2):
                for comb in itertools.combinations_with_replacement(range(len(moves)), c):
                    T = {a: dict(S[a]) for a in (x, yy)}
                    for i in comb:
                        a, j, s = moves[i]
                        T[a][j] += s
                    if any(not 0 <= T[a][j] <= 100 for a in T for j in J):
                        continue
                    better, _ = A.official_better(T, J)
                    if better(x, yy):
                        best = c
                        break
                if best is not None:
                    break
            got = A.pair_cost(S, J, x, yy)
            checked += 1
            if best != got:
                bad += 1
                print("MISMATCH", y, x, yy, "brute", best, "dp", got)
print("pairs checked", checked, "mismatches", bad)
