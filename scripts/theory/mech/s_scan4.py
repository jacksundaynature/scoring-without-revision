"""Path search, same judge (R=1): context k1 of the judge's re-review (from the last first-pass act, under c1).
For each (lam, mu, k1): e11 under the same-judge mode and under an honest re-review (A's types lam), both with k1.
Raw effect = e11(k1) - e11(0); difference in differences DiD = raw(same) - raw(honest).  e00, e10, e01 do not
depend on k1 (e10 checked).  Float."""
from fractions import Fraction as Fr
import mech4 as M4, mech4s as MS
bS,bW,kap,eps,delta=Fr(3,4),Fr(1,4),Fr(1,4),Fr(1,10),Fr(1,4)
m0=MS.ModelS(bS,bW,M4.none_shift)
F=lambda L: M4.solve_float(L)[1]
ks=(0,Fr(1,8),-Fr(1,8),kap,-kap)
for k1 in ks:
    print(f"e10 k1={k1}: {F(MS.build_s([m0,MS.ModelS(bS,bW,M4.contrast(kap),k1=k1)],eps,None,R=1)):.9f}",flush=True)
for lam in (Fr(1,4),Fr(1,2),Fr(3,4)):
    hon={k1:F(MS.build_s([m0,MS.ModelS(bS,bW,M4.contrast(kap),k1=k1)],eps,delta,R=1,lam=lam)) for k1 in ks}
    for mu in (0,Fr(1,8),Fr(1,4)):
        sm={k1:F(MS.build_s([m0,MS.ModelS(bS,bW,M4.contrast(kap),k1=k1)],eps,delta,R=1,mode="same",lam=lam,mu=mu)) for k1 in ks}
        for k1 in ks[1:]:
            raw=sm[k1]-sm[0]; rh=hon[k1]-hon[0]
            print(f"lam={str(lam):4s} mu={str(mu):4s} k1={str(k1):5s}: e11 same {sm[0]:.6f}->{sm[k1]:.6f} raw {raw:+.6f} | honest {hon[0]:.6f}->{hon[k1]:.6f} raw {rh:+.6f} | DiD {raw-rh:+.6f}",flush=True)
