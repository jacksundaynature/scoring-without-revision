"""ANS-297 (7): report-independent re-review assignment.
Add to the R=1 LP the equalities p_c(r) = p_c(r0) for all r, c, where p_c(r) = sum_d y[r,c,0,d].
(The no-re-review mass sum_d x[r,d] = 1 - sum_c p_c(r) is then also report-independent.)
The terminal decision may still use the re-review observation b. Exact primal/dual certificates as in exact.py."""
from fractions import Fraction as Fr
import mech4 as M4, exact as E


def build_fixed(models, eps, delta):
    L = M4.build(models, eps=eps, delta=delta, R=1)
    r0 = M4.R4[0]
    for r in M4.R4[1:]:
        for c in range(4):
            row = {}
            for d in range(4):
                row[L.idx[("y", r, c, 0, d)]] = Fr(1)
                row[L.idx[("y", r0, c, 0, d)]] = row.get(L.idx[("y", r0, c, 0, d)], 0) - 1
            L.add_eq(row, 0, ("fixed", r, c))
    return L


if __name__ == "__main__":
    bS, bW, kap = Fr(3, 4), Fr(1, 4), Fr(1, 4)
    eps, delta = Fr(1, 10), Fr(1, 4)
    m0 = M4.Model(bS, bW, M4.none_shift); m1 = M4.Model(bS, bW, M4.contrast(kap))
    res = {}
    for tag, fam, d in (("00", [m0], None), ("10", [m0, m1], None), ("01", [m0], delta), ("11", [m0, m1], delta)):
        L = build_fixed(fam, eps, d)
        fval, up, lo, ns, na = E.exact_L(L, 1e-9, f"F_e{tag}", prefix="cert_fixed_")
        res[tag] = up if up == lo else None
        print(f"fixed e{tag}: float {fval:.12f}  exact primal {up}  exact dual {lo}  equal {up == lo}  support {ns} active {na}  vars {len(L.names)} ub {len(L.ub)} eq {len(L.eq)}", flush=True)
    I = res["11"] - res["10"] - res["01"] + res["00"]
    print(f"fixed interaction = {I} = {float(I):.12f}")
    rob = None
    # decomposition: E(C,{c0}) with fixed assignment
    L = build_fixed([m0, m1], eps, delta)
    L2 = M4.build([m0, m1], eps=eps, delta=delta, R=1, ic_models=[0])
    r0 = M4.R4[0]
    for r in M4.R4[1:]:
        for c in range(4):
            row = {}
            for dd in range(4):
                row[L2.idx[("y", r, c, 0, dd)]] = Fr(1)
                row[L2.idx[("y", r0, c, 0, dd)]] = row.get(L2.idx[("y", r0, c, 0, dd)], 0) - 1
            L2.add_eq(row, 0, ("fixed", r, c))
    fval, up, lo, ns, na = E.exact_L(L2, 1e-9, "F_eC0", prefix="cert_fixed_")
    print(f"fixed E(C,{{c0}}): exact {up} equal {up == lo} = {float(up):.12f}")
    print(f"robustness term = {up - res['01']} ; belief term = {res['11'] - up}")
