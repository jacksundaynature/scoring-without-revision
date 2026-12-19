"""Sizes relevant for a Lean check: nonzeros of all rows restricted to the primal support."""
import json
from fractions import Fraction as Fr
import mech4 as M4
bS, bW, kap = Fr(3, 4), Fr(1, 4), Fr(1, 4)
m0 = M4.Model(bS, bW, M4.none_shift); m1 = M4.Model(bS, bW, M4.contrast(kap))
for R in (0, 1):
    for tag, fam, d in (("00", [m0], None), ("10", [m0, m1], None), ("01", [m0], Fr(1, 4)), ("11", [m0, m1], Fr(1, 4))):
        L = M4.build(fam, eps=Fr(1, 10), delta=d, R=R)
        cert = json.load(open(f"cert_exact_R{R}_e{tag}.json"))
        sup = {L.idx[eval(nm)] for nm, _ in cert["primal"]}
        nnz = sum(sum(1 for v in row if v in sup) for row, _, _ in L.ub + L.eq)
        print(f"R={R} e{tag}: rows {len(L.ub)+len(L.eq)}, nonzeros restricted to primal support {nnz}")
