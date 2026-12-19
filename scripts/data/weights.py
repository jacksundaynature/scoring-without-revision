"""Judge weights and the set of acts in the top three.  Exact rational arithmetic throughout.

Usage: python3 -I scripts/weights.py data out

Each act a has a score vector s_a (one entry per score column).  For a weight vector w (w_j >= 0, sum w_j = 1,
the same for every act) the weighted total is w.s_a.  A set S of three acts *passes strictly* under w if
w.(s_a - s_b) > 0 for every a in S and b not in S; it *passes with ties allowed* if every such value is >= 0.
P_S = {w : S passes strictly} is an open convex polytope (relative to the weight region).

Weight regions: the whole simplex ("full"), and the boxes W_delta = {w : sum w = 1, |w_j - 1/J| <= delta/J}
for delta in DELTAS (delta = 1 still lies inside the simplex but is smaller than it).

For each contest and region the program solves, for every 3-set S, the linear programme
    t*(S) = max t  subject to  w.(s_a - s_b) >= t  (a in S, b not in S),  w in region,
with an exact rational simplex method (Bland's rule).  S passes strictly for some w iff t* > 0, and with ties
allowed iff t* >= 0.  When t* > 0 the optimal w is a witness and is checked exactly.  When t* <= 0 the LP duals
give lambda >= 0 with sum 1 over the constraints such that max_{w in region} sum_k lambda_k w.d_k = t*; this
(Farkas / minimax) certificate is checked independently by an exact greedy maximisation over the region.

Derived per contest and region: the realisable passing sets, the acts that pass for some w, the acts that pass
for every w ("sure"), the pairs that can pass together, and the *Helly-type failures*: 3-sets T that cannot
pass although each of the three pairs in T can pass together (each with some third act).  A failure is called
*explained by a sure act* if some act outside T passes for every w in the region.

Columns: all columns of the first-round table, as in the published total (2001: 7 judges and 3 audience venues;
the 7 judges alone are the variant "2001J").  Acts are labelled #1..#n by the official order (total, then the
judges' pairwise majority; the two pairs still level keep input order).  Columns are labelled J1..J_J in the
order of the data table (2001 audience venues V1..V3).  Public outputs contain no names.
Also: the radius delta* at which the current top three can first change (closed form, exact), and the discrete
weights "drop one column" and "double one column".  A small artificial example is found by a seeded search.
"""
import collections
import csv
import itertools
import os
import random
import sys
from fractions import Fraction as Fr

DELTAS = [Fr(5, 100), Fr(1, 10), Fr(2, 10), Fr(3, 10), Fr(5, 10), Fr(1)]
K = 3


# ------------------------------------------------------------------ exact simplex
def simplex_max(c, A, b):
    """max c.x s.t. A x <= b, x >= 0 (Fractions).  Chvatal's dictionary method, Bland's rule, auxiliary x0
    for negative b.  Returns (value, x, y) with y the duals of the rows, or None if infeasible."""
    m, n = len(A), len(c)
    X0 = n + m
    # dictionary: basic[i] = D[i][0] + sum_j D[i][1+j] * x_{nonb[j]}
    nonb = list(range(n))
    basic = [n + i for i in range(m)]
    D = [[Fr(b[i])] + [Fr(-A[i][j]) for j in range(n)] for i in range(m)]

    def pivot(D, obj, basic, nonb, r, e):
        # x_basic[r] leaves, x_nonb[e] enters
        row = D[r]
        a = row[1 + e]
        newrow = [-v / a for v in row]
        newrow[1 + e] = Fr(1) / a
        for i in range(len(D)):
            if i == r:
                continue
            f = D[i][1 + e]
            if f:
                Ri = D[i]
                for k in range(len(Ri)):
                    if k == 1 + e:
                        Ri[k] = f * newrow[k]
                    else:
                        Ri[k] += f * newrow[k]
        f = obj[1 + e]
        if f:
            for k in range(len(obj)):
                if k == 1 + e:
                    obj[k] = f * newrow[k]
                else:
                    obj[k] += f * newrow[k]
        D[r] = newrow
        basic[r], nonb[e] = nonb[e], basic[r]

    def run(D, obj, basic, nonb):
        while True:
            cand = [(nonb[j], j) for j in range(len(nonb)) if obj[1 + j] > 0]
            if not cand:
                return True
            _, e = min(cand)
            best = None
            for i in range(len(D)):
                if D[i][1 + e] < 0:
                    ratio = D[i][0] / -D[i][1 + e]
                    key = (ratio, basic[i])
                    if best is None or key < best[0]:
                        best = (key, i)
            if best is None:
                return False  # unbounded
            pivot(D, obj, basic, nonb, best[1], e)

    if min(D[i][0] for i in range(m)) < 0:
        nonb.append(X0)
        for i in range(m):
            D[i].append(Fr(1))
        obj = [Fr(0)] * (n + 1) + [Fr(-1)]
        r = min(range(m), key=lambda i: (D[i][0], basic[i]))
        pivot(D, obj, basic, nonb, r, len(nonb) - 1)
        run(D, obj, basic, nonb)
        if obj[0] < 0:
            return None
        if X0 in basic:
            r = basic.index(X0)
            e = next(j for j in range(len(nonb)) if D[r][1 + j] != 0)
            pivot(D, obj, basic, nonb, r, e)
        e = nonb.index(X0)
        for i in range(m):
            del D[i][1 + e]
        del nonb[e]
    obj = [Fr(0)] * (1 + len(nonb))
    for j in range(n):
        if j in nonb:
            obj[1 + nonb.index(j)] += c[j]
        else:
            i = basic.index(j)
            for k in range(len(obj)):
                obj[k] += c[j] * D[i][k]
    if not run(D, obj, basic, nonb):
        raise RuntimeError("unbounded")
    x = [Fr(0)] * n
    for i, v in enumerate(basic):
        if v < n:
            x[v] = D[i][0]
    y = [Fr(0)] * m
    for j, v in enumerate(nonb):
        if n <= v < n + m:
            y[v - n] = -obj[1 + j]
    return obj[0], x, y


