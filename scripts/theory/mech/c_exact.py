"""M4c exact values (primal and dual certified) for all settings and mechanism classes.
Settings: (i) re-review without context (kappa2=0); (ii) contrast context kappa2=+1/4 (the requested
setting); (iii) assimilation context kappa2=-1/4 (sign reversed).  First pass: contrast kappa=1/4 under c1.
Classes: A (adaptive), N (second step not adaptive to b1), NS (N + symmetric order).
Also: delta* = least delta at which the no-(I) optimum e10 stays attainable (IC under both models)."""
import json, sys, time
from fractions import Fraction as Fr
import mech4 as M4, mech4c as MC, exact as E
bS, bW, kap, eps, delta = Fr(3, 4), Fr(1, 4), Fr(1, 4), Fr(1, 10), Fr(1, 4)
m0 = MC.ModelC(bS, bW, M4.none_shift)
settings = (("i", Fr(0)), ("ii", kap), ("iii", -kap))
out = {}
def ex(L, tag):
    fval, up, lo, ns, na = E.exact_L(L, tag=tag, prefix="out_c_cert_")
    assert up == lo, tag
    print(f"{tag}: {up} = {float(up):.12f}", flush=True)
    return up
for cls in ("A", "N", "NS"):
    out[(cls, "e00")] = ex(MC.build_c([m0], eps, None, cls), f"{cls}_e00")
    out[(cls, "e01")] = ex(MC.build_c([m0], eps, delta, cls), f"{cls}_e01")
    for st, k2 in settings:
        m1 = MC.ModelC(bS, bW, M4.contrast(kap), rr_kappa=k2)
        for key, L in (("e10", MC.build_c([m0, m1], eps, None, cls)),
                       ("e11", MC.build_c([m0, m1], eps, delta, cls)),
                       ("eC0", MC.build_c([m0, m1], eps, delta, cls, ic_models=[0])),
                       ("k10", MC.build_c([m1], eps, None, cls)),
                       ("k11", MC.build_c([m1], eps, delta, cls))):
            out[(cls, st, key)] = ex(L, f"{cls}_{st}_{key}")
        out[(cls, st, "dstar")] = ex(MC.build_c([m0, m1], eps, None, cls, delta_var=True, err_cap=out[(cls, st, "e10")]),
                                     f"{cls}_{st}_dstar")
print("\nSUMMARY (exact; floats shown)")
for cls in ("A", "N", "NS"):
    e00, e01 = out[(cls, "e00")], out[(cls, "e01")]
    for st, _ in settings:
        g = lambda k: out[(cls, st, k)]
        d2 = g("e11") - g("e10") - e01 + e00
        print(f"class {cls} setting ({st}): e00 {float(e00):.6f} e10 {float(g('e10')):.6f} e01 {float(e01):.6f} "
              f"e11 {float(g('e11')):.6f} E(C,c0) {float(g('eC0')):.6f} 2nd-diff {float(d2):+.6f} "
              f"belief {float(g('e11')-g('eC0')):+.6f} robust {float(g('eC0')-e01):+.6f} delta* {float(g('dstar')):.6f} "
              f"| known: k10 {float(g('k10')):.6f} k11 {float(g('k11')):.6f}")
    for st in ("ii", "iii"):
        d2 = lambda s: out[(cls, s, "e11")] - out[(cls, s, "e10")] - e01 + e00
        A2 = d2(st) - d2("i"); Ad = out[(cls, st, "dstar")] - out[(cls, "i", "dstar")]
        print(f"  amplification ({st} vs i), class {cls}: second-difference change {float(A2):+.6f} (exact {A2}); "
              f"delta* change {float(Ad):+.6f} (exact {Ad})")
for st, _ in settings:
    c = out[("NS", st, "e11")] - out[("A", st, "e11")]
    print(f"cost of symmetrising (NS - A) in e11, setting ({st}): {float(c):+.6f} (exact {c}); "
          f"of non-adaptivity (N - A): {float(out[('N', st, 'e11')] - out[('A', st, 'e11')]):+.6f}")
json.dump({str(k): str(v) for k, v in out.items()}, open("out_c_values.json", "w"), indent=0)
