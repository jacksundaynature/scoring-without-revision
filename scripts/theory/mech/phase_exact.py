"""Exact (primal = dual) values at representative cells of the phase grid. -> out_phase_exact.txt, out_phase_cert_*.json"""
from fractions import Fraction as Fr
import phase as PH, exact as E
cells = [("contrast", Fr(2,3), Fr(1,3), Fr(1,4), "fixed"),
         ("low", Fr(4,5), Fr(1,10), Fr(1,4), "fixed"),
         ("low", Fr(4,5), Fr(1,10), Fr(1,4), "gen"),
         ("sym", Fr(3,4), Fr(1,4), Fr(1,4), "gen"),
         ("low", Fr(3,4), Fr(1,8), Fr(1,4), "R0")]
eps = Fr(1,10)
out = open("out_phase_exact.txt", "w")
for fam, p, kap, d, cls in cells:
    ms = PH.family(fam, p, kap)
    v = {}
    for key, L in (("e00", PH.build(ms[:1], eps, None, cls)), ("e10", PH.build(ms, eps, None, cls)),
                   ("e01", PH.build(ms[:1], eps, d, cls)), ("e11", PH.build(ms, eps, d, cls)),
                   ("eC0", PH.build(ms, eps, d, cls, ic_models=[0]))):
        tag = f"{fam}_p{p}_k{kap}_d{d}_{cls}_{key}".replace("/", "o")
        fval, up, lo, ns, na = E.exact_L(L, tag=tag, prefix="out_phase_cert_")
        assert up == lo, tag
        v[key] = up
    d2 = v["e11"] - v["e10"] - v["e01"] + v["e00"]
    line = (f"{fam} p={p} kappa={kap} delta={d} {cls}: " + " ".join(f"{k}={x}" for k, x in v.items())
            + f" | second difference {d2} = {float(d2):.12f} | belief {v['e11']-v['eC0']} | robustness {v['eC0']-v['e01']} | order cost {v['e10']-v['e00']}")
    print(line, flush=True); out.write(line + "\n"); out.flush()