# ------------------------------------------------------------------ regions
def region(J, delta):
    if delta is None:
        return [Fr(0)] * J, [Fr(1)] * J
    # lower bounds are truncated at 0 (matters only for delta > 1); delta >= J - 1 is the whole simplex
    return [max(Fr(0), (1 - delta) / J)] * J, [min(Fr(1), (1 + delta) / J)] * J


def min_over_box(d, delta):
    """min of d.w over W_delta (exact)."""
    lo, hi = region(len(d), delta)
    g, _ = greedy_max([-v for v in d], lo, hi)
    return -g


def greedy_max(cvec, lo, hi):
    """max cvec.w over {sum w = 1, lo <= w <= hi} (exact)."""
    w = list(lo)
    rem = 1 - sum(lo)
    for j in sorted(range(len(cvec)), key=lambda j: -cvec[j]):
        add = min(rem, hi[j] - lo[j])
        w[j] += add
        rem -= add
    assert rem == 0
    return sum(cv * wv for cv, wv in zip(cvec, w)), w


def solve_set(Svec, inside, outside, lo, hi):
    """t* for the set `inside` (exact), witness w, certificate lambda over the pairs."""
    J = len(lo)
    pairs = [(a, b) for a in inside for b in outside]
    dk = [[Svec[a][j] - Svec[b][j] for j in range(J)] for a, b in pairs]
    M = max(abs(v) for d in dk for v in d) + 1
    full = all(l == 0 for l in lo) and all(h == 1 for h in hi)
    r = 1 - sum(lo)
    A, b = [], []
    for d in dk:  # t' - d.v <= M + d.l
        A.append([-Fr(v) for v in d] + [Fr(1)])
        b.append(M + sum(Fr(v) * l for v, l in zip(d, lo)))
    if not full:
        for j in range(J):
            A.append([Fr(1) if i == j else Fr(0) for i in range(J)] + [Fr(0)])
            b.append(hi[j] - lo[j])
    A.append([Fr(1)] * J + [Fr(0)])
    b.append(r)
    A.append([Fr(-1)] * J + [Fr(0)])
    b.append(-r)
    c = [Fr(0)] * J + [Fr(1)]
    res = simplex_max(c, A, b)
    assert res is not None
    val, x, y = res
    t = val - M
    w = [lo[j] + x[j] for j in range(J)]
    assert sum(w) == 1 and all(lo[j] <= w[j] <= hi[j] for j in range(J))
    marg = min(sum(Fr(v) * wj for v, wj in zip(d, w)) for d in dk)
    assert marg == t, (marg, t)
    lam = y[:len(dk)]
    s = sum(lam)
    assert s > 0 and all(v >= 0 for v in lam)
    lam = [v / s for v in lam]
    cvec = [sum(lam[k] * dk[k][j] for k in range(len(dk))) for j in range(J)]
    gmax, _ = greedy_max(cvec, lo, hi)
    assert gmax == t, (gmax, t)  # minimax certificate: no w in the region does better than t
    return t, w, {pairs[k]: lam[k] for k in range(len(dk)) if lam[k]}


