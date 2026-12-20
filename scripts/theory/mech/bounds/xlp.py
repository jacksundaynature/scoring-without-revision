"""Exact rational linear programming for small instances.

Problem:  minimise  const + c.x   subject to  A x <= b,  x >= 0,  with every b_i >= 0
(so x = 0 is feasible and no phase 1 is needed).  All data are Fractions.

solve(A, b, c, const) runs a tableau simplex in exact arithmetic (Bland's rule, so it terminates)
and returns (value, x, y) where
  x  is an optimal primal vector,
  y  >= 0 is a dual vector with  A^T y + c >= 0  componentwise,
and value = const + c.x = const - b.y.  check() re-verifies both certificates from scratch:
primal feasibility gives value as an attained upper bound, and weak duality
(c.x >= -y.A x >= -y.b for every feasible x) gives value as a lower bound.
"""
from fractions import Fraction as Fr


def solve(A, b, c, const=Fr(0), max_pivots=200000):
    m, n = len(A), len(c)
    assert all(bi >= 0 for bi in b)
    # tableau rows: [coeffs of x (n), slacks (m), rhs]
    T = []
    for i in range(m):
        row = [Fr(v) for v in A[i]] + [Fr(0)] * m + [Fr(b[i])]
        row[n + i] = Fr(1)
        T.append(row)
    z = [Fr(v) for v in c] + [Fr(0)] * m + [Fr(0)]  # reduced costs; z[-1] = -(objective - const)
    basis = [n + i for i in range(m)]
    W = n + m
    for _ in range(max_pivots):
        # Bland: smallest index with negative reduced cost
        e = next((j for j in range(W) if z[j] < 0), None)
        if e is None:
            break
        # ratio test, Bland tie-break on smallest basis index
        best = None
        for i in range(m):
            a = T[i][e]
            if a > 0:
                r = T[i][-1] / a
                if best is None or r < best[0] or (r == best[0] and basis[i] < basis[best[1]]):
                    best = (r, i)
        if best is None:
            raise ValueError("unbounded")
        p = best[1]
        piv = T[p][e]
        Tp = [v / piv for v in T[p]]
        T[p] = Tp
        nz = [k for k, v in enumerate(Tp) if v != 0]
        for i in range(m):
            if i != p:
                f = T[i][e]
                if f != 0:
                    Ti = T[i]
                    for k in nz:
                        Ti[k] -= f * Tp[k]
        f = z[e]
        for k in nz:
            z[k] -= f * Tp[k]
        basis[p] = e
    else:
        raise RuntimeError("pivot limit")
    x = [Fr(0)] * n
    for i, bv in enumerate(basis):
        if bv < n:
            x[bv] = T[i][-1]
    # duals: reduced cost of slack i equals y_i (for min with <= rows, y_i = z[n+i] >= 0)
    y = [z[n + i] for i in range(m)]
    val = check(A, b, c, const, x, y)
    return val, x, y


