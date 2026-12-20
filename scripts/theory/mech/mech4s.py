"""Finite model M4s: M4 / M4c with a STRATEGIC re-reviewer.

First pass, prior, contrast family and (F) as in M4 (mech4.py).  After the first-pass report r of judge A the
mechanism may stop, or request a re-review of act u (bit b1, reported as beta1); with R=2 it may then stop or
request a re-review of act v (bit b2, reported beta2), and finally drops one act d.

Variables (joint weights over the mechanism's own choices; reported bits index the branches):
  x[r,d], y1[r,u,beta1,d], and for R=2 y2[r,u,beta1,v,beta2,d].
Equalities: normalisation per r; branch totals equal for beta1 = 0,1 (per r,u) and for beta2 = 0,1
(per r,u,beta1,v)  -- the mechanism chooses u before the report on u, v before the report on v.

Signal model under model M (all bits conditionally independent given theta, also for repeated acts):
  first pass: M.Ps (from mech4.Model);
  re-review 1 of u: base(q_u) + k1-context from the LAST FIRST-PASS ACT (position 3) if u != 3
                    (+k1 if q_3=W,q_u=S ; -k1 if q_3=S,q_u=W) -- used for the same-judge mode;
  re-review 2 of v: base(q_v) + k2-context from the first re-reviewed act u if v != u (as in M4c).

Utilities.  A type is (a, sign) with utility
   U_d(theta) = (1-lam) * [1{d=a} if sign=drop else 1{d!=a}] + lam * 1{d=theta}
plus, for each re-review report, an accuracy bonus mu * 1{reported bit = 1{reviewed act is strong}}.
Judge A in modes "honest"/"sep" uses the same lam and no accuracy bonus (lam=0: the 8 stake types of M4).

Modes:
  "honest": B reports truthfully (M4 / M4c); interim delta-BIC for A only.
  "sep":    B is a different strategic reviewer with its own type (types of B use lam, mu).  B sees only the
            requests and its own bits (not r, not the first pass).  Interim delta-BIC for A (B truthful) and
            for B at each of its information sets, against all continuation deviations (epigraph variables).
  "same":   R=1 only.  The judge A also performs the re-review, with its own first-pass bits in mind, and
            its type (lam, mu) applies to both stages.  Interim delta-BIC at the first-pass signal s against
            every (r', continuation map (u,b1) -> beta1), plus delta-BIC at each on-path re-review
            information set (s, u, b1).
(I) is imposed separately under each order model listed in ic_models (default: all models)."""
import itertools
from fractions import Fraction as Fr
import mech4 as M4
from mech4 import R4, TH, qual, LP

B2 = (0, 1)


class ModelS(M4.Model):
    def __init__(self, base_S, base_W, shift, k1=Fr(0), k2=Fr(0)):
        super().__init__(base_S, base_W, shift)
        self.k1, self.k2 = Fr(k1), Fr(k2)

    def Pb1(self, th, u, b):
        q = qual(th); p = self.base(q[u])
        if u != 3:
            if q[3] == "W" and q[u] == "S": p += self.k1
            elif q[3] == "S" and q[u] == "W": p -= self.k1
        assert 0 <= p <= 1
        return p if b else 1 - p

    def Pb2(self, th, u, v, b):
        q = qual(th); p = self.base(q[v])
        if u != v:
            if q[u] == "W" and q[v] == "S": p += self.k2
            elif q[u] == "S" and q[v] == "W": p -= self.k2
        assert 0 <= p <= 1
        return p if b else 1 - p


def types(lam):
    lam = Fr(lam)
    out = []
    for a in range(4):
        for sign in ("drop", "keep"):
            def U(d, th, a=a, sign=sign):
                st = (1 if d == a else 0) if sign == "drop" else (0 if d == a else 1)
                return (1 - lam) * st + lam * (1 if d == th else 0)
            out.append(((a, sign), U))
    return out


def match(beta, th, act):
    return 1 if (beta == 1) == (qual(th)[act] == "S") else 0


def addto(row, other, w=1):
    for k, v in other.items():
        nv = row.get(k, 0) + w * v
        if nv == 0: row.pop(k, None)
        else: row[k] = nv
    return row


