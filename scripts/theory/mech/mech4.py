"""Finite model M4: four acts, drop one, one strategic judge, at most R=1 honest re-review.

Positions 1..4 (performance order; mechanisms are position-based, which is without loss by relabelling
symmetry).  theta = position of the single weak act, uniform.  First pass: the judge sees the acts in
order and gets one bit per act, P(bit=1) = base(q) + shift(q, q_prev), q_prev = quality of the previous
position (none for position 1).  The judge reports r in {0,1}^4.  The mechanism then (randomly) picks
c in {0 (none), 1..4}; an honest reviewer views act c once, with no context, bit b ~ base(q_c).
Finally one act d is dropped.  Error = P(d != theta).

Variables (all probabilities, joint with the assignment):
  x[r,d]     = P(c=0, drop d | r)
  y[r,c,b,d] = P(c, drop d | r, re-review bit b)      sum_d y[r,c,0,d] = sum_d y[r,c,1,d] = p[r,c]
Constraints:
  sum_d x[r,d] + sum_c p[r,c] = 1.
  (F, eps): pass probabilities g(k,w) = 1 - P_w(drop k): all strong-act values (k != w) within eps,
            all weak-act values (k = w) within eps.
  (I, delta): delta-BIC for every stake type (a, sign): a judge who wants act a dropped (sign +) or kept
            (sign -), with posterior pi(theta|s) after first-pass bits s, gains at most delta from any
            report r' (re-review is honest).  Multiplied by P(s) to keep coefficients polynomial.
Exact arithmetic: models are given with Fractions; the LP is solved in floating point (HiGHS) and the
solution and a dual certificate are then reconstructed and checked in exact rational arithmetic
(see certify.py)."""
import itertools
from fractions import Fraction as Fr
import numpy as np

R4 = list(itertools.product((0, 1), repeat=4))
TH = (0, 1, 2, 3)


def qual(theta):
    return ["W" if k == theta else "S" for k in range(4)]


class Model:
    def __init__(self, base_S, base_W, shift, rerev=True):
        """shift: function (q, q_prev or None, k) -> Fraction added to P(bit=1)."""
        self.bS, self.bW, self.shift, self.rerev = Fr(base_S), Fr(base_W), shift, rerev
        self.P1 = {}                      # P1[theta][k] = P(first-pass bit 1 at position k)
        for th in TH:
            q = qual(th)
            self.P1[th] = [self.base(q[k]) + shift(q[k], q[k - 1] if k else None, k) for k in range(4)]
            for v in self.P1[th]: assert 0 <= v <= 1
        self.Ps = {th: {r: self.prob_bits(th, r) for r in R4} for th in TH}

    def base(self, q):
        return self.bS if q == "S" else self.bW

    def prob_bits(self, th, r):
        out = Fr(1)
        for k in range(4):
            p = self.P1[th][k]
            out *= p if r[k] else 1 - p
        return out

    def Pb(self, th, c, b):               # honest re-review of position c (0..3), no context
        p = self.base(qual(th)[c])
        return p if b else 1 - p


def contrast(kappa):
    kappa = Fr(kappa)
    def f(q, qp, k):
        if qp is None: return Fr(0)
        if q == "S" and qp == "W": return kappa
        if q == "W" and qp == "S": return -kappa
        return Fr(0)
    return f


def none_shift(q, qp, k):
    return Fr(0)


def lowstart(kappa):
    kappa = Fr(kappa)
    def f(q, qp, k):
        return -kappa if k == 0 else Fr(0)
    return f


# ---------------------------------------------------------------- LP construction
class LP:
    """min c.x  s.t.  A_ub x <= b_ub, A_eq x = b_eq, x >= 0 ; all data Fractions (sparse dict rows)."""
    def __init__(self):
        self.names = []; self.idx = {}; self.c = {}
        self.ub = []; self.eq = []

    def var(self, name):
        if name not in self.idx:
            self.idx[name] = len(self.names); self.names.append(name)
        return self.idx[name]

    def add_ub(self, row, rhs, tag): self.ub.append((row, Fr(rhs), tag))
    def add_eq(self, row, rhs, tag): self.eq.append((row, Fr(rhs), tag))