# ------------------------------------------------------------------ analysis of one score table
def analyse(Svec, n, regions):
    """Svec[a] = score vector of act a (a = 0..n-1).  Returns per region: dict with sets, t, witnesses, certs."""
    acts = list(range(n))
    out = {}
    tfull = {}
    for key, (lo, hi) in regions:
        res = {}
        for S in itertools.combinations(acts, K):
            if key != "full" and tfull[S] < 0:
                res[S] = None  # infeasible even with ties on the larger region
                continue
            outside = [b for b in acts if b not in S]
            res[S] = solve_set(Svec, S, outside, lo, hi)
            if key == "full":
                tfull[S] = res[S][0]
        out[key] = res
    return out


def derive(res, n, Svec, lo, hi):
    """From the LP results of one region: sets, passable, sure, co-passing pairs, Helly-type failures."""
    acts = range(n)
    feas = {"strict": [S for S, r in res.items() if r is not None and r[0] > 0],
            "ties": [S for S, r in res.items() if r is not None and r[0] >= 0]}
    D = {}
    for mode, F in feas.items():
        Fs = [set(S) for S in F]
        passable = sorted({a for S in F for a in S})
        sure = sorted(a for a in acts if Fs and all(a in S for S in Fs))
        pairs = {p for S in F for p in itertools.combinations(S, 2)}
        fails = []
        for T in itertools.combinations(acts, 3):
            if T in F:
                continue
            if all(p in pairs for p in itertools.combinations(T, 2)):
                expl = [x for x in sure if x not in T]
                strict_mode = mode == "strict"
                dom = []
                for a in T:
                    for b in acts:
                        if b in T:
                            continue
                        gm, _ = greedy_max([Svec[a][j] - Svec[b][j] for j in range(len(lo))], lo, hi)
                        if (gm <= 0) if strict_mode else (gm < 0):
                            dom.append((a, b))
                fails.append((T, expl, dom))
        D[mode] = dict(sets=F, passable=passable, sure=sure, pairs=pairs, fails=fails)
    return D


def radius(Svec, top):
    """Smallest delta at which some a in top and b outside can tie (exact, all delta >= 0).
    f(delta) = min_{w in W_delta} d.w is linear on [0,1] and on each [J/(m+1)-1, J/m-1] beyond 1 (the lower bounds
    are then 0 and the minimiser fills the m smallest entries up to (1+delta)/J), so the first root is found exactly
    by evaluating f at the breakpoints and interpolating linearly.  Returns (radius, closed form valid for <= 1)."""
    J = len(Svec[0])
    bps = sorted({Fr(0), Fr(1)} | {Fr(J, m) - 1 for m in range(1, J) if Fr(J, m) - 1 > 1})
    best = None
    for a in top:
        for b in range(len(Svec)):
            if b in top:
                continue
            d = [Svec[a][j] - Svec[b][j] for j in range(J)]
            vals = [min_over_box(d, x) for x in bps]
            if vals[0] <= 0:
                r = Fr(0)
            else:
                r = None
                for i in range(1, len(bps)):
                    if vals[i] <= 0:
                        r = bps[i - 1] + vals[i - 1] * (bps[i] - bps[i - 1]) / (vals[i - 1] - vals[i])
                        assert min_over_box(d, r) == 0
                        break
            if r is not None and (best is None or r < best):
                best = r
    closed = radius_closed(Svec, top)
    assert closed == best or (best > 1 and closed > 1), (best, closed)
    return best


def threshold_delta(Svec, S, J):
    """Smallest delta (exact) at which S passes with ties allowed: min delta s.t. d_k.w >= 0, |J w_j - 1| <= delta,
    w >= 0, sum w = 1.  Used for delta <= 1 only."""
    n = len(Svec)
    outside = [b for b in range(n) if b not in S]
    A, b = [], []
    for a_ in S:
        for c in outside:
            A.append([-Fr(Svec[a_][j] - Svec[c][j]) for j in range(J)] + [Fr(0)])
            b.append(Fr(0))
    for j in range(J):
        A.append([Fr(J) if i == j else Fr(0) for i in range(J)] + [Fr(-1)])
        b.append(Fr(1))
        A.append([Fr(-J) if i == j else Fr(0) for i in range(J)] + [Fr(-1)])
        b.append(Fr(-1))
    A.append([Fr(1)] * J + [Fr(0)])
    b.append(Fr(1))
    A.append([Fr(-1)] * J + [Fr(0)])
    b.append(Fr(-1))
    res = simplex_max([Fr(0)] * J + [Fr(-1)], A, b)
    if res is None:
        return None
    val, x, _ = res
    w, dl = x[:J], x[J]
    assert sum(w) == 1 and all(abs(J * v - 1) <= dl for v in w)
    assert all(sum(Fr(Svec[a_][j] - Svec[c][j]) * w[j] for j in range(J)) >= 0 for a_ in S for c in outside)
    return dl


