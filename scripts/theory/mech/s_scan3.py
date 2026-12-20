"""R=2, separate strategic re-reviewer B (does both re-reviews; the 2nd is judged against the 1st under c1, size k2).
Float. Common type family lam for A and B, accuracy bonus mu for B's reports. Main parameters as M4."""
from fractions import Fraction as Fr
import mech4 as M4, mech4s as MS
bS,bW,kap,eps,delta=Fr(3,4),Fr(1,4),Fr(1,4),Fr(1,10),Fr(1,4)
m0=MS.ModelS(bS,bW,M4.none_shift)
F=lambda L: M4.solve_float(L)[1]
base={}
for k2 in (0,kap,-kap):
    m1=MS.ModelS(bS,bW,M4.contrast(kap),k2=k2)
    base[k2]=F(MS.build_s([m0,m1],eps,None,R=2))
e00=F(MS.build_s([m0],eps,None,R=2))
print(f"e00 {e00:.6f} e10 " + " ".join(f"k2={k}:{v:.6f}" for k,v in base.items()), flush=True)
for mode,lam,mu in (("honest",0,0),("sep",0,0),("sep",0,Fr(1,8)),("honest",Fr(1,2),0),("sep",Fr(1,2),0),("sep",Fr(1,2),Fr(1,8))):
    e01=F(MS.build_s([m0],eps,delta,R=2,mode=mode,lam=lam,mu=mu))
    for k2 in (0,kap,-kap):
        m1=MS.ModelS(bS,bW,M4.contrast(kap),k2=k2)
        e11=F(MS.build_s([m0,m1],eps,delta,R=2,mode=mode,lam=lam,mu=mu))
        eC0=F(MS.build_s([m0,m1],eps,delta,R=2,mode=mode,lam=lam,mu=mu,ic_models=[0]))
        d2=e11-base[k2]-e01+e00
        print(f"R=2 mode={mode:6s} lam={str(lam):4s} mu={str(mu):4s} k2={str(k2):5s}: e01 {e01:.6f} e10 {base[k2]:.6f} e11 {e11:.6f} eC0 {eC0:.6f} 2nd {d2:+.6f} belief {e11-eC0:+.6f}", flush=True)
