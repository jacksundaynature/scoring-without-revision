"""Exact position effects for ONE noise-free judge (exact rational arithmetic).

n acts with i.i.d. continuous qualities in uniformly random order.  The judge's absolute
yardstick puts an act into one of m equiprobable quantile bins (labels 1..m):
  R1 : score = bin                                  (position-free; Theorem 1 => flat)
  R3 : score = bin projected onto the integers that keep the judge's own scores strictly ordered
       like the true order against earlier acts, if possible; otherwise weakly (tie with the
       neighbour nearer to the bin).  (rule R3 of m1order.py with theta = 0, noise-free)
The top t scores advance; ties at the cut are broken uniformly at random.
Enumeration: all nondecreasing bin vectors (by true rank) with multinomial probabilities, times
all n! running orders.  Prints P_r(k) = P(true rank r advances | performs k-th) and
U(k) = P(true best is uniquely top | performs k-th).

usage: python3 exact_small.py
"""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, permutations
from math import factorial
from collections import Counter


def r3_scores(bins, order, m):
    """bins[i] = bin of the act of true rank index i (0 = worst); order = running order of indices."""
    sc = {}
    for i in order:
        c = bins[i]
        lower = max((sc[a] for a in sc if a < i), default=0)
        upper = min((sc[a] for a in sc if a > i), default=m + 1)
        if upper - lower >= 2:
            s = min(max(c, lower + 1), upper - 1)
        else:
            s = min(max(c, max(lower, 1)), min(upper, m))
        sc[i] = s
    return sc


def adv_probs(sc, n, t):
    """P(each act advances) with random tie-break at the cut."""
    vals = sorted(sc.values(), reverse=True)
    cut = vals[t - 1]
    above = sum(1 for v in vals if v > cut)
    at = sum(1 for v in vals if v == cut)
    return {a: (Fr(1) if v > cut else (Fr(t - above, at) if v == cut else Fr(0))) for a, v in sc.items()}


def run(n, m, t):
    res = {rule: {"P": [[Fr(0)] * n for _ in range(n)], "U": [Fr(0)] * n} for rule in ("R1", "R3")}
    perms = list(permutations(range(n)))
    tot = Fr(0)
    for bins in combinations_with_replacement(range(1, m + 1), n):
        mult = Counter(bins)
        w = Fr(factorial(n), m ** n)
        for c in mult.values():
            w /= factorial(c)
        tot += w
        wp = w / len(perms)
        r1 = {i: bins[i] for i in range(n)}
        a1 = adv_probs(r1, n, t)
        u1 = 1 if sum(1 for v in r1.values() if v == r1[n - 1]) == 1 else 0
        for order in perms:
            pos = {a: k for k, a in enumerate(order)}
            sc = r3_scores(bins, order, m)
            a3 = adv_probs(sc, n, t)
            u3 = 1 if sum(1 for v in sc.values() if v == sc[n - 1]) == 1 and max(sc.values()) == sc[n - 1] else 0
            for i in range(n):
                r = n - 1 - i                       # 0 = best
                res["R1"]["P"][r][pos[i]] += wp * a1[i] * n     # conditional on position: x n
                res["R3"]["P"][r][pos[i]] += wp * a3[i] * n
            res["R1"]["U"][pos[n - 1]] += wp * u1 * n
            res["R3"]["U"][pos[n - 1]] += wp * u3 * n
    assert tot == 1
    return res


if __name__ == "__main__":
    import time
    t0 = time.time()
    for n, m, t in [(4, 4, 2), (4, 6, 2), (5, 5, 2), (5, 7, 2), (5, 10, 2), (6, 6, 2), (6, 8, 2), (6, 8, 3)]:
        res = run(n, m, t)
        print(f"\n## n={n}, m={m}, top {t} advance  (single noise-free judge; exact)")
        print("| rule | quantity | " + " | ".join(f"k={k}" for k in range(1, n + 1)) + " |")
        print("|---|---|" + "---|" * n)
        for rule in ("R1", "R3"):
            for r in sorted({0, t - 1, t}):
                row = res[rule]["P"][r]
                print(f"| {rule} | P_{r+1}(k) | " + " | ".join(f"{float(x):.4f}" for x in row) + " |")
            print(f"| {rule} | U(k) | " + " | ".join(f"{float(x):.4f}" for x in res[rule]["U"]) + " |")
        for rule in ("R1", "R3"):
            print(f"  {rule}: P_{t}(1) = {res[rule]['P'][t-1][0]}, P_{t}({n}) = {res[rule]['P'][t-1][n-1]}, U(1) = {res[rule]['U'][0]}, U({n}) = {res[rule]['U'][n-1]}")
    print(f"\nelapsed {time.time()-t0:.0f}s")