def sweep(Svec, n, J, tfull, upto=Fr(1)):
    """Families of strictly realisable sets for every delta in (0, upto]: piecewise constant between the thresholds
    (t*(delta) is concave on [0,1], so S passes strictly exactly for delta > threshold when t*(full) > 0)."""
    th = {}
    for S, t in tfull.items():
        if t is not None and t > 0:
            v = threshold_delta(Svec, S, J)
            if v is not None and v < upto:
                th[S] = v
    cuts = sorted(set(th.values()) | {upto})
    out = []
    prev = Fr(0)
    for c in cuts:
        if c <= prev:
            continue
        mid = (prev + c) / 2
        fam = [S for S, v in th.items() if v < mid]
        acts = range(n)
        sure = [a for a in acts if all(a in S for S in fam)]
        pairs = {p for S in fam for p in itertools.combinations(S, 2)}
        unforced = [T for T in itertools.combinations(acts, 3) if T not in fam
                    and all(p in pairs for p in itertools.combinations(T, 2)) and not [x for x in sure if x not in T]]
        out.append((prev, c, len(fam), unforced))
        prev = c
    return th, out


def radius_closed(Svec, top):
    """Closed form sum(d)/h(d); equals the radius when the radius is <= 1."""
    J = len(Svec[0])
    h2 = J // 2
    best = None
    for a in top:
        for b in range(len(Svec)):
            if b in top:
                continue
            d = sorted(Svec[a][j] - Svec[b][j] for j in range(J))
            tot = sum(d)
            h = sum(d[J - h2:]) - sum(d[:h2])
            if tot <= 0:
                r = Fr(0)
            elif h == 0:
                continue
            else:
                r = Fr(tot, h)
            if best is None or r < best:
                best = r
    return best


def topset_weighted(Svec, w):
    n = len(Svec)
    tot = [sum(wj * s for wj, s in zip(w, Svec[a])) for a in range(n)]
    order = sorted(range(n), key=lambda a: -tot[a])
    if tot[order[K - 1]] == tot[order[K]]:
        return None
    return tuple(sorted(order[:K]))


