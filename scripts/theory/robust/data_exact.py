#!/usr/bin/env python3
"""Smallest number of judges whose scores, rewritten, can change the published advancing set (exact).

For each contest (21; all voters, including the three audience venues of the first contest; K = number of
published finalists) and each aggregation rule A, t_min(A) is the smallest t such that SOME set T of t
judges and SOME rewrite of all their scores makes an act outside the published finalists a SURE member of
A's top K (fewer than K acts ranked at least as high: the convention of the earlier manipulation table).
t_min = 0 if A's own top K on the published scores is not surely the published finalists.

Scales for the rewritten scores: '0-100' (the contest's scale), 'contest' (min..max of all scores of that
contest), 'judge' (each rewritten judge's own min..max in that contest; score rules only).
Erasures: smallest number of judges whose REMOVAL changes A's sure top K.

Method.  Score-monotone rules (official sum with its tie-break, sum without tie-break, trimmed sum,
majority-judgment median) depend on an act's own column only and are non-decreasing in each score, so for
target x the rewrite 'x at the top of the range, everyone else at the bottom' dominates; we check it for
every T.  Rank rules (Borda with average ranks, Copeland with draws 1/2, Kemeny): any weak order of the
acts is realisable inside both the 0-100 and the contest range (each contest range has >= 12 levels).
Raising x to the top of a rewritten judge is dominant.  Borda: the other acts' points are decided by an
integer programme (scipy milp) over weak orders of the rewritten judges, after exact necessary and
sufficient screens.  Copeland: integer programme over the rewritten judges' weak orders.  Kemeny: lower
bound from the pairwise-margin certificate (Lemma in section_code.md) and upper bound from explicit
rewrites; reported as an interval when they differ.
usage: python3 data_exact.py > out/data_exact.txt   (also writes out/data_exact.csv)
"""
import csv, collections, itertools, sys, time
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

DATA = "../../../data"
TMAX = 4


def load():
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    judges = collections.defaultdict(list)
    for r in csv.DictReader(open(f"{DATA}/m1_scores.csv", encoding="utf-8")):
        y = int(r["year"]); S[y][r["act"]][r["judge"]] = int(r["score"])
        if r["judge"] not in judges[y]: judges[y].append(r["judge"])
    fin = collections.defaultdict(set)
    for r in csv.DictReader(open(f"{DATA}/m1_acts.csv", encoding="utf-8")):
        if r["finalist"] == "1": fin[int(r["year"])].add(r["act"])
    out = {}
    for y in sorted(S):
        acts = sorted(S[y]); J = judges[y]
        M = np.array([[S[y][a][j] for a in acts] for j in J], dtype=float)   # (J, n)
        out[y] = (M, [acts.index(a) for a in fin[y]])
    return out


