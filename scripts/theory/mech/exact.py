"""Exact optimum by complementary slackness on the support of the HiGHS solution.
Primal: solve the active rows restricted to the primal support exactly; dual: solve the support columns
restricted to the active rows exactly; check both in exact arithmetic (certify.check_primal/check_dual).
If both checks pass and the objectives agree, the common value is the exact optimum."""
import sys, json
from fractions import Fraction as Fr
import numpy as np
import mech4 as M4, certify as C


def solve_exact(rows, rhs, n):
    """Gaussian elimination over Fractions; rows: list of dict col->coef; returns one solution (free vars 0)."""
    A = [{k: Fr(v) for k, v in r.items()} for r in rows]; b = [Fr(v) for v in rhs]
    piv = []; used = [False] * len(A)
    where = {}
    r_i = 0
    order = list(range(len(A)))
    for col in range(n):
        p = None
        for i in range(len(A)):
            if not used[i] and A[i].get(col, 0) != 0: p = i; break
        if p is None: continue
        used[p] = True; where[col] = p
        inv = 1 / A[p][col]
        A[p] = {k: v * inv for k, v in A[p].items()}; b[p] *= inv
        for i in range(len(A)):
            if i != p and A[i].get(col, 0) != 0:
                f = A[i][col]
                for k, v in A[p].items():
                    nv = A[i].get(k, 0) - f * v
                    if nv == 0: A[i].pop(k, None)
                    else: A[i][k] = nv
                b[i] -= f * b[p]
    for i in range(len(A)):
        if not used[i] and b[i] != 0: raise ValueError("inconsistent")
    x = [Fr(0)] * n
    for col, p in where.items(): x[col] = b[p]
    return x


def exact_opt(models, eps, delta, R, tol=1e-9, tag=None, **kw):
    L = M4.build(models, eps=eps, delta=delta, R=R, **kw)
    return exact_L(L, tol, tag)


def exact_L(L, tol=1e-9, tag=None, prefix="cert_exact_"):
    last = None
    for method in ("highs-ds", "highs-ipm", "highs"):
        for t in (tol, 1e-7, 1e-11):
            try:
                return _exact_L(L, t, tag, prefix, method)
            except (AssertionError, ValueError) as e:
                last = e
    raise last


def _exact_L(L, tol, tag, prefix, method):
    res, fval = M4.solve_float(L, method=method)
    n = len(L.names)
    S = [j for j in range(n) if res.x[j] > tol]
    Sidx = {j: k for k, j in enumerate(S)}
    act = [i for i, (row, rhs, tag) in enumerate(L.ub) if abs(res.ineqlin.residual[i]) < tol]
    rows = [{Sidx[v]: w for v, w in row.items() if v in Sidx} for row, rhs, tag in L.eq] + \
           [{Sidx[v]: w for v, w in L.ub[i][0].items() if v in Sidx} for i in act]
    rhs = [r for _, r, _ in L.eq] + [L.ub[i][1] for i in act]
    xs = solve_exact(rows, rhs, len(S))
    x = [Fr(0)] * n
    for j, k in Sidx.items(): x[j] = xs[k]
    up = C.check_primal(L, x)
    # dual: unknowns = active ub rows (u) + all eq rows (v); equations: columns in S tight
    cols = C.columns(L)
    dact = [i for i in range(len(L.ub)) if abs(res.ineqlin.marginals[i]) > tol]
    unk = [("u", i) for i in dact] + [("v", i) for i in range(len(L.eq))]
    uidx = {k: m for m, k in enumerate(unk)}
    # tight columns: in the support, or zero reduced cost in the float dual
    yu = res.ineqlin.marginals; yv = res.eqlin.marginals
    tight = []
    for j in range(n):
        rc = float(L.c.get(j, 0)) - sum(float(w) * (yu[i] if k == "u" else yv[i]) for (k, i), w in cols[j].items())
        if j in Sidx or abs(rc) < tol: tight.append(j)
    drows = [{uidx[k]: w for k, w in cols[j].items() if k in uidx} for j in tight]
    drhs = [L.c.get(j, Fr(0)) for j in tight]
    ys = solve_exact(drows, drhs, len(unk))
    u = [Fr(0)] * len(L.ub); v = [Fr(0)] * len(L.eq)
    for (k, i), m in uidx.items():
        if k == "u": u[i] = ys[m]
        else: v[i] = ys[m]
    lo = C.check_dual(L, u, v, cols)
    if tag is not None:
        nz_rows = [i for i in range(len(L.ub)) if u[i] != 0]
        json.dump({"value": str(up), "lower_equals_upper": up == lo,
                   "n_vars": n, "n_ub_rows": len(L.ub), "n_eq_rows": len(L.eq),
                   "nnz_all_rows": sum(len(r) for r, _, _ in L.ub) + sum(len(r) for r, _, _ in L.eq),
                   "nnz_rows_with_nonzero_dual": sum(len(L.ub[i][0]) for i in nz_rows) + sum(len(r) for r, _, _ in L.eq),
                   "max_denominator_primal": max(a.denominator for a in x),
                   "max_denominator_dual": max([a.denominator for a in u] + [a.denominator for a in v]),
                   "primal": [[str(L.names[j]), str(a)] for j, a in enumerate(x) if a != 0],
                   "dual_ub": [[str(L.ub[i][2]), str(a)] for i, a in enumerate(u) if a != 0],
                   "dual_eq": [[str(L.eq[i][2]), str(a)] for i, a in enumerate(v) if a != 0]},
                  open(f"{prefix}{tag}.json", "w"), indent=0)
    return fval, up, lo, len(S), len(act)


if __name__ == "__main__":
    bS, bW, kap = Fr(3, 4), Fr(1, 4), Fr(1, 4)
    eps, delta = Fr(1, 10), Fr(1, 4)
    m0 = M4.Model(bS, bW, M4.none_shift); m1 = M4.Model(bS, bW, M4.contrast(kap))
    res = {}
    for R in (0, 1):
        for tag, fam, d in (("00", [m0], None), ("10", [m0, m1], None), ("01", [m0], delta), ("11", [m0, m1], delta)):
            try:
                fval, up, lo, ns, na = exact_opt(fam, eps, d, R, tag=f"R{R}_e{tag}")
                res[(R, tag)] = up if up == lo else None
                print(f"R={R} e{tag}: float {fval:.12f}  exact primal {up}  exact dual {lo}  equal {up == lo}  support {ns} active {na}", flush=True)
            except Exception as e:
                print(f"R={R} e{tag}: exact solve failed: {e!r}", flush=True)
        if all(res.get((R, t)) is not None for t in ("00", "10", "01", "11")):
            I = res[(R, "11")] - res[(R, "10")] - res[(R, "01")] + res[(R, "00")]
            print(f"R={R} interaction e11-e10-e01+e00 = {I} = {float(I):.12f}")