def build_s(models, eps=None, delta=None, R=1, mode="honest", lam=0, mu=0, ic_models=None, restrict=None,
            delta_var=False, err_cap=None):
    assert R in (1, 2) and mode in ("honest", "sep", "same")
    assert not (mode == "same" and R == 2)
    lam, mu = Fr(lam), Fr(mu)
    L = LP()
    X = {(r, d): L.var(("x", r, d)) for r in R4 for d in range(4)}
    Y1 = {(r, u, b, d): L.var(("y1", r, u, b, d)) for r in R4 for u in range(4) for b in B2 for d in range(4)}
    Y2 = {}
    if R == 2:
        for r in R4:
            for u in range(4):
                for b in B2:
                    for v in range(4):
                        for b2 in B2:
                            for d in range(4): Y2[(r, u, b, v, b2, d)] = L.var(("y2", r, u, b, v, b2, d))

    def z(r, u, b, v):                 # mass of requesting v after (r,u,beta1=b)
        return {Y2[(r, u, b, v, 0, d)]: Fr(1) for d in range(4)}

    def p1(r, u, b=0):                 # mass of requesting u after r (same for both b by consistency)
        row = {Y1[(r, u, b, d)]: Fr(1) for d in range(4)}
        if R == 2:
            for v in range(4): addto(row, z(r, u, b, v))
        return row

    for r in R4:
        row = {X[(r, d)]: Fr(1) for d in range(4)}
        for u in range(4):
            addto(row, p1(r, u, 0))
            L.add_eq(addto(p1(r, u, 0), p1(r, u, 1), -1), 0, ("cons1", r, u))
            if R == 2:
                for b in B2:
                    for v in range(4):
                        L.add_eq(addto(z(r, u, b, v), {Y2[(r, u, b, v, 1, d)]: Fr(1) for d in range(4)}, -1), 0,
                                 ("cons2", r, u, b, v))
        if restrict == "fixed":        # R=1: request probabilities independent of the report
            if r != R4[0]:
                for u in range(4):
                    L.add_eq(addto(p1(r, u, 0), p1(R4[0], u, 0), -1), 0, ("fixed", r, u))
        L.add_eq(row, 1, ("norm", r))

    # utility-weighted outcome of the truthful continuation after report r, in world th
    def cont(M, th, r, Ud, w=Fr(1)):
        row = {}
        for d in range(4):
            ud = Ud(d)
            if ud == 0: continue
            addto(row, {X[(r, d)]: w * ud})
            for u in range(4):
                for b in B2:
                    pb = M.Pb1(th, u, b)
                    addto(row, {Y1[(r, u, b, d)]: w * ud * pb})
                    if R == 2:
                        for v in range(4):
                            for b2 in B2:
                                addto(row, {Y2[(r, u, b, v, b2, d)]: w * ud * pb * M.Pb2(th, u, v, b2)})
        return row

    T = L.var(("t",))
    if delta_var:
        DV = L.var(("delta",)); L.c = {DV: Fr(1)}; L.add_ub({T: Fr(1)}, err_cap, ("cap",))
    else:
        L.c = {T: Fr(1)}
    L.const = Fr(0)

    def ic(row, Pinfo_row, tag):
        """row (gain) <= delta * Pinfo_row (a linear form or constant dict with key None)."""
        g = dict(row)
        const = Fr(0)
        for k, v in Pinfo_row.items():
            if k is None: const += v
            else:
                if delta_var: raise NotImplementedError("delta_var with variable information mass")
                addto(g, {k: -Fr(delta) * v})
        if delta_var:
            g[DV] = g.get(DV, 0) - const; L.add_ub(g, 0, tag)
        else:
            L.add_ub(g, Fr(delta) * const, tag)

    TY_A = types(lam)          # A's types use the same lam (no accuracy bonus on the first-pass report)
    TY_B = types(lam)
    nau = [0]

    def aux(name):
        nau[0] += 1
        return L.var(name)

    for mi, M in enumerate(models):
        obj = {}
        for th in TH:
            for r in R4:
                addto(obj, cont(M, th, r, lambda d, th=th: 1 if d == th else 0, -M.Ps[th][r] / 4))
        obj[T] = Fr(-1)
        L.add_ub(obj, -1, ("err", mi))
        if eps is not None:
            mS, mW = L.var(("mS", mi)), L.var(("mW", mi))
            for w in TH:
                for k in range(4):
                    rowD = {}
                    for r in R4: addto(rowD, cont(M, w, r, lambda d, k=k: 1 if d == k else 0, M.Ps[w][r]))
                    m = mW if k == w else mS
                    r1 = dict(rowD); r1[m] = r1.get(m, 0) + 1; L.add_ub(r1, 1, ("F_lo", mi, w, k))
                    r2 = {v: -x for v, x in rowD.items()}; r2[m] = r2.get(m, 0) - 1
                    L.add_ub(r2, Fr(eps) - 1, ("F_hi", mi, w, k))
        if (delta is None and not delta_var) or (ic_models is not None and mi not in ic_models):
            continue
        # ---- judge A, first-pass report (B truthful) ----
        if mode in ("honest", "sep"):
            for s in R4:
                Ps = sum(M.Ps[th][s] for th in TH) / 4
                if Ps == 0: continue
                for (tname, U) in TY_A:
                    truth = {}
                    for th in TH: addto(truth, cont(M, th, s, lambda d, th=th: U(d, th), M.Ps[th][s] / 4))
                    for rp in R4:
                        if rp == s: continue
                        dev = {}
                        for th in TH: addto(dev, cont(M, th, rp, lambda d, th=th: U(d, th), M.Ps[th][s] / 4))
                        ic(addto(dev, truth, -1), {None: Ps}, ("IA", mi, s, tname, rp))
        # ---- separate strategic re-reviewer B ----
        if mode == "sep":
            for (tname, U) in TY_B:
                for u in range(4):
                    for b1 in B2:
                        om = {(th, r): M.Ps[th][r] / 4 * M.Pb1(th, u, b1) for th in TH for r in R4}
                        Pinfo = {}
                        for (th, r), w in om.items(): addto(Pinfo, p1(r, u, b1), w)

                        def term1(beta):
                            row = {}
                            for (th, r), w in om.items():
                                for d in range(4):
                                    ud = U(d, th)
                                    if ud: addto(row, {Y1[(r, u, beta, d)]: w * ud})
                                if mu:
                                    addto(row, p1(r, u, beta), w * mu * match(beta, th, u))
                            return row

                        def term2(beta, v, b2, beta2):
                            row = {}
                            for (th, r), w in om.items():
                                w2 = w * M.Pb2(th, u, v, b2)
                                for d in range(4):
                                    ud = U(d, th)
                                    if ud: addto(row, {Y2[(r, u, beta, v, beta2, d)]: w2 * ud})
                                if mu:
                                    addto(row, z(r, u, beta, v), w2 * mu * match(beta2, th, v))
                            return row

                        truth = term1(b1)
                        if R == 2:
                            for v in range(4):
                                for b2 in B2: addto(truth, term2(b1, v, b2, b2))
                        for beta in B2:
                            if R == 1:
                                if beta == b1: continue
                                ic(addto(term1(beta), truth, -1), Pinfo, ("IB1", mi, tname, u, b1, beta))
                            else:
                                g = term1(beta)
                                for v in range(4):
                                    for b2 in B2:
                                        W = aux(("wB", mi, tname, u, b1, beta, v, b2))
                                        for beta2 in B2:
                                            rr = addto({W: Fr(-1)}, term2(beta, v, b2, beta2))
                                            L.add_ub(rr, 0, ("wB", mi, tname, u, b1, beta, v, b2, beta2))
                                        g[W] = g.get(W, 0) + 1
                                ic(addto(g, truth, -1), Pinfo, ("IB1", mi, tname, u, b1, beta))
                        if R == 2:      # second-stage information sets after a truthful first report
                            for v in range(4):
                                for b2 in B2:
                                    Pinfo2 = {}
                                    for (th, r), w in om.items():
                                        addto(Pinfo2, {Y2[(r, u, b1, v, b2, d)]: Fr(1) for d in range(4)},
                                              w * M.Pb2(th, u, v, b2))
                                    ic(addto(term2(b1, v, b2, 1 - b2), term2(b1, v, b2, b2), -1), Pinfo2,
                                       ("IB2", mi, tname, u, b1, v, b2))
        # ---- same judge does the re-review (R=1) ----
        if mode == "same":
            for s in R4:
                Ps = sum(M.Ps[th][s] for th in TH) / 4
                if Ps == 0: continue
                for (tname, U) in TY_B:
                    def stage(rp, u, b1, beta):
                        row = {}
                        for th in TH:
                            w = M.Ps[th][s] / 4 * M.Pb1(th, u, b1)
                            for d in range(4):
                                ud = U(d, th)
                                if ud: addto(row, {Y1[(rp, u, beta, d)]: w * ud})
                            if mu: addto(row, p1(rp, u, beta), w * mu * match(beta, th, u))
                        return row

                    def stop(rp):
                        row = {}
                        for th in TH:
                            w = M.Ps[th][s] / 4
                            for d in range(4):
                                ud = U(d, th)
                                if ud: addto(row, {X[(rp, d)]: w * ud})
                        return row
                    truth = stop(s)
                    for u in range(4):
                        for b1 in B2: addto(truth, stage(s, u, b1, b1))
                    for rp in R4:
                        g = stop(rp)
                        for u in range(4):
                            for b1 in B2:
                                W = aux(("wJ", mi, s, tname, rp, u, b1))
                                for beta in B2:
                                    L.add_ub(addto({W: Fr(-1)}, stage(rp, u, b1, beta)), 0,
                                             ("wJ", mi, s, tname, rp, u, b1, beta))
                                g[W] = g.get(W, 0) + 1
                        ic(addto(g, truth, -1), {None: Ps}, ("IJ", mi, s, tname, rp))
                    # on-path re-review information sets
                    for u in range(4):
                        for b1 in B2:
                            Pinfo = {}
                            for th in TH: addto(Pinfo, p1(s, u, b1), M.Ps[th][s] / 4 * M.Pb1(th, u, b1))
                            ic(addto(stage(s, u, b1, 1 - b1), stage(s, u, b1, b1), -1), Pinfo,
                               ("IJ2", mi, s, tname, u, b1))
    L.n_aux = nau[0]
    return L
