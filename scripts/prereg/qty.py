"""Pre-registered quantities of one contest's first round (and final vote), computed from a score matrix.

A contest is given as an integer array s with shape (J, n): s[j, k] is judge j's score for the act at running
position k+1.  Every quantity below is a function of s alone (plus the final votes for the final-round ones);
the definitions are those of the paper (paper_draft.md, Section 2).  Used both by the simulation of the
model (simulate_prereg.py) and by the scoring script (score_prereg.py), so that model and data are treated
identically.  No names are used anywhere.
"""
import itertools
from fractions import Fraction as Fr

import numpy as np

K = 3   # acts advancing to the final round


# ---------------------------------------------------------------- official order
def official_order(s, tiekey=None):
    """Acts sorted by the official rule: total, then the judges' pairwise majority between two acts with equal
    totals (Copeland count inside the group of equal totals), then tiekey (a per-act number; larger first) if
    given.  Returns (order, unresolved): unresolved[i] is True if places i+1 and i+2 are not separated by the
    total or the majority."""
    J, n = s.shape
    T = s.sum(0)
    beats = lambda a, b: (s[:, a] > s[:, b]).sum() > (s[:, a] < s[:, b]).sum()
    cop = np.zeros(n)
    for a in range(n):
        for b in range(n):
            if a != b and T[a] == T[b] and beats(a, b):
                cop[a] += 1
    tk = np.zeros(n) if tiekey is None else np.asarray(tiekey, float)
    order = sorted(range(n), key=lambda a: (-T[a], -cop[a], -tk[a]))
    unres = []
    for i in range(n - 1):
        a, b = order[i], order[i + 1]
        unres.append(T[a] == T[b] and not beats(a, b))
    return order, unres


# ---------------------------------------------------------------- pairwise majority and cycles
def margins(s):
    """M[a, b] = #judges scoring a higher - #judges scoring b higher (equal scores abstain)."""
    gt = (s[:, :, None] > s[:, None, :]).sum(0)
    return gt - gt.T


def classify(M, t):
    a, b, c = t
    cyc = (M[a, b], M[b, c], M[c, a])
    if all(v > 0 for v in cyc) or all(v < 0 for v in cyc):
        return "strict"
    for x, y, z in itertools.permutations(t):
        if M[x, y] >= 0 and M[y, z] >= 0 and not M[x, z] >= 0:
            return "draw"
    return None


def cycles(M):
    n = M.shape[0]
    st = dr = 0
    for t in itertools.combinations(range(n), 3):
        c = classify(M, t)
        st += c == "strict"
        dr += c == "draw"
    return st, dr


# ---------------------------------------------------------------- Kendall's W
def avg_ranks(col):
    """ranks 1 = highest score, ties averaged (as Fractions)."""
    n = len(col)
    idx = sorted(range(n), key=lambda a: -col[a])
    out = [None] * n
    i = 0
    while i < n:
        k = i
        while k + 1 < n and col[idx[k + 1]] == col[idx[i]]:
            k += 1
        for t in range(i, k + 1):
            out[idx[t]] = Fr(i + k + 2, 2)
        i = k + 1
    return out


def kendall_w(s, acts):
    """Kendall's W of the judges' rankings of the given acts, averaged ranks for ties, usual tie correction."""
    sub = s[:, acts]
    m, n = sub.shape
    rows = [avg_ranks(list(sub[j])) for j in range(m)]
    R = [sum(r[a] for r in rows) for a in range(n)]
    Rbar = Fr(m * (n + 1), 2)
    S = sum((x - Rbar) ** 2 for x in R)
    T = 0
    for r in rows:
        for c in np.unique([float(v) for v in r], return_counts=True)[1]:
            T += int(c) ** 3 - int(c)
    den = Fr(m * m * (n ** 3 - n), 12) - Fr(m * T, 12)
    return float(S / den) if den else None      # every judge ties every act: W undefined (VOID)


