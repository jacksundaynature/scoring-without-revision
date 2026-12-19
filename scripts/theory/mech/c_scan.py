"""M4c, floating point: values for settings (i) no re-review context / (ii) re-review context,
mechanism classes A / N / NS, unknown and known order model."""
import time, sys
from fractions import Fraction as Fr
import mech4 as M4, mech4c as MC
bS, bW, kap, eps, delta = Fr(3, 4), Fr(1, 4), Fr(1, 4), Fr(1, 10), Fr(1, 4)
m0 = MC.ModelC(bS, bW, M4.none_shift)
def solve(L): return M4.solve_float(L)[1]
for setting, k2 in (("(i) no re-review context", Fr(0)), ("(ii) re-review context", kap)):
    m1 = MC.ModelC(bS, bW, M4.contrast(kap), rr_kappa=k2)
    for restrict in ("A", "N", "NS"):
        t0 = time.time()
        e00 = solve(MC.build_c([m0], eps, None, restrict))
        e10 = solve(MC.build_c([m0, m1], eps, None, restrict))
        e01 = solve(MC.build_c([m0], eps, delta, restrict))
        e11 = solve(MC.build_c([m0, m1], eps, delta, restrict))
        eC0 = solve(MC.build_c([m0, m1], eps, delta, restrict, ic_models=[0]))
        k10 = solve(MC.build_c([m1], eps, None, restrict))
        k11 = solve(MC.build_c([m1], eps, delta, restrict))
        print(f"{setting} class {restrict}: e00 {e00:.6f} e10 {e10:.6f} e01 {e01:.6f} e11 {e11:.6f} "
              f"E(C,c0) {eC0:.6f} | 2nd diff {e11-e10-e01+e00:+.6f} belief {e11-eC0:+.6f} robust {eC0-e01:+.6f} "
              f"| known c1: no-I {k10:.6f} I {k11:.6f}  2nd diff(known) {k11-k10-e01+e00:+.6f}  [{time.time()-t0:.0f}s]", flush=True)
