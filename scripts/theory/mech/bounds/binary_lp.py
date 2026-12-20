"""Two acts, select one (n=2, K=1); J strategic reviewers; each reviewer observes one binary signal
that points to the better act with probability q (independently given the state); uniform prior on
which act is better.  A mechanism is any map f: {0,1}^J -> [0,1] (probability of selecting act 1).
Error = Bayes error under truthful reports (= worst-case error for the symmetric optimum).

Constraints:
  DS  : ex-post (dominant-strategy) delta-IC: |f(r) - f(r')| <= delta when r, r' differ in one coordinate.
  BIC : interim delta-IC: for each j, own signal s, and the other report 1-s,
        |E[f(1-s, R_-j) - f(s, R_-j) | S_j = s]| <= delta  (others truthful).
  none: no incentive constraint.

For each (J, q, delta, mode) the exact optimum over ALL f (not only symmetric ones) is computed by the
exact simplex in xlp.py, with primal and dual certificates checked in rational arithmetic, and compared
with the closed forms:
  DS  : E clip(1/2 + delta (W - J/2), 0, 1),  W ~ Bin(J, 1-q)                     (Theorem B1 / Prop. A2)
  BIC : majority vote plus the fractional-knapsack correction                        (Proposition A3)
  none: P(majority wrong), ties split.
Usage: python3 binary_lp.py [Jmax]   -> prints a table; writes out_binary_lp.txt
"""
import sys, itertools, time
from fractions import Fraction as Fr
from math import comb
import xlp


def binom(J, p, k):
    return comb(J, k) * p ** k * (1 - p) ** (J - k)


def clip(x):
    return min(Fr(1), max(Fr(0), x))


def ds_formula(J, q, d):
    return sum(binom(J, 1 - q, w) * clip(Fr(1, 2) + d * (w - Fr(J, 2))) for w in range(J + 1))


def none_formula(J, q):
    return sum(binom(J, 1 - q, w) * (1 if 2 * w > J else (Fr(1, 2) if 2 * w == J else 0)) for w in range(J + 1))


def bic_weights(J, q):
    """w(m) = P(K' = m | own signal = 0), K' = number of 1-reports among the other J-1."""
    return [q * binom(J - 1, 1 - q, m) + (1 - q) * binom(J - 1, q, m) for m in range(J)]


def bic_formula(J, q, d, detail=False):
    """Symmetric 1-D LP solved by the fractional-knapsack rule (Proposition A3)."""
    p0 = [binom(J, 1 - q, k) for k in range(J + 1)]
    w = bic_weights(J, q)
    W = lambda m: w[m] if 0 <= m <= J - 1 else Fr(0)
    ks = [k for k in range(J + 1) if 2 * k < J]
    base = sum(p0[J - k] for k in ks) + (p0[J // 2] / 2 if J % 2 == 0 else 0)
    G0 = sum(W(k - 1) - W(k) for k in range(J + 1) if 2 * k > J)
    if J % 2 == 0:
        G0 += (W(J // 2 - 1) - W(J // 2)) / 2
    a = {k: p0[k] - p0[J - k] for k in ks}
    dk = {k: (W(k - 1) - W(k)) - (W(J - k - 1) - W(J - k)) for k in ks}
    if G0 <= d:
        return (base, G0, {}) if detail else base
    D = G0 - d
    cand = sorted([k for k in ks if dk[k] < 0], key=lambda k: a[k] / (-dk[k]))
    cost, g = Fr(0), {}
    for k in cand:
        t = min(Fr(1), D / (-dk[k]))
        g[k] = t; cost += t * a[k]; D -= t * (-dk[k])
        if D == 0:
            break
    assert D == 0
    return (base + cost, G0, g) if detail else base + cost


def build(J, q, d, mode):
    prof = list(itertools.product((0, 1), repeat=J))
    idx = {r: i for i, r in enumerate(prof)}
    n = len(prof)
    P0 = [Fr(1)] * n; P1 = [Fr(1)] * n
    for i, r in enumerate(prof):
        for s in r:  # state 0: act 0 better, signal 0 w.p. q
            P0[i] *= q if s == 0 else 1 - q
            P1[i] *= q if s == 1 else 1 - q
    c = [(P0[i] - P1[i]) / 2 for i in range(n)]
    A, b = [], []
    for i in range(n):  # f <= 1
        row = [Fr(0)] * n; row[i] = Fr(1); A.append(row); b.append(Fr(1))
    if mode == "DS":
        for r in prof:
            for j in range(J):
                if r[j] == 0:
                    r1 = r[:j] + (1,) + r[j + 1:]
                    for sg in (1, -1):
                        row = [Fr(0)] * n; row[idx[r1]] = Fr(sg); row[idx[r]] = Fr(-sg)
                        A.append(row); b.append(d)
    elif mode == "BIC":
        for j in range(J):
            for s in (0, 1):
                # conditional law of others given S_j = s
                post0 = q if s == 0 else 1 - q  # P(state 0 | s)
                row = [Fr(0)] * n
                for rest in itertools.product((0, 1), repeat=J - 1):
                    pr0 = pr1 = Fr(1)
                    for t in rest:
                        pr0 *= q if t == 0 else 1 - q
                        pr1 *= q if t == 1 else 1 - q
                    pw = post0 * pr0 + (1 - post0) * pr1
                    rt = rest[:j] + (s,) + rest[j:]
                    rd = rest[:j] + (1 - s,) + rest[j:]
                    row[idx[rd]] += pw; row[idx[rt]] -= pw
                A.append(row); b.append(d)
                A.append([-v for v in row]); b.append(d)
    return A, b, c, Fr(1, 2)


def main():
    Jmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    qs = [Fr(2, 3), Fr(3, 4), Fr(9, 10)]
    ds = [Fr(1, 20), Fr(1, 10), Fr(1, 6), Fr(1, 4), Fr(1, 3), Fr(1, 2)]
    out = []
    pr = lambda s: (print(s), out.append(s))
    pr("# exact optimum over all f vs closed forms (n=2,K=1, binary signals of quality q)")
    pr("J | q | delta | mode | exact optimum (certified) | float | closed form | match")
    nmis = 0
    for J in range(1, Jmax + 1):
        for q in qs:
            A, b, c, k0 = build(J, q, None, "none")
            v, _, _ = xlp.solve(A, b, c, k0)
            f = none_formula(J, q)
            pr(f"{J} | {q} | - | none | {v} | {float(v):.6f} | {f} | {v == f}")
            nmis += v != f
            for d in ds:
                for mode in ("DS", "BIC"):
                    t0 = time.time()
                    A, b, c, k0 = build(J, q, d, mode)
                    v, x, y = xlp.solve(A, b, c, k0)
                    f = ds_formula(J, q, d) if mode == "DS" else bic_formula(J, q, d)
                    pr(f"{J} | {q} | {d} | {mode} | {v} | {float(v):.6f} | {f} | {v == f}")
                    nmis += v != f
    pr(f"# mismatches: {nmis}")
    with open("out_binary_lp.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