# ---------------------------------------------------------------- weights (exact, as in the paper's Section 5)
def _min_over_box(d, delta):
    """min of d.w over W_delta = {sum w = 1, max(0,(1-delta)/J) <= w_j <= min(1,(1+delta)/J)} (exact)."""
    J = len(d)
    lo = max(Fr(0), (1 - delta) / J)
    hi = min(Fr(1), (1 + delta) / J)
    w = [lo] * J
    rem = 1 - lo * J
    val = Fr(0)
    for j in sorted(range(J), key=lambda j: d[j]):
        add = min(rem, hi - lo)
        w[j] += add
        rem -= add
    return sum(Fr(int(dj)) * wj for dj, wj in zip(d, w))


def radius(s, top):
    """Smallest delta >= 0 at which, for some weights w in W_delta (w_j >= 0, sum w_j = 1, |J w_j - 1| <= delta),
    some act outside `top` ties with one inside: a tie for the pair (a, b) with d = s_a - s_b is possible at delta
    iff min_{W_delta} d.w <= 0 <= max_{W_delta} d.w.  At delta = 0 both equal the equal-weight value; W_delta grows
    with delta, so the first delta is a root of the min (if the insider is ahead at equal weights) or of the max
    (if the outsider is ahead, possible only for published finalists that are not the top three).
    None if no pair can tie anywhere on the simplex (recorded as 99 in the files)."""
    J, n = s.shape
    bps = sorted({Fr(0), Fr(1)} | {Fr(J, m) - 1 for m in range(1, J) if Fr(J, m) - 1 > 1})
    best = None
    for a in top:
        for b in range(n):
            if b in top:
                continue
            d = [int(x) for x in s[:, a] - s[:, b]]
            if sum(d) < 0:                      # outsider ahead at equal weights: track the max instead
                d = [-x for x in d]
            vals = [_min_over_box(d, x) for x in bps]
            if vals[0] <= 0:                    # here vals[0] = sum(d)/J >= 0, so this is an exact tie at delta 0
                r = Fr(0)
            else:
                r = None
                for i in range(1, len(bps)):
                    if vals[i] <= 0:
                        r = bps[i - 1] + vals[i - 1] * (bps[i] - bps[i - 1]) / (vals[i - 1] - vals[i])
                        break
            if r is not None and (best is None or r < best):
                best = r
    return best


def sets_delta1(s):
    """Number of three-sets that pass strictly under some weighting in W_1 (each weight between 0 and twice
    the equal share).  LP: max t s.t. w.(s_a - s_b) >= t for a in S, b not in S; w in W_1.  Pre-screening by
    single-comparison dominance (exact); the LP (scipy HiGHS) decides the rest with margin tolerance 1e-9."""
    from scipy.optimize import linprog
    J, n = s.shape
    hi = Fr(2, J)
    # dom[a, b]: max over W_1 of w.(s_a - s_b) <= 0  ->  a can never be strictly above b
    def maxbox(d):
        return -_min_over_box([-x for x in d], Fr(1))
    never = np.zeros((n, n), bool)
    for a in range(n):
        for b in range(n):
            if a != b:
                never[a, b] = maxbox([int(x) for x in s[:, a] - s[:, b]]) <= 0
    count = 0
    for S in itertools.combinations(range(n), K):
        out = [b for b in range(n) if b not in S]
        if any(never[a, b] for a in S for b in out):
            continue
        D = np.array([s[:, a] - s[:, b] for a in S for b in out], float)        # rows: constraints
        # variables (w_1..w_J, t): maximise t  <=>  minimise -t;  -D w + t <= 0
        c = np.zeros(J + 1); c[-1] = -1
        A = np.hstack([-D, np.ones((len(D), 1))])
        res = linprog(c, A_ub=A, b_ub=np.zeros(len(D)), A_eq=[[1.0] * J + [0.0]], b_eq=[1.0],
                      bounds=[(0, float(hi))] * J + [(None, None)], method="highs")
        assert res.status == 0, res.message
        count += -res.fun > 1e-9
    return count


