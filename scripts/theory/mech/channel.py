"""Which constraints carry the interaction in the main M4 instance (R=1)?  Floating point (HiGHS).
Variants of e11: (I) imposed only under the no-effect model / only under the contrast model;
(F) imposed only under one model; and (F) dropped."""
from fractions import Fraction as Fr
import mech4 as M4
bS, bW, kap, eps, delta = Fr(3, 4), Fr(1, 4), Fr(1, 4), Fr(1, 10), Fr(1, 4)
m0 = M4.Model(bS, bW, M4.none_shift); m1 = M4.Model(bS, bW, M4.contrast(kap))
def e(fam, eps, delta, **kw):
    return M4.solve_float(M4.build(fam, eps=eps, delta=delta, R=1, **kw))[1]
e00, e10, e01 = e([m0], eps, None), e([m0, m1], eps, None), e([m0], eps, delta)
print(f"e00 {e00:.9f} e10 {e10:.9f} e01 {e01:.9f}")
for name, kw, ep in (("e11 (all)", {}, eps), ("e11, I only under no-effect model", {"ic_models": [0]}, eps),
                     ("e11, I only under contrast model", {"ic_models": [1]}, eps),
                     ("e11, F only under no-effect model", {"f_models": [0]}, eps),
                     ("e11, F dropped", {}, None)):
    v = e([m0, m1], ep, delta, **kw)
    print(f"{name}: {v:.9f}  second difference vs (e10,e01,e00): {v - e10 - e01 + e00:+.9f}")
for name, ep in (("no F at all: e00,e10,e01,e11", None),):
    a, b, c, d = e([m0], ep, None), e([m0, m1], ep, None), e([m0], ep, delta), e([m0, m1], ep, delta)
    print(f"{name}: {a:.9f} {b:.9f} {c:.9f} {d:.9f}  second difference {d-b-c+a:+.9f}")