# ------------------------------------------------------------------ rules: value per act, larger = better
def key_sum(M):  return [(v,) for v in M.sum(0)]
def key_trim(M): return [(v,) for v in (M.sum(0) - M.max(0) - M.min(0))]
def key_mj(M):
    keys = []
    for a in range(M.shape[1]):
        g = sorted(M[:, a]); seq = []
        while g:
            seq.append(g.pop((len(g) - 1) // 2))
        keys.append(tuple(seq))
    return keys
def key_borda(M):
    J, n = M.shape
    return [(sum((M[j] < M[j, a]).sum() + 0.5 * ((M[j] == M[j, a]).sum() - 1) for j in range(J)),) for a in range(n)]
def pair_w(M):
    return (M[:, :, None] > M[:, None, :]).sum(0)          # w[a,b] = #judges with a above b
def key_copeland(M):
    w = pair_w(M); n = M.shape[1]
    return [(sum(1.0 if w[a, b] > w[b, a] else 0.5 if w[a, b] == w[b, a] else 0.0 for b in range(n) if b != a),) for a in range(n)]


def sure_top(keys, K, better=None):
    """sure top-K members: #acts at least as good (excluding self) < K."""
    n = len(keys)
    if better is None:
        better = lambda b, a: keys[b] > keys[a]
        geq = lambda b, a: keys[b] >= keys[a]
    else:
        geq = lambda b, a: not better(a, b)
    return {a for a in range(n) if sum(1 for b in range(n) if b != a and geq(b, a)) < K}


def official_sure(M, K):
    tot = M.sum(0); n = M.shape[1]
    def better(a, b):
        if tot[a] != tot[b]: return tot[a] > tot[b]
        return (M[:, a] > M[:, b]).sum() > (M[:, a] < M[:, b]).sum()
    return sure_top(None or [0] * n, K, better)


SCORE_RULES = {"sum_official": None, "sum_plain": key_sum, "trimmed_1": key_trim, "median_MJ": key_mj}


def sure_score_rule(name, M, K):
    if name == "sum_official": return official_sure(M, K)
    return sure_top(SCORE_RULES[name](M), K)


def kemeny_sure(M, K):
    """sure top-K under Kemeny: acts in the top K of EVERY optimal order (DP over subsets).
    Returns (intersection of the top-K sets of all optimal orders, list of those sets)."""
    w = pair_w(M).astype(float); n = M.shape[1]
    full = (1 << n) - 1
    bits = ((np.arange(1 << n)[:, None] >> np.arange(n)[None, :]) & 1).astype(float)
    cs = np.einsum('sb,ab->sa', 1 - bits, w)   # cs[S,a] = sum_{b not in S} w[a,b]
    best = np.full(1 << n, -np.inf); best[0] = 0.0
    for S in range(1, 1 << n):
        ins = np.nonzero(bits[S])[0]
        best[S] = np.max(best[S ^ (1 << ins)] + cs[S, ins])
    rest = np.full(1 << n, -np.inf); rest[full] = 0.0
    for S in range(full - 1, -1, -1):
        outs = np.nonzero(1 - bits[S])[0]
        rest[S] = np.max(rest[S | (1 << outs)] + cs[S, outs])
    opt = best[full]
    pc = bits.sum(1)
    pref = np.nonzero((pc == K) & (np.abs(best + rest - opt) < 1e-9))[0]
    sets = [set(np.nonzero(bits[S])[0].tolist()) for S in pref]
    return set.intersection(*sets), sets


# ------------------------------------------------------------------ score rules: exact t_min
def tmin_score(name, M, fin, K, lo_hi):
    J, n = M.shape
    if sure_score_rule(name, M, K) - set(fin): return 0    # literal (B): 0 only if an outsider is already sure
    outs = [x for x in range(n) if x not in fin]
    for t in range(1, J + 1):
        for T in itertools.combinations(range(J), t):
            for x in outs:
                M2 = M.copy()
                for j in T:
                    lo, hi = lo_hi(j)
                    M2[j, :] = lo; M2[j, x] = hi
                if x in sure_score_rule(name, M2, K): return t
    return None


def tmin_erase(sure_fn, M, fin, K):
    J = M.shape[0]
    if sure_fn(M) != set(fin): return 0
    for t in range(1, J):
        for T in itertools.combinations(range(J), t):
            keep = [j for j in range(J) if j not in T]
            if sure_fn(M[keep]) != set(fin): return t
    return None


# ------------------------------------------------------------------ weak-order MILP helpers
def weak_order_vars(t, acts):
    """indices for q[j,a,b] (a >= b in judge j's weak order), a != b in acts."""
    idx = {}
    for j in range(t):
        for a in acts:
            for b in acts:
                if a != b: idx[(j, a, b)] = len(idx)
    return idx


def weak_order_constraints(idx, t, acts, nvar):
    rows, lb, ub = [], [], []
    def row(coefs, l, u):
        r = np.zeros(nvar)
        for k, c in coefs: r[k] += c
        rows.append(r); lb.append(l); ub.append(u)
    for j in range(t):
        for a, b in itertools.combinations(acts, 2):
            row([(idx[(j, a, b)], 1), (idx[(j, b, a)], 1)], 1, 2)                 # completeness
        for a, b, c in itertools.permutations(acts, 3):
            row([(idx[(j, a, b)], 1), (idx[(j, b, c)], 1), (idx[(j, a, c)], -1)], -np.inf, 1)   # transitivity
    return rows, lb, ub


def borda_feasible(Mh, x, B, C, t, K):
    """Rewritten judges (t of them): x top, B next (any order), C at the bottom as a weak order to be chosen.
    Honest part Mh (J-t, n).  Need every c in C strictly below x in total Borda.  Returns True/False."""
    n = Mh.shape[1]
    hb = np.array(key_borda(Mh))[:, 0] if Mh.shape[0] else np.zeros(n)
    m = len(C)
    bx = hb[x] + t * (n - 1)
    # points of c from a rewritten judge = (#C strictly below) + 0.5 (#C tied) = 0.5 * sum_{d != c} (q[c,d] - q[d,c] + 1)
    cap = {c: bx - hb[c] - 0.5 for c in C}                      # need total_c <= bx - 1/2 (totals are in Z/2)
    # screen: real relaxation (necessary only: average-rank vectors of weak orders lie in the permutohedron);
    # every case passing it is decided by the weak-order integer programme (ANS-294: no sufficient screen)
    caps = sorted(cap[c] for c in C)
    g = lambda k: t * k * (k - 1) / 2
    if any(sum(caps[:k]) < g(k) - 1e-9 for k in range(1, m + 1)):
        return False
    idx = weak_order_vars(t, C); nv = len(idx)
    rows, lb, ub = weak_order_constraints(idx, t, C, nv)
    for c in C:
        r = np.zeros(nv); const = 0.0
        for j in range(t):
            for d in C:
                if d != c:
                    r[idx[(j, c, d)]] += 0.5; r[idx[(j, d, c)]] -= 0.5; const += 0.5
        rows.append(r); lb.append(-np.inf); ub.append(cap[c] - const)
    res = milp(np.zeros(nv), constraints=LinearConstraint(np.array(rows), lb, ub), integrality=np.ones(nv),
               bounds=Bounds(0, 1))
    return res.status == 0


def tmin_borda(M, fin, K):
    J, n = M.shape
    if sure_top(key_borda(M), K) - set(fin): return 0
    outs = [x for x in range(n) if x not in fin]
    for t in range(1, min(TMAX, J) + 1):
        for T in itertools.combinations(range(J), t):
            Mh = np.delete(M, list(T), axis=0)
            for x in outs:
                others = [a for a in range(n) if a != x]
                for B in itertools.combinations(others, K - 1):
                    C = [a for a in others if a not in B]
                    if borda_feasible(Mh, x, B, C, t, K): return t
    return f">{min(TMAX, J)}"


def copeland_feasible(Mh, x, t, K):
    """x on top of every rewritten judge; the other acts' weak orders are variables.  Copeland with draws 1/2.
    Feasible iff at most K-1 acts have Copeland >= Copeland(x)."""
    n = Mh.shape[1]
    others = [a for a in range(n) if a != x]
    wh = pair_w(Mh) if Mh.shape[0] else np.zeros((n, n))
    hm = wh - wh.T                                                 # honest margins
    # x's margins are fixed: honest + t
    mx = {b: hm[x, b] + t for b in others}
    cx = sum(1.0 if mx[b] > 0 else 0.5 if mx[b] == 0 else 0.0 for b in others)
    idx = weak_order_vars(t, others); nq = len(idx)
    pairs = [(a, b) for a, b in itertools.combinations(others, 2)]
    # outcome binaries for each unordered pair: win_ab, draw_ab, win_ba (sum = 1)
    oidx = {}
    for (a, b) in pairs:
        for k in ("ab", "d", "ba"):
            oidx[(a, b, k)] = nq + len(oidx)
    nz = nq + len(oidx)
    zidx = {a: nz + i for i, a in enumerate(others)}                # z_a = 1 if a allowed at >= Copeland(x)
    nv = nz + len(zidx)
    rows, lb, ub = weak_order_constraints(idx, t, others, nv)
    def row(coefs, l, u):
        r = np.zeros(nv)
        for k, c in coefs: r[k] += c
        rows.append(r); lb.append(l); ub.append(u)
    BIG = 2 * (Mh.shape[0] + t) + 2
    for (a, b) in pairs:
        row([(oidx[(a, b, "ab")], 1), (oidx[(a, b, "d")], 1), (oidx[(a, b, "ba")], 1)], 1, 1)
        # margin m = hm[a,b] + sum_j (q[j,a,b] - q[j,b,a])   (q-q = +1 strict a>b, 0 tie, -1 b>a)
        mc = [(idx[(j, a, b)], 1) for j in range(t)] + [(idx[(j, b, a)], -1) for j in range(t)]
        base = hm[a, b]
        # win_ab -> m >= 1 ; win_ba -> m <= -1 ; draw -> m == 0
        row(mc + [(oidx[(a, b, "ab")], -BIG)], 1 - base - BIG, np.inf)      # m >= 1 - BIG(1-win_ab)
        row(mc + [(oidx[(a, b, "ba")], BIG)], -np.inf, -1 - base + BIG)      # m <= -1 + BIG(1-win_ba)
        row(mc + [(oidx[(a, b, "d")], BIG)], -np.inf, -base + BIG)           # m <= 0 + BIG(1-d)
        row(mc + [(oidx[(a, b, "d")], -BIG)], -base - BIG, np.inf)           # m >= 0 - BIG(1-d)
    # Copeland(a) = sum over b != a of outcome + vs x (fixed: a beats x iff hm[a,x]-t > 0)
    for a in others:
        coefs = []
        const = 1.0 if hm[a, x] - t > 0 else 0.5 if hm[a, x] - t == 0 else 0.0
        for (u, v) in pairs:
            if a == u: coefs += [(oidx[(u, v, "ab")], 1), (oidx[(u, v, "d")], 0.5)]
            if a == v: coefs += [(oidx[(u, v, "ba")], 1), (oidx[(u, v, "d")], 0.5)]
        # Copeland(a) <= cx - 1/2 unless z_a = 1
        coefs.append((zidx[a], -n))
        row(coefs, -np.inf, cx - 0.5 - const)
    row([(zidx[a], 1) for a in others], 0, K - 1)
    integ = np.ones(nv)
    res = milp(np.zeros(nv), constraints=LinearConstraint(np.array(rows), lb, ub), integrality=integ,
               bounds=Bounds(0, 1))
    return res.status == 0


def copeland_margin_safe(Mh, fin, t, n):
    """certificate: every finalist beats every other act by honest margin > t (then t rewritten judges cannot
    reverse or draw any such pair, and finalists stay strictly above the rest under Copeland and Kemeny)."""
    wh = pair_w(Mh) if Mh.shape[0] else np.zeros((n, n)); hm = wh - wh.T
    return all(hm[y, x] > t for y in fin for x in range(n) if x not in fin)


def tmin_copeland(M, fin, K):
    J, n = M.shape
    if sure_top(key_copeland(M), K) - set(fin): return 0
    for t in range(1, min(TMAX, J) + 1):
        for T in itertools.combinations(range(J), t):
            Mh = np.delete(M, list(T), axis=0)
            if copeland_margin_safe(Mh, fin, t, n): continue
            for x in range(n):
                if x in fin: continue
                if copeland_feasible(Mh, x, t, K): return t
    return f">{min(TMAX, J)}"


def tmin_kemeny(M, fin, K):
    """(lower, upper): lower from the margin certificate, upper from explicit rewrites."""
    J, n = M.shape
    sure, _ = kemeny_sure(M, K)
    if sure - set(fin): return (0, 0)
    lower = 1 if sure != set(fin) else None     # baseline tie at the cut: no sure outsider yet
    for t in range(1, J + 1):
        if lower is not None: break
        if any(not copeland_margin_safe(np.delete(M, list(T), axis=0), fin, t, n)
               for T in itertools.combinations(range(J), t)):
            lower = t; break
    upper = None
    for t in range(lower, min(TMAX, J) + 1):
        hit = False
        for T in itertools.combinations(range(J), t):
            for x in [a for a in range(n) if a not in fin]:
                for y in fin:
                    # rewrite: x top, y bottom, others in published-total order in between (two variants)
                    for variant in (0, 1):
                        M2 = M.copy()
                        tot = M.sum(0)
                        mid = [a for a in np.argsort(tot) if a not in (x, y)]
                        if variant == 1:
                            mid = [a for a in mid if a in fin] + [a for a in mid if a not in fin]   # finalists low
                        for j in T:
                            M2[j, y] = 0
                            for r, a in enumerate(mid): M2[j, a] = 1 + r
                            M2[j, x] = 50
                        if x in kemeny_sure(M2, K)[0]:
                            hit = True; break
                    if hit: break
                if hit: break
            if hit: break
        if hit: upper = t; break
    return (lower, upper if upper is not None else f">{min(TMAX, J)}")


# ------------------------------------------------------------------ recovery semantics (R): the sure top-K set
# is no longer exactly the reference set  <=>  some reference member y is no longer sure
def tmin_score_R(name, M, fin, K, lo_hi):
    J, n = M.shape
    if sure_score_rule(name, M, K) != set(fin): return 0
    for t in range(1, J + 1):
        for T in itertools.combinations(range(J), t):
            for y in fin:
                M2 = M.copy()
                for j in T:
                    lo, hi = lo_hi(j)
                    M2[j, :] = hi; M2[j, y] = lo
                if sure_score_rule(name, M2, K) != set(fin): return t
    return None


def borda_feasible_R(Mh, y, A, t, K):
    """rewritten judges: y at the bottom, the K acts of A on top (weak order among them to be chosen);
    need total Borda of every a in A >= total of y."""
    n = Mh.shape[1]
    hb = np.array(key_borda(Mh))[:, 0] if Mh.shape[0] else np.zeros(n)
    need = {a: hb[y] - hb[a] - t * (n - K) for a in A}          # points needed above the block base n-K
    m = len(A)
    f = lambda k: t * k * (2 * (m - 1) - (k - 1)) / 2              # t * (sum of k largest of 0..m-1)
    nd = sorted((need[a] for a in A), reverse=True)
    if any(sum(nd[:k]) > f(k) + 1e-9 for k in range(1, m + 1)): return False
    idx = weak_order_vars(t, list(A)); nv = len(idx)
    rows, lb, ub = weak_order_constraints(idx, t, list(A), nv)
    for a in A:
        r = np.zeros(nv); const = 0.0
        for j in range(t):
            for d in A:
                if d != a:
                    r[idx[(j, a, d)]] += 0.5; r[idx[(j, d, a)]] -= 0.5; const += 0.5
        rows.append(r); lb.append(need[a] - const); ub.append(np.inf)
    res = milp(np.zeros(nv), constraints=LinearConstraint(np.array(rows), lb, ub), integrality=np.ones(nv),
               bounds=Bounds(0, 1))
    return res.status == 0


def tmin_borda_R(M, fin, K):
    J, n = M.shape
    if sure_top(key_borda(M), K) != set(fin): return 0
    for t in range(1, min(TMAX, J) + 1):
        for T in itertools.combinations(range(J), t):
            Mh = np.delete(M, list(T), axis=0)
            for y in fin:
                others = [a for a in range(n) if a != y]
                for A in itertools.combinations(others, K):
                    if borda_feasible_R(Mh, y, A, t, K): return t
    return f">{min(TMAX, J)}"


def copeland_feasible_R(Mh, y, t, K):
    """y at the bottom of every rewritten judge; others' weak orders free; need >= K acts with Copeland >= y's."""
    n = Mh.shape[1]
    others = [a for a in range(n) if a != y]
    wh = pair_w(Mh) if Mh.shape[0] else np.zeros((n, n)); hm = wh - wh.T
    my = {b: hm[y, b] - t for b in others}
    cy = sum(1.0 if my[b] > 0 else 0.5 if my[b] == 0 else 0.0 for b in others)
    idx = weak_order_vars(t, others); nq = len(idx)
    pairs = list(itertools.combinations(others, 2))
    oidx = {}
    for (a, b) in pairs:
        for k in ("ab", "d", "ba"): oidx[(a, b, k)] = nq + len(oidx)
    nz = nq + len(oidx)
    zidx = {a: nz + i for i, a in enumerate(others)}
    nv = nz + len(zidx)
    rows, lb, ub = weak_order_constraints(idx, t, others, nv)
    def row(coefs, l, u):
        r = np.zeros(nv)
        for k, c in coefs: r[k] += c
        rows.append(r); lb.append(l); ub.append(u)
    BIG = 2 * (Mh.shape[0] + t) + 2
    for (a, b) in pairs:
        row([(oidx[(a, b, "ab")], 1), (oidx[(a, b, "d")], 1), (oidx[(a, b, "ba")], 1)], 1, 1)
        mc = [(idx[(j, a, b)], 1) for j in range(t)] + [(idx[(j, b, a)], -1) for j in range(t)]
        base = hm[a, b]
        row(mc + [(oidx[(a, b, "ab")], -BIG)], 1 - base - BIG, np.inf)
        row(mc + [(oidx[(a, b, "ba")], BIG)], -np.inf, -1 - base + BIG)
        row(mc + [(oidx[(a, b, "d")], BIG)], -np.inf, -base + BIG)
        row(mc + [(oidx[(a, b, "d")], -BIG)], -base - BIG, np.inf)
    for a in others:
        coefs = []
        const = 1.0 if hm[a, y] + t > 0 else 0.5 if hm[a, y] + t == 0 else 0.0
        for (u, v) in pairs:
            if a == u: coefs += [(oidx[(u, v, "ab")], 1), (oidx[(u, v, "d")], 0.5)]
            if a == v: coefs += [(oidx[(u, v, "ba")], 1), (oidx[(u, v, "d")], 0.5)]
        coefs.append((zidx[a], -n))                  # Copeland(a) >= cy - n (1 - z_a)
        row(coefs, cy - const - n, np.inf)
    row([(zidx[a], 1) for a in others], K, np.inf)
    res = milp(np.zeros(nv), constraints=LinearConstraint(np.array(rows), lb, ub), integrality=np.ones(nv),
               bounds=Bounds(0, 1))
    return res.status == 0


def tmin_copeland_R(M, fin, K):
    J, n = M.shape
    if sure_top(key_copeland(M), K) != set(fin): return 0
    for t in range(1, min(TMAX, J) + 1):
        for T in itertools.combinations(range(J), t):
            Mh = np.delete(M, list(T), axis=0)
            if copeland_margin_safe(Mh, fin, t, n): continue
            for y in fin:
                if copeland_feasible_R(Mh, y, t, K): return t
    return f">{min(TMAX, J)}"


def tmin_kemeny_R(M, fin, K):
    J, n = M.shape
    sure, _ = kemeny_sure(M, K)
    if sure != set(fin): return (0, 0)          # (R): a baseline tie already defeats recovery
    lower = None
    for t in range(1, J + 1):
        if any(not copeland_margin_safe(np.delete(M, list(T), axis=0), fin, t, n)
               for T in itertools.combinations(range(J), t)):
            lower = t; break
    tot = M.sum(0)
    for t in range(lower, min(TMAX, J) + 1):
        for T in itertools.combinations(range(J), t):
            for y in fin:
                for x in [a for a in range(n) if a not in fin]:
                    for variant in (0, 1):
                        mid = [a for a in np.argsort(tot) if a not in (x, y)]
                        if variant == 1:
                            mid = [a for a in mid if a in fin] + [a for a in mid if a not in fin]
                        M2 = M.copy()
                        for j in T:
                            M2[j, y] = 0
                            for r, a in enumerate(mid): M2[j, a] = 1 + r
                            M2[j, x] = 50
                        if kemeny_sure(M2, K)[0] != set(fin): return (lower, t)
    return (lower, f">{min(TMAX, J)}")


def main():
    t0 = time.time()
    D = load()
    rows = []
    print("# data_exact: t_min = smallest number of rewritten judges that can make a non-finalist a sure top-K member")
    print("# columns: year, J, n, K, then per rule: rewrite 0-100 / contest range / judge range (score rules), erasures")
    for y, (M, pub) in D.items():
        J, n = M.shape; K = len(pub)
        clo, chi = M.min(), M.max()
        own = {"sum_official": official_sure(M, K), "sum_plain": sure_top(key_sum(M), K),
               "trimmed_1": sure_top(key_trim(M), K), "median_MJ": sure_top(key_mj(M), K),
               "borda": sure_top(key_borda(M), K), "copeland": sure_top(key_copeland(M), K),
               "kemeny": kemeny_sure(M, K)[0]}
        for refname in ("published", "own"):
            r = dict(year=y, J=J, n=n, K=K, ref=refname)
            for rule, S0 in own.items():   # baseline status of the reference: match / tie (proper subset) / differs
                rf = set(pub) if refname == "published" else (S0 if len(S0) == K else None)
                r[f"{rule}|base"] = ("undef" if rf is None else "match" if S0 == rf else
                                     "differs" if S0 - rf else "tie")
            def ref(rule):
                if refname == "published": return list(pub)
                return list(own[rule]) if len(own[rule]) == K else None
            for name in SCORE_RULES:
                fin = ref(name)
                if fin is None:
                    for v in ("0-100", "contest", "judge", "erase", "R0-100", "Rcontest"): r[f"{name}|{v}"] = "undef"
                    continue
                r[f"{name}|0-100"] = tmin_score(name, M, fin, K, lambda j: (0, 100))
                r[f"{name}|contest"] = tmin_score(name, M, fin, K, lambda j: (clo, chi))
                r[f"{name}|judge"] = tmin_score(name, M, fin, K, lambda j: (M[j].min(), M[j].max()))
                r[f"{name}|erase"] = tmin_erase(lambda MM: sure_score_rule(name, MM, K), M, fin, K)
                r[f"{name}|R0-100"] = tmin_score_R(name, M, fin, K, lambda j: (0, 100))
                r[f"{name}|Rcontest"] = tmin_score_R(name, M, fin, K, lambda j: (clo, chi))
            for name, fn_any, key in (("borda", tmin_borda, key_borda), ("copeland", tmin_copeland, key_copeland)):
                fin = ref(name)
                if fin is None:
                    r[f"{name}|any"] = r[f"{name}|erase"] = r[f"{name}|Rany"] = "undef"; continue
                r[f"{name}|any"] = fn_any(M, fin, K)
                r[f"{name}|Rany"] = (tmin_borda_R if name == "borda" else tmin_copeland_R)(M, fin, K)
                r[f"{name}|erase"] = tmin_erase(lambda MM: sure_top(key(MM), K), M, fin, K)
            fin = ref("kemeny")
            if fin is None:
                r["kemeny|lower"] = r["kemeny|upper"] = r["kemeny|erase"] = r["kemeny|Rlower"] = r["kemeny|Rupper"] = "undef"
            else:
                lo_, up_ = tmin_kemeny(M, fin, K)
                r["kemeny|lower"] = lo_; r["kemeny|upper"] = up_
                lo_, up_ = tmin_kemeny_R(M, fin, K)
                r["kemeny|Rlower"] = lo_; r["kemeny|Rupper"] = up_
                r["kemeny|erase"] = tmin_erase(lambda MM: kemeny_sure(MM, K)[0], M, fin, K)
            rows.append(r)
            print(y, refname, {k: v for k, v in r.items() if k not in ("year", "ref")}, f"({time.time()-t0:.0f}s)", flush=True)
    keys = list(rows[0].keys())
    with open("out/data_exact.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print(f"elapsed {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