# ---------------------------------------------------------------- leave one judge out
def loo_changes(s, finalists):
    """Number of judges whose removal leaves the top three not uniquely equal to the finalists (an unresolved
    tie at the cut counts as a change), with the official rule applied to the remaining judges."""
    J, n = s.shape
    fin = set(finalists)
    cnt = 0
    for j in range(J):
        s2 = np.delete(s, j, axis=0)
        T = s2.sum(0)
        beats = lambda a, b: (s2[:, a] > s2[:, b]).sum() > (s2[:, a] < s2[:, b]).sum()
        better = lambda a, b: T[a] > T[b] or (T[a] == T[b] and beats(a, b))
        nb = [sum(better(b, a) for b in range(n) if b != a) for a in range(n)]
        ntie = [sum(not better(a, b) and not better(b, a) for b in range(n) if b != a) for a in range(n)]
        sure = {a for a in range(n) if nb[a] + ntie[a] < K}
        poss = {a for a in range(n) if nb[a] < K}
        cnt += not (sure == poss == fin)
    return cnt


# ---------------------------------------------------------------- all first-round quantities
FIRST_ROUND = ["mean_score", "sd_score", "mean_judge_range", "sd_totals", "tied_total_pairs",
               "gap12_per_judge", "gap34_per_judge", "early_finalists", "mean_finalist_position",
               "strict_cycles", "draw_cycles", "condorcet", "reversed_pairs", "W_finalists", "W_all",
               "radius", "sets_delta1", "loo_changes"]


def first_round(s, finalists=None, tiekey=None, with_lp=True, order=None):
    """s: (J, n) integer scores by running position.  finalists: the three acts (column indices) that advanced
    (if None: the top three of the order).  order: a complete place order (best first); if None, the model's
    rule official_order(s, tiekey) (used by the simulation: total, Copeland count among equal totals, then the
    random key).  Published contests go through observed() below, which supplies every admissible order.
    Returns a dict of the quantities (W is None when undefined)."""
    s = np.asarray(s)
    J, n = s.shape
    T = s.sum(0)
    if order is None:
        order, unres = official_order(s, tiekey)
    else:
        unres = [False] * (n - 1)
    if finalists is None:
        finalists = order[:K]
    fin = sorted(finalists)
    Ts = np.sort(T)[::-1]
    M = margins(s)
    st, dr = cycles(M)
    cw = [a for a in range(n) if all(M[a, b] > 0 for b in range(n) if b != a)]
    cond = 0 if not cw else (1 if cw[0] == order[0] else 2)       # 0 none, 1 = first place, 2 = other act
    rev = sum(M[order[i], order[k]] < 0 for i in range(n) for k in range(i + 1, n))
    q = dict(
        mean_score=float(s.mean()),
        sd_score=float(s.std()),                                   # population SD over all cells
        mean_judge_range=float((s.max(1) - s.min(1)).mean()),
        sd_totals=float(T.std()),                                  # population SD of the n totals
        tied_total_pairs=int(sum(T[a] == T[b] for a in range(n) for b in range(a + 1, n))),
        gap12_per_judge=float((Ts[0] - Ts[1]) / J),
        gap34_per_judge=float((Ts[2] - Ts[3]) / J),
        early_finalists=int(sum(a < 3 for a in fin)),              # finalists who performed in positions 1-3
        mean_finalist_position=float(np.mean([a + 1 for a in fin])),
        strict_cycles=int(st), draw_cycles=int(dr), condorcet=int(cond), reversed_pairs=int(rev),
        W_finalists=kendall_w(s, fin), W_all=kendall_w(s, list(range(n))),
        loo_changes=int(loo_changes(s, fin)),
    )
    r = radius(s, set(fin))
    q["radius"] = float(r) if r is not None else float("nan")
    q["radius_exact"] = f"{r.numerator}/{r.denominator}" if r is not None else ""
    q["sets_delta1"] = int(sets_delta1(s)) if with_lp else -1
    q["unresolved_cut"] = bool(unres[K - 1])
    return q


# ---------------------------------------------------------------- published contests: the complete tie rule
# Registered rule for places.  (1) Higher total first.  (2) Inside a group of equal totals, a beats b if more
# judges score a higher than b (equal scores abstain).  If this relation has no cycle inside the group, the
# admissible orders of the group are its linear extensions (pairs with equal majority, or related only
# through other acts, stay free unless implied); if it has a cycle, every order of the group is admissible.
# Places the scores and this rule leave open are "unresolved".  Published finalists (and a published complete
# place order, if supplied) are authoritative.  A quantity whose value differs between the admissible orders
# that agree with the published information is VOID.  The admissible orders are handled through "blocks"
# (consecutive sets of acts, each with mode 'ext' = linear extensions of the majority relation, or 'all').

