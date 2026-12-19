"""Exact rational certificates for the M4 linear programs.

For  min c.x  s.t.  A_ub x <= b_ub,  A_eq x = b_eq,  x >= 0  (all data Fractions):
 * primal certificate: a rational x, exactly feasible; its objective is an upper bound (achievability);
 * dual certificate: rational u <= 0 (one per <= row), v free (one per = row) with
   A_ub^T u + A_eq^T v <= c componentwise; then b_ub.u + b_eq.v is a lower bound (weak duality).
Both are built from the floating-point HiGHS solution by rounding and an exact repair step, then checked
in exact arithmetic.  Usage: python3 certify.py  (runs the main instance, writes cert_*.json)."""
import json, sys
from fractions import Fraction as Fr
import numpy as np
import mech4 as M4


def rat(x, D=10**12):
    return Fr(x).limit_denominator(D)


def columns(L):
    cols = [dict() for _ in L.names]
    for i, (row, rhs, tag) in enumerate(L.ub):
        for v, w in row.items(): cols[v][("u", i)] = w
    for i, (row, rhs, tag) in enumerate(L.eq):
        for v, w in row.items(): cols[v][("v", i)] = w
    return cols


def check_primal(L, x):
    for j, v in enumerate(x): assert v >= 0, ('neg', j, L.names[j], float(v))
    for row, rhs, tag in L.eq:
        assert sum(w * x[v] for v, w in row.items()) == rhs, tag
    for row, rhs, tag in L.ub:
        assert sum(w * x[v] for v, w in row.items()) <= rhs, tag
    return L.const + sum(w * x[v] for v, w in L.c.items())


def check_dual(L, u, v, cols=None):
    cols = cols or columns(L)
    for i, a in enumerate(u): assert a <= 0, ('dual pos', L.ub[i][2], float(a))
    for j, col in enumerate(cols):
        lhs = sum(w * (u[i] if k == "u" else v[i]) for (k, i), w in col.items())
        assert lhs <= L.c.get(j, 0), (j, L.names[j], float(lhs - L.c.get(j, 0)))
    return L.const + sum(rhs * u[i] for i, (row, rhs, tag) in enumerate(L.ub)) + \
        sum(rhs * v[i] for i, (row, rhs, tag) in enumerate(L.eq))


def primal_cert(L, res):
    """round, renormalise the equality structure, then mix with the constant mechanism."""
    n = len(L.names); idx = L.idx
    x = [max(Fr(0), rat(val)) for val in res.x]
    R = any(k[0] == "y" for k in L.names)
    for r in M4.R4:
        if R:
            for c in range(4):
                s0 = sum(x[idx[("y", r, c, 0, d)]] for d in range(4))
                s1 = sum(x[idx[("y", r, c, 1, d)]] for d in range(4))
                if s1 == 0:
                    for d in range(4): x[idx[("y", r, c, 1, d)]] = s0 / 4
                else:
                    for d in range(4): x[idx[("y", r, c, 1, d)]] *= s0 / s1
        tot = sum(x[idx[("x", r, d)]] for d in range(4))
        if R: tot += sum(x[idx[("y", r, c, 0, d)]] for c in range(4) for d in range(4))
        for j, nm in enumerate(L.names):
            if nm[0] in ("x", "y") and nm[1] == r: x[j] /= tot
    # auxiliary variables recomputed exactly
    def lhs(row): return sum(w * x[v] for v, w in row.items())
    # constant mechanism: x[r,d]=1/4, no re-review
    const = [Fr(0)] * n
    for r in M4.R4:
        for d in range(4): const[idx[("x", r, d)]] = Fr(1, 4)
    for lam in [Fr(0)] + [Fr(1, 10**k) for k in range(12, 2, -1)]:
        z = [(1 - lam) * a + lam * b for a, b in zip(x, const)]
        # set t, mS, mW optimally given mechanism
        for j, nm in enumerate(L.names):
            if nm[0] in ("t", "mS", "mW"): z[j] = Fr(0)
        x_ = z
        # t = max over err rows of (1 - P) ; m = min over its F_lo rows of g
        tval = Fr(0); mvals = {}
        for row, rhs, tag in L.ub:
            if tag[0] == "err":
                s = sum(w * x_[v] for v, w in row.items() if L.names[v] != ("t",))
                tval = max(tval, s - rhs)      # row: s - t <= rhs  -> t >= s - rhs
            if tag[0] == "F_lo":
                mv = [v for v in row if L.names[v][0] in ("mS", "mW")][0]
                s = sum(w * x_[v] for v, w in row.items() if v != mv)
                g = rhs - s
                mvals[mv] = min(mvals.get(mv, g), g)
        x_[idx[("t",)]] = tval
        for mv, g in mvals.items(): x_[mv] = g
        try:
            val = check_primal(L, x_)
            return x_, val, lam
        except AssertionError:
            continue
    raise RuntimeError("primal repair failed")


