"""Social-choice analysis of M-1 Grand Prix first-round scores.

Usage: python3 -I scripts/analyze.py data out
All comparisons use integers / fractions.Fraction.  The only irrational quantity is the
z-score sum; it is evaluated with decimal at 80 digits and every comparison is certified by
|difference| > 1e-60 (otherwise reported as an exact-tie candidate).

Voters = the columns of the first-round table (judges; in 2001 also the three audience
venues, as in the official total).  K = number of acts that advanced to the final
(2 in 2001, 3 otherwise).
"""
import csv
import collections
import itertools
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 80
EPS = Decimal("1e-60")


# ---------------------------------------------------------------- data
def load(d):
    S = collections.defaultdict(dict)  # (year)->{(act):{judge:score}}
    order = collections.defaultdict(dict)
    judges = collections.defaultdict(list)
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            y = int(r["year"])
            S[y].setdefault(r["act"], {})[r["judge"]] = int(r["score"])
            order[y][r["act"]] = int(r["order"])
            if r["judge"] not in judges[y]:
                judges[y].append(r["judge"])
    acts = {}
    with open(os.path.join(d, "m1_acts.csv"), encoding="utf-8") as f:
        A = list(csv.DictReader(f))
    for r in A:
        acts.setdefault(int(r["year"]), []).append(r)
    F = collections.defaultdict(dict)
    with open(os.path.join(d, "m1_final.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["vote"] == "1":
                F[int(r["year"])][r["judge"]] = r["act"]
    return S, order, judges, acts, F


# ---------------------------------------------------------------- generic ranking helpers
def rank_from_key(acts, key, higher=True):
    """key: act -> comparable. returns act -> number of acts strictly better."""
    nb = {}
    for a in acts:
        if higher:
            nb[a] = sum(1 for b in acts if key[b] > key[a])
        else:
            nb[a] = sum(1 for b in acts if key[b] < key[a])
    return nb


def rank_from_better(acts, better):
    return {a: sum(1 for b in acts if b != a and better(b, a)) for a in acts}


def topk(acts, nb, ntie, K):
    """nb: #strictly better; ntie: #tied (excl. self).  Returns (sure, possible)."""
    sure = {a for a in acts if nb[a] + ntie[a] < K}
    poss = {a for a in acts if nb[a] < K}
    return sure, poss


def ties_from_key(acts, key):
    return {a: sum(1 for b in acts if b != a and key[b] == key[a]) for a in acts}


# ---------------------------------------------------------------- rules
def official_better(S, J):
    tot = {a: sum(S[a][j] for j in J) for a in S}

    def better(a, b):
        if tot[a] != tot[b]:
            return tot[a] > tot[b]
        na = sum(1 for j in J if S[a][j] > S[b][j])
        nb = sum(1 for j in J if S[a][j] < S[b][j])
        return na > nb
    return better, tot


def pairwise(S, J):
    acts = list(S)
    w = {(a, b): sum(1 for j in J if S[a][j] > S[b][j]) for a in acts for b in acts if a != b}
    return w


def borda(S, J):
    acts = list(S)
    return {a: sum(Fr(sum(1 for b in acts if S[b][j] < S[a][j])) +
                   Fr(sum(1 for b in acts if b != a and S[b][j] == S[a][j]), 2) for j in J) for a in acts}


def ranksum_avg(S, J):
    acts = list(S)
    return {a: sum(1 + Fr(sum(1 for b in acts if S[b][j] > S[a][j])) +
                   Fr(sum(1 for b in acts if b != a and S[b][j] == S[a][j]), 2) for j in J) for a in acts}


def ranksum_min(S, J):
    acts = list(S)
    return {a: sum(1 + sum(1 for b in acts if S[b][j] > S[a][j]) for j in J) for a in acts}


def copeland(S, J, w):
    acts = list(S)
    return {a: sum((Fr(1) if w[(a, b)] > w[(b, a)] else Fr(1, 2) if w[(a, b)] == w[(b, a)] else Fr(0))
                   for b in acts if b != a) for a in acts}


def smith_set(acts, w):
    beats = lambda a, b: w[(a, b)] > w[(b, a)]
    # Smith set = smallest non-empty set whose members beat every outsider.
    # Compute via Copeland-ordered prefixes (the Smith set is a prefix of the Copeland order).
    cop = {a: sum(1 for b in acts if b != a and beats(a, b)) for a in acts}
    srt = sorted(acts, key=lambda a: -cop[a])
    for k in range(1, len(srt) + 1):
        X = set(srt[:k])
        if all(beats(a, b) for a in X for b in acts if b not in X):
            # make sure ties in cop at the boundary are included
            return X
    return set(acts)


def condorcet(acts, w):
    win = [a for a in acts if all(w[(a, b)] > w[(b, a)] for b in acts if b != a)]
    los = [a for a in acts if all(w[(a, b)] < w[(b, a)] for b in acts if b != a)]
    weak = [a for a in acts if all(w[(a, b)] >= w[(b, a)] for b in acts if b != a)]
    return win, los, weak


def kemeny(acts, w, K):
    n = len(acts)
    idx = {a: i for i, a in enumerate(acts)}
    full = (1 << n) - 1
    # f[mask]: min internal disagreement cost of ordering 'mask'; cost of placing a below set S = sum_{b in S} w(a,b)
    f = [0] * (1 << n)
    cnt = [0] * (1 << n)
    cnt[0] = 1
    INF = 10 ** 9
    for mask in range(1, 1 << n):
        best, c = INF, 0
        m = mask
        while m:
            lb = m & -m
            i = lb.bit_length() - 1
            m ^= lb
            rest = mask ^ lb
            cost = f[rest]
            r = rest
            while r:
                lb2 = r & -r
                k = lb2.bit_length() - 1
                r ^= lb2
                cost += w[(acts[i], acts[k])]
            if cost < best:
                best, c = cost, cnt[rest]
            elif cost == best:
                c += cnt[rest]
        f[mask], cnt[mask] = best, c
    opt = f[full]

    def cross(S):  # S above complement: cost = sum_{a in C, b in S} w(a,b)
        C = full ^ S
        tot = 0
        for i in range(n):
            if C >> i & 1:
                for k in range(n):
                    if S >> k & 1:
                        tot += w[(acts[i], acts[k])]
        return tot

    def opt_prefixes(k):
        res = []
        for S in range(1 << n):
            if bin(S).count("1") == k and f[S] + f[full ^ S] + cross(S) == opt:
                res.append({acts[i] for i in range(n) if S >> i & 1})
        return res
    # one optimal order (greedy reconstruction)
    order, S = [], 0
    while S != full:
        for i in range(n):
            if not S >> i & 1:
                T = S | (1 << i)
                if f[T] + f[full ^ T] + cross(T) == opt and \
                        (f[T] == f[S] + sum(w[(acts[i], acts[k])] for k in range(n) if S >> k & 1)):
                    order.append(acts[i])
                    S = T
                    break
        else:
            raise RuntimeError("reconstruction failed")
    return opt, cnt[full], opt_prefixes(K), opt_prefixes(1), order


def mj_key(S, J, a):
    g = sorted(S[a][j] for j in J)
    seq = []
    while g:
        i = (len(g) - 1) // 2  # lower median (Balinski-Laraki majority grade)
        seq.append(g.pop(i))
    return tuple(seq)


def trimmed(S, J):
    return {a: sum(S[a][j] for j in J) - max(S[a][j] for j in J) - min(S[a][j] for j in J) for a in S}


def zsum(S, J):
    acts = list(S)
    n = len(acts)
    out = {a: Decimal(0) for a in acts}
    for j in J:
        mu = Fr(sum(S[a][j] for a in acts), n)
        var = sum((S[a][j] - mu) ** 2 for a in acts) / n
        sd = (Decimal(var.numerator) / Decimal(var.denominator)).sqrt()
        for a in acts:
            x = S[a][j] - mu
            out[a] += (Decimal(x.numerator) / Decimal(x.denominator)) / sd
    return out


# ---------------------------------------------------------------- exact LP (matrix game value)
def game_value(M):
    """Value of zero-sum game, row player maximises, payoff M[r][c] (Fractions).  Exact."""
    rows, cols = len(M), len(M[0])
    mn = min(min(r) for r in M)
    shift = (-mn + 1) if mn <= 0 else Fr(0)
    P = [[M[r][c] + shift for c in range(cols)] for r in range(rows)]
    # max sum(y) s.t. P y <= 1 (rows constraints), y >= 0; value = 1/opt - shift
    # tableau: rows x (cols + rows slack + rhs)
    T = [[P[r][c] for c in range(cols)] + [Fr(1) if k == r else Fr(0) for k in range(rows)] + [Fr(1)]
         for r in range(rows)]
    z = [Fr(-1)] * cols + [Fr(0)] * rows + [Fr(0)]
    basis = [cols + r for r in range(rows)]
    while True:
        e = next((c for c in range(cols + rows) if z[c] < 0), None)  # Bland
        if e is None:
            break
        best, l = None, None
        for r in range(rows):
            if T[r][e] > 0:
                ratio = T[r][-1] / T[r][e]
                if best is None or ratio < best or (ratio == best and basis[r] < basis[l]):
                    best, l = ratio, r
        piv = T[l][e]
        T[l] = [v / piv for v in T[l]]
        for r in range(rows):
            if r != l and T[r][e] != 0:
                fac = T[r][e]
                T[r] = [v - fac * u for v, u in zip(T[r], T[l])]
        fac = z[e]
        z = [v - fac * u for v, u in zip(z, T[l])]
        basis[l] = e
    opt = z[-1]
    return 1 / opt - shift


def positional_vectors(S, J):
    """V[k][a] = score of a under 'top-k approval' weights (1..1,0..0), k=1..n-1, ties averaged."""
    acts = list(S)
    n = len(acts)
    V = []
    for k in range(1, n):
        sc = {a: Fr(0) for a in acts}
        for j in J:
            for a in acts:
                hi = sum(1 for b in acts if S[b][j] > S[a][j])  # positions hi+1 .. hi+t
                t = 1 + sum(1 for b in acts if b != a and S[b][j] == S[a][j])
                # weight 1 for positions <= k
                inside = max(0, min(k, hi + t) - hi)
                sc[a] += Fr(inside, t)
        V.append(sc)
    return V


def positional_family(S, J, K):
    acts = list(S)
    V = positional_vectors(S, J)
    win = {}
    for a in acts:
        M = [[V[k][a] - V[k][b] for b in acts if b != a] for k in range(len(V))]
        win[a] = game_value(M)
    topK = {}
    for a in acts:
        others = [b for b in acts if b != a]
        best = None
        for B in itertools.combinations(others, K - 1):
            cols = [b for b in others if b not in B]
            M = [[V[k][a] - V[k][b] for b in cols] for k in range(len(V))]
            v = game_value(M)
            best = v if best is None or v > best else best
        topK[a] = best
    return win, topK


# ---------------------------------------------------------------- robustness
def official_rank(S, J, K):
    better, tot = official_better(S, J)
    acts = list(S)
    nb = rank_from_better(acts, better)
    nt = {a: sum(1 for b in acts if b != a and not better(a, b) and not better(b, a)) for a in acts}
    return nb, nt


def manipulation(S, J, K, j, lo, hi):
    """Can judge j alone (scores in [lo,hi]) change the top-K set / the 1st place?
    Returns (acts that can be brought into top-K, acts that can be made sole 1st)."""
    acts = list(S)
    nb0, nt0 = official_rank(S, J, K)
    top0 = {a for a in acts if nb0[a] < K}
    first0 = {a for a in acts if nb0[a] == 0}
    enter, first = [], []
    for x in acts:
        S2 = {a: dict(S[a]) for a in acts}
        for a in acts:
            S2[a][j] = hi if a == x else lo
        nb, nt = official_rank(S2, J, K)
        if x not in top0 and nb[x] + nt[x] < K:
            enter.append(x)
        if x not in first0 and nb[x] + nt[x] == 0:
            first.append(x)
    return enter, first


def pair_cost(S, J, x, y):
    """Min sum |delta| over cells of x and y (integers in [0,100]) so that x is ranked above y
    under the official rule (total, then #judges preferring)."""
    tx = sum(S[x][j] for j in J)
    ty = sum(S[y][j] for j in J)
    g = ty - tx
    if g < 0:
        return 0
    # with exactly g unit moves: d_j = S[y][j]-S[x][j] reduced by r_j>=0, sum r_j = g, sum d' = 0.
    # capacity per judge: S[y][j] + (100 - S[x][j])
    d = [S[y][j] - S[x][j] for j in J]
    cap = [S[y][j] + 100 - S[x][j] for j in J]
    NEG = -10 ** 9
    best = {0: 0}  # used budget -> max (#neg - #pos)
    for dj, cj in zip(d, cap):
        nxt = {}
        for used, val in best.items():
            for r in range(0, min(cj, g - used) + 1):
                dd = dj - r
                v = val + (1 if dd < 0 else -1 if dd > 0 else 0)
                u = used + r
                if nxt.get(u, NEG) < v:
                    nxt[u] = v
        best = nxt
    if best.get(g, NEG) > 0:
        return g
    return g + 1


def margin(S, J, inside, outside):
    """returns (min cost, sorted list of all minimising (x, y) pairs) -- deterministic"""
    costs = {(x, y): pair_cost(S, J, x, y) for x in sorted(outside) for y in sorted(inside)}
    best = min(costs.values())
    return best, sorted(k for k, v in costs.items() if v == best)


# ---------------------------------------------------------------- main
def fmt(s):
    return "{" + ", ".join(sorted(s)) + "}"


def main():
    d, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    S_all, order, judges, acts_tab, F = load(d)
    rep = []
    P = lambda *a: rep.append(" ".join(str(x) for x in a))
    rule_rows, loo_rows, man_rows, mov_rows, pos_rows, fin_rows, cond_rows = [], [], [], [], [], [], []
    cases = [(y, None) for y in sorted(S_all)] + [(2001, "special7")]
    for y, variant in cases:
        S = S_all[y]
        J = list(judges[y])
        if variant == "special7":
            J = [j for j in J if not j.startswith("一般:")]
        tag = f"{y}" + (f"[{variant}]" if variant else "")
        acts = sorted(S, key=lambda a: order[y][a])
        tab = {r["act"]: r for r in acts_tab[y]}
        finalists = {a for a in acts if tab[a]["finalist"] == "1"}
        K = len(finalists)
        P(f"\n==================== {tag}  acts={len(acts)} voters={len(J)} K={K}")
        P("voters:", ", ".join(J))
        # official
        nb, nt = official_rank(S, J, K)
        sure, poss = topk(acts, nb, nt, K)
        first_off = {a for a in acts if nb[a] == 0}
        P("official top-K:", fmt(sure), "| 1st:", fmt(first_off), "| actual finalists:", fmt(finalists))
        rules = {}
        tot = {a: sum(S[a][j] for j in J) for a in acts}
        rules["sum(公式,同点は審査員の対戦数)"] = (nb, nt)
        rules["sum(同点処理なし)"] = (rank_from_key(acts, tot), ties_from_key(acts, tot))
        b = borda(S, J)
        rules["Borda(同点は平均順位)"] = (rank_from_key(acts, b), ties_from_key(acts, b))
        ra = ranksum_avg(S, J)
        assert rank_from_key(acts, ra, higher=False) == rank_from_key(acts, b)  # theorem: same order
        rm = ranksum_min(S, J)
        rules["順位和(同点は上の順位)"] = (rank_from_key(acts, rm, higher=False), ties_from_key(acts, rm))
        w = pairwise(S, J)
        c = copeland(S, J, w)
        rules["Copeland(引分け1/2)"] = (rank_from_key(acts, c), ties_from_key(acts, c))
        mj = {a: mj_key(S, J, a) for a in acts}
        rules["中央値(MJ, Balinski-Laraki)"] = (rank_from_key(acts, mj), ties_from_key(acts, mj))
        tr = trimmed(S, J)
        rules["最高最低除外の合計"] = (rank_from_key(acts, tr), ties_from_key(acts, tr))
        z = zsum(S, J)
        zr = {}
        for a in acts:
            zr[a] = sum(1 for bb in acts if z[bb] - z[a] > EPS)
            amb = [bb for bb in acts if bb != a and abs(z[bb] - z[a]) <= EPS]
            assert not amb, ("z-score tie candidate", tag, a, amb)
        rules["z得点の合計"] = (zr, {a: 0 for a in acts})
        opt, nopt, prefK, pref1, korder = kemeny(acts, w, K)
        win, los, weak = condorcet(acts, w)
        sm = smith_set(acts, w)
        cond_rows.append((tag, ";".join(win), ";".join(weak), ";".join(los), ";".join(sorted(sm)), fmt(first_off),
                          ";".join(sorted(finalists)), int(sm <= finalists)))
        P(f"Condorcet winner: {win or 'なし'} | weak CW: {weak or 'なし'} | Condorcet loser: {los or 'なし'} | Smith set: {fmt(sm)}")
        P(f"Kemeny: min disagreement {opt}, #optimal orders {nopt}, one optimal order: {' > '.join(korder)}")
        P(f"  Kemeny top-K sets among optimal orders: {[fmt(s) for s in prefK]}; winners: {[fmt(s) for s in pref1]}")
        for name, (nbr, ntr) in rules.items():
            s1, p1 = topk(acts, nbr, ntr, K)
            f1s, f1p = topk(acts, nbr, ntr, 1)
            if s1 == p1:
                st = "同じ" if s1 == finalists else "異なる"
                topdesc = fmt(s1)
            else:
                st = "境界に同点" if finalists <= p1 and s1 <= finalists else "異なる(境界に同点)"
                topdesc = f"確定{fmt(s1)} 候補{fmt(p1)}"
            fst = fmt(f1s) if f1s == f1p else f"候補{fmt(f1p)}"
            if f1s == f1p == first_off:
                same1 = "同じ"
            elif first_off <= f1p and f1s <= first_off:
                same1 = "同点(実際の1位を含む)"
            else:
                same1 = "異なる"
            P(f"  {name:28s} top-K {topdesc:60s} [{st}]  1位 {fst} [{same1}]")
            rule_rows.append((tag, name, topdesc, st, fst, same1))
        ks = prefK
        st = "同じ" if (len(ks) == 1 and ks[0] == finalists) else ("異なる" if all(s != finalists for s in ks) else "最適順位により異なる")
        rule_rows.append((tag, "Kemeny", " / ".join(fmt(s) for s in ks), st,
                          " / ".join(fmt(s) for s in pref1),
                          "同じ" if pref1 == [first_off] else
                          ("最適順位により異なる" if first_off in pref1 else "異なる")))
        P(f"  {'Kemeny':28s} top-K {' / '.join(fmt(s) for s in ks)} [{st}] 1位 {' / '.join(fmt(s) for s in pref1)}")
        rule_rows.append((tag, "Smith集合", fmt(sm), "-", "-", "-"))
        # positional family
        pw, pt = positional_family(S, J, K)
        canwin = [a for a in acts if pw[a] >= 0]
        strict = [a for a in acts if pw[a] > 0]
        cantop = [a for a in acts if pt[a] >= 0]
        cantop_s = [a for a in acts if pt[a] > 0]
        P(f"Positional family: possible (co-)winners {canwin}; possible unique winners {strict}; possible top-K members (ties allowed) {cantop}; strictly {cantop_s}")
        pos_rows.append((tag, ";".join(canwin), ";".join(strict), ";".join(cantop), ";".join(cantop_s),
                         ";".join(f"{a}:{pw[a]}" for a in acts)))
        # leave one out
        for j in J:
            J2 = [x for x in J if x != j]
            nb2, nt2 = official_rank(S, J2, K)
            s2, p2 = topk(acts, nb2, nt2, K)
            f2 = {a for a in acts if nb2[a] == 0}
            ch = "変わる" if not (s2 == p2 == finalists) else "同じ"
            ch1 = "変わる" if f2 != first_off or any(nb2[a] + nt2[a] == 0 and a not in f2 for a in acts) else "同じ"
            loo_rows.append((tag, j, fmt(s2) if s2 == p2 else f"確定{fmt(s2)} 候補{fmt(p2)}", ch, fmt(f2), ch1))
        P("leave-one-out (top-K changes for):", [r[1] for r in loo_rows if r[0] == tag and r[3] == "変わる"],
          "| 1st changes for:", [r[1] for r in loo_rows if r[0] == tag and r[5] == "変わる"])
        # manipulation by a single judge
        for j in J:
            used = [S[a][j] for a in acts]
            for rng, (lo, hi) in (("used", (min(used), max(used))), ("0-100", (0, 100))):
                e, f1 = manipulation(S, J, K, j, lo, hi)
                man_rows.append((tag, j, rng, lo, hi, ";".join(e), ";".join(f1)))
        mu = [r for r in man_rows if r[0] == tag and r[2] == "used" and r[5]]
        P(f"single-judge manipulation within used range: {len(mu)}/{len(J)} voters can change top-K;",
          f"within 0-100: {len([r for r in man_rows if r[0]==tag and r[2]=='0-100' and r[5]])}/{len(J)}")
        # margin of victory
        mK, argK = margin(S, J, finalists, [a for a in acts if a not in finalists])
        m1, arg1 = margin(S, J, first_off, [a for a in acts if a not in first_off])
        pk = "; ".join(f"{a}>{b}" for a, b in argK)
        p1 = "; ".join(f"{a}>{b}" for a, b in arg1)
        mov_rows.append((tag, mK, pk, m1, p1))
        P(f"margin of victory: top-K {mK} points ({pk}); 1st {m1} points ({p1})")
        # final round description
        if variant is None and F.get(y):
            fins = sorted(finalists, key=lambda a: order[y][a])
            agree = tie = 0
            pred_votes = collections.Counter()
            for j in J:
                if j.startswith("一般:"):
                    continue
                if j not in F[y]:
                    continue
                mx = max(S[a][j] for a in fins)
                top = [a for a in fins if S[a][j] == mx]
                if len(top) > 1:
                    tie += 1
                    for a in top:
                        pred_votes[a] += Fr(1, len(top))
                else:
                    pred_votes[top[0]] += 1
                    agree += (F[y][j] == top[0])
            actual = collections.Counter(F[y].values())
            champ = max(actual, key=lambda a: (actual[a], tot[a]))
            fin_rows.append((y, len(F[y]), agree, tie, len(F[y]) - agree - tie,
                             ";".join(f"{a}:{actual[a]}" for a in fins),
                             ";".join(f"{a}:{pred_votes[a]}" for a in fins),
                             champ, fmt(first_off)))
            P(f"final: votes {dict(actual)}; first-round-implied votes {dict((a, str(v)) for a, v in pred_votes.items())};",
              f"judges whose vote = their unique first-round favourite among finalists: {agree}, tied favourites: {tie}")

    def w(name, hdr, rows):
        with open(os.path.join(out, name), "w", newline="", encoding="utf-8") as f:
            cw = csv.writer(f)
            cw.writerow(hdr)
            cw.writerows(rows)
    w("rules.csv", ["year", "rule", "topK", "topK_vs_actual", "first", "first_vs_actual"], rule_rows)
    w("leave_one_out.csv", ["year", "removed", "topK", "topK_change", "first", "first_change"], loo_rows)
    w("manipulation.csv", ["year", "judge", "range", "lo", "hi", "can_enter_topK", "can_become_first"], man_rows)
    w("margin.csv", ["year", "mov_topK", "pair_topK", "mov_first", "pair_first"], mov_rows)
    w("positional.csv", ["year", "possible_cowinners", "possible_unique_winners", "possible_topK_with_ties", "possible_topK_strict", "game_values"], pos_rows)
    w("final_round.csv", ["year", "judges", "vote_eq_unique_fav", "fav_tied", "vote_ne_fav", "actual_votes",
                          "implied_votes", "champion", "first_round_1st"], fin_rows)
    w("condorcet.csv", ["year", "condorcet_winner", "weak_condorcet_winners", "condorcet_loser", "smith_set",
                        "official_first", "finalists", "smith_subset_of_finalists"], cond_rows)
    with open(os.path.join(out, "report.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