def _beats(s):
    gt = (s[:, :, None] > s[:, None, :]).sum(0)
    return gt > gt.T


def _closure(B, members):
    """ancestors[a] = set of acts that must come before a (transitive closure of 'beats' inside members)."""
    anc = {a: {b for b in members if B[b, a]} for a in members}
    changed = True
    while changed:
        changed = False
        for a in members:
            new = set().union(*[anc[b] for b in anc[a]]) if anc[a] else set()
            if not new <= anc[a]:
                anc[a] |= new; changed = True
    return anc


def blocks_of(s, acts=None):
    s = np.asarray(s)
    n = s.shape[1]
    acts = list(range(n)) if acts is None else list(acts)
    T = s.sum(0)
    B = _beats(s)
    out = []
    for t in sorted({int(T[a]) for a in acts}, reverse=True):
        g = sorted(a for a in acts if T[a] == t)
        anc = _closure(B, g)
        cyc = any(a in anc[a] for a in g)
        out.append(dict(members=g, mode="all" if cyc else "ext"))
    return out, B


def _anc(blk, B):
    return _closure(B, blk["members"]) if blk["mode"] == "ext" else {a: set() for a in blk["members"]}


def prefix_sets(blk, B, r):
    """sets of r acts that can come first in the block"""
    m = blk["members"]
    if blk["mode"] == "all":
        return [frozenset(c) for c in itertools.combinations(m, r)]
    anc = _anc(blk, B)
    return [frozenset(c) for c in itertools.combinations(m, r) if all(anc[a] <= set(c) for a in c)]


def possible_tops(s, acts=None):
    blocks, B = blocks_of(s, acts)
    fixed, used = set(), 0
    for blk in blocks:
        m = len(blk["members"])
        if used + m <= K:
            fixed |= set(blk["members"]); used += m
            if used == K:
                return {frozenset(fixed)}
        else:
            return {frozenset(fixed | p) for p in prefix_sets(blk, B, K - used)}
    return {frozenset(fixed)}


def constrain(blocks, B, F):
    """Split the block containing the cut so that F comes first.  Returns new blocks or None if impossible."""
    F = set(F)
    out, used = [], 0
    for blk in blocks:
        m = set(blk["members"])
        inF = m & F
        if inF and used + len(inF) <= K and out and any(set(o["members"]) - F for o in out):
            return None                    # an act outside F would come before an act of F
        if not inF or inF == m:
            if inF == m and used + len(m) > K:
                return None
            out.append(blk); used += len(inF)
            continue
        if frozenset(inF) not in prefix_sets(blk, B, len(inF)) or used + len(inF) != K:
            return None
        out.append(dict(members=sorted(inF), mode=blk["mode"]))
        out.append(dict(members=sorted(m - inF), mode=blk["mode"]))
        used += len(inF)
    return out if used == K else None


def order_features(blocks, B, M):
    """first-place candidates, reversed-pair count (None if it varies), place of each act (None if varies)"""
    first = blocks[0]
    anc0 = _anc(first, B)
    first_cand = [a for a in first["members"] if not anc0[a]] if first["mode"] == "ext" else list(first["members"])
    rev, varies = 0, False
    places, p0 = {}, 1
    seen = []
    for blk in blocks:
        m = blk["members"]
        rev += sum(M[x, y] < 0 for x in seen for y in m)
        if blk["mode"] == "all":
            if any(M[x, y] != 0 for x in m for y in m if x != y):
                varies = True
            for a in m:
                places[a] = p0 if len(m) == 1 else None
        else:
            anc = _anc(blk, B)
            desc = {a: {b for b in m if a in anc[b]} for a in m}
            for a in m:
                lo, hi = p0 + len(anc[a]), p0 + len(m) - 1 - len(desc[a])
                places[a] = lo if lo == hi else None
        seen += m
        p0 += len(m)
    return first_cand, (None if varies else int(rev)), places


