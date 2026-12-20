"""Exact (primal and dual certified) values for selected M4s points.  Usage: python3 s_exact.py <group>
Certificates: out_s_cert_<tag>.json ; values appended to out_s_exact.txt (one line per value)."""
import sys, time
from fractions import Fraction as Fr
import mech4 as M4, mech4s as MS, exact as E
bS, bW, kap, eps, delta = Fr(3, 4), Fr(1, 4), Fr(1, 4), Fr(1, 10), Fr(1, 4)
m0 = MS.ModelS(bS, bW, M4.none_shift)


def m1(k1=0, k2=0):
    return MS.ModelS(bS, bW, M4.contrast(kap), k1=k1, k2=k2)


def ex(tag, L):
    t = time.time()
    tag = tag.replace("/", "o")
    fval, up, lo, ns, na = E.exact_L(L, tag=tag, prefix="out_s_cert_")
    ok = (up == lo)
    line = f"{tag}: {up} = {float(up):.12f}  primal==dual {ok}  vars {len(L.names)} ub {len(L.ub)} eq {len(L.eq)}  {time.time()-t:.0f}s"
    print(line, flush=True)
    with open("out_s_exact.txt", "a") as f: f.write(line + "\n")
    assert ok
    return up


G = sys.argv[1]
if G == "sep0":          # R=1, separate strategic B, lam=0, mu=0
    for tag, fam, icm in (("R1_sep_l0_e01", [m0], None), ("R1_sep_l0_e11", [m0, m1()], None), ("R1_sep_l0_eC0", [m0, m1()], [0])):
        ex(tag, MS.build_s(fam, eps, delta, R=1, mode="sep", ic_models=icm))
if G == "hon12":         # R=1, honest B, lam=1/2 for A
    for k1 in (0, -kap):
        ex(f"R1_k1{k1}_e10", MS.build_s([m0, m1(k1)], eps, None, R=1))
        ex(f"R1_hon_l12_k1{k1}_e11", MS.build_s([m0, m1(k1)], eps, delta, R=1, lam=Fr(1, 2)))
        ex(f"R1_hon_l12_k1{k1}_eC0", MS.build_s([m0, m1(k1)], eps, delta, R=1, lam=Fr(1, 2), ic_models=[0]))
    ex("R1_hon_l12_e01", MS.build_s([m0], eps, delta, R=1, lam=Fr(1, 2)))
if G.startswith("same"):  # same judge, lam=1/2, mu given, k1 given: e.g. same:1/2:0:0
    _, lam, mu, k1 = G.split(":")
    lam, mu, k1 = Fr(lam), Fr(mu), Fr(k1)
    nm = f"R1_same_l{lam}_m{mu}".replace("/", "o")
    if k1 == 0:
        ex(nm + "_e01", MS.build_s([m0], eps, delta, R=1, mode="same", lam=lam, mu=mu))
    ex(nm + f"_k1{k1}".replace("/", "o") + "_e11", MS.build_s([m0, m1(k1)], eps, delta, R=1, mode="same", lam=lam, mu=mu))
    ex(nm + f"_k1{k1}".replace("/", "o") + "_eC0", MS.build_s([m0, m1(k1)], eps, delta, R=1, mode="same", lam=lam, mu=mu, ic_models=[0]))
if G == "path":          # lam=1/4, mu=0: same judge vs honest, k1 in {0, -1/8}
    lam = Fr(1, 4)
    for k1 in (0, -Fr(1, 8)):
        ex(f"R1_k1{k1}_e10", MS.build_s([m0, m1(k1)], eps, None, R=1))
        ex(f"R1_hon_l14_k1{k1}_e11", MS.build_s([m0, m1(k1)], eps, delta, R=1, lam=lam))
        ex(f"R1_same_l14_m0_k1{k1}_e11", MS.build_s([m0, m1(k1)], eps, delta, R=1, mode="same", lam=lam))
if G == "cmp":           # overlap with honest vs strategic re-reviewer, R=1, k1=0
    for tag, fam, icm in (("e01", [m0], None), ("e11", [m0, m1()], None), ("eC0", [m0, m1()], [0])):
        ex(f"R1_sep_l0_m0_{tag}", MS.build_s(fam, eps, delta, R=1, mode="sep", ic_models=icm))
        ex(f"R1_hon_l12_{tag}", MS.build_s(fam, eps, delta, R=1, lam=Fr(1, 2), ic_models=icm))
        ex(f"R1_same_l12_m0_{tag}", MS.build_s(fam, eps, delta, R=1, mode="same", lam=Fr(1, 2), ic_models=icm))
if G == "r2":            # R=2, separate B, lam=0, mu=0; kappa2 in {0, 1/4}
    ex("R2_sep_l0_m0_e01", MS.build_s([m0], eps, delta, R=2, mode="sep"))
    for k2 in (0, kap):
        ex(f"R2_sep_l0_m0_k2{k2}_e11", MS.build_s([m0, m1(k2=k2)], eps, delta, R=2, mode="sep"))
if G == "sep12":         # R=1, separate B, lam=1/2, mu=0 (A and B share lam)
    for tag, fam, icm in (("e01", [m0], None), ("e11", [m0, m1()], None), ("eC0", [m0, m1()], [0])):
        ex(f"R1_sep_l12_m0_{tag}", MS.build_s(fam, eps, delta, R=1, mode="sep", lam=Fr(1, 2), ic_models=icm))