# ------------------------------------------------------------------ data
def load(d):
    acts = collections.defaultdict(list)
    with open(os.path.join(d, "m1_acts.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            acts[int(r["year"])].append(dict(act=r["act"], total=int(r["total_published"])))
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    cols = collections.defaultdict(list)
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            y = int(r["year"])
            if r["judge"] not in cols[y]:
                cols[y].append(r["judge"])
            S[y][r["judge"]][r["act"]] = int(r["score"])
    return acts, S, cols


def lab(T):
    return "{" + ",".join(f"#{a + 1}" for a in T) + "}"


def fmtw(w, clab):
    return " ".join(f"{c}={v}" for c, v in zip(clab, w))


def main():
    d, o = sys.argv[1], sys.argv[2]
    acts, S, cols = load(d)
    out = []
    P = out.append
    P("# 審査員の重みと上位 3 組(weights.py の出力から自動生成)\n")
    P("重み w は全組共通、w_j ≥ 0、Σw_j = 1。範囲: 単体全体(full)と W_δ = {|w_j − 1/J| ≤ δ/J}。"
      "「厳密」= 3 組のどれもが外のどの組より加重合計が真に大きい。「同点可」= ≥。LP は有理数の単体法で解き、"
      "解 w(t>0)と双対の証明書(t≤0)を有理数で検算した。\n")
    regions_keys = ["full"] + [str(x) for x in DELTAS]
    yrows, srows, frows, drows = [], [], [], []
    contests = []
    for y in sorted(acts):
        contests.append((str(y), y, cols[y]))
        if y == 2001:
            contests.append(("2001J", y, [c for c in cols[y] if not c.startswith("一般:")]))
    nfail_cert = 0
    sweeps = {}
    for key, y, C in contests:
        A = acts[y]
        names = [a["act"] for a in A]
        judges = [c for c in cols[y] if not c.startswith("一般:")]
        tot = {a: sum(S[y][c][a] for c in C) for a in names}
        if key == str(y):
            for a in A:
                assert tot[a["act"]] == a["total"], (y, a["act"])  # published total = sum of all columns

        def better(x, z):
            if tot[x] != tot[z]:
                return tot[x] > tot[z]
            return sum(S[y][j][x] > S[y][j][z] for j in judges) > sum(S[y][j][x] < S[y][j][z] for j in judges)
        R = sorted(names, key=lambda a: sum(better(b, a) for b in names))
        n, J = len(R), len(C)
        Svec = [[S[y][c][a] for c in C] for a in R]
        clab = []
        jn = vn = 0
        for c in C:
            if c.startswith("一般:"):
                vn += 1
                clab.append(f"V{vn}")
            else:
                jn += 1
                clab.append(f"J{jn}")
        regs = [("full", region(J, None))] + [(str(x), region(J, x)) for x in DELTAS]
        res = analyse(Svec, n, regs)
        t1 = {S_: (r[0] if r else None) for S_, r in res["1"].items()}
        th, sw = sweep(Svec, n, J, t1)
        for x in DELTAS:  # the sweep agrees with the LPs on the grid
            if x not in th.values():
                assert sorted(S_ for S_, v in th.items() if v < x) == sorted(S_ for S_, r in res[str(x)].items() if r and r[0] > 0), (key, x)
        rad = radius(Svec, (0, 1, 2))
        if rad > 1:  # check the radius above 1 directly by LPs just below and above it
            for x, want_one in ((rad - Fr(1, 100), True), (rad + Fr(1, 100), False)):
                lo_, hi_ = region(J, x)
                cnt = sum(1 for S_ in itertools.combinations(range(n), K)
                          if solve_set(Svec, S_, [c for c in range(n) if c not in S_], lo_, hi_)[0] > 0)
                assert (cnt == 1) == want_one, (key, x, cnt)
            P(f"(検算){key}: 半径 {rad} > 1。δ = 半径 ∓ 1/100 で LP により通過集合が 1 つ / 2 つ以上を確認")
        first_unforced = next((lo_ for lo_, hi_, _, uf in sw if uf), None)
        sweeps[key] = (sw, first_unforced)
        top0 = (0, 1, 2)
        rad = radius(Svec, top0)
        rng_cols = sum(max(v) - min(v) for v in ([S[y][c][a] for a in R] for c in C)) / J
        cut = Fr(sum(Svec[2]) - sum(Svec[3]), J)
        for rk in regions_keys:
            Dv = derive(res[rk], n, Svec, *dict(regs)[rk])
            for S_, r in res[rk].items():
                srows.append(dict(contest=key, region=rk, set=lab(S_), t_star=str(r[0]) if r else "infeasible_on_full",
                                  strict=int(bool(r) and r[0] > 0), ties=int(bool(r) and r[0] >= 0)))
            st, ti = Dv["strict"], Dv["ties"]
            if rk != "full":
                dl = Fr(rk)
                if dl != rad:
                    assert (len(st["sets"]) == 1) == (dl < rad), (key, rk, rad)  # radius consistent with the LPs
                else:
                    assert len(st["sets"]) == 1 and len(ti["sets"]) > 1, (key, rk)  # at the radius: only ties change
            yrows.append(dict(contest=key, region=rk, acts=n, columns=J,
                              sets_strict=len(st["sets"]), sets_ties=len(ti["sets"]),
                              passable=len(st["passable"]), passable_labels=";".join(f"#{a + 1}" for a in st["passable"]),
                              sure=len(st["sure"]), sure_labels=";".join(f"#{a + 1}" for a in st["sure"]),
                              pairs_copass=len(st["pairs"]),
                              helly_strict=len(st["fails"]), helly_strict_unexplained=sum(1 for _, e, _ in st["fails"] if not e),
                              helly_strict_combined=sum(1 for _, e, dm in st["fails"] if not e and not dm),
                              helly_ties=len(ti["fails"]), helly_ties_unexplained=sum(1 for _, e, _ in ti["fails"] if not e),
                              helly_ties_combined=sum(1 for _, e, dm in ti["fails"] if not e and not dm),
                              radius=str(rad), radius_dec=f"{float(rad):.4f}", mean_column_range=f"{float(rng_cols):.3f}",
                              cut_gap_per_column=f"{float(cut):.3f}"))
            for T, expl, dom in st["fails"]:
                lo, hi = dict(regs)[rk]
                tT = res[rk][T]
                if tT is None:  # infeasible on full -> solve on this region for a certificate
                    tT = solve_set(Svec, T, [b for b in range(n) if b not in T], lo, hi)
                t, _, cert = tT
                assert t <= 0
                cvec = [sum(v * (Svec[a][j] - Svec[b][j]) for (a, b), v in cert.items()) for j in range(J)]
                gm, _ = greedy_max(cvec, lo, hi)
                assert gm <= 0
                nfail_cert += 1
                wit = []
                for p in itertools.combinations(T, 2):
                    Sbest = max((S_ for S_ in st["sets"] if set(p) <= set(S_)), key=lambda S_: res[rk][S_][0])
                    w = res[rk][Sbest][1]
                    assert topset_weighted(Svec, w) == Sbest
                    wit.append(f"{lab(p)} with {lab(Sbest)}: {fmtw(w, clab)}")
                frows.append(dict(contest=key, region=rk, triple=lab(T), explained_by_sure=";".join(f"#{a + 1}" for a in expl),
                                  dominated_pairs=";".join(f"#{b + 1}>#{a + 1}" for a, b in dom),
                                  kind="sure" if expl else ("dominance" if dom else "combined"),
                                  t_star=str(t), witnesses=" | ".join(wit),
                                  certificate=" + ".join(f"{v}*(#{a + 1}-#{b + 1})" for (a, b), v in sorted(cert.items())),
                                  certificate_max=str(gm)))
        # discrete weights
        for op in ("drop", "double"):
            for j in range(J):
                w = [Fr(1)] * J
                w[j] = Fr(0) if op == "drop" else Fr(2)
                s = sum(w)
                w = [v / s for v in w]
                ts = topset_weighted(Svec, w)
                drows.append(dict(contest=key, op=op, column=clab[j], top3=lab(ts) if ts else "tie_at_cut",
                                  changed="tie" if ts is None else int(ts != top0)))
    def write(name, rows):
        with open(os.path.join(o, name), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    write("weights_year.csv", yrows)
    write("weights_sets.csv", srows)
    write("weights_helly.csv", frows if frows else [dict(contest="", region="", triple="", explained_by_sure="", dominated_pairs="", kind="", t_star="",
                                                          witnesses="", certificate="", certificate_max="")])
    write("weights_discrete.csv", drows)

    # ---- summary
    P("## 1. 大会ごと(単体全体と δ)\n")
    P("| 大会 | 組 | 列 | 半径 δ* | 実現できる通過集合(厳密) full / δ=1 / 0.5 / 0.3 / 0.2 / 0.1 / 0.05 | 通過できる組 full / δ=1 / 0.5 | 必ず通過 full / δ=1 / 0.5 | Helly 型(厳密) full / δ=1 / 0.5 / 0.3 / 0.2 / 0.1 / 0.05 | 必ず通過で説明されない : そのうち 1 対の優越でも説明されない | 列の得点幅の平均 | 3 位と 4 位の差 / 列 |")
    P("|---|---|---|---|---|---|---|---|---|---|---|")
    order_keys = ["full", "1", "1/2", "3/10", "1/5", "1/10", "1/20"]
    by = collections.defaultdict(dict)
    for r in yrows:
        by[r["contest"]][r["region"]] = r
    for key, _, _ in contests:
        rr = by[key]
        P(f"| {key} | {rr['full']['acts']} | {rr['full']['columns']} | {rr['full']['radius']} ({rr['full']['radius_dec']}) | "
          + " / ".join(str(rr[k]["sets_strict"]) for k in order_keys) + " | "
          + " / ".join(str(rr[k]["passable"]) for k in order_keys[:3]) + " | "
          + " / ".join(f"{rr[k]['sure']}" + (f" ({rr[k]['sure_labels']})" if rr[k]['sure'] else "") for k in order_keys[:3]) + " | "
          + " / ".join(str(rr[k]["helly_strict"]) for k in order_keys) + " | "
          + " / ".join(f'{rr[k]["helly_strict_unexplained"]}:{rr[k]["helly_strict_combined"]}' for k in order_keys) + " | "
          + f"{rr['full']['mean_column_range']} | {rr['full']['cut_gap_per_column']} |")
    P("")
    main21 = [k for k, _, _ in contests if k != "2001J"]
    for k in order_keys:
        L = [by[c][k] for c in main21]
        P(f"- {k}: 21 大会で、厳密な Helly 型 {sum(r['helly_strict'] for r in L)}(大会 {sum(r['helly_strict'] > 0 for r in L)})、"
          f"うち必ず通過の組で説明されない {sum(r['helly_strict_unexplained'] for r in L)}(大会 {sum(r['helly_strict_unexplained'] > 0 for r in L)});"
          f"必ず通過でも 1 対の優越(外の組が中の組に領域全体で負けない)でも説明されない {sum(r['helly_strict_combined'] for r in L)}(大会 {sum(r['helly_strict_combined'] > 0 for r in L)});"
          f"同点可 {sum(r['helly_ties'] for r in L)}、必ず通過で説明されない {sum(r['helly_ties_unexplained'] for r in L)}、どちらでも説明されない {sum(r['helly_ties_combined'] for r in L)};"
          f"実現できる通過集合の合計 {sum(r['sets_strict'] for r in L)}、通過集合が 1 つだけの大会 {sum(r['sets_strict'] == 1 for r in L)}")
    for k in ("full", "1", "1/2"):
        for name, L in (("2001–2010", [c for c in main21 if int(c) <= 2010]), ("2015–2025", [c for c in main21 if int(c) >= 2015])):
            R_ = [by[c][k] for c in L]
            P(f"  - {k} {name}: 大会 {len(L)}、通過集合の合計 {sum(r['sets_strict'] for r in R_)}、通過できる組の合計 {sum(r['passable'] for r in R_)}、"
              f"必ず通過が 1 組以上の大会 {sum(r['sure'] > 0 for r in R_)}、Helly 型 {sum(r['helly_strict'] for r in R_)}(大会 {sum(r['helly_strict'] > 0 for r in R_)})、"
              f"どちらでも説明されない {sum(r['helly_strict_combined'] for r in R_)}(大会 {sum(r['helly_strict_combined'] > 0 for r in R_)})")
        R_ = [by[c][k] for c in main21]
        P(f"  - {k} 21 大会: 必ず通過が 1 組以上の大会 {sum(r['sure'] > 0 for r in R_)}、必ず通過の組の合計 {sum(r['sure'] for r in R_)}、通過できる組の合計 {sum(r['passable'] for r in R_)}")
    P(f"\nHelly 型の各例について、3 対それぞれの重みの例(厳密に検算)と、3 組の不可能性の証明書(双対の係数で不等式を足し、"
      f"領域上の最大値が ≤ 0 になることを厳密に検算)を out/weights_helly.csv に出力した。検算した例: {nfail_cert}")
    P(f"2001J(2001 年の審査員 7 人だけ): " + ", ".join(f"{k}: 集合 {by['2001J'][k]['sets_strict']}、Helly {by['2001J'][k]['helly_strict']}" for k in order_keys))

    P("\n## 1b. δ の連続な掃引(0 < δ ≤ 1)\n")
    P("各集合 S について、同点可で通過できる最小の δ_S を LP(min δ)で厳密に求めた。t*(δ) は [0,1] で凹なので、t*(1) > 0 の S は δ > δ_S で厳密に通過する。"
      "通過集合の族は δ_S の間で一定なので、各区間の中点で Helly 型を調べた(格子の δ では LP の結果と一致を確認)。")
    for k_ in [k for k, _, _ in contests]:
        sw, fu = sweeps[k_]
        P(f"- {k_}: 区間 {len(sw)}、必ず通過の組で説明されない Helly 型が現れる最初の δ: {('(' + str(fu) + ' より大きい δ、' + f'{float(fu):.4f})') if fu is not None else 'δ ≤ 1 では現れない'}")
    fus = [sweeps[k_][1] for k_ in main21 if sweeps[k_][1] is not None]
    P(f"21 大会で、必ず通過の組で説明されない厳密な Helly 型が δ ≤ 1 で現れる大会 {len(fus)}、その最小の δ の下端 {min(fus) if fus else '—'}"
      + (f"({float(min(fus)):.4f})" if fus else ""))
    P("\n## 2. 半径 δ*(現行の上位 3 組が変わりうる最小の δ)\n")
    P("δ* = min_{a∈上位3, b∉上位3} min{δ : min_{w∈W_δ} d·w ≤ 0}、d = s_a − s_b。W_δ の下限は 0 で切る。δ ≤ 1 では閉じた式 Σ_j d_j / h(d)"
      "(h(d) = 大きい方から ⌊J/2⌋ 個の和 − 小さい方から ⌊J/2⌋ 個の和)と一致する(assert)。δ > 1 では区分線形の根を厳密に求める。"
      "δ < δ* では W_δ 上で通過集合は現行の 1 つだけ、δ > δ* では別の集合が厳密に実現される(全 δ で LP の結果と一致を確認)。")
    rads = sorted((by[c]["full"]["radius"], c) for c in main21)
    P("大会ごと: " + ", ".join(f"{c}: {by[c]['full']['radius_dec']}" for c in main21))
    per = {"2001–2010": [c for c in main21 if int(c) <= 2010], "2015–2025": [c for c in main21 if int(c) >= 2015]}
    for name, L in per.items():
        v = sorted(Fr(by[c]["full"]["radius"]) for c in L)
        med = (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2
        P(f"- {name}: {len(L)} 大会、δ* の中央値 {float(med):.4f}、範囲 {float(v[0]):.4f}〜{float(v[-1]):.4f}、"
          f"実現できる通過集合(full)の平均 {sum(by[c]['full']['sets_strict'] for c in L) / len(L):.2f}、δ=0.5 の平均 {sum(by[c]['1/2']['sets_strict'] for c in L) / len(L):.2f}")
    byJ = collections.defaultdict(list)
    for c in main21:
        byJ[by[c]["full"]["columns"]].append(c)
    for Jn in sorted(byJ):
        L = byJ[Jn]
        P(f"- 列 {Jn}: {len(L)} 大会 ({', '.join(L)})、δ* の平均 {sum(float(Fr(by[c]['full']['radius'])) for c in L) / len(L):.4f}、"
          f"通過集合(full)の平均 {sum(by[c]['full']['sets_strict'] for c in L) / len(L):.2f}")

    P("\n## 3. 離散的な重み(1 列を除く・1 列を倍にする)\n")
    for op in ("drop", "double"):
        L = [r for r in drows if r["contest"] in main21 and r["op"] == op]
        ch = [r for r in L if r["changed"] == 1]
        P(f"- {op}: {len(L)} 通り、上位 3 組が変わる {len(ch)}(大会 {len({r['contest'] for r in ch})})、3 位と 4 位が同点 {sum(r['changed'] == 'tie' for r in L)}")
    P("1 列を除く重みは W_1 の境界(δ=1、他の列は 1/(J−1))、倍にする重みは δ = (J−1)/(J+1) の点に当たる。")
    # comparison with leave_one_out.csv (2002+, K=3, official tie rule)
    loo = list(csv.DictReader(open(os.path.join(o, "leave_one_out.csv"), encoding="utf-8")))
    loo_ch = collections.Counter(r["year"] for r in loo if r["topK_change"] == "変わる" and r["year"] != "2001")
    dr_ch = collections.Counter(r["contest"] for r in drows if r["op"] == "drop" and r["changed"] == 1 and r["contest"] not in ("2001", "2001J"))
    dr_tie = collections.Counter(r["contest"] for r in drows if r["op"] == "drop" and r["changed"] == "tie" and r["contest"] not in ("2001", "2001J"))
    P(f"既存の leave_one_out.csv(2002〜、公式の同点処理)との比較: 変わる件数が一致する大会 "
      f"{sum(loo_ch[str(y)] == dr_ch[str(y)] for y in sorted(acts) if y != 2001)}/20、"
      f"不一致: " + (", ".join(f"{y}: 既存 {loo_ch[str(y)]}、本稿 {dr_ch[str(y)]}(同点 {dr_tie[str(y)]})" for y in sorted(acts) if y != 2001 and loo_ch[str(y)] != dr_ch[str(y)]) or "なし"))

    # ---- artificial example
    P("\n## 4. 人工の例\n")
    toy1 = [[0, 10], [10, 0], [4, 4], [6, 6]]
    r1 = analyse(toy1, 4, [("full", region(2, None))])["full"]
    d1 = derive(r1, 4, toy1, *region(2, None))["strict"]
    P(f"例 1(列 2、組 4): 点 {toy1}。通過集合 {[lab(S_) for S_ in d1['sets']]}、必ず通過 {[f'#{a + 1}' for a in d1['sure']]}、"
      f"Helly 型 {[(lab(T), [f'#{a + 1}' for a in e]) for T, e, _ in d1['fails']]}")
    rng = random.Random(20261219)
    found = None
    tries = 0
    while found is None and tries < 20000:
        tries += 1
        nn, JJ = 6, 3
        toy = [[rng.randint(0, 9) for _ in range(JJ)] for _ in range(nn)]
        if len({tuple(v) for v in toy}) < nn:
            continue
        rr = analyse(toy, nn, [("full", region(JJ, None))])["full"]
        if any(r[0] == 0 for r in rr.values() if r is not None):
            continue  # keep the example away from ties
        dd = derive(rr, nn, toy, *region(JJ, None))["strict"]
        un = [(T, e) for T, e, dm in dd["fails"] if not e and not dm]
        if un:
            found = (toy, rr, dd, un)
    if found:
        toy, rr, dd, un = found
        T = un[0][0]
        P(f"例 2(列 3、組 6、乱数の種 20261219 の {tries} 回目): 点 {toy}。通過集合 {[lab(S_) for S_ in dd['sets']]}、"
          f"必ず通過 {[f'#{a + 1}' for a in dd['sure']]}。必ず通過でも 1 対の優越でも説明されない Helly 型 {[lab(T_) for T_, _ in un]}。どの t* も 0 でない(同点の境界にない)。")
        for p in itertools.combinations(T, 2):
            Sb = max((S_ for S_ in dd["sets"] if set(p) <= set(S_)), key=lambda S_: rr[S_][0])
            P(f"  - {lab(p)} は {lab(Sb)} として w = ({', '.join(str(v) for v in rr[Sb][1])}) で通過(余裕 {rr[Sb][0]})")
        t, _, cert = rr[T]
        P(f"  - {lab(T)} は不可能: t* = {t}。証明書 " + " + ".join(f"{v}·(s{a + 1} − s{b + 1})" for (a, b), v in sorted(cert.items()))
          + f" = ({', '.join(str(sum(v * (toy[a][j] - toy[b][j]) for (a, b), v in cert.items())) for j in range(3))})(全成分 < 0 なので、どの重みでも和は負)")
    else:
        P("例 2: 探索の範囲で見つからず")
    with open(os.path.join(o, "weights_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