def observed(s, finalists=None, published_order=None, with_lp=True):
    """Quantities of a published contest under the registered rule (see above).  Returns (q, places, notes);
    places[a] is the first-round place of act a (None if unresolved)."""
    s = np.asarray(s)
    J, n = s.shape
    notes = []
    M = margins(s)
    if published_order is not None:
        blocks = [dict(members=[a], mode="ext") for a in published_order]
        B = _beats(s)
    else:
        blocks, B = blocks_of(s)
        if finalists is not None:
            cb = constrain(blocks, B, finalists)
            if cb is None:
                notes.append("published finalists are not a top three admissible under the rule: places are taken "
                             "from the scores alone (finalist-dependent quantities use the published finalists)")
            else:
                blocks = cb
    if finalists is not None:
        Fs = [sorted(finalists)]
    else:
        tops = possible_tops(s) if published_order is None else {frozenset(published_order[:K])}
        Fs = [sorted(t) for t in sorted(tops, key=sorted)]
        if len(Fs) > 1:
            notes.append(f"advancing set not fixed by the scores and the rule ({len(Fs)} possible sets)")
    first_cand, rev, places = order_features(blocks, B, M)
    vals = []
    for F in Fs:
        q = first_round(s, F, with_lp=False, order=list(range(n)))     # order-free parts; order parts set below
        q["loo_changes"] = loo_changes_observed(s, F)
        vals.append(q)
    q = {}
    for k in FIRST_ROUND + ["radius_exact"]:
        if k in ("sets_delta1", "condorcet", "reversed_pairs"):
            continue
        vs = [v[k] for v in vals]
        same = all((a == b) or (isinstance(a, float) and isinstance(b, float) and a != a and b != b)
                   for a, b in zip(vs, vs[1:]))
        q[k] = vs[0] if same else None
        if not same:
            notes.append(f"{k} depends on the unresolved advancing set: VOID")
    cw = [a for a in range(n) if all(M[a, b] > 0 for b in range(n) if b != a)]
    conds = {0} if not cw else {1 if a == cw[0] else 2 for a in first_cand}
    q["condorcet"] = conds.pop() if len(conds) == 1 else None
    if q["condorcet"] is None:
        notes.append("condorcet: first place unresolved: VOID")
    q["reversed_pairs"] = rev
    if rev is None:
        notes.append("reversed_pairs depends on an unresolved order inside a group with a majority cycle: VOID")
    q["sets_delta1"] = int(sets_delta1(s)) if with_lp else -1
    for k in ("W_finalists", "W_all"):
        if q.get(k) is None and all(v[k] is None for v in vals):
            notes.append(f"{k}: every judge ties every act concerned (W undefined): VOID")
    return q, places, notes


def loo_changes_observed(s, F):
    """judges whose removal leaves some admissible top three different from F (same rule, eight judges)"""
    cnt = 0
    for j in range(s.shape[0]):
        cnt += possible_tops(np.delete(s, j, axis=0)) != {frozenset(F)}
    return cnt


# ---------------------------------------------------------------- final vote
FINAL = ["winner_is_first", "winner_place", "unanimous", "vote_margin"]


def final_vote(votes_by_place, places=None, winner=None):
    """votes_by_place: votes of the finalists listed in order of first-round place (one vote per judge).
    places: their actual first-round places (default 1, 2, 3); winner: index (into the list) of the announced
    winner, overriding the rule.  Without an override, equal votes go to the better first-round place.
    F1 = [winner's place == 1]; F2 = winner's place (category 3 means 3 or worse); F3 = [winner has every vote];
    F4 = winner's votes - largest number of votes of another finalist (None = VOID if negative)."""
    v = list(votes_by_place)
    places = list(places) if places is not None else list(range(1, len(v) + 1))
    win = max(range(len(v)), key=lambda i: (v[i], -places[i])) if winner is None else winner
    others = sorted((v[i] for i in range(len(v)) if i != win), reverse=True)
    m = int(v[win] - others[0])
    return dict(winner_is_first=int(places[win] == 1), winner_place=int(places[win]),
                unanimous=int(v[win] == sum(v)), vote_margin=m if m >= 0 else None)