def dual_cert(L, res):
    cols = columns(L)
    u = [min(Fr(0), rat(a)) for a in res.ineqlin.marginals] if L.ub else []
    v = [rat(a) for a in res.eqlin.marginals]
    idx = L.idx
    # (1) t column: sum over err rows of (-1)*u <= 1
    errs = [i for i, (row, rhs, tag) in enumerate(L.ub) if tag[0] == "err"]
    s = sum(-u[i] for i in errs)
    if s > 1:
        for i in errs: u[i] = u[i] / s
    # (2) m columns: coefficient +1 in F_lo rows, -1 in F_hi rows: sum u_lo - sum u_hi <= 0
    for j, nm in enumerate(L.names):
        if nm[0] in ("mS", "mW"):
            lo = [i for (k, i), w in cols[j].items() if w == 1]
            hi = [i for (k, i), w in cols[j].items() if w == -1]
            S = sum(u[i] for i in lo) - sum(u[i] for i in hi)
            if S > 0:      # shrink |u_hi|
                tot = -sum(u[i] for i in hi)
                f = (tot - S) / tot if tot > 0 else Fr(0)
                for i in hi: u[i] *= max(f, Fr(0))
    eqi = {tag: i for i, (row, rhs, tag) in enumerate(L.eq)}
    def slack(j):
        lhs = sum(w * (u[i] if k == "u" else v[i]) for (k, i), w in cols[j].items())
        return L.c.get(j, 0) - lhs
    R = any(k[0] == "y" for k in L.names)
    # (3) y[.,1,.] columns via cons duals (coefficient -1)
    if R:
        for r in M4.R4:
            for c in range(4):
                worst = min(slack(idx[("y", r, c, 1, d)]) for d in range(4))
                if worst < 0: v[eqi[("cons", r, c)]] -= worst
    # (4) x and y[.,0,.] columns via norm duals (coefficient +1)
    for r in M4.R4:
        js = [idx[("x", r, d)] for d in range(4)]
        if R: js += [idx[("y", r, c, 0, d)] for c in range(4) for d in range(4)]
        worst = min(slack(j) for j in js)
        if worst < 0: v[eqi[("norm", r)]] += worst
    lb = check_dual(L, u, v, cols)
    return u, v, lb


def certify(models, eps, delta, R, tag):
    L = M4.build(models, eps=eps, delta=delta, R=R)
    res, fval = M4.solve_float(L)
    x, ub, lam = primal_cert(L, res)
    u, v, lb = dual_cert(L, res)
    with open(f"cert_{tag}.json", "w") as f:
        json.dump({"tag": tag, "float": fval, "upper": str(ub), "lower": str(lb), "mix_lambda": str(lam),
                   "n_vars": len(L.names), "n_ub": len(L.ub), "n_eq": len(L.eq),
                   "nnz": sum(len(r) for r, _, _ in L.ub) + sum(len(r) for r, _, _ in L.eq),
                   "primal": {str(L.names[j]): str(a) for j, a in enumerate(x) if a != 0},
                   "dual_ub": {str(L.ub[i][2]): str(a) for i, a in enumerate(u) if a != 0},
                   "dual_eq": {str(L.eq[i][2]): str(a) for i, a in enumerate(v) if a != 0}}, f)
    return fval, ub, lb, L


if __name__ == "__main__":
    from fractions import Fraction as Fr
    bS, bW, kap = Fr(3, 4), Fr(1, 4), Fr(1, 4)
    eps, delta, R = Fr(1, 10), Fr(1, 4), 1
    m0 = M4.Model(bS, bW, M4.none_shift); m1 = M4.Model(bS, bW, M4.contrast(kap))
    out = {}
    for tag, fam, d in (("00", [m0], None), ("10", [m0, m1], None), ("01", [m0], delta), ("11", [m0, m1], delta)):
        fval, ub, lb, L = certify(fam, eps, d, R, tag)
        out[tag] = (ub, lb)
        print(f"e{tag}: float {fval:.10f}  certified [{float(lb):.12f}, {float(ub):.12f}]  width {float(ub-lb):.2e}  "
              f"vars {len(L.names)} ub-rows {len(L.ub)} eq-rows {len(L.eq)}", flush=True)
    inter_lo = out["11"][1] - out["10"][0] - out["01"][0] + out["00"][1]
    print(f"certified lower bound on e11 - e10 - e01 + e00: {float(inter_lo):.10f}  (exact rational {inter_lo})")
