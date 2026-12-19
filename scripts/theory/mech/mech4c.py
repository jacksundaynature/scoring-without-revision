"""Finite model M4c: M4 with up to two sequential honest re-reviews (R=2, B=6) whose second signal may
carry a contrast context from the first re-reviewed act.

First pass and the strategic judge are as in M4 (mech4.py).  After the report r the mechanism may stop,
or ask for a re-review of act c1 (honest, no context; bit b1), then stop, or ask for a second re-review
of act c2 (bit b2), then drop one act d.  Under an order model with re-review context ("rr" flag),
P(b2=1) = base(q_c2) + kappa2 if q_c1 = W and q_c2 = S, - kappa2 if q_c1 = S and q_c2 = W, else base.

Variables (joint with the path):
  x[r,d]                       stop at once, drop d
  y1[r,c1,b1,d]                stop after the first re-review
  y2[r,c1,b1,c2,b2,d]          after both re-reviews
Equalities: normalisation per r; branch totals equal for b1 = 0, 1 (per r, c1) and for b2 = 0, 1
(per r, c1, b1, c2).
Restrictions on the second step (keyword `restrict`):
  "A"  : fully adaptive (default)
  "N"  : the probability of continuing to c2 does not depend on b1
  "NS" : as N, and the order is symmetric: P(c1=u, c2=v | r) = P(c1=v, c2=u | r) for u != v
Also `delta_var=True` turns delta into a variable to be minimised subject to error <= err_cap."""
import itertools
from fractions import Fraction as Fr
import mech4 as M4
from mech4 import R4, TH, qual, LP


class ModelC(M4.Model):
    def __init__(self, base_S, base_W, shift, rr_kappa=Fr(0)):
        super().__init__(base_S, base_W, shift)
        self.k2 = Fr(rr_kappa)

    def Pb2(self, th, c1, c2, b):
        q = qual(th)
        p = self.base(q[c2])
        if c1 != c2:
            if q[c1] == "W" and q[c2] == "S": p += self.k2
            elif q[c1] == "S" and q[c2] == "W": p -= self.k2
        assert 0 <= p <= 1
        return p if b else 1 - p


def build_c(models, eps=None, delta=None, restrict="A", ic_models=None, delta_var=False, err_cap=None):
    L = LP()
    X = {(r, d): L.var(("x", r, d)) for r in R4 for d in range(4)}
    Y1 = {(r, c, b, d): L.var(("y1", r, c, b, d)) for r in R4 for c in range(4) for b in (0, 1) for d in range(4)}
    Y2 = {(r, c, b, c2, b2, d): L.var(("y2", r, c, b, c2, b2, d)) for r in R4 for c in range(4) for b in (0, 1)
          for c2 in range(4) for b2 in (0, 1) for d in range(4)}

    def branch1(r, c, b):        # total mass on branch (r, c1=c, b1=b)
        row = {Y1[(r, c, b, d)]: Fr(1) for d in range(4)}
        for c2 in range(4):
            for d in range(4): row[Y2[(r, c, b, c2, 0, d)]] = Fr(1)
        return row

    def sub(a, b):
        out = dict(a)
        for k, v in b.items(): out[k] = out.get(k, 0) - v
        return {k: v for k, v in out.items() if v != 0}

    for r in R4:
        row = {X[(r, d)]: Fr(1) for d in range(4)}
        for c in range(4):
            for k, v in branch1(r, c, 0).items(): row[k] = row.get(k, 0) + v
            L.add_eq(sub(branch1(r, c, 0), branch1(r, c, 1)), 0, ("cons1", r, c))
            for b in (0, 1):
                for c2 in range(4):
                    L.add_eq(sub({Y2[(r, c, b, c2, 0, d)]: Fr(1) for d in range(4)},
                                 {Y2[(r, c, b, c2, 1, d)]: Fr(1) for d in range(4)}), 0, ("cons2", r, c, b, c2))
            if restrict in ("N", "NS"):
                for c2 in range(4):
                    L.add_eq(sub({Y2[(r, c, 0, c2, 0, d)]: Fr(1) for d in range(4)},
                                 {Y2[(r, c, 1, c2, 0, d)]: Fr(1) for d in range(4)}), 0, ("nonad", r, c, c2))
        if restrict == "NS":
            for u, v in itertools.combinations(range(4), 2):
                L.add_eq(sub({Y2[(r, u, 0, v, 0, d)]: Fr(1) for d in range(4)},
                             {Y2[(r, v, 0, u, 0, d)]: Fr(1) for d in range(4)}), 0, ("sym", r, u, v))
        L.add_eq(row, 1, ("norm", r))

    def drop_row(M, th, a, weights):
        row = {}
        def add(v, w): row[v] = row.get(v, 0) + w
        for r, w in weights.items():
            if w == 0: continue
            add(X[(r, a)], w)
            for c in range(4):
                for b in (0, 1):
                    pb = M.Pb(th, c, b)
                    add(Y1[(r, c, b, a)], w * pb)
                    for c2 in range(4):
                        for b2 in (0, 1):
                            add(Y2[(r, c, b, c2, b2, a)], w * pb * M.Pb2(th, c, c2, b2))
        return row

    T = L.var(("t",))
    if delta_var:
        DV = L.var(("delta",))
        L.c = {DV: Fr(1)}; L.const = Fr(0)
        L.add_ub({T: Fr(1)}, err_cap, ("cap",))
    else:
        L.c = {T: Fr(1)}; L.const = Fr(0)
    for mi, M in enumerate(models):
        obj = {}
        for th in TH:
            for v, w in drop_row(M, th, th, M.Ps[th]).items(): obj[v] = obj.get(v, 0) - w / 4
        obj[T] = Fr(-1)
        L.add_ub(obj, -1, ("err", mi))
        if eps is not None:
            mS, mW = L.var(("mS", mi)), L.var(("mW", mi))
            for w in TH:
                for k in range(4):
                    rowD = drop_row(M, w, k, M.Ps[w]); m = mW if k == w else mS
                    r1 = dict(rowD); r1[m] = r1.get(m, 0) + 1; L.add_ub(r1, 1, ("F_lo", mi, w, k))
                    r2 = {v: -x for v, x in rowD.items()}; r2[m] = r2.get(m, 0) - 1
                    L.add_ub(r2, Fr(eps) - 1, ("F_hi", mi, w, k))
        if (delta is not None or delta_var) and (ic_models is None or mi in ic_models):
            for s in R4:
                Ps = sum(M.Ps[th][s] for th in TH) / 4
                if Ps == 0: continue
                for a in range(4):
                    truth = {}
                    for th in TH:
                        for v, w in drop_row(M, th, a, {s: M.Ps[th][s] / 4}).items(): truth[v] = truth.get(v, 0) + w
                    for rp in R4:
                        if rp == s: continue
                        dev = {}
                        for th in TH:
                            for v, w in drop_row(M, th, a, {rp: M.Ps[th][s] / 4}).items(): dev[v] = dev.get(v, 0) + w
                        g = sub(dev, truth)
                        ng = {v: -x for v, x in g.items()}
                        if delta_var:
                            g[DV] = -Ps; ng[DV] = -Ps
                            L.add_ub(g, 0, ("I+", mi, s, a, rp)); L.add_ub(ng, 0, ("I-", mi, s, a, rp))
                        else:
                            L.add_ub(g, Fr(delta) * Ps, ("I+", mi, s, a, rp)); L.add_ub(ng, Fr(delta) * Ps, ("I-", mi, s, a, rp))
    return L