def solve_general(Aub, bub, Aeq, beq, c, const=Fr(0), max_pivots=500000):
    """min const + c.x  s.t.  Aub x <= bub,  Aeq x = beq,  x >= 0  (any signs of b).
    Two-phase exact simplex, Bland's rule.  Returns (value, x, u_ub, u_eq) with u_ub <= 0, u_eq free,
    Aub^T u_ub + Aeq^T u_eq <= c, value = const + c.x = const + bub.u_ub + beq.u_eq (checked)."""
    n = len(c)
    rows = [(list(map(Fr, r)), Fr(bi), "ub") for r, bi in zip(Aub, bub)] + \
           [(list(map(Fr, r)), Fr(bi), "eq") for r, bi in zip(Aeq, beq)]
    m = len(rows)
    nub = len(Aub)
    # columns: x (n) | slack for ub rows (nub) | unit column per row (m): artificial, or identity for slack rows
    W = n + nub + m
    T, basis, sig = [], [], []
    for i, (r, bi, kind) in enumerate(rows):
        s = Fr(1) if bi >= 0 else Fr(-1)
        sig.append(s)
        row = [s * v for v in r] + [Fr(0)] * (nub + m) + [s * bi]
        if kind == "ub":
            row[n + i] = s
        row[n + nub + i] = Fr(1)
        T.append(row)
        basis.append(n + nub + i)
    art = set(range(n + nub, W))
    # rows of kind ub with s=+1: the slack is a valid basic variable; swap it in to avoid needless artificials
    for i, (r, bi, kind) in enumerate(rows):
        if kind == "ub" and sig[i] == 1:
            basis[i] = n + i  # the unit column stays as an identical shadow column (never enters)
    need_art = [i for i in range(m) if basis[i] >= n + nub]

    def run(z, allowed):
        for _ in range(max_pivots):
            e = next((j for j in allowed if z[j] < 0), None)
            if e is None:
                return
            best = None
            for i in range(m):
                a = T[i][e]
                if a > 0:
                    r_ = T[i][-1] / a
                    if best is None or r_ < best[0] or (r_ == best[0] and basis[i] < basis[best[1]]):
                        best = (r_, i)
            if best is None:
                raise ValueError("unbounded")
            pivot(best[1], e, z)
        raise RuntimeError("pivot limit")

    def pivot(p, e, z):
        piv = T[p][e]
        Tp = [v / piv for v in T[p]]
        T[p] = Tp
        nz = [k for k, v in enumerate(Tp) if v != 0]
        for i in range(m):
            if i != p:
                f = T[i][e]
                if f != 0:
                    Ti = T[i]
                    for k in nz:
                        Ti[k] -= f * Tp[k]
        f = z[e]
        if f != 0:
            for k in nz:
                z[k] -= f * Tp[k]
        basis[p] = e

    # phase 1: minimise sum of artificials that are basic
    z1 = [Fr(0)] * (W + 1)
    for i in need_art:
        z1[n + nub + i] = Fr(1)
    for i in need_art:  # make reduced costs consistent with the basis
        for k in range(W + 1):
            z1[k] -= T[i][k]
    allowed1 = [j for j in range(n + nub)]
    run(z1, allowed1)
    if z1[-1] != 0:
        raise ValueError("infeasible", -z1[-1])
    # drive artificial basics out
    for i in range(m):
        if basis[i] >= n + nub:
            e = next((j for j in range(n + nub) if T[i][j] != 0), None)
            if e is not None:
                pivot(i, e, z1)
    # phase 2
    z = [Fr(0)] * (W + 1)
    for j in range(n):
        z[j] = Fr(c[j])
    for i in range(m):
        bv = basis[i]
        if z[bv] != 0:
            f = z[bv]
            for k in range(W + 1):
                z[k] -= f * T[i][k]
    run(z, list(range(n + nub)))
    x = [Fr(0)] * n
    for i, bv in enumerate(basis):
        if bv < n:
            x[bv] = T[i][-1]
    # duals: reduced cost of unit column of row i is -pi_i (cost 0); u_i = sig_i * pi_i
    u = [-z[n + nub + i] * sig[i] for i in range(m)]
    uub, ueq = u[:nub], u[nub:]
    val = check_general(Aub, bub, Aeq, beq, c, const, x, uub, ueq)
    return val, x, uub, ueq


def check_general(Aub, bub, Aeq, beq, c, const, x, uub, ueq):
    n = len(c)
    assert all(v >= 0 for v in x)
    for r, bi in zip(Aub, bub):
        assert sum(r[j] * x[j] for j in range(n) if r[j] != 0) <= bi
    for r, bi in zip(Aeq, beq):
        assert sum(r[j] * x[j] for j in range(n) if r[j] != 0) == bi
    assert all(v <= 0 for v in uub)
    for j in range(n):
        s = sum(Aub[i][j] * uub[i] for i in range(len(Aub)) if uub[i] != 0 and Aub[i][j] != 0) + \
            sum(Aeq[i][j] * ueq[i] for i in range(len(Aeq)) if ueq[i] != 0 and Aeq[i][j] != 0)
        assert s <= c[j], ("dual col", j)
    up = const + sum(c[j] * x[j] for j in range(n))
    lo = const + sum(bi * ui for bi, ui in zip(bub, uub)) + sum(bi * ui for bi, ui in zip(beq, ueq))
    assert up == lo, ("gap", up, lo)
    return up


def check(A, b, c, const, x, y):
    m, n = len(A), len(c)
    assert all(v >= 0 for v in x), "x negative"
    for i in range(m):
        assert sum(A[i][j] * x[j] for j in range(n) if A[i][j] != 0) <= b[i], ("row", i)
    assert all(v >= 0 for v in y), "y negative"
    for j in range(n):
        assert sum(A[i][j] * y[i] for i in range(m) if A[i][j] != 0 and y[i] != 0) + c[j] >= 0, ("dual col", j)
    up = const + sum(c[j] * x[j] for j in range(n))
    lo = const - sum(b[i] * y[i] for i in range(m))
    assert up == lo, ("gap", up, lo)
    return up