def build(M, eps=None, delta=None, R=1, ic_models=None, f_models=None):
    """M: a Model or a list of Models (robust/minimax version: error <= t under every model)."""
    models = M if isinstance(M, (list, tuple)) else [M]
    L = LP()
    X = {(r, d): L.var(("x", r, d)) for r in R4 for d in range(4)}
    Y = {}
    if R >= 1:
        for r in R4:
            for c in range(4):
                for b in (0, 1):
                    for d in range(4):
                        Y[(r, c, b, d)] = L.var(("y", r, c, b, d))
    # normalisation
    for r in R4:
        row = {X[(r, d)]: Fr(1) for d in range(4)}
        if R >= 1:
            for c in range(4):
                for d in range(4): row[Y[(r, c, 0, d)]] = row.get(Y[(r, c, 0, d)], 0) + 1
                row2 = {Y[(r, c, 0, d)]: Fr(1) for d in range(4)}
                for d in range(4): row2[Y[(r, c, 1, d)]] = Fr(-1)
                L.add_eq(row2, 0, ("cons", r, c))
        L.add_eq(row, 1, ("norm", r))

    def drop_row(th, a, report_weights):
        """row of P(drop a) as linear form: sum_r w_r [x[r,a] + sum_c sum_b P(b|th,c) y[r,c,b,a]]"""
        row = {}
        for r, w in report_weights.items():
            if w == 0: continue
            row[X[(r, a)]] = row.get(X[(r, a)], 0) + w
            if R >= 1:
                for c in range(4):
                    for b in (0, 1):
                        v = Y[(r, c, b, a)]; row[v] = row.get(v, 0) + w * M.Pb(th, c, b)
        return row

    T = L.var(("t",))
    L.c = {T: Fr(1)}; L.const = Fr(0)
    for mi, M in enumerate(models):
        # objective: error = 1 - (1/4) sum_th P_th(drop th)  -> minimise -(1/4) sum ... (constant 1 added)
        obj = {}
        for th in TH:
            for v, w in drop_row(th, th, M.Ps[th]).items():
                obj[v] = obj.get(v, 0) - w / 4
        obj[T] = Fr(-1)
        L.add_ub(obj, -1, ("err", mi))
        # (F)
        if eps is not None and (f_models is None or mi in f_models):
            eps = Fr(eps)
            mS, mW = L.var(("mS", mi)), L.var(("mW", mi))
            for w in TH:
                for k in range(4):
                    rowD = drop_row(w, k, M.Ps[w])          # P_w(drop k); g = 1 - that
                    m = mW if k == w else mS
                    # m <= g  ->  m + P(drop) <= 1 ;  g <= m + eps -> -P(drop) - m <= eps - 1
                    r1 = dict(rowD); r1[m] = r1.get(m, 0) + 1; L.add_ub(r1, 1, ("F_lo", mi, w, k))
                    r2 = {v: -x for v, x in rowD.items()}; r2[m] = r2.get(m, 0) - 1; L.add_ub(r2, eps - 1, ("F_hi", mi, w, k))
        # (I)
        if delta is not None and (ic_models is None or mi in ic_models):
            delta = Fr(delta)
            for s in R4:
                # weights for posterior * P(s): P(theta, s) = P_th(s)/4
                for a in range(4):
                    truth = {}
                    for th in TH:
                        for v, w in drop_row(th, a, {s: M.Ps[th][s] / 4}).items():
                            truth[v] = truth.get(v, 0) + w
                    Ps = sum(M.Ps[th][s] for th in TH) / 4
                    for rp in R4:
                        if rp == s: continue
                        dev = {}
                        for th in TH:
                            for v, w in drop_row(th, a, {rp: M.Ps[th][s] / 4}).items():
                                dev[v] = dev.get(v, 0) + w
                        # sign +: dev - truth <= delta * P(s) ; sign -: truth - dev <= delta * P(s)
                        rp_ = {v: dev.get(v, 0) - truth.get(v, 0) for v in set(dev) | set(truth)}
                        rm_ = {v: -x for v, x in rp_.items()}
                        L.add_ub({v: x for v, x in rp_.items() if x != 0}, delta * Ps, ("I+", mi, s, a, rp))
                        L.add_ub({v: x for v, x in rm_.items() if x != 0}, delta * Ps, ("I-", mi, s, a, rp))
    return L


def solve_float(L, method="highs"):
    from scipy.optimize import linprog
    from scipy.sparse import lil_matrix
    n = len(L.names)
    c = np.zeros(n)
    for v, w in L.c.items(): c[v] = float(w)
    def mat(rows):
        A = lil_matrix((len(rows), n)); b = np.zeros(len(rows))
        for i, (row, rhs, tag) in enumerate(rows):
            for v, w in row.items(): A[i, v] = float(w)
            b[i] = float(rhs)
        return A.tocsr(), b
    Aub, bub = mat(L.ub) if L.ub else (None, None)
    Aeq, beq = mat(L.eq)
    bounds = [(0, None)] * n
    res = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method=method)
    assert res.status == 0, res.message
    return res, float(L.const) + res.fun
